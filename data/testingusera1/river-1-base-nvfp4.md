# testingusera1/River-1-Base-NVFP4

## Resumen

River-1-Base-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo base `riverai-org/River-1-Base`, distribuido por el perfil `testingusera1` con el sello de Blackfrost AI Research. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE latente) de gran escala: 2,66 billones de parametros totales con 52,8 mil millones activos por token, 62 capas y 1.536 expertos enrutados por capa, con una longitud de contexto nativa de 1M tokens.

El modelo resuelve el problema del coste de despliegue de modelos de este tamano: reduce el checkpoint BF16 original de aproximadamente 5,3 TB a 1,75 TB (1.749,14 GiB) mediante cuantizacion NVFP4 de los pesos de expertos, manteniendo intactos el resto de tensores (embeddings, routers, LM head, controladores DS-mHC y tablas Engram). El paquete incluye un kit de servicio para GPU Blackwell con kernels Triton/FlashInfer y un servidor HTTP compatible con OpenAI.

Es relevante ahora porque demuestra la viabilidad de servir modelos de escala trillion-parameter en un nodo de 8× B300, con unas 177,4 GiB de VRAM por GPU y 86,8 GiB libres, alcanzando 40,5 tokens/s de media y 46,8 tokens/s de pico en batch size 1. Es un modelo base pretrained, no un modelo afinado para instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE latente (latent-MoE) con MLA global proyectada, SWA local hibrida, DS-mHC de 4 flujos y memoria Engram; 62 capas, 1.536 expertos enrutados por capa |
| Parametros totales | 2,66 T (aproximado, segun model card) |
| Parametros activos | 52,8 B (aproximado, segun model card) |
| Longitud de contexto | 1M tokens nativa |
| Tipos de cuantizacion | NVFP4 (bloque de 16, escalas E4M3FN y escala global FP32 por experto); BF16/FP32 sin perdida para capas densas; BF16 para tablas Engram |
| Idiomas soportados | Ingles (en) |
| Licencia | river-1-open-model-license (license: other) |
| Formato de pesos | Safetensors (254 shards; `model-*.safetensors` en BF16/FP32 y `model-*.nvfp4.safetensors` en NVFP4 empaquetado uint8) |

## Arquitectura y entrenamiento

El modelo combina una arquitectura Mixture-of-Experts latente con atencion multi-cabeza latente (MLA) global proyectada y atencion de ventana deslizante (SWA) local hibrida. Cada capa enruta tokens hacia 1.536 expertos MoE, con proyecciones `w_gate`, `w_up` y `w_down` almacenadas en NVFP4. El modulo DS-mHC de 4 flujos y las tablas de memoria condicional Engram (en capas L1 y L30, 437,1 GiB en BF16) completan el diseno. El checkpoint cuantizado conserva un contrato numerico verificado: los pesos densos son byte-identicos por SHA-256 al modelo base y los expertos enrutados coinciden con `numerics_river1.py` con error maximo de 0,000e+00.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card indica que los pesos son "stock weights" sin edicion de alineamiento, seguridad ni comportamiento (0 DWM). La cuantizacion NVFP4 emplea six-max para `w_gate` y `w_up` y la variante Four-Over-Six para `w_down`, con empaquetado de dos nibbles E2M1 por byte.

## Capacidades

- Generacion de texto autoregresiva en ingles a partir de un modelo base pretrained (requiere `[BOS]` con id 128000 y framing tipo `User: ... / Assistant:` para completar).
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible; al ser un modelo base, las capacidades dependen del fine-tuning posterior.
- Soporte de tool calling / function calling: no disponible (modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base).
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales: contexto nativo de 1M tokens, memoria condicional Engram con offload a CPU sin consumo de VRAM, y arquitectura optimizada para GPU Blackwell con kernels CuTe-DSL, Triton y FlashInfer.
- Modo thinking: no disponible.

## Casos de uso

