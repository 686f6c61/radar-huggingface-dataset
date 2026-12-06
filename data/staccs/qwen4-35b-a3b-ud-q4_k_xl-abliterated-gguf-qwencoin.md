# staccs/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF-Qwencoin

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF-Qwencoin es una cuantizacion GGUF de Qwen4-35B-A3B, un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado originalmente por Alibaba Qwen, publicada por el usuario staccs en Hugging Face. El modelo base es la version UD-Q4_K_XL de Unsloth, sobre la que se ha aplicado una edicion de "abliteracion" (eliminacion direccional de la direccion de rechazo) procedente de OpenUncensored, que sustituye 78 tensores para reducir el comportamiento de rechazo del modelo. El resultado conserva el tamano y la velocidad del original, con licencia Apache-2.0.

El modelo se presenta empaquetado junto con un llama.cpp parcheado (llama-q4-cp4) y una plantilla de chat propia ("Arrow"), orientado a ejecutarse en una GPU de 8 GB con 32 GB de RAM de sistema y una ventana de contexto de 262.144 tokens. La model card anade un conjunto de artefactos denominados "Qwencoin" (circuitos de consenso SHA-256 y QWork/1) y "Leanify/1" (verificacion de aserciones en Lean 4), que el autor describe como integrados en el flujo de inferencia, aunque no forman parte de los pesos del modelo en sentido estricto.

Es relevante para desarrolladores que necesitan un modelo MoE grande con contexto muy largo en hardware de consumo, y para quienes investigan tecnicas de abliteracion y cuantizacion de precisión mixta. No obstante, conviene tratar con cautela las afirmaciones de la model card sobre verificacion formal y consenso, que no estan respaldadas por documentacion tecnica externa verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet (atencion hibrida) |
| Parametros totales | 56.376.690.560 (56,4 B) |
| Parametros activos | 3 B (indicado por el nombre A3B; no confirmado en la informacion) |
| Longitud de contexto | 262.144 tokens (segun la model card) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (Q8_0, Q6_K y Q5_K por tensor); KV cache q8_0; variante high-precision con K/V en F16 y gates DeltaNet en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards, 36,2 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con capas de atencion hibridas que combinan Gated DeltaNet (una forma de atencion lineal con estado recurrente) y atencion estandar. Segun la model card, el modelo contiene 256 expertos enrutados mas un experto compartido, con proyecciones `ffn_down_exps` y `ffn_down_shexp`. La cuantizacion de Unsloth (UD-Q4_K_XL) asigna tipos Q8_0, Q6_K y Q5_K segun la sensibilidad de cada tensor, usando una imatrix por experto para los expertos enrutados.

Sobre esa base, la version abliterated aplica una ablacion direccional: `W' = W - 1.5 B Bᵀ W` sobre el lado de salida (residual) de 2.048 dimensiones, con B formado por 2 direcciones ortonormales por tensor, en las capas 8 a 33. Los 78 tensores afectados son el `ssm_out` de Gated DeltaNet (20), el `attn_output` (6), el `ffn_down_shexp` del experto compartido (26) y los `ffn_down_exps` de los 256 expertos enrutados (26). El procedimiento se realizo tomando cada tensor en BF16 del GGUF de Unsloth, editando en float64 y recuantizando con el cuantizador de ggml al tipo original, evitando la perdida adicional de desquantizar-recuantizar. No se documentan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset) ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 262.144 tokens).
- Razonamiento y matemáticas (el modelo base Qwen4 esta orientado a tareas de razonamiento; no se detalla en la informacion).
- Generacion de codigo (la model card reporta perplejidad sobre codigo como metrica de calidad de la cuantizacion).
- Comportamiento "uncensored": la abliteracion reduce los rechazos del modelo ante peticiones que el original rechazaria.
- Soporte de plantilla de chat propia ("Arrow") incluida en el repositorio.
- Integracion con llama.cpp parcheado (llama-q4-cp4) para procesamiento de prompt selectivo sobre cache cuantizada.
- Artefactos declarados de verificacion (Qwencoin: SHA-256 y QWork/1; Leanify/1 con Lean 4) descritos en la model card, sin documentacion tecnica independiente disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multimodales (vision, audio): no disponible en la informacion.

## Casos de uso

