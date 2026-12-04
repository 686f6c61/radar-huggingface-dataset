# Xylolabs/Sophon-Realtime-4B-Flash-GGUF

## Resumen

Sophon-Realtime-4B-Flash es un modelo de lenguaje de 4.022 millones de parámetros (4B) desarrollado por Adventists.ai, del que Xylolabs publica esta conversión a GGUF para su uso con llama.cpp. Forma parte de la familia Sophon-Realtime, un sistema de voz full-duplex pensado para conversación en tiempo real, donde este modelo actúa como el "pensador" (thinker) que genera respuestas de texto con etiquetas de sonido. Esta ficha cubre exclusivamente los pesos del modelo de texto cuantizados; el codificador de audio, el talker y las voces del sistema original no están incluidos en este repositorio.

El modelo base se distribuye bajo licencia Apache 2.0, soporta chino e inglés y está diseñado para integrarse en pipelines de generación de texto conversacional. La relevancia de esta versión GGUF radica en que permite ejecutar el componente de texto en hardware de consumo mediante cuantizaciones que van desde Q8_0 (4,28 GB) hasta Q2_K (1,67 GB), con métricas de fidelidad publicadas frente a la referencia BF16.

La conversión la firma Xylolabs, que ha generado un fichero imatrix para mejorar la calidad de las cuantizaciones y documenta la divergencia KL y la coincidencia top-1 de cada variante. El repositorio ocupa 19,1 GB e incluye siete cuantizaciones más la matriz de importancia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la información disponible) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo en llama-server) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza transformer y su función como componente de texto ("thinker") dentro de un sistema de voz full-duplex. En el diseño original de Sophon-Realtime, este modelo escucha mientras el usuario habla, decide a partir de la voz cuándo ha terminado y escribe una respuesta con etiquetas de sonido como `[laughter]`, `[cough]`, `[sigh]`, `[breath]` o `<strong>…</strong>`, que después son vocalizadas por un modelo de habla ligero (un forward pass por cada trama de 80 ms en la variante Flash).

No se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a GGUF realizada por Xylolabs emplea una matriz de importancia (imatrix) para guiar la cuantización y requiere llama.cpp en el commit `cd959bae` o posterior. La variante Flash del sistema completo alcanza 87,7 en la media de cuatro tareas de Full-Duplex-Bench v1.0 y un tiempo hasta el primer audio de 0,21 s en una RTX PRO 6000, aunque estos datos corresponden al sistema completo y no al modelo de texto aislado.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Producción de respuestas con etiquetas de sonido no verbales (`[laughter]`, `[cough]`, `[sigh]`, `[breath]`, `<strong>…</strong>`) para su posterior síntesis por el componente de habla.
- Funcionamiento como "thinker" dentro de un pipeline de voz full-duplex: recibe la transcripción y genera el texto que se vocaliza mientras se escribe.
- Compatibilidad con endpoints (`endpoints_compatible`) según las etiquetas del repositorio.
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio directo ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo genera el texto de respuesta que un componente TTS vocaliza, con etiquetas de sonido que aportan naturalidad a la conversación; encaja en arquitecturas full-duplex donde la latencia del componente de texto es crítica.
- Chat conversacional multilingüe chino-inglés: útil para aplicaciones de atención al cliente o asistentes que deban alternar entre ambos idiomas con un contexto de hasta 32K tokens.
- Despliegue en hardware de consumo: con Q4_K_M (2,50 GB) o Q5_K_M (2,89 GB) puede ejecutarse en GPUs de gama media o incluso en CPU mediante llama.cpp, lo que facilita prototipos locales sin infraestructura dedicada.
- Investigación en sistemas de diálogo por voz: sirve como bloque de texto reproducible para experimentar con pipelines de voz sin depender de APIs propietarias, gracias a su licencia Apache 2.0.
- Generación de diálogos con prosodia marcada: las etiquetas de sonido permiten construir guiones conversacionales que un motor TTS interpreta con risas, suspiros o énfasis.
- Evaluación de cuantizaciones: el repositorio publica métricas KL y top-1 por cuantización, lo que lo convierte en un caso práctico para estudiar el impacto de la compresión en modelos de 4B.
- Integración en servicios compatibles con OpenAI Realtime: el sistema original expone `/v1/realtime` y `/v1/chat/completions`, de modo que el componente de texto puede encajar en arquitecturas ya existentes de ese ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de conocimiento o razonamiento (MMLU, HumanEval, GSM8K) en la información disponible. Sí se incluyen métricas de fidelidad de cuantización frente a BF16:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB | 0,001298 | 98,27% | 0,001165 | 98,53% | 0,002291 | 98,06% |
| Q6_K | 3,31 GB | 0,004544 | 96,73% | 0,004013 | 97,18% | 0,006404 | 96,84% |
| Q5_K_M | 2,89 GB | 0,010587 | 95,33% | 0,009248 | 96,14% | 0,012417 | 95,22% |
| Q4_K_M | 2,50 GB | 0,036419 | 91,78% | 0,030192 | 92,67% | 0,035295 | 91,02% |
| Q4_K_S | 2,38 GB | 0,042298 | 91,12% | 0,036180 | 92,33% | 0,040708 | 90,63% |
| Q3_K_M | 2,08 GB | 0,117611 | 85,58% | 0,099802 | 86,39% | 0,136515 | 82,92% |
| Q2_K | 1,67 GB | 0,364607 | 74,48% | 0,368231 | 77,22% | 0,479837 | 69,51% |

