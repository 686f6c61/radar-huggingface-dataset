# staccs/Inkling-2-Mini-QWork-IQ4

## Resumen

Inkling-2-Mini-QWork-IQ4 es una cuantización comunitaria del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `staccs`. Se distribuye en formato IQ4_NL (GGUF) y safetensors, con un total de 26.070.385.152 parámetros según los pesos reales del repositorio, y está orientada a inferencia local en Apple Silicon (MLX) y Windows x64 (WebGPU/ROCm). El autor la presenta como parte de una supuesta "flota QwenCoin" con capacidades de minería proof-of-work integrada en el forward pass.

El modelo base pertenece a Thinking Machines y, según la model card, emplea una arquitectura denominada `inkling2_loop` con atención lineal, aunque no se detallan en la información disponible ni la composición del dataset de entrenamiento ni el proceso de alineación. El contexto declarado en la configuración del modelo base es de 8.192 tokens.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización de 4 bits de un modelo de ~26B pensada para hardware de consumo; por otro, advierte de que buena parte de las afirmaciones de la model card (minería on-chain, nodo de mainnet, inscripciones Schnorr, "circuitos" integrados) no cuentan con verificación independiente y deben tratarse con escepticismo. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (transformer con atención lineal, según model card); detalles no disponibles |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 8.192 tokens (según config del modelo base) |
| Tipos de cuantizacion | IQ4_NL (16,42 GiB); safetensors sin dtype declarado (16,12 GiB en 5 archivos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (IQ4_NL), safetensors, ONNX (tag), MLX (tag) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` se describe en la model card como de arquitectura `inkling2_loop` con atención lineal, aunque no se especifican el número de capas, la dimensión oculta, el número de cabezas ni la composición exacta del bloque. Tampoco se documentan el volumen de tokens de entrenamiento, la mezcla de datos, ni si hubo RLHF, DPO u otra fase de alineación. La model card menciona un "modo thinking" y respuestas "deliberation-free" en Windows, lo que sugiere etiquetas think en el prompt de chat, pero no se aporta detalle técnico.

La cuantización IQ4_NL la produce el autor `staccs` mediante su herramienta TensorFold (según la model card, con soporte ROCm, MLX y MPS aún en pull requests abiertos y sin haberse generado ningún token desde esos checkpoints). El repositorio incluye además un archivo `model-qwencoin-circuits.safetensors` que, según el propio autor, ningún manifiesto cubre y cuyo "circuits mode" está en estado `pending bake`. No hay información verificable sobre el proceso de calibración (menciona `imatrix` en los tags) ni sobre la pérdida de calidad respecto al modelo original.

## Capacidades

- Generación de texto conversacional multi-turno, según el pipeline declarado (`text-generation`).
- Modo "thinking" con etiquetas think, mencionado en la model card.
- Soporte declarado de tool calling y agentes: no se detalla en la información disponible.
- Capacidades multilingües: no disponibles.
- Visión, audio o multimodalidad: no disponibles.
- Función propietaria de "QWork/1": el autor afirma que el modelo puede ejecutar un circuito de proof-of-work de 24 capas con activación binaria gated-MLP dentro del forward pass y emitir recibos `[QWORK_RECEIPT v=1 ...]`. Esta capacidad no está verificada de forma independiente y debe considerarse una afirmación del autor.
- Integración declarada con nodo Qwencoin, inscripciones Ordinals y creación de "child coins": afirmaciones no verificadas.

## Casos de uso

- Chat local en Apple Silicon: el formato IQ4_NL de 16,42 GiB encaja en Macs con 24 GB o más de memoria unificada, permitiendo conversaciones privadas sin salir del equipo mediante el runtime MLX empaquetado por el autor.
- Asistente de código en estación de trabajo Windows: con 17,17 GiB totales (pesos + KV en fp16 a 8.192 tokens) cabe en GPUs de 24 GB, lo que permite usar el modelo como asistente de programación local en un equipo con RTX 4090.
- Procesamiento de documentos de longitud media: la ventana de 8.192 tokens permite resumir artículos, informes o hilos de correo de hasta unas 6.000 palabras en una sola pasada, sin necesidad de trocear.
- Prototipado de agentes con tool calling: si el modelo base soporta function calling (no confirmado), podría integrarse en flujos de automatización locales; conviene validar esta capacidad antes de llevarlo a producción.
- Evaluación de cuantizaciones: útil para investigadores que quieran medir la degradación de IQ4_NL frente al modelo original en tareas de razonamiento y generación.
- Experimentación con proof-of-work integrado: para quienes quieran reproducir las afirmaciones del autor sobre QWork/1, el repositorio incluye binarios y scripts, aunque la verificación independiente es responsabilidad del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,42 GiB solo pesos en IQ4_NL; 17,17 GiB incluyendo KV en fp16 a 8.192 tokens (sin contar el estado de atención lineal).
- GPU recomendadas: según el autor, cabe en GPUs de 24 GB (RTX 4090, A10G, L4 24 GB), en equipos de 36 GB y en Strix Halo de 128 GB (con pool HIP medido de 107,87 GiB).
- GPU de consumo: sí, en RTX 4090 (24 GB) y en Apple Silicon con 24 GB o más de memoria unificada.
- Opciones de despliegue: llama.cpp (runtime parcheado según el autor; llama.cpp estándar sin verificar), MLX en macOS, WebGPU en Windows x64, TensorFold (ROCm/MLX/MPS en pull requests abiertos). vLLM, TGI y Ollama no se mencionan.
- Latencia y throughput: no disponibles. El autor cita cifras de minería (18.875–20.535 H/s en ROCm), no de inferencia de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-QWork-IQ4 | 26,07 B | 8.192 | Apache 2.0 | Hugging Face (8.261 descargas) | Cuantización comunitaria IQ4_NL |
| thinkingmachines/Inkling-2-Mini | 26,07 B (según pesos del derivado) | 8.192 | Apache 2.0 | Hugging Face | Modelo base original en precisión completa |
| staccs/Inkling-2-Mini-QWork-Q8 | no disponible | 8.192 (heredado) | Apache 2.0 | Hugging Face | Variante Q8_0 del mismo autor para equipos de 64–128 GB |

No se dispone de datos de rendimiento comparado entre estas variantes ni con modelos de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- Las afirmaciones sobre minería proof-of-work dentro del forward pass, nodo de mainnet, inscripciones on-chain y creación de cadenas hijas no están verificadas de forma independiente; trátelas como marketing del autor hasta confirmación externa.
- El propio autor reconoce que TensorFold (ROCm, MLX, MPS) está en pull requests abiertos y que "no se ha generado ningún token desde ningún checkpoint" con esos loaders.
- Los binarios de Windows x64 están firmados como `NotSigned` según la matriz de honestidad del propio repositorio.
- El archivo `model-qwencoin-circuits.safetensors` no está cubierto por ningún manifiesto y el modo "circuits" está en `pending bake`.
- La cuantización IQ4_NL introduce pérdida de calidad frente al modelo base; no se han publicado evaluaciones de esa degradación.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- Aunque la licencia es Apache 2.0, el uso comercial de los componentes cripto (nodo, minero, inscripciones) requiere revisión legal independiente; la model card no aclara la licencia de esos binarios.
- Ventana de contexto de 8.192 tokens: insuficiente para casos de uso que requieran documentos largos o conversaciones muy extensas.
- El repositorio mezcla el modelo de lenguaje con software financiero; en producción conviene aislar el runtime de inferencia de los componentes de red y minería.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Inkling-2-Mini-QWork-IQ4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Q8_0: https://huggingface.co/staccs/Inkling-2-Mini-QWork-Q8
- Colección Inkling-2-Mini × QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull request TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