- Investigacion de arquitecturas MoE a gran escala: el checkpoint permite reproducir y analizar el comportamiento de un MoE latente de 2,66 T con 52,8 B activos sin necesidad de un cluster multinodo, gracias a su ajuste en 8× B300.
- Fine-tuning y adaptacion al dominio: al ser un modelo base sin edicion de alineamiento, es punto de partida para SFT o DPO en tareas especificas, con la ventaja de partir de un checkpoint cuantizado de menor huella que el BF16 original.
- Evaluacion de cuantizacion NVFP4: el contrato de paridad bit-exacta (error 0,000e+00 frente a `numerics_river1.py`) lo convierte en banco de pruebas para estudiar el impacto de NVFP4 en modelos trillion-parameter.
- Procesamiento de documentos largos en ingles: la ventana nativa de 1M tokens permite ingerir libros completos o repositorios de codigo en una sola pasada sin tecnicas de chunking.
- Generacion de codigo en pipelines internos: el modelo base puede integrarse via el servidor HTTP compatible con OpenAI incluido en `serving-kit/` para tareas de autocompletado o generacion de codigo en entornos controlados.
- Servicio de inferencia de alto rendimiento en Blackwell: el kit de servicio TP=8 + EP=8 con CUDA Graph de un solo grafo y FlashInfer CuTe-DSL `w4a16` permite desplegar el modelo con 40,5 tok/s de media en BS=1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no aparecen en la model card). Los unicos datos de rendimiento son de inferencia en hardware Blackwell:

| Metrica | Valor medido | Notas |
|---|---|---|
| Throughput BS=1 | 40,5 tok/s de media; 46,8 tok/s de pico | 8× NVIDIA B300 SXM6 AC, serving-kit TP=8 + EP=8 |
| VRAM por GPU | 177,4 GiB asignados, 86,8 GiB libres | Con contexto KV de 65.536 tokens |
| VRAM para Engram | 0 GiB | Offload a CPU por mmap zero-copy (437,1 GiB en host) |
| Paridad NVFP4 | Error maximo 0,000e+00 | Frente a `numerics_river1.py` |

## Requisitos de hardware

- VRAM estimada para inferencia: 177,4 GiB por GPU en configuracion 8× B300 (274 GiB HBM3e por GPU) con contexto KV de 65.536 tokens; el checkpoint completo ocupa 1.749,14 GiB.
- GPU recomendadas: 8× NVIDIA B300 SXM6 AC (referencia medida) u 8× B200 con longitud de KV ajustada. Se requiere hardware Blackwell para las instrucciones NVFP4.
- Cabe en GPU consumer: no. El modelo no cabe en GPUs de consumo (RTX 4090, etc.) por su escala de 1,75 TB.
- Opciones de despliegue: serving-kit propio con SGLang (imagen `lmsysorg/sglang` fijada por digest), FlashInfer 0.7.7, Triton 3.9, torch 2.15.0+cu134; servidor HTTP compatible con OpenAI con streaming. No hay soporte documentado para llama.cpp, Ollama o TGI.
- Memoria host: 2,9 TiB de RAM para las tablas Engram en CPU.
- Latencia y throughput: 40,5 tok/s de media y 46,8 tok/s de pico en BS=1 segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| River-1-Base-NVFP4 | 2,66 T totales / 52,8 B activos | 1M | 40,5 tok/s en 8× B300 (BS=1) | river-1-open-model-license | Hugging Face (testingusera1) |
| River-1-Base (BF16) | 2,66 T totales / 52,8 B activos | 1M | No disponible | river-1-open-model-license | Hugging Face (riverai-org) |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se dispone de datos del propio modelo y de su version BF16 upstream; no hay informacion de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base pretrained, no un chat model: responde a completados y requiere framing explicito; no tiene alineamiento de seguridad ni de comportamiento (0 DWM).
- Solo soporta ingles; no hay capacidades multilingues confirmadas.
- La licencia `river-1-open-model-license` (license: other) no se detalla en la informacion disponible; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- La cuantizacion NVFP4 esta orientada a GPU Blackwell; en hardware anterior no se puede ejecutar con las ventajas descritas y es posible que ni siquiera sea compatible.
- El despliegue exige un nodo de 8 GPUs de 274 GiB de VRAM y 2,9 TiB de RAM, lo que restringe el acceso a practicamente entornos de investigacion con infraestructura dedicada.
- Riesgo de alucinacion y sesgos: no hay datos publicados sobre evaluaciones de sesgo o fidelidad para este checkpoint.
- El repositorio tiene 0 descargas y 0 likes, creado el mismo dia de su publicacion; no hay validacion independiente de la comunidad.
- La longitud de contexto KV efectiva en la medicion de VRAM es de 65.536 tokens, inferior al contexto nativo de 1M; usar la ventana completa puede requerir mas VRAM o configuraciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/testingusera1/River-1-Base-NVFP4
- Modelo base: https://huggingface.co/riverai-org/River-1-Base
