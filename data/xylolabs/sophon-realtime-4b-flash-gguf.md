# Xylolabs/Sophon-Realtime-4B-Flash-GGUF

## Resumen

Sophon-Realtime-4B-Flash-GGUF es la versión cuantizada en formato GGUF del componente de texto (denominado "thinker") del modelo adventists-ai/Sophon-Realtime-4B-Flash, preparada por Xylolabs para su uso con llama.cpp. El modelo original forma parte de la familia Sophon-Realtime de Adventists.ai, un sistema de conversación por voz en tiempo real con diseño full-duplex: escucha mientras el usuario habla, decide a partir de la voz cuándo ha terminado la intervención y genera una respuesta con etiquetas de sonido. Esta conversión incluye únicamente el cerebro de texto de 4B parámetros; el codificador de audio, el talker y las voces no están incluidos.

El modelo base emplea una arquitectura transformer de aproximadamente 4.022 millones de parámetros (4B) y está orientado a conversación multilingüe en chino e inglés. La relevancia de esta ficha radica en que permite ejecutar el componente de razonamiento del sistema en hardware de consumo mediante cuantizaciones de 1,67 GB (Q2_K) hasta 4,28 GB (Q8_0), con métricas de degradación publicadas frente al modelo BF16 original. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base DuplexJev-4B-Para con adaptador de escritura de etiquetas fusionado) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en la invocación con llama-server; no se especifica el máximo oficial) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K (con fichero imatrix de 7,77 MB) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4B parámetros construido sobre DuplexJev-4B-Para, un modelo de voz abierto de Adventists.ai, al que se ha fusionado un adaptador para escribir etiquetas de sonido como `[laughter]`, `[cough]`, `[sigh]`, `[breath]` y marcadores `<strong>…</strong>`. El sistema completo Sophon-Realtime es full-duplex: el modelo escucha de forma continua, detecta el final del turno del usuario a partir de la señal de voz y emite la respuesta etiquetada mientras un modelo de habla más ligero la vocaliza (un pase forward por cada frame de 80 ms en la variante Flash). El cerebro de 4B es solo texto, sin capacidad de visión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la documentación proporcionada. La cuantización de Xylolabs se realizó con llama.cpp (requiere el commit `cd959bae` o posterior) y emplea un fichero imatrix para mejorar la precisión de las cuantizaciones bajas.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Escritura de etiquetas de sonido no verbales (`[laughter]`, `[cough]`, `[sigh]`, `[breath]`) y marcadores de énfasis (`<strong>…</strong>`) para su posterior síntesis por el modelo de habla.
- Razonamiento orientado a diálogo multi-turno en el contexto del sistema full-duplex.
- Compatibilidad con endpoints tipo OpenAI (`/v1/realtime` y `/v1/chat/completions`) cuando se sirve como parte del sistema completo con vLLM-Omni.
- Funcionamiento como modelo de texto independiente mediante llama.cpp con plantilla Jinja (`--jinja`).
- No dispone de visión, audio ni tool calling documentados en esta conversión.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo actúa como cerebro de texto que decide cuándo ha terminado el usuario y genera respuestas con etiquetas de sonido, integrándose en el pipeline full-duplex de Sophon-Realtime para atención al cliente o interfaces conversacionales.
- Despliegue en hardware de consumo: con cuantizaciones Q4_K_M (2,50 GB) o Q5_K_M (2,89 GB) puede ejecutarse en GPUs de 8-12 GB de VRAM, permitiendo prototipos de agentes conversacionales locales sin infraestructura en la nube.
- Investigación en conversación full-duplex: el modelo permite estudiar la detección de fin de turno y la generación de respuestas etiquetadas en un entorno reproducible con llama.cpp.
- Integración en aplicaciones de chat multilingüe (zh/en): el modelo puede servir como backend de texto para chats con contexto de hasta 32K tokens, aunque sin las capacidades de audio del sistema completo.
- Evaluación de cuantizaciones: las métricas KL y top-1 publicadas por Xylolabs permiten elegir el equilibrio entre tamaño y fidelidad (por ejemplo, Q6_K con 96,73% de top-1 frente a Q2_K con 74,48%) para entornos con restricciones de memoria.
- Sistemas de voz con presupuesto de latencia ajustado: la variante Flash del modelo base alcanza 0,21 s hasta el primer audio en una RTX PRO 6000, lo que lo hace adecuado para interacciones en tiempo real cuando se combina con el resto del pipeline.

## Benchmarks y rendimiento

