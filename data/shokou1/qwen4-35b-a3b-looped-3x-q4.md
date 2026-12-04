# Shokou1/Qwen4-35B-A3B-Looped-3x-Q4

## Resumen

Qwen4-35B-A3B Looped 3x Q4 es un experimento de investigacion publicado por el usuario Shokou1 sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo nuevo entrenado desde cero, sino de un parche para llama.cpp que reutiliza los pesos originales del modelo y reejecuta un bloque de cuatro capas intermedias (indices 20 a 23, base cero) tres veces durante la inferencia. El grafo resultante ejecuta 48 pasos de capa sobre los 40 conjuntos de pesos originales, manteniendo caches independientes para cada pasada.

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 35.000 millones de parametros totales y 3.000 millones activos, desarrollado por Alibaba Qwen. La propuesta de este experimento es explorar si reaplicar capas intermedias con estados recurrentes separados (QSA key/value e indexer, y estado recurrente y de convolucion de Gated DeltaNet) mejora la capacidad de razonamiento sin aumentar el numero de parametros almacenados.

La relevancia es fundamentalmente de investigacion: se distribuye como GGUF cuantizado en Q4_K_M, con scripts de descarga, parche de runtime y trazas de prueba. El autor solo valida que el runtime genera texto y reutiliza cache correctamente; no hay evaluacion de calidad, throughput ni comportamiento en contexto largo. Es un artefacto experimental, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloque de capas reejecutado (looped transformer) sobre Qwen4-35B-A3B; incluye atencion QSA y capas Gated DeltaNet |
| Parametros totales | 35.000 millones (heredados del modelo base) |
| Parametros activos | 3.000 millones (MoE, heredado del modelo base) |
| Longitud de contexto | No disponible como especificacion oficial; la prueba realizada usa 1.024 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 (pesos); parche y codigo de lanzamiento bajo MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos que combina mecanismos de atencion QSA y capas Gated DeltaNet, estas ultimas con estado recurrente y de convolucion. Sobre esa base, el parche de llama.cpp introduce una modificacion en el grafo de ejecucion: el bloque de cuatro capas en los indices 20 a 23 se ejecuta tres veces consecutivas. Cada pasada mantiene su propia cache de clave/valor e indexer de QSA, asi como su propio estado recurrente y de convolucion de Gated DeltaNet, de modo que las pasadas no comparten estado interno aunque si comparten pesos.

No hay entrenamiento adicional: los pesos permanecen congelados y el experimento es puramente de inferencia. El autor desactiva la decodificacion especulativa MTP y limita las pruebas a texto. El paquete incluye el parche de runtime, lanzadores y trazas de prueba. La innovacion tecnica es el reciclado de capas con estado separado por pasada, una variante de looped transformer aplicada en tiempo de inferencia sobre un modelo ya entrenado.

## Capacidades

- Generacion de texto en ingles y chino, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y conocimiento general presumiblemente equivalentes al modelo base, aunque no evaluados en este experimento.
- Reutilizacion de cache de prompt entre peticiones, verificada en las pruebas del autor.
- Soporte de tool calling y function calling: no confirmado en este experimento; depende del modelo base y no se documenta.
- Capacidades de agente y razonamiento multi-paso: no evaluadas.
- Capacidades multilingues limitadas a en y zh segun la model card.
- Modo thinking: no documentado en este experimento.
- Vision y audio: no soportados (inferencia solo de texto).

## Casos de uso

- Investigacion sobre looped transformers: el paquete permite reproducir la comparativa 1x/2x/3x con `verify_matrix.py` para estudiar el efecto del reciclado de capas sobre la calidad y el coste computacional.
- Experimentos academicos de reutilizacion de pesos: util para medir si reejecutar capas intermedias mejora tareas de razonamiento sin aumentar parametros almacenados.
- Pruebas de runtime en llama.cpp: sirve como banco de pruebas para validar parches de grafo, caches por pasada y estado recurrente separado en Gated DeltaNet.
- Analisis de consumo de memoria: las trazas permiten comparar el coste de cache QSA KV e indexer (25 a 30 MiB) y el estado GDN (63 a 76 MiB) entre 1x, 2x y 3x.
- Docencia y divulgacion: ejemplo practico de como modificar el grafo de inferencia de un modelo MoE sin reentrenar.
- Evaluacion comparativa de latencia: util para cuantificar el sobrecoste de 48 pasos de capa frente a 40 en hardware consumer como una RTX 5090 Laptop de 24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una prueba de humo (smoke test) con batch 1, contexto 1.024, CUDA 12.8 y una RTX 5090 Laptop de 24 GB, en la que las tres configuraciones respondieron correctamente a preguntas sobre capitales (Tokio y Pekin) y los tokens de salida en ingles coincidieron tras reutilizar cache.

| Configuracion | Pasos de capa | QSA KV + indexer (MiB) | Estado GDN (MiB) | Tokens de prompt cacheados |
|---|---:|---:|---:|---:|
| 1x | 40 | 25,00 | 63,09 | 43 / 47 |
| 2x | 44 | 27,50 | 69,38 | 43 / 47 |
| 3x | 48 | 30,00 | 75,66 | 43 / 47 |

## Requisitos de hardware

- Los pesos ocupan 33,5 GiB en disco en cuantizacion Q4_K_M.
- VRAM estimada: el autor ejecuta la variante 3x en una RTX 5090 Laptop con 24 GB, con lecturas bajo demanda de los embeddings por capa y los buffers principales en GPU; el margen es ajustado.
- GPU recomendadas: RTX 5090 (24 GB) como minimo validado; para mayor holgura, A100 40/80 GB o H100.
- Cabe en GPU consumer de gama alta con 24 GB o mas, segun la prueba del autor; no se documenta su funcionamiento en GPUs de 16 GB o menos.
- Opciones de despliegue: llama.cpp parcheado (revision fijada 59b7165), Docker con acceso a GPU NVIDIA, Python 3.11 o superior. No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; el autor indica que deben evaluarse por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B Looped 3x Q4 | 35B totales / 3B activos (48 pasos de capa) | No disponible (prueba a 1.024) | Apache 2.0 (pesos) + MIT (parche) | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (40 pasos) | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B GGUF original (ggml-org) | 35B totales / 3B activos | No disponible en la informacion | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes; la unica diferencia documentada es el numero de pasos de capa y el consumo de cache.

## Limitaciones y advertencias

- Experimento de investigacion sin evaluacion de calidad: el autor solo verifica generacion y reutilizacion de cache, no razonamiento ni long-context.
- Sin datos de benchmarks, latencia ni throughput; no apto para decisiones de produccion sin evaluacion propia.
- Solo texto e idiomas en y zh; sin soporte documentado de vision, audio ni otros idiomas.
- Decodificacion especulativa MTP desactivada, lo que puede reducir el throughput frente al modelo base.
- Pesos congelados: el reciclado de capas no ha sido entrenado, por lo que el efecto sobre la calidad es incierto.
- Requiere un parche especifico de llama.cpp y una revision fijada; no es compatible con runtimes estandar sin modificacion.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen4-35B-A3B, no evaluados en esta variante.
- Licencia Apache 2.0 en pesos y MIT en el parche permiten uso comercial, pero la falta de validacion desaconseja su uso en produccion.
- Proyecto comunitario independiente, sin soporte oficial de Alibaba Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/Qwen4-35B-A3B-Looped-3x-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original Q4_K_M (ggml-org): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Revision de llama.cpp usada: 59b716523f1ba73be12a9f0f51eb4c072b7fa523
