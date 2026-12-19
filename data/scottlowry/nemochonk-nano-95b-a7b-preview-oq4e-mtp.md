# scottlowry/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp es una cuantizacion mixta de precision del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario scottlowry en Hugging Face. El checkpoint se ha generado con la herramienta oQ (oMLX v0.8.7) y se distribuye en formato MLX safetensors, orientado a inferencia en hardware Apple Silicon. El nombre del modelo base sugiere una arquitectura Mixture of Experts (MoE) de ~95B parametros totales con ~7B activos, aunque el autor de la cuantizacion no detalla la arquitectura ni el contexto.

La relevancia de esta publicacion es practica: reduce el almacenamiento del checkpoint a 58.5 GB (54.423 GiB de pesos) con una media efectiva de 4.667 bits por peso, aplicando una distribucion mixta que mantiene en BF16 y en 8 bits los componentes mas sensibles (cabeza MTP, vision y capas selectas) mientras cuantiza a MXFP4 con grupo 32 el grueso de los pesos del modelo de lenguaje. Incluye una cabeza MTP (Multi-Token Prediction) de 3.3B parametros logicos, lo que habilita decodificacion especulativa en tiempo de inferencia.

No se dispone de informacion sobre la model card del modelo base, la licencia, los idiomas soportados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del modelo base sugiere MoE; no confirmado en la informacion) |
| Parametros totales | 100.162B logicos en el checkpoint cuantizado (95.192B LM + 1.670B vision + 3.300B MTP head) |
| Parametros activos | no disponible (el sufijo A7B del nombre base sugiere ~7B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 grupo 32 (4.25 bits/peso, 93.264% de pesos), affine 8-bit grupo 64 (8.50 bits/peso, 4.989%), BF16 (16 bits/peso, 1.747%); media efectiva 4.667 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 58.436 GB / 54.423 GiB en disco |

## Arquitectura y entrenamiento

La informacion disponible corresponde unicamente al proceso de cuantizacion, no al entrenamiento del modelo base. El checkpoint se ha producido con oQ de oMLX v0.8.7 mediante cuantizacion mixta de precision, con la siguiente distribucion: 93.416B parametros logicos (93.264%) en MXFP4 con grupo de 32 a 4.25 bits/peso, 4.997B (4.989%) en affine 8-bit con grupo de 64 a 8.50 bits/peso y 1.750B (1.747%) en BF16 a 16 bits/peso. El almacenamiento resultante es de 54.423 GiB (58.436 GB).

El desglose por componente indica 95.192B parametros logicos en el modelo de lenguaje (53.282 GB), 1.670B en el modulo de vision (3.339 GB) y 3.300B en la cabeza MTP (1.815 GB). La presencia de un modulo de vision confirma capacidades multimodales en el modelo base, y la cabeza MTP (Multi-Token Prediction) permite tecnicas de decodificacion especulativa para acelerar la generacion. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones de atencion.

## Capacidades

- Generacion de texto y razonamiento, segun el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (no detallado en la informacion).
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 1.670B parametros logicos, lo que implica soporte multimodal imagen-texto.
- Decodificacion especulativa mediante cabeza MTP (Multi-Token Prediction) de 3.300B parametros logicos, que predice varios tokens por paso para reducir latencia.
- Ejecucion en hardware Apple Silicon mediante la libreria MLX.
- Soporte de tool calling, agentes, multi-step reasoning y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint en MLX safetensors de 58.5 GB esta pensado para ejecutarse con la libreria MLX en equipos Apple con memoria unificada suficiente (por encima de 64 GB), evitando la dependencia de CUDA.
- Asistentes multimodales en local: el modulo de vision permite procesar imagenes junto con texto en flujos de analisis documental o descripcion de imagenes sin enviar datos a la nube.
- Generacion de texto acelerada por MTP: la cabeza Multi-Token Prediction permite usar decodificacion especulativa para reducir la latencia por token en tareas de generacion larga, como resumenes o redaccion.
- Prototipado de agentes con modelos MoE grandes en estacion de trabajo: con ~7B parametros activos estimados por el nombre base, el coste computacional por token es menor que el de un modelo denso de 95B, lo que facilita iteraciones rapidas en local.
- Evaluacion de cuantizacion mixta: util para investigadores que comparan la perdida de calidad de MXFP4 grupo 32 frente a 8-bit y BF16 en un modelo de ~100B parametros logicos.
- Despliegue en entornos con restricciones de red o privacidad: al ser un checkpoint descargable y ejecutable en local, encaja en escenarios donde no se permite el envio de datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el checkpoint ocupa 54.423 GiB (58.436 GB) en disco; en carga completa en memoria se necesita al menos esa cantidad mas el overhead de KV cache y activaciones, por lo que se recomienda un equipo con 64 GB o mas de memoria unificada.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (series M con memoria unificada de 64 GB o superior, como M2 Ultra o M3/M4 Max con 64-128 GB). No esta pensado para GPU NVIDIA/AMD.
- Cabe en consumer GPU: no en GPU consumer con 24 GB (RTX 4090) ni en GPUs de datacenter con 40-80 GB en su forma actual de 58.5 GB, salvo que se recuantice.
- Opciones de despliegue: libreria MLX (etiqueta `mlx` y `library_name: mlx` en la model card); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni de arquitectura del modelo base, por lo que no es posible establecer una comparativa fundamentada con alternativas.

## Limitaciones y advertencias

- La cuantizacion MXFP4 a 4.25 bits/peso en el 93.264% de los pesos puede degradar la calidad frente al modelo base en BF16; no se han publicado evaluaciones de la perdida de precision.
- El checkpoint esta en formato MLX, por lo que no es directamente ejecutable en GPUs NVIDIA ni en stacks habituales como vLLM o llama.cpp sin conversion adicional.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` antes de desplegarlo.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada.
- El recuento de parametros del checkpoint es de pesos logicos del modelo cuantizado; no debe inferirse el tamano del modelo base a partir de el.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
