# zviratko/Qwen4-35B-A3B-abliterated-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-abliterated-oQ6h-mtp es una cuantizacion de 6 bits en formato oQh (trellis-coded) del modelo orcarouter/Qwen4-35B-A3B-abliterated, publicada por el usuario zviratko para el runtime oMLX sobre Apple Silicon. El modelo base es un MoE de 35B parametros totales con 3B activos, 256 expertos (8 activos), 40 capas, ventana de contexto de 1M tokens, torre de vision y cabeza de prediccion multi-token (MTP), derivado del Qwen/Qwen4-35B-A3B original. La variante "abliterated" proyecta fuera un subespacio de rechazo tridimensional de todos los pesos que escriben en el flujo residual, reduciendo sustancialmente la alineacion de seguridad.

La contribucion de esta ficha es la cuantizacion: reduce el peso en disco de 68 GiB en BF16 a 45,2 GB (29,5 GiB residentes con offload de la tabla PLE a SSD) y acelera la inferencia aproximadamente un 50% en las pruebas del autor, manteniendo una fidelidad cercana al BF16 de origen (KL media de 0,027). Conserva la torre de vision en BF16 sin cuantizar y la cabeza MTP propia de orcarouter, basada en la actualizacion "1207" de Qwen.

Es relevante para quienes ejecutan modelos grandes en Macs con memoria unificada: permite servir un MoE de 35B con vision y contexto de 1M en hardware de consumo de gama alta, a costa de depender de un runtime especifico (oMLX 0.8.6 o superior) y de asumir las implicaciones de seguridad de un modelo abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion hibrida (atencion completa y DeltaNet/linear attention), vision tower y cabeza MTP; 40 capas, 256 expertos con 8 activos |
| Parametros totales | 35B (segun denominacion del modelo base; recuento sin verificar) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | oQ6h: trellis-coded code t6 en 33 capas y affine 8-bit (grupo 64) en 7 capas sensibles (17, 22, 23, 25, 26, 33, 36); affine 8-bit grupo 64 en proyecciones de atencion, DeltaNet, indexer de atencion dispersa, PLE key/value y mixers; PLE en affine 6-bit grupo 32; lm_head affine 8-bit; cabeza MTP mixta (expertos 6-bit, resto 8-bit); torre de vision en BF16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh para oMLX); 132 tensores trellis-coded; 45,2 GB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 256 expertos enrutados (8 activos por token) y expertos compartidos, 40 capas y una combinacion de atencion completa con DeltaNet (atencion lineal) y un indexer de atencion dispersa. Incorpora una torre de vision para entrada image-text-to-text, una tabla de embeddings n-gram por capa (PLE) y una cabeza de prediccion multi-token. La ventana de contexto alcanza 1M tokens.

La variante abliterated de orcarouter no entrena nada: proyecta fuera un subespacio de rechazo tridimensional de cada peso que escribe en el flujo residual (salidas de atencion y atencion lineal, proyecciones de salida de expertos enrutados y compartidos, proyeccion de valor del embedding n-gram, embedding de tokens y cabeza MTP). La cabeza MTP sigue la actualizacion "1207" de Qwen; el autor verifico que 28 de sus 31 tensores son identicos byte a byte al original y los 3 restantes (escritores residuales de la cabeza) difieren un 4%, coherente con la edicion de rechazo. La cuantizacion oQ6h aplica calibracion imatrix con el dataset oqe_code_multilingual (128 muestras de 512 tokens; el 99,95% de los expertos vio tokens de calibracion), rotacion de Hadamard, busqueda trellis y bloques de 8 bits. El build se realizo con una build de desarrollo de oMLX del 10 de diciembre de 2026 sobre un M5 Max de 128 GB mas tres GPUs CUDA alquiladas (RTX PRO 6000 en Runpod), con un tiempo total de 1 h 27 min.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Comprension de imagenes (pipeline image-text-to-text) mediante torre de vision conservada en BF16.
- Capacidades de codigo y matematicas heredadas del modelo base Qwen4 (no se detallan evaluaciones especificas en la informacion disponible).
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor throughput.
- Soporte de tool calling y function calling: no documentado explicitamente en la model card; se asume heredado del modelo base, sin confirmacion.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la informacion disponible.
- Multilingue limitado: la model card declara solo ingles, aunque la calibracion uso un dataset code_multilingual.
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Asistente de codigo en local sobre Mac: el modelo puede autocompletar y explicar codigo con contexto largo (hasta 1M tokens) en un equipo Apple Silicon de 128 GB, usando oMLX con offload de PLE a SSD y MTP activado para reducir latencia.
- Analisis de repositorios completos: con 1M tokens de contexto se pueden cargar arboles de codigo extensos y hacer preguntas transversales sobre arquitectura, dependencias o deuda tecnica sin trocear el material.
- Procesamiento de documentos con imagenes: capturas de pantalla, diagramas o PDFs escaneados pueden enviarse al modelo gracias a la torre de vision, util para extraer informacion estructurada de documentacion tecnica.
- Prototipado de agentes con herramientas: si el modelo base conserva el soporte de tool calling, puede integrarse en bucles de razonamiento multi-paso para automatizar tareas de desarrollo; conviene validar esta capacidad antes de llevarla a produccion.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar como la proyeccion del subespacio de rechazo afecta al comportamiento del modelo, comparando con la variante Uncensored y con el BF16 original.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o material editorial que requiera evitar rechazos del modelo alineado, con la advertencia de que la responsabilidad legal y etica recae en el usuario.
- Evaluacion de cuantizaciones en Apple Silicon: util como referencia para medir el impacto de oQ6h frente a BF16 en calidad (KL 0,027) y velocidad (aproximadamente 50% mas rapido) en un M5 Max.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Reporta metricas de fidelidad de la cuantizacion frente al BF16 de origen:

