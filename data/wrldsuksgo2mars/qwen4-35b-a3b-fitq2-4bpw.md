# wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-4bpw

## Resumen

Qwen4-35B-A3B-FITQ2-4bpw es una cuantizacion de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de Qwen con 26.401.746.145 parametros de pesos completos segun los metadatos del Hub. El repositorio lo publica el usuario wrldsuksgo2mars bajo licencia Apache 2.0 y aplica el esquema propietario FITQ 2.0 sobre los expertos enrutados del modelo base, manteniendo el nucleo denso, la torre de vision, los embeddings y los routers en su formato original.

La particularidad de esta variante es que los expertos enrutados se codifican exactamente a 4.000000 bits por peso, repartiendo la mitad de las matrices en el codigo `fq3p5` y la otra mitad en `fq4p5`, mientras que el nucleo denso y el `lm_head` usan un unico codigo `fq6` de FITQ 2.0. El resultado ocupa 41,38 GB en 11 ficheros safetensors.

Su relevancia practica es limitada fuera de un entorno muy concreto: el propio autor advierte de que cargar el modelo requiere el loader de FITQ 2.0 de CuteAFD y que Transformers, vLLM y otros runtimes no pueden leer este repositorio. Ademas, la fidelidad del motor no se ha medido todavia y la model card no emite ninguna afirmacion de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (qwen4_moe) con torre de vision y capa MTP |
| Parametros totales | 26.401.746.145 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0: `fq3p5` y `fq4p5` en expertos enrutados (4,000000 bpw medios), `fq6` en nucleo denso y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (la misma que el modelo base) |
| Formato de pesos | safetensors (11 ficheros, 41,38 GB) con `fitq_manifest.json` y `cuteafd.json` |
| Modelo base | Qwen/Qwen4-35B-A3B (commit c93e56b88723044caa5fb44d752795e41f7a0cc8) |
| Libreria | cuteafd |
| Pipeline | image-text-to-text |
| Datos de calibracion | wrldsuksgo2mars/agentic-quant-panel-v3 (commit e3ac6ee6) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 40 capas de expertos enrutados, 256 expertos por capa y proyecciones gate/up/down, mas una capa MTP (multi-token prediction). La cuantizacion afecta a 31.488 matrices de expertos enrutados (40 capas mas la capa MTP): 15.744 se codifican con `fq3p5` y 15.744 con `fq4p5`, lo que da una media exacta de 4.000000 bits por peso. El nucleo denso (260 matrices lineales) y el `lm_head` se codifican como un unico nucleo `fq6`. La torre de vision, los embeddings, los routers, las normas y otros 996 tensores pequenos se conservan tal cual estaban en el modelo fuente, igual que las 128 tablas de n-gram embedding por capa (PLE).

Cada matriz cuantizada incorpora signos de entrada (±1), escalas de fila en FP32 y una rotacion de anchura 128. El contrato de covarianza empleado es `fp32-products-k128-fp64-sum-fp32-storage-v1`. La codificacion se realizo con la herramienta MCQ de cuteafd (commit 5e86ad74) y el encoder FITQ 2.0 de tpurtell/GPTQModel (commit 7ea496ae), en una unica pasada que genero tres variantes hermanas (3bpw, 4bpw y K3.5).

La calibracion se hizo sobre el dataset agentic-quant-panel-v3: 1.426 registros agenticos (1.135.459 tokens), 250 registros del paquete estandar (512.000 tokens) y 12 documentos largos completos (251.341 tokens), en total 1.898.800 tokens. Cada capa se calibra sobre las activaciones del modelo original. El repositorio incluye tambien `per-module-errors.csv` con el error de cuantizacion por modulo y `reply-ref-00001-of-00001.safetensors`, que almacena en F32 las medias de entrada de expertos por capa obtenidas en la calibracion.

## Capacidades

- Generacion de texto y procesamiento multimodal de imagen y texto, segun el pipeline declarado `image-text-to-text` heredado del modelo base.
- Razonamiento y generacion de codigo: capacidades propias de Qwen4-35B-A3B, no verificadas en esta cuantizacion.
- Soporte de tool calling y function calling: heredado del modelo base, no verificado.
- Soporte de agentes y razonamiento multi-paso: el dataset de calibracion esta orientado a trazas agenticas, lo que sugiere que el modelo base esta pensado para ese uso, pero no hay evaluacion publicada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Prediccion multi-token: el modelo base incluye una capa MTP, cuyos expertos tambien se cuantizan en este repositorio.
- No se ha medido la fidelidad del motor de inferencia, por lo que ninguna de estas capacidades esta cuantificada en esta variante.