Xylolabs publica métricas de fidelidad de cuantización (KL y top-1 frente a BF16) en tres conjuntos: WikiText-2, Chat y Held-out.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB | 0,001298 | 98,27% | 0,001165 | 98,53% | 0,002291 | 98,06% |
| Q6_K | 3,31 GB | 0,004544 | 96,73% | 0,004013 | 97,18% | 0,006404 | 96,84% |
| Q5_K_M | 2,89 GB | 0,010587 | 95,33% | 0,009248 | 96,14% | 0,012417 | 95,22% |
| Q4_K_M | 2,50 GB | 0,036419 | 91,78% | 0,030192 | 92,67% | 0,035295 | 91,02% |
| Q4_K_S | 2,38 GB | 0,042298 | 91,12% | 0,036180 | 92,33% | 0,040708 | 90,63% |
| Q3_K_M | 2,08 GB | 0,117611 | 85,58% | 0,099802 | 86,39% | 0,136515 | 82,92% |
| Q2_K | 1,67 GB | 0,364607 | 74,48% | 0,368231 | 77,22% | 0,479837 | 69,51% |

Del modelo base (4B) se publican además estos resultados en la model card upstream:

| Benchmark | 4B | 32B (publicado) |
|---|---:|---:|
| VoiceBench overall | 62,4 | 82,8 |
| Big Bench Audio (respuesta hablada, transcrita) | 44,3% | 81,8% |
| Full-Duplex-Bench v1.0 (4 tareas, media) | 87,7 (build Flash) | no disponible para 32B en la información proporcionada |

No hay resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q8_0 ocupan 4,28 GB y la caché KV en f16 a contexto de 32K requiere 4,83 GB, lo que suma aproximadamente 9,1 GB más overhead. Con Q4_K_M (2,50 GB) el total ronda los 7,5 GB a 32K de contexto.
- GPU recomendadas: el sistema completo Sophon-Realtime 4B Flash usa aproximadamente 21 GB en una GPU de 24 GB (por ejemplo, RTX 4090 o RTX PRO 6000). Esta conversión GGUF sola, al no incluir el codificador de audio ni el talker, puede ejecutarse en GPUs consumer de 8-12 GB con cuantizaciones Q4/Q5.
- Cabe en GPU consumer: sí, con Q4_K_M o inferiores en tarjetas de 8 GB o más; Q8_0 requiere al menos 10-12 GB para contexto largo.
- Opciones de despliegue: llama.cpp (llama-server, requiere commit `cd959bae` o posterior), con el fichero imatrix `Sophon-Realtime-4B-Flash.imatrix` (7,77 MB) para cuantizaciones. El sistema completo se sirve con vLLM-Omni. Existe una variante MLX para Apple Silicon con 16 GB o más.
- Latencia y throughput: no se publican cifras para la versión GGUF. En el sistema completo, el primer audio tarda 0,21 s en una RTX PRO 6000 para el build Flash.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sophon-Realtime-4B-Flash-GGUF | ~4B | 32K (ejemplo) | Apache 2.0 | GGUF en HF | Solo componente de texto; requiere el resto del pipeline para voz |
| Sophon-Realtime-4B-Tag | ~4B | no disponible | Apache 2.0 | HF y ModelScope | Variante con modelo de habla expresivo; usa ~27 GB en GPU de 32 GB |
| Sophon-Realtime-4B-E2E | ~4B | no disponible | Apache 2.0 | HF y ModelScope | Variante con talker de ~350M; usa ~31 GB en GPU de 32 GB |
| Sophon-Realtime-32B-Flash | ~32B | no disponible | Apache 2.0 | HF y ModelScope | Misma familia a mayor escala; VoiceBench 82,8 frente a 62,4 del 4B |

No se dispone de comparaciones con modelos de texto de 4B ajenos a la familia en la información proporcionada.

## Limitaciones y advertencias

- Esta conversión GGUF solo incluye el componente de texto ("thinker"); el codificador de audio, el talker y las voces no están incluidos, por lo que no puede usarse como sistema de voz por sí sola.
- El modelo base es solo de voz/texto: no tiene capacidad de visión.
- Idiomas limitados a chino e inglés; no se documenta soporte para castellano.
- La cuantización Q2_K degrada significativamente la fidelidad (top-1 de 69,51% en Held-out), por lo que no se recomienda para producción.
- Riesgo de alucinación y sesgos no documentados en la información disponible.
- El sistema completo está pensado para conversación en tiempo real; el uso como modelo de texto aislado puede no reflejar su comportamiento previsto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes adicionales tienen sus propias condiciones que deben verificarse.
- Requiere llama.cpp en el commit `cd959bae` o posterior para funcionar correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-GGUF
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Variante MLX: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash-MLX
- Variante Tag: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Tag
- Variante E2E: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-E2E
- Modelo DuplexJev-4B-Para: https://huggingface.co/adventists-ai/DuplexJev-4B-Para
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime
- Repositorio GitHub: https://github.com/adventists-ai/sophon-realtime
- Changelog: https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md
- API alojada: https://api.adventists.ai/console/
- Documentación de la API: https://api.adventists.ai/console/docs
- ModelScope (Flash): https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-Flash
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
