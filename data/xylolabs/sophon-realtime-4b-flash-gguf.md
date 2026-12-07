# Xylolabs/Sophon-Realtime-4B-Flash-GGUF

## Resumen

Sophon-Realtime-4B-Flash-GGUF es la conversión a formato GGUF del componente de texto (denominado "thinker" en la documentación del autor) del modelo adventists-ai/Sophon-Realtime-4B-Flash, un modelo multimodal de conversación por voz en tiempo real desarrollado por Adventists.ai. La conversión y cuantización la ha realizado Xylolabs mediante llama.cpp, publicando siete niveles de cuantización (Q8_0 a Q2_K) junto con un fichero imatrix. El modelo base pertenece a la familia Sophon-Realtime, que incluye variantes de 4B y 32B parámetros con diseño full-duplex.

El modelo resuelve el problema de mantener conversaciones de voz naturales con detección de turno basada en la voz del usuario, generación de respuestas con etiquetas de sonido y síntesis de habla simultánea a la escritura. Sin embargo, esta conversión GGUF incluye únicamente el modelo de texto: el codificador de audio, el talker y las voces no están incluidos, por lo que no es posible ejecutar el pipeline de voz completo solo con estos ficheros.

Con 4.022 millones de parámetros y licencia Apache 2.0, la relevancia de esta ficha radica en que permite ejecutar el componente de razonamiento del modelo en hardware de consumo mediante llama.cpp, con cuantizaciones que van desde 1,67 GB (Q2_K) hasta 4,28 GB (Q8_0), y una ventana de contexto de 32.768 tokens según el ejemplo de ejecución de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (componente de texto del modelo Sophon-Realtime-4B-Flash; arquitectura exacta no disponible) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE según la informacion disponible) |
| Longitud de contexto | 32.768 tokens (según ejemplo de ejecución con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del componente de texto más allá de que se trata del "thinker" del modelo Sophon-Realtime-4B-Flash. El modelo base emplea un diseño full-duplex que combina un modelo de lenguaje con capacidades de conversación por voz: escucha mientras el usuario habla, decide a partir de la voz cuándo ha terminado el turno, escribe una respuesta con etiquetas de sonido (`[laughter]`, `[cough]`, `[sigh]`, `[breath]`, `<strong>…</strong>`) y habla mientras escribe. En la variante Flash, un modelo de habla más ligero y rápido pronuncia la respuesta etiquetada con un pase forward por cada fotograma de 80 ms.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del repositorio GGUF no incluye información sobre innovaciones técnicas del componente de texto más allá de su integración en el pipeline full-duplex. La cuantización se realizó con llama.cpp (commit `cd959bae` o superior) e incluye un fichero imatrix de 7,77 MB para guiar el proceso.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Generación de respuestas con etiquetas de sonido para el pipeline de voz del modelo base (risa, tos, suspiro, respiración, énfasis).
- Razonamiento multi-turno dentro de un contexto de 32.768 tokens.
- Integración con llama.cpp mediante `llama-server` con soporte de plantilla Jinja (`--jinja`).
- El modelo base soporta conversación full-duplex con detección de turno basada en voz, aunque esta conversión GGUF no incluye el codificador de audio ni el talker.
- Compatibilidad con endpoints (`endpoints_compatible` según los tags del repositorio).

## Casos de uso

- Razonamiento de texto en local: el componente thinker puede emplearse como modelo de chat en llama.cpp para generar las respuestas textuales que posteriormente un pipeline de TTS externo convertiría en voz, sustituyendo al modelo de habla original.
- Prototipado de asistentes conversacionales: con 32K de contexto y cuantizaciones desde 1,67 GB, permite iterar sobre lógica de diálogo en máquinas sin GPU dedicada antes de desplegar el pipeline completo de voz.
- Generación de diálogos con anotaciones expresivas: el modelo produce etiquetas de sonido que pueden parsearse para controlar un motor TTS propio, útil en desarrollo de videojuegos o contenidos interactivos.
- Evaluación de cuantizaciones: los datos de KL y top-1 frente a BF16 publicados permiten elegir el nivel de compresión adecuado según el presupuesto de VRAM y la tolerancia a pérdida de calidad en producción.
- Despliegue en entornos con restricciones de memoria: la versión Q2_K (1,67 GB) cabe en GPUs de gama baja o incluso en CPU, adecuada para tareas de generación de texto menos exigentes.
- Investigación sobre modelos bilingües chino-inglés: permite estudiar el comportamiento del componente de texto de un modelo de voz en tareas de razonamiento y conversación sin necesidad de infraestructura de audio.
- Servicio de chat compatible con OpenAI: mediante `llama-server` se expone una API compatible con `/v1/chat/completions`, facilitando la integración en aplicaciones existentes.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (KL divergence y top-1 agreement frente a BF16) sobre WikiText-2, un conjunto de chat y un conjunto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB | 0,001298 | 98,27% | 0,001165 | 98,53% | 0,002291 | 98,06% |
| Q6_K | 3,31 GB | 0,004544 | 96,73% | 0,004013 | 97,18% | 0,006404 | 96,84% |
| Q5_K_M | 2,89 GB | 0,010587 | 95,33% | 0,009248 | 96,14% | 0,012417 | 95,22% |
| Q4_K_M | 2,50 GB | 0,036419 | 91,78% | 0,030192 | 92,67% | 0,035295 | 91,02% |
| Q4_K_S | 2,38 GB | 0,042298 | 91,12% | 0,036180 | 92,33% | 0,040708 | 90,63% |
| Q3_K_M | 2,08 GB | 0,117611 | 85,58% | 0,099802 | 86,39% | 0,136515 | 82,92% |
| Q2_K | 1,67 GB | 0,364607 | 74,48% | 0,368231 | 77,22% | 0,479837 | 69,51% |

El modelo base (variante Flash) obtiene 87,7 en Full-Duplex-Bench v1.0 (media de 4 tareas), según la model card del modelo original. No se han publicado resultados de benchmarks de razonamiento (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: entre 1,67 GB (Q2_K) y 4,28 GB (Q8_0) solo para los pesos; el KV cache en f16 a 32K de contexto ocupa 4,83 GB adicionales.
- Configuración recomendada por el autor: Q4_K_M (2,50 GB) con `-ngl 99 -c 32768`.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M con contexto completo; RTX 3060/4060 en adelante. El modelo base completo requiere una GPU de 24 GB (usa ~21 GB), pero esta conversión GGUF solo contiene el thinker.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en GPUs de 8 GB o menos si se ajusta el contexto; Q2_K y Q3_K_M pueden ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (versión `cd959bae` o superior), `llama-server` con `--jinja`. No se mencionan vLLM, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sophon-Realtime-4B-Flash-GGUF | 4,02B | 32.768 | Apache 2.0 | GGUF | Solo componente de texto; pipeline de voz incompleto |
| Sophon-Realtime-4B-Flash (base) | 4,02B (thinker) + audio/talker | No disponible | Apache 2.0 | Safetensors / MLX | Pipeline full-duplex completo; requiere ~21 GB en GPU de 24 GB |
| Sophon-Realtime-4B-Tag | No disponible | No disponible | Apache 2.0 | No disponible | Variante con modelo de habla expresivo; 94,3 en Full-Duplex-Bench |
| Sophon-Realtime-4B-E2E | No disponible (talker ~350M) | No disponible | Apache 2.0 | No disponible | Variante end-to-end con talker compacto; 92,3 en Full-Duplex-Bench |

No se dispone de comparación con modelos de texto de 4B de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Esta conversión GGUF contiene únicamente el componente de texto (thinker); el codificador de audio, el talker y las voces no están incluidos, por lo que no puede ejecutar el pipeline de voz completo de forma autónoma.
- Idiomas limitados a chino e inglés; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Las cuantizaciones bajas pierden calidad de forma notable: Q3_K_M baja al 85,58% de top-1 en WikiText-2 y Q2_K al 74,48%, con un KL de 0,36, lo que puede provocar degradación en tareas de razonamiento.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Aunque la licencia es Apache 2.0, conviene verificar el fichero NOTICE y la licencia del modelo base para cumplir con los requisitos de atribución en uso comercial.
- Requiere llama.cpp en el commit `cd959bae` o superior; versiones anteriores pueden no cargar los ficheros correctamente.
- El contexto máximo verificado en el ejemplo de ejecución es de 32.768 tokens; no se documenta si el modelo base soporta ventanas mayores.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-GGUF
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Variante MLX: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash-MLX
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime
- Repositorio GitHub: https://github.com/adventists-ai/sophon-realtime
- Changelog: https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md
- API alojada: https://api.adventists.ai/console/
- Documentación de la API: https://api.adventists.ai/console/docs
- llama.cpp (commit referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
