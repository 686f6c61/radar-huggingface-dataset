# Shiftedx/Qwen4-35B-A3B-MLX-Quality

## Resumen

Qwen4-35B-A3B-MLX-Quality es una cuantizacion de 4 bits en formato MLX del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) multimodal de Qwen con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La ha publicado el usuario Shiftedx en Hugging Face para ejecucion local en Apple Silicon mediante MLX y MLX-VLM, con soporte de entrada imagen-texto y pesos en safetensors.

El paquete aplica una receta de cuantizacion mixta: pesos de lenguaje en 4 bits afines con grupo de 64, tablas n-gram PLE con grupo de 64, routers elegibles en 8 bits, 142 modulos reconstruidos en 8 bits, 120 modulos de expertos compartidos en 6 bits y 60 proyecciones recurrentes de entrada en BF16 desde el checkpoint original, mientras que la torre de vision conserva la precision de origen. El autor la marca como superseded por Shiftedx/Qwen4-35B-A3B-MLX-4bit (r1gd2), con una divergencia KL media frente a BF16 de 0,540 y top-1 del 78,3 %, frente a 0,172 y 89,2 % de la version recomendada.

Su relevancia practica es acotada: sirve como referencia historica de una receta de cuantizacion MLX para Qwen4 MoE y para reproducir los resultados del banco Shiftedx Bench, pero para despliegues nuevos conviene usar la variante r1gd2 o una cuantizacion de mayor fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal, con torre de vision y proyecciones recurrentes; el autor menciona pesos MTP nativos en el checkpoint de origen |
| Parametros totales | 35B (35.000 millones, segun el identificador del modelo; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3.000 millones activos, segun el identificador) |
| Longitud de contexto | Hasta 131.072 tokens en el banco; contexto efectivo probado de 65.536 tokens |
| Tipos de cuantizacion | 4-bit affine (grupo 64) en pesos de lenguaje y tablas PLE; 8-bit affine en routers elegibles y 142 modulos; 6-bit en 120 modulos de expertos compartidos; BF16 en 60 proyecciones recurrentes de entrada y en la torre de vision |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 33,3 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE multimodal de Qwen con torre de vision y pipeline image-text-to-text. El autor indica que incluye pesos MTP (multi-token prediction) nativos en el checkpoint de origen, aunque el paquete publicado es un pack autoregresivo y el banco se ejecuto con MTP en profundidad "not-applicable". El paquete se construyo a partir del espejo BF16 de Unsloth, verificando que los 33 shards de origen coincidian con la publicacion oficial de Qwen.

La cuantizacion se realizo con cuantizacion afina por grupos (grupo 64 en 4 bits para lenguaje y tablas PLE, 8 bits para routers elegibles) y una receta "Quality" que reconstruye selectivamente modulos sensibles a mayor precision: 142 modulos en 8 bits, 120 modulos de expertos compartidos en 6 bits y 60 proyecciones recurrentes de entrada en BF16. El modelo paso una carga estricta (strict load). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva en modo de razonamiento alto (`reasoning_effort=high`).
- Entrada multimodal imagen-texto mediante torre de vision a precision original.
- Soporte de tool calling y function calling: en el banco, 6/6 casos con los ajustes recomendados y esquemas JSON nativos; el autor incluye un parche que habilita llamadas a herramientas en XML de Qwen.
- Razonamiento agente multi-paso: 2/2 casos en modo greedy y 1/2 con ajustes recomendados.
- Contexto largo: recuperacion verificada hasta 65.536 tokens; fallo en los centinelas de recuperacion a 131.072 tokens.
- Salida JSON estructurada mediante esquemas nativos de Qwen4.
- Capacidades multilingues: no disponible.
- Modo thinking con etiquetas think y `preserve_thinking` habilitado en la codificacion nativa de mensajes.

## Casos de uso

- Evaluacion de recetas de cuantizacion MLX: usar este paquete como referencia para medir la divergencia KL y top-1 frente a BF16 al comparar recetas (Quality frente a r1gd2 o Unsloth 4-bit), reproduciendo el banco Shiftedx Bench v0.5.1 con la revision fijada.
- Inferencia local en Apple Silicon: ejecutar el modelo en un Mac con memoria unificada de 64 GiB (host de referencia: Apple M4 Max) mediante `mlx_vlm.server` con `--max-kv-size 65536` y el parche del procesador nativo de Qwen4.
- Asistente multimodal de escritorio: procesar imagenes y texto en un flujo image-text-to-text local para tareas de descripcion, extraccion de informacion o preguntas sobre capturas, aprovechando que la torre de vision conserva BF16.
- Automatizacion con tool calling: integrar el servidor OpenAI-compatible de MLX-VLM con el parche de llamadas XML para exponer herramientas a un agente local; el banco reporta 6/6 en la categoria de tool calling con ajustes recomendados.
- Flujos de razonamiento con contexto largo: analisis de documentos de hasta 65.536 tokens con `reasoning_effort=high` y salida JSON, donde el banco reporta 13/15 en contexto largo con los ajustes recomendados.
- Reproduccion de benchmarks: usar los casos y manifiestos publicados (`cases.jsonl`, `settings.json`, `native-json.patch`) para validar configuraciones de sampler, presupuesto de contexto y precision de KV antes de pasar a produccion.