Como referencia del sistema completo (no del modelo de texto aislado), la variante Flash obtiene 87,7 en la media de cuatro tareas de Full-Duplex-Bench v1.0 y 0,21 s hasta el primer audio en una RTX PRO 6000.

## Requisitos de hardware

- VRAM estimada para los pesos: 1,67 GB (Q2_K), 2,08 GB (Q3_K_M), 2,38 GB (Q4_K_S), 2,50 GB (Q4_K_M), 2,89 GB (Q5_K_M), 3,31 GB (Q6_K) y 4,28 GB (Q8_0).
- Caché KV en f16 a 32K de contexto: 4,83 GB adicionales, según la model card.
- Presupuesto total orientativo a 32K de contexto: en torno a 7,3 GB con Q4_K_M y unos 9,1 GB con Q8_0.
- GPU recomendadas: cualquier GPU con al menos 8-10 GB de VRAM para Q4_K_M a contexto completo; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 son opciones válidas. Para Q8_0 a 32K conviene disponer de 10-12 GB.
- Cabe en GPU de consumo: sí, en la mayoría de modelos con 8 GB o más si se reduce el contexto o se usa Q4_K_S/Q4_K_M.
- Opciones de despliegue: llama.cpp (commit `cd959bae` o posterior), `llama-server` con `--jinja`, y cualquier herramienta basada en llama.cpp como Ollama o LM Studio (no confirmado explícitamente en la información disponible).
- Comando de ejemplo: `./build/bin/llama-server -m Sophon-Realtime-4B-Flash-Q4_K_M.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput: no disponibles para el modelo de texto aislado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Sophon-Realtime-4B-Flash (GGUF) | 4,02B | 32K | Apache 2.0 | GGUF | Componente de texto de un sistema de voz full-duplex; solo zh/en |
| Sophon-Realtime-4B-Tag | 4B | no disponible | Apache 2.0 | no disponible | Misma familia, variante con modelo de habla expresivo; requiere ~27 GB en una GPU de 32 GB |
| Sophon-Realtime-4B-E2E | 4B | no disponible | Apache 2.0 | no disponible | Misma familia, talker compacto de ~350M; requiere ~31 GB en una GPU de 32 GB |
| Sophon-Realtime-4B-Flash-MLX | 4B | no disponible | Apache 2.0 | MLX | Misma variante para Apple silicon con 16 GB o más |

No se dispone de datos de benchmarks comparativos frente a modelos de texto de propósito general de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio contiene únicamente los pesos del modelo de texto; el codificador de audio, el talker y las voces no están incluidos, por lo que no reproduce el sistema de voz completo por sí solo.
- Idiomas limitados a chino e inglés; no se garantiza un rendimiento adecuado en castellano.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de veracidad.
- Las cuantizaciones bajas degradan notablemente la fidelidad: Q2_K baja al 74,48% de coincidencia top-1 en WikiText-2 y Q3_K_M al 85,58%, por lo que no se recomiendan para producción sensible a la calidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Requiere llama.cpp en el commit `cd959bae` o posterior; versiones anteriores pueden no cargar correctamente el modelo.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` del repositorio, que atribuye la fuente original a Adventists.ai.
- No se documenta soporte de tool calling, agentes o visión, lo que limita su uso en pipelines que dependan de esas capacidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-GGUF
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Model card del modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash/blob/60135a5b72eed8811ff27e91c4ef547de41eb9da/README.md
- Variante MLX: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash-MLX
- Variante Tag: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Tag
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime
- Repositorio GitHub: https://github.com/adventists-ai/sophon-realtime
- Changelog: https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md
- API alojada: https://api.adventists.ai/console/
- Documentación de la API: https://api.adventists.ai/console/docs
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- ModelScope (Tag): https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-Tag
