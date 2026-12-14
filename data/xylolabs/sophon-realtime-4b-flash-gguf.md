# Xylolabs/Sophon-Realtime-4B-Flash-GGUF

## Resumen

Sophon-Realtime-4B-Flash-GGUF es la conversión a formato GGUF del componente de texto (denominado "thinker" en la documentación del autor) del modelo adventists-ai/Sophon-Realtime-4B-Flash. Lo publica Xylolabs, un tercero que toma los pesos originales de Adventists.ai y los cuantiza para su uso con llama.cpp. Es, por tanto, un artefacto de despliegue, no un modelo nuevo: el interés está en que permite ejecutar en local y con hardware modesto el "cerebro" lingüístico de un sistema de voz full-duplex de 4B parámetros.

El modelo base pertenece a la familia Sophon-Realtime, un sistema de conversación por voz en tiempo real que escucha mientras el usuario habla, decide cuándo ha terminado y responde con etiquetas de sonido. Esta versión GGUF incluye únicamente el modelo de texto; el codificador de audio, el "talker" y las voces no están incluidos, de modo que sirve para generar y razonar sobre texto, no para reproducir la experiencia de voz completa.

La relevancia práctica es doble: por un lado, ofrece cuantizaciones desde Q2_K (1,67 GB) hasta Q8_0 (4,28 GB) con métricas de divergencia KL y acuerdo top-1 frente a BF16 publicadas por el autor de la conversión; por otro, mantiene la licencia Apache 2.0 del modelo original, lo que facilita su uso comercial. El contexto máximo indicado en los ejemplos de ejecución es de 32.768 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de texto de 4B; la model card no detalla la arquitectura interna) |
| Parámetros totales | 4.022.468.096 (4B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de ejecución con `-c 32768`) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K (con imatrix) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo de texto más allá de que forma parte de un sistema full-duplex de 4B parámetros. El sistema completo del que procede combina un modelo de texto ("thinker"), un codificador de audio y un modelo de habla; esta conversión GGUF aísla solo el primero. Los detalles sobre número de tokens de entrenamiento, composición del dataset o uso de RLHF/DPO no están disponibles en la información proporcionada.

La innovación destacable del sistema original es su diseño full-duplex: el modelo escucha mientras el usuario habla y decide a partir de la voz cuándo ha terminado, escribe una respuesta con etiquetas de sonido (`[laughter]`, `[cough]`, `[sigh]`, `[breath]`, `<strong>…</strong>`) y habla mientras la genera. En la variante Flash, un modelo de habla más ligero pronuncia la respuesta etiquetada con un pase forward por cada trama de 80 ms. Esta conversión GGUF no incluye esa parte de habla. La cuantización se realizó con una matriz de importancia (imatrix) y el autor publica métricas de fidelidad frente a BF16.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento y respuesta multi-turno dentro de la ventana de contexto de 32K tokens.
- Generación de etiquetas de sonido y marcas de énfasis propias del sistema Sophon-Realtime (el modelo de texto las produce, aunque esta conversión no las convierte en audio).
- Integración con llama.cpp mediante `llama-server` y compatibilidad con plantillas Jinja (`--jinja`).
- Soporte de decodificación con caché KV en f16 para contextos largos.
- No incluye capacidades de audio, visión ni síntesis de voz: el codificador de audio, el talker y las voces quedan fuera de esta conversión.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Chat de texto local en chino e inglés: desplegar el modelo con `llama-server` en una estación de trabajo para conversaciones multi-turno con hasta 32K tokens de contexto, aprovechando las cuantizaciones Q4_K_M o Q5_K_M como equilibrio entre tamaño y fidelidad.
- Prototipado de sistemas de voz sin GPU dedicada: usar el "thinker" en GGUF para desarrollar y depurar la lógica de generación de respuestas con etiquetas de sonido antes de integrarlo con el resto del pipeline de audio del sistema original.
- Asistente conversacional en hardware de consumo: ejecutar la variante Q4_K_M (2,50 GB) en una GPU de gama media o incluso en CPU, adecuada para demos y entornos de desarrollo con recursos limitados.
- Generación de diálogos con marcas expresivas: producir texto con etiquetas `[laughter]`, `[sigh]` o `<strong>` para alimentar posteriormente un motor TTS externo que las interprete.
- Evaluación comparativa de cuantizaciones: emplear las métricas KL y top-1 publicadas para elegir el nivel de cuantización según el presupuesto de VRAM y la tolerancia a la pérdida de fidelidad en una aplicación concreta.
- Despliegue en Apple Silicon y entornos sin CUDA: al estar en GGUF, puede ejecutarse con llama.cpp en CPU o con aceleración Metal, útil para pruebas en portátiles.
- Servicio de texto ligero en producción: con 4B parámetros y licencia Apache 2.0, sirve para tareas de generación acotadas donde no se requiere un modelo mayor.

## Benchmarks y rendimiento

