# tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview

## Resumen

Moon-Beam 2 · 8B-A1B · Research NPU Q4_0 es una build experimental de cuantización en formato GGUF `Q4_0` del adaptador de investigación Moon-Beam 2, publicada por el usuario tablinum. Se trata de un modelo de arquitectura MoE de aproximadamente 7.900 millones de parámetros totales, de los cuales unos 1.000 millones están activos por token (de ahí la nomenclatura 8B-A1B), derivado de Moon-Beam 1. El modelo base del que parte es tablinum/Moon-Beam-2-8B-A1B-Research, un adaptador pequeño (0,29 % de los parámetros de Moon-Beam 1) entrenado sobre 14 millones de tokens para que la red ejecutase sus capas intermedias dos veces.

El propósito concreto de esta publicación es validar el formato `Q4_0` que consumen las NPU (unidades de procesamiento neuronal), empaquetando los pesos en un único archivo de 4,48 GB con una ventana de contexto de 131.072 tokens. Es relevante ahora porque permite reproducir un experimento temprano de inferencia en NPU y porque el propio autor documenta con transparencia la fidelidad de la cuantización frente a los pesos BF16 originales, con métricas de coincidencia del siguiente token y divergencia KL.

Los resultados del experimento mostraron que ejecutar las capas intermedias dos veces apenas cambia el rendimiento respecto a una sola pasada, por lo que esta build ejecuta la pasada única. El autor recomienda no usar esta build en producción y remitir a la versión final Moon-Beam 2 GGUF (contexto de 3,1 millones de tokens) o, para NPU en portátiles Snapdragon, a Moon-Beam 1 para Hexagon NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), derivada de Moon-Beam 1, con capas intermedias ejecutadas una sola pasada |
| Parametros totales | 7.893.392.800 (aproximadamente 7,9B) |
| Parametros activos | Aproximadamente 1.000 millones (1B, segun la nomenclatura 8B-A1B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF mixta: 306 tensores en Q4_0, 5 tensores en Q4_1, 215 tensores en F32; embeddings y capa de salida en Q4_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo unico de 4,48 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de inspiración en Moon-Beam 1, con aproximadamente 7,9B de parámetros totales y en torno a 1B activos por token. Esta build concreta incorpora los pesos de un adaptador entrenado sobre 14 millones de tokens (0,29 % de los parámetros de Moon-Beam 1) cuyo objetivo era que la red ejecutase sus capas intermedias dos veces. El experimento comparó Moon-Beam 1 con la pasada única y la doble pasada, observando diferencias mínimas (ARC-Challenge: 90,7 %, 90,7 % y 91,3 %; MMLU: 66,6 %, 67,8 % y 66,6 %; GSM8K: 89,0 %, 87,0 % y 87,0 %). Por ese motivo, esta build ejecuta las capas intermedias una sola vez.

Los pesos se almacenan en GGUF con cuantización mixta `Q4_0`/`Q4_1`/F32. El autor documenta la fidelidad de esta cuantización frente a los pesos BF16 de investigación: coincidencia del siguiente token del 94,63 % con divergencia KL de 0,0260 en chat, código y matemáticas, y del 88,92 % con divergencia KL de 0,0590 en WikiText. No se documentan en la información disponible detalles sobre RLHF, DPO, composición del dataset ni innovaciones como decodificación especulativa.

## Capacidades

- Generación de texto en ingles con modo de razonamiento (thinking on).
- Ventana de contexto de 131.072 tokens, adecuada para conversaciones largas y documentos extensos.
- Inferencia en formato GGUF compatible con llama.cpp estándar.
- Orientado a inferencia en NPU mediante el formato `Q4_0`, con un archivo único de 4,48 GB.
- Capacidad de razonamiento mixto demostrada en benchmarks de ARC-Challenge, MMLU y GSM8K (evaluados sobre el adaptador, no sobre este archivo).
- Uso conversacional (tag `conversational` en el Hub).
- No se documentan capacidades de tool calling, visión, audio, agentes o multilingüismo distintas del inglés.

## Casos de uso

- Reproducción de investigación: replicar el experimento de doble pasada de capas intermedias y comparar métricas frente a Moon-Beam 1 usando llama.cpp estándar y los pesos BF16 de referencia.
- Validación de cuantización Q4_0: medir empíricamente la fidelidad de Q4_0 frente a BF16 en un MoE de 8B-A1B con métricas ya publicadas (94,63 % de coincidencia del siguiente token en chat/código/matemáticas), como base para otras builds NPU.
- Experimentación en edge / NPU: servir una sola vez un archivo de 4,48 GB en dispositivos con NPU compatible con Q4_0, aunque el autor no ha medido este archivo concreto en NPU.
- Conversaciones largas en desarrollo: durante desarrollo, probar la ventana de 131K tokens con llama-server usando la configuración recomendada de sampling (temperatura 1.0, top-p 0.95, top-k 20).
- Inferencia de razonamiento en portátiles con Snapdragon: integrar esta build como referencia cuando se vaya a portar el comportamiento de Moon-Beam 2 a Hexagon NPU, aunque la build recomendada para ese caso es Moon-Beam 1.
- Banco de pruebas para comparativas de cuantizaciones: utilizar esta build junto a las variantes NVFP4, MLX 4-bit y MLX 8-bit del mismo adaptador para comparar divergencia KL y throughput entre formatos.

## Benchmarks y rendimiento

El autor publica resultados del adaptador (Moon-Beam 1 / Research), no de este archivo GGUF concreto. Las métricas son porcentaje de acierto:

| Modelo | ARC-Challenge | MMLU | GSM8K |
|---|---:|---:|---:|
| Moon-Beam 1 | 90,7 % | 66,6 % | 89,0 % |
| Research build, una pasada | 90,7 % | 67,8 % | 87,0 % |
| Research build, dos pasadas | 91,3 % | 66,6 % | 87,0 % |

Fidelidad de cuantización de este archivo frente a los pesos BF16:

| Texto | Coincidencia siguiente token | Divergencia KL |
|---|---:|---:|
| Chat, código y matemáticas | 94,63 % | 0,0260 |
| WikiText | 88,92 % | 0,0590 |

No hay benchmarks de este archivo GGUF concreto ejecutado en NPU ni comparativas publicadas con modelos de terceros en la información disponible.

## Requisitos de hardware

- Tamaño de archivo: 4,48 GB en GGUF, lo que permite inferencia en portátiles y equipos consumer con 8 GB de RAM o VRAM o más.
- GPUs consumer: cabe holgadamente en RTX 3060/4060 (8-12 GB) y con margen amplio en RTX 4070/4080/4090 y GPUs Apple Silicon con 8 GB unificados o más (existen builds MLX 4-bit y 8-bit del mismo adaptador).
- GPUs de servidor: A100, H100 y similares con soporte para llama.cpp o vLLM mediante formato GGUF; no se documentan cifras de throughput ni latencia.
- Despliegue: llama.cpp (`llama-server -m Moon-Beam-2-8B-A1B-RP-Q4_0.gguf -c 32768 --temp 1.0 --top-p 0.95 --top-k 20`), tenga en cuenta que no se ha probado en NPU Snapdragon.
- Recomendaciones de sampling: temperatura 1.0, top-p 0.95, top-k 20, thinking activado; evitar decodificación greedy o temperaturas bajas por riesgo de bucles de repetición; reservar al menos 32K tokens de salida para problemas difíciles.
- No se documentan cifras de latencia, throughput ni consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---:|---|
| Moon-Beam 2 Research NPU (esta build) | 7,9B totales / ~1B activos | 131K | ARC-C 90,7 %, MMLU 67,8 %, GSM8K 87,0 % (una pasada, adaptador) | MIT | Research preview, no recomendado para uso diario |
| Moon-Beam 2 GGUF (versión final) | 7,9B totales / ~1B activos | 3,1M | No disponible en la informacion | MIT | Recomendado para conversaciones largas en GPU pequeña, archivo mínimo 2,08 GB |
| Moon-Beam 1 GGUF | 8B / ~1B activos | 131K | ARC-C 90,7 %, MMLU 66,6 %, GSM8K 89,0 % | MIT | Archivo mínimo 2,14 GB; recomendado para datos con librería de consulta |
| Moon-Beam 1 NPU (Hexagon) | 8B / ~1B activos | 131K | No disponible en la informacion | MIT | Recomendado para NPU Snapdragon |

## Limitaciones y advertencias

- No se han medido datos de NPU para este archivo; las cifras de velocidad y batería de la página de Moon-Beam 1 corresponden a ese modelo.
- Esta build no supera a Moon-Beam 1 en rendimiento; el propio autor lo indica como motivo para no usarla en producción.
- La ventana es de 131K tokens, frente a los 3,1M de la versión final.
- Recomendación explícita del autor: usar la build final Moon-Beam 2 GGUF o, para NPU Snapdragon, Moon-Beam 1 NPU; esta página existe solo para reproducir el experimento.
- Riesgo de bucles de repetición en razonamiento largo si se usa decodificación greedy o temperatura baja; usar temperatura 1.0, top-p 0.95 y top-k 20.
- Solo inglés; no se documenta soporte multilingüe.
- Sesgos y tasas de alucinación: no documentados en la información disponible.
- Licencia MIT sin aparentes restricciones de uso comercial, aunque la condición de "research preview" implica que el autor no la respalda para producción.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview
- Modelo base / adaptador: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Versión final GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Versión Moon-Beam 1 NPU Snapdragon: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-NPU
- Moon-Beam 1 GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Variantes del mismo adaptador:
  - GGUF Research: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
  - NVFP4 Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview
  - MLX 4-bit Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview
  - MLX 8-bit Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview
  - Checkpoint 1 GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
  - Pesos completos Moon-Beam 2: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