| Metrica | Valor |
|---|---|
| KL media frente al BF16 de origen | 0,027 |
| KL media de la variante n-gram en BF16 | 0,024 (diferencia por debajo del ruido del metodo) |
| Memoria residente en oMLX con offload de PLE | 29,5 GiB |
| Memoria en BF16 | 68 GiB |
| Mejora de velocidad en prueba paralela | aproximadamente 50% |
| Tamano en disco | 45,2 GB (PLE 17,9 GB, cabeza MTP 0,7 GB, torre de vision 0,9 GB) |
| Expertos que vieron calibracion | 31.473 de 31.488 (99,95%) |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 29,5 GiB residentes en oMLX con offload de la tabla PLE a SSD; sin offload, el peso en disco es de 45,2 GB, por lo que se recomienda al menos 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon de gama alta; el autor uso un M5 Max de 128 GB. No hay datos de rendimiento en GPUs NVIDIA para esta cuantizacion concreta, ya que el formato oQh requiere oMLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (64 GB o mas); no es compatible con GPUs discretas convencionales por el formato.
- Opciones de despliegue: exclusivamente oMLX 0.8.6 o superior con soporte de oQh v2 (trellis-coded, jundot/omlx#6211) y la mejora de bloques de 8 bits oQ6h (jundot/omlx#6293). mlx-lm y mlx-vlm estandar no pueden cargarlo.
- Latencia y throughput: aproximadamente 50% mas rapido que el BF16 en la prueba paralela del autor; no se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| zviratko/Qwen4-35B-A3B-abliterated-oQ6h-mtp | 35B totales, 3B activos | 1M | oQ6h (trellis + affine 8-bit) | 29,5 GiB con offload | Apache 2.0 | Hugging Face, requiere oMLX |
| zviratko/Qwen4-35B-A3B-abliterated-oQ6h-ngram-mtp | 35B totales, 3B activos | 1M | oQ6h con tabla n-gram en BF16 | Igual con offload de PLE | Apache 2.0 | Hugging Face, requiere oMLX |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales, 3B activos | 1M | BF16 | 68 GiB | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales, 3B activos | 1M | BF16 | 68 GiB | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo abliterated: la alineacion de seguridad esta sustancialmente reducida; puede generar contenido que el modelo original rechazaria. La model card remite a las responsabilidades indicadas por el autor del modelo base.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Qwen4.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos de lenguaje de esta escala.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado por una variante sin alineacion de seguridad.
- Dependencia de runtime: requiere oMLX 0.8.6 o superior con soporte oQh v2 y oQ6h; no funciona en mlx-lm, mlx-vlm, llama.cpp, vLLM ni Ollama.
- El recuento de parametros esta sin verificar y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- La calibracion se realizo con solo 128 muestras de 512 tokens, lo que puede dejar margen de mejora en la fidelidad de la cuantizacion.
- El autor no repitio la verificacion de que el build con GPUs CUDA produce salida identica bit a bit al build solo en Mac con el tamano de paso usado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-abliterated-oQ6h-mtp
- Variante con tabla n-gram en BF16: https://huggingface.co/zviratko/Qwen4-35B-A3B-abliterated-oQ6h-ngram-mtp
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Runtime oMLX: https://github.com/jundot/omlx
- Pull request oQh v2: https://github.com/jundot/omlx/pull/6211
- Pull request oQ6h 8-bit: https://github.com/jundot/omlx/pull/6293
- Pull request de busqueda trellis: https://github.com/jundot/omlx/pull/6304
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