El autor de la conversión publica métricas de fidelidad de cada cuantización frente a BF16 (divergencia KL y acuerdo top-1) sobre WikiText-2, un conjunto de chat y un conjunto held-out:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB | 0,001298 | 98,27% | 0,001165 | 98,53% | 0,002291 | 98,06% |
| Q6_K | 3,31 GB | 0,004544 | 96,73% | 0,004013 | 97,18% | 0,006404 | 96,84% |
| Q5_K_M | 2,89 GB | 0,010587 | 95,33% | 0,009248 | 96,14% | 0,012417 | 95,22% |
| Q4_K_M | 2,50 GB | 0,036419 | 91,78% | 0,030192 | 92,67% | 0,035295 | 91,02% |
| Q4_K_S | 2,38 GB | 0,042298 | 91,12% | 0,036180 | 92,33% | 0,040708 | 90,63% |
| Q3_K_M | 2,08 GB | 0,117611 | 85,58% | 0,099802 | 86,39% | 0,136515 | 82,92% |
| Q2_K | 1,67 GB | 0,364607 | 74,48% | 0,368231 | 77,22% | 0,479837 | 69,51% |

Del sistema original se menciona una puntuación de 87,7 en Full-Duplex-Bench v1.0 (media de 4 tareas) para la variante Flash completa y un tiempo hasta el primer audio de 0,21 s en una RTX PRO 6000. Estos datos corresponden al sistema completo con audio, no a esta conversión de solo texto. No se han publicado resultados de benchmarks de conocimiento o razonamiento (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos van de 1,67 GB (Q2_K) a 4,28 GB (Q8_0). A ello se suma la caché KV; el autor indica que la caché KV en f16 a 32K de contexto ocupa 4,83 GB.
- Configuración de referencia: Q8_0 (4,28 GB) más caché KV f16 a 32K (4,83 GB) ronda los 9,1 GB, por lo que cabe en GPUs de 12 GB o más.
- GPU recomendadas: cualquier GPU con 8-12 GB o más para las cuantizaciones mayores; las variantes Q4 y Q3 caben en GPUs de 6-8 GB.
- GPU de consumo: sí, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y similares; las cuantizaciones pequeñas pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp (requiere la versión `cd959bae` o posterior), con `llama-server` y la opción `--jinja`; también es compatible con cualquier frontend que consuma GGUF vía llama.cpp.
- Comando de ejemplo: `./build/bin/llama-server -m Sophon-Realtime-4B-Flash-Q4_K_M.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput: no disponibles para esta conversión de solo texto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de conocimiento ni de especificaciones de arquitectura del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría. La comparación más directa disponible es con las otras variantes del mismo sistema Sophon-Realtime 4B:

| Modelo | Parámetros | Contexto | Full-Duplex-Bench v1.0 | Primer audio | VRAM | Licencia |
|---|---|---:|---:|---:|---:|---|
| Sophon-Realtime-4B-Flash (sistema completo) | 4B (texto) + habla ligera | no disponible | 87,7 | 0,21 s | ~21 GB (GPU 24 GB) | Apache 2.0 |
| Sophon-Realtime-4B-Tag | 4B (texto) + TTS expresivo | no disponible | 94,3 | 0,4 s | ~27 GB (GPU 32 GB) | Apache 2.0 |
| Sophon-Realtime-4B-E2E | 4B (texto) + talker ~350M | no disponible | 92,3 | 0,31 s | ~31 GB (GPU 32 GB) | Apache 2.0 |
| Esta conversión GGUF (solo texto) | 4B | 32K | no aplica | no aplica | 1,67-4,28 GB + KV | Apache 2.0 |

Comparación con modelos de texto de 4B de otros autores: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Esta conversión incluye únicamente el modelo de texto; no reproduce la funcionalidad de voz del sistema original (sin codificador de audio, sin talker, sin voces).
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Las cuantizaciones bajas pierden fidelidad de forma notable: Q2_K cae al 74,48% de acuerdo top-1 en WikiText-2 y Q3_K_M al 85,58%, frente al 98,27% de Q8_0. Para producción conviene Q5_K_M o superior.
- Riesgo de alucinación inherente a un modelo de 4B parámetros; no se han publicado evaluaciones de veracidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la conversión remite al NOTICE y a la licencia del modelo original; conviene revisar ambos documentos antes de redistribuir.
- Requiere una versión concreta de llama.cpp (`cd959bae` o posterior); versiones anteriores pueden no cargar los pesos correctamente.
- El contexto de 32K con caché KV en f16 consume 4,83 GB adicionales, lo que puede agotar la VRAM en GPUs pequeñas; reducir `-c` o usar caché cuantizada mitiga el problema.
- No hay información sobre soporte de tool calling, agentes o modos de razonamiento explícitos; no debe asumirse su disponibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-GGUF
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Model card del modelo base (referencia citada): https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash/blob/60135a5b72eed8811ff27e91c4ef547de41eb9da/README.md
- Variante MLX para Apple Silicon: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash-MLX
- Variante Tag: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Tag
- Variante E2E: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-E2E
- ModelScope (Tag): https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-Tag
- ModelScope (Flash): https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-Flash
- ModelScope (E2E): https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-E2E
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime
- Repositorio GitHub: https://github.com/adventists-ai/sophon-realtime
- Changelog: https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md
- API alojada: https://api.adventists.ai/console/
- Documentación de la API: https://api.adventists.ai/console/docs
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