## Casos de uso

- Investigacion de esquemas de cuantizacion: el repositorio sirve como material de estudio para comparar el impacto de `fq3p5`/`fq4p5` a 4 bpw frente a las variantes hermanas de 3 bpw y K3.5, usando `per-module-errors.csv` como referencia de error por modulo.
- Evaluacion de motores de inferencia alternativos: util para equipos que desarrollan o auditan el loader de FITQ 2.0 en CuteAFD, ya que permite validar la carga de 31.488 matrices empaquetadas y la reconstruccion de escalas y signos.
- Despliegue de agentes multimodales en entornos controlados: si se dispone de CuteAFD y se acepta la ausencia de evaluacion de calidad, el modelo puede ejecutar tareas de imagen-texto con trazas agenticas similares a las del panel de calibracion.
- Prototipado de asistentes con vision sobre GPU unica: los 41,38 GB de pesos permiten, en principio, cargar el modelo en una GPU de 48 GB o superior, lo que facilita pruebas de concepto sin infraestructura multi-GPU.
- Analisis de trazas agenticas largas: el panel de calibracion incluye 12 documentos largos completos, lo que indica que el modelo base se probo con contextos extensos, aunque la longitud de contexto soportada no esta documentada.
- Reproduccion de codificaciones: al documentarse los commits exactos de MCQ y del encoder GPTQModel, el repositorio permite reproducir la codificacion desde el modelo base en BF16 para estudios de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la fidelidad del motor no se ha medido y que no se emite ninguna afirmacion de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 41,38 GB solo para los pesos en el formato empaquetado, mas el overhead de activaciones, cache KV y tensores no cuantizados (torre de vision, embeddings, routers y tablas PLE).
- GPU recomendadas: A100 80 GB, H100 80 GB o GPU con 48 GB o mas para carga ajustada; no hay datos de latencia ni throughput.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 32 GB sin tecnicas adicionales no documentadas.
- Opciones de despliegue: exclusivamente CuteAFD con el loader de FITQ 2.0. Transformers, vLLM, llama.cpp, Ollama y TGI no pueden cargar este repositorio segun el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-4bpw | 26.401.746.145 | no disponible | safetensors FITQ 2.0 (41,38 GB) | Apache 2.0 | solo CuteAFD |
| Qwen4-35B-A3B-FITQ2-3bpw | no disponible | no disponible | safetensors FITQ 2.0 | Apache 2.0 | solo CuteAFD |
| Qwen4-35B-A3B-FITQ2-K3.5 | no disponible | no disponible | safetensors FITQ 2.0 | Apache 2.0 | solo CuteAFD |
| Qwen/Qwen4-35B-A3B (base, BF16) | no disponible | no disponible | safetensors BF16 | Apache 2.0 | Transformers, vLLM y otros |

Las tres variantes FITQ2 proceden de la misma codificacion y comparten limitaciones de runtime; la diferencia principal es la tasa de bits por peso. El modelo base en BF16 es la unica alternativa con soporte en runtimes estandar, a costa de un mayor tamano en disco y VRAM.

## Limitaciones y advertencias

- El repositorio no es cargable con Transformers, vLLM ni otros runtimes estandar: requiere el loader de FITQ 2.0 de CuteAFD.
- La fidelidad del motor de inferencia no se ha medido; no existe ninguna evaluacion publicada de calidad, perplejidad ni benchmarks.
- Los parametros activos, la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- La cuantizacion a 4 bpw sobre expertos enrutados puede degradar tareas sensibles a precision, aunque no hay datos que lo confirmen ni lo descarten.
- El modelo base incluye una torre de vision que se conserva sin cuantizar, por lo que el consumo de memoria real supera el de los pesos empaquetados.
- Licencia Apache 2.0 heredada del modelo base; el repositorio solo cambia la codificacion de los pesos, pero conviene revisar el fichero LICENSE del modelo base para obligaciones de atribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Riesgo de alucinacion y sesgos: no evaluados en esta cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/LICENSE
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Variante 3 bpw: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-3bpw
- Variante K3.5: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-K3.5
- CuteAFD: https://github.com/tpurtell/cuteafd
- Encoder GPTQModel (fork): https://github.com/tpurtell/GPTQModel