## Benchmarks y rendimiento

Resultados del banco Shiftedx Bench v0.5.1 sobre la revision `cb11e4613a870a4f4b00950ae62f9e5c49bb3a52`, host Apple M4 Max con 64 GiB de memoria unificada, MLX 0.32.5, MLX-VLM bb22412, decodificacion autoregresiva, KV sin cuantizar, una sola peticion activa y presupuesto de servidor de 133.120 tokens:

| Categoria | Greedy original | Ajustes recomendados + esquemas JSON |
|---|---:|---:|
| Quality | 4/10 (40,0 %) | 7/10 |
| Long context | 5/15 (33,3 %) | 13/15 |
| Tool calling | 5/6 (83,3 %) | 6/6 |
| Agentic | 2/2 (100,0 %) | 1/2 |
| Vision | 1/4 (25,0 %) | 4/4 |

Tiempos y memoria del pase greedy: Quality 1,75 s de media, Long context 25,26 s, Tool calling 1,01 s, Agentic 5,32 s, Vision 0,99 s; tiempo total de peticiones medido 417,13 s. La tasa de decodificacion (tok/s) y la memoria activa pico no se reportan.

Comparacion de fidelidad frente a BF16 declarada por el autor:

| Paquete | KL media vs BF16 | Top-1 |
|---|---:|---:|
| Qwen4-35B-A3B-MLX-Quality (este) | 0,540 | 78,3 % |
| Shiftedx/Qwen4-35B-A3B-MLX-4bit (r1gd2, GPTQ) | 0,172 | 89,2 % |
| Unsloth 4-bit | 0,174 | 89,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 33,3 GB en safetensors MLX; el peso en memoria durante la inferencia es del mismo orden, mas la cache KV.
- Host de referencia del autor: Apple M4 Max con 64 GiB de memoria unificada, ejecutando con presupuesto de 133.120 tokens y KV sin cuantizar.
- No se proporcionan estimaciones de VRAM para GPU NVIDIA ni GPU recomendadas (A100, H100, RTX 4090); el formato MLX esta orientado a Apple Silicon.
- Despliegue: `mlx_vlm.server` (servidor OpenAI-compatible) con `--trust-remote-code` y `--max-kv-size 65536`, aplicando antes el parche `qwen4-native-processor.patch` sobre MLX-VLM revision bb22412.
- Versiones probadas: MLX 0.32.5, Transformers 5.26.0, MLX-VLM bb22412.
- Latencia observada en el banco: entre 0,99 s y 25,26 s de media por caso segun categoria; throughput en tok/s no disponible.
- No hay datos de despliegue con vLLM, llama.cpp, Ollama ni TGI para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad vs BF16 (KL / top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Quality | 35B totales, A3B activos | 65.536 efectivos (131.072 probados) | 0,540 / 78,3 % | Apache 2.0 | Hugging Face, MLX |
| Shiftedx/Qwen4-35B-A3B-MLX-4bit (r1gd2) | 35B totales, A3B activos | No disponible | 0,172 / 89,2 % | Apache 2.0 | Hugging Face, MLX; marcado como reemplazo |
| Unsloth 4-bit de Qwen4-35B-A3B | 35B totales, A3B activos | No disponible | 0,174 / 89,0 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, A3B activos | No disponible | Referencia (0) | Apache 2.0 | Hugging Face, checkpoint oficial |

## Limitaciones y advertencias

- El propio autor marca este paquete como superseded: la variante r1gd2 tiene una divergencia KL tres veces menor (0,172 frente a 0,540) y un top-1 de 89,2 % frente a 78,3 %. No deberia usarse en produccion nueva.
- El banco es propio del autor (Shiftedx Bench v0.5.1), con 37 casos y sin puntuacion compuesta de inteligencia; las cifras son especificas de la revision, el contrato de ejecucion y el host.
- Los resultados con ajustes recomendados combinan sampler y esquemas JSON; no se aisla el efecto de cada uno y no hay control FP8.
- Fallos de JSON estricto: 9 casos de contexto largo, 1 de calidad y 3 de vision devolvieron salida envuelta en bloques Markdown y se contabilizaron como fallo.
- La recuperacion en contexto largo falla a 131.072 tokens; el contexto efectivo probado es de 65.536.
- El servidor requiere aplicar un parche a MLX-VLM revision bb22412 y usar `--trust-remote-code`; sin el parche no se habilitan las llamadas a herramientas XML nativas de Qwen.
- La torre de vision mantiene BF16, por lo que el ahorro de memoria de la cuantizacion es menor en cargas multimodales.
- Sesgos conocidos y comportamiento multilingue: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las dependencias (MLX-VLM, codigo con `trust-remote-code`) deben revisarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-Quality
- Variante recomendada (r1gd2): https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-4bit
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Espejo BF16 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Revision del espejo Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B/tree/9b467e7598180d34a90bd4af55f7720b514627ab
- Revision oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Revision evaluada del paquete: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-Quality/tree/cb11e4613a870a4f4b00950ae62f9e5c49bb3a52
- Commit de MLX-VLM requerido: https://github.com/Neywa-Labs/mlx-vlm/commit/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Dataset del banco: https://huggingface.co/datasets/Shiftedx/shiftedx-bench/tree/9a43027a84dc4a4a283220f58314b5768245ec58