- Asistentes conversacionales de contexto largo: el modelo puede mantener conversaciones multi-turno con hasta 262.144 tokens de contexto en una GPU de 8 GB, adecuado para analisis de documentos extensos o historiales de chat prolongados.
- Analisis de repositorios de codigo: con contexto de 262k tokens y buena velocidad de procesamiento de prompt (824 t/s a 204k tokens en una RTX 3070 Ti Laptop), permite cargar fragmentos grandes de codigo fuente para revision o generacion.
- Despliegue en hardware de consumo: pensado explicitamente para GPUs de 8 GB con 32 GB de RAM de sistema, lo que permite servir un MoE de 56 B en estaciones de trabajo modestas o portatiles.
- Investigacion sobre abliteracion: util para estudiar el efecto de la ablacion direccional sobre el comportamiento de rechazo y la calidad general, comparando con el modelo base sin editar.
- Generacion de codigo en pipelines locales: la variante high-precision (K/V en F16) ofrece mayor fidelidad para tareas de codigo donde la cuantizacion agresiva de KV puede degradar resultados.
- Experimentacion con verificacion formal: los artefactos Leanify/1 y QWork/1 descritos permiten explorar flujos donde las aserciones del modelo se validan contra un kernel Lean 4, aunque su madurez y soporte no estan documentados externamente.
- Procesamiento por lotes de documentos largos: la velocidad de prompt processing (1.064 t/s a 20,7k tokens en cp4) permite procesar lotes de documentos en hardware de consumo.

## Benchmarks y rendimiento

La model card no reporta benchmarks estandar (MMLU, HumanEval, GSM8K). Solo incluye metricas de perplejidad y velocidad de la cuantizacion:

| Metrica | cp3 | cp4 |
|---|---|---|
| Contexto | 262.144 tokens | 262.144 tokens |
| KV cache | q4_0 | q8_0 |
| Perplejidad en codigo (q8_0 completa: 1,7614) | 1,7655 | 1,7620 |
| Prompt, 20,7k tokens (RTX 3070 Ti Laptop 8 GB) | 955 t/s | 1.064 t/s |
| Prompt, 50k tokens | ~600-650 t/s | ~890-930 t/s |
| Prompt, 204k tokens | no disponible | 824 t/s |
| Decode | 35,4 t/s | 35,3 t/s |
| Prompt, 20,7k tokens (RTX 5070 12 GB) | 1.083 t/s | 1.473 t/s |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo cuantizado ocupa 36,2 GB en disco (dos shards); con KV cache q8_0 y contexto de 262k, la model card indica que cabe en una GPU de 8 GB con 32 GB de RAM de sistema, lo que implica offloading parcial a RAM.
- GPU recomendadas: RTX 3070 Ti Laptop (8 GB) y RTX 5070 (12 GB) segun las mediciones de la model card; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun el autor, en GPUs de 8 GB con suficiente RAM de sistema.
- Opciones de despliegue: llama.cpp parcheado incluido (llama-q4-cp4); el autor indica compatibilidad con vLLM, SGLang y Transformers para el modelo base sin editar ("strict-loader-safe"), pero la version abliterated se distribuye para llama.cpp.
- Latencia y throughput: decode de ~35 t/s y prompt processing de 824-1.473 t/s segun GPU y longitud de prompt (ver tabla anterior).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q4_K_XL-abliterated (este) | 56,4 B totales / 3 B activos | 262.144 | Apache-2.0 | GGUF | Abliterado, con llama.cpp parcheado |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 56,4 B totales / 3 B activos | no disponible | Apache-2.0 | GGUF | Sin edicion de rechazo |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | safetensors (edit) | Fuente de la edicion de abliteracion |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion altera el comportamiento de rechazo del modelo; puede generar contenido que el modelo original rechazaria, con implicaciones eticas y de seguridad en produccion.
- La model card contiene afirmaciones sobre verificacion formal (Lean 4), consenso (QWork/1) y "notariado" en el forward pass que no estan respaldadas por documentacion tecnica independiente; deben tratarse como no verificadas.
- No se documentan los idiomas soportados; el modelo base Qwen suele ser multilingue, pero no se confirma en la informacion.
- La cuantizacion Q4_K_XL introduce perdida de precision; la variante high-precision ocupa 10,6 GB mas de disco y puede provocar compactaciones de contexto mas frecuentes en sesiones de agente largas.
- El rendimiento medido se limita a GPUs de consumo (RTX 3070 Ti Laptop, RTX 5070); no hay datos en GPUs de datacenter.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- La licencia Apache-2.0 permite uso comercial, pero la edicion abliterated puede no estar cubierta por las garantias del modelo original; conviene revisar los terminos del modelo base de Qwen.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF-Qwencoin
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fuente de la edicion de abliteracion: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante high-precision: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF/tree/main/high-precision
- Repositorio gemelo citado en la model card: https://huggingface.co/staccs/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF-Qwencoin
