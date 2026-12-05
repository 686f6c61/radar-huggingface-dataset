# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4 es una distribucion cuantizada del modelo Qwen3.6-35B-A3B de Qwen Team, preparada por Xylolabs especificamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una conversion de pesos que aplica cuantizacion en bloque de punto flotante (BFP4, formato `bfloat4_b`) a las capas de atencion, DeltaNet y a los expertos enrutados y compartidos, manteniendo el resto de tensores en bf16. El objetivo es reducir el peso de 69,32 GB en BF16 a 20,991 GB empaquetados, con una divergencia de distribucion (KL medio de 0,05013) cercana a la de una cuantizacion Q4_K_M estandar de llama.cpp (0,0404).

El modelo base es un transformer hibrido con mezcla de expertos (MoE) de 35.951.822.704 parametros totales, de los cuales solo una fraccion (A3B, aproximadamente 3.000 millones) se activa por token, lo que abarata la inferencia frente a un denso de tamano equivalente. La pipeline declarada es `image-text-to-text`, por lo que el modelo conserva capacidad multimodal de entrada.

La relevancia actual de esta ficha es doble: por un lado documenta una ruta de despliegue concreta para hardware no-GPU (NPUs Tensix), y por otro sirve de referencia para evaluar el coste de cuantizar un MoE hibrido a 4 bits por bloque sin degradar en exceso la calidad. La licencia Apache 2.0 facilita el uso comercial tanto del modelo como de los scripts de empaquetado y verificacion publicados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion y capas DeltaNet (lineal), mezcla de expertos (MoE) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | aproximadamente 3.000 millones (variante A3B); cifra exacta no disponible |
| Longitud de contexto | no disponible (la demo de Tensix menciona una variante `traced_128k`) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en atencion, DeltaNet y expertos enrutados/compartidos; resto en bf16; referencia Q4_K_M en llama.cpp |
| Idiomas soportados | no disponible (la evaluacion KL usa ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), indexado con `model.safetensors.index.json` y metadatos en `quant4.json` |
| Tamano empaquetado | 20,991 GB (bfp4) frente a 69,32 GB en BF16 |
| Divergencia KL media | 0,05013 (bfp4) frente a 0,0404 (Q4_K_M) |
| Hardware objetivo | Tenstorrent Tensix: Wormhole y Blackhole |
| Libreria declarada | transformers (carga en bf16 via `AutoModelForCausalLM`) |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento del modelo base; solo indica que deriva de Qwen/Qwen3.6-35B-A3B, cuyo blog de Qwen Team (abril de 2026) se cita como referencia. La arquitectura, segun los nombres de tensores que aparecen en los scripts (`model.language_model.layers.0.linear_attn.in_proj_a.weight`), combina capas de atencion con capas DeltaNet (atencion lineal con estado recurrente) y una capa MoE con expertos enrutados y compartidos. Esa hibridacion es la que permite un contexto largo con coste cuadratico reducido en parte de las capas.

La innovacion tecnica de esta distribucion es el esquema de cuantizacion BFP4 por bloques: cada bloque de valores comparte un exponente y almacena mantisas de 4 bits, lo que encaja con la unidad de computo Tensix (`ttnn.bfloat4_b`). El repositorio incluye `quant4.json`, que mapea capa por capa el formato aplicado (`bfp4` o `bfp8`), y dos utilidades: `pack_tensix.py`, que empaqueta las matrices al layout de tile requerido por TTNN, y `verify_grid.py`, que comprueba la ida y vuelta de los valores empaquetados contra los tensores originales. La validacion de calidad se hizo sobre 8.188 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), con un limite de KL medio de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.6-35B-A3B.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento multi-paso y modo agentico, segun el titulo del blog del modelo base ("Agentic Coding Power").
- Generacion de codigo, aunque no se detallan benchmarks en la informacion disponible.
- Capacidad multilingue: la evaluacion KL cubre ingles y coreano; el resto de idiomas no esta documentado.
- Inferencia en NPUs Tenstorrent Tensix mediante TTNN y tt-metal, con demo en `models/demos/blackhole/qwen36/demo/text_demo.py`.
- Carga estandar en transformers con `dtype="bfloat16"` y `device_map="auto"` para entornos GPU/CPU convencionales.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Un cluster con Wormhole o Blackhole puede servir el modelo desde la carpeta `bfp4/` usando TTNN, con 21 GB de pesos en DRAM en lugar de 69 GB, lo que libera memoria para cache KV en contextos largos.
- Sustitucion de GPU en entornos con restricciones de suministro: equipos que ya operan hardware Tensix pueden incorporar un modelo de 35B con activacion de 3B sin depender de NVIDIA, manteniendo la licencia Apache 2.0 para uso comercial.
- Prototipado en transformers antes de portar a TTNN: el mismo checkpoint carga en bf16 con `AutoModelForCausalLM`, lo que permite validar prompts, plantillas de chat y calidad de salida en una estacion de trabajo antes de empaquetar para Tensix.
- Investigacion sobre cuantizacion BFP4: el par de scripts `pack_tensix.py` y `verify_grid.py` sirve como referencia reproducible para medir el impacto de bfloat4_b en modelos MoE hibridos, comparando el KL de 0,05013 con el 0,0404 de Q4_K_M.
- Procesamiento de documentos con imagen y texto: al conservar la pipeline image-text-to-text, puede usarse para extraccion de informacion de capturas, formularios o paginas escaneadas, siempre que el backend Tensix soporte la torre visual (no confirmado en la informacion disponible).
- Evaluacion comparativa de backends: util para medir throughput y latencia de un MoE de 35B en Tensix frente a una GPU con Q4_K_M, dado que ambas cuantizaciones tienen tamanos empaquetados casi identicos (20,991 GB frente a 21,713 GB).
- Fine-tuning o adaptacion posterior: al estar en safetensors y licencia Apache 2.0, se puede partir del checkpoint para ajuste con LoRA, aunque la cuantizacion BFP4 complica el entrenamiento directo y requeriria volver al BF16 del modelo base.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion, no benchmarks de tareas.

| Metrica | bfp4 (este modelo) | Q4_K_M (llama.cpp) | BF16 (base) |
|---|---|---|---|
| Tamano empaquetado (GB) | 20,991 | 21,713 | 69,32 |
| KL medio a BF16 | 0,05013 | 0,0404 | 0 |
| Corpus de evaluacion | 8.188 posiciones, ingles (WikiText-2 test) y coreano (Wikipedia) | mismo corpus | mismo corpus |
| Limite de aceptacion | 1,5 x KL de Q4_K_M | referencia | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16: los 35.951.822.704 parametros a 2 bytes por peso suponen unos 71,9 GB, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) o reparto en varias.
- VRAM para inferencia en bfp4: unos 21 GB de pesos empaquetados; con cache KV y overhead, el objetivo practico es de 24 a 32 GB.
- GPU consumer: el checkpoint bfp4 esta pensado para Tensix, no para CUDA; en GPU habria que usar la ruta Q4_K_M de llama.cpp, que cabe en una RTX 4090 (24 GB) o en una RTX 3090 (24 GB) con contexto moderado.
- Hardware nativo: tarjetas Tenstorrent Wormhole y Blackhole; la demo de la model card apunta a la ruta `models/demos/blackhole/qwen36/` de tt-metal v0.81.1.
- Opciones de despliegue: TTNN/tt-metal para Tensix; transformers con `device_map="auto"` para validacion en bf16; llama.cpp con Q4_K_M como alternativa fuera de Tensix. vLLM, TGI y Ollama no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles. La model card solo indica que la demo se ejecuta con la variante `traced_128` (sin `traced_128k`), lo que sugiere una prueba de 128 tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4 | 35,95B totales, ~3B activos | no disponible | BFP4 + bf16 | Apache 2.0 | Hugging Face, 305 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B totales, ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B Q4_K_M (llama.cpp) | 35,95B totales, ~3B activos | no disponible | Q4_K_M | Apache 2.0 | conversion comunitaria |

La comparativa se limita al mismo modelo base en distintos formatos, porque la informacion disponible no incluye otros modelos de referencia. Frente al BF16, la version BFP4 reduce el peso un 70 % con un KL medio de 0,05. Frente a Q4_K_M, es ligeramente mas compacta (20,991 GB frente a 21,713 GB) pero con mayor divergencia (0,05013 frente a 0,0404), un intercambio razonable si el objetivo es ejecutar en Tensix y no en CPU/GPU.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible (KL 0,05013) superior a la de Q4_K_M; en tareas sensibles a matices, como generacion de codigo largo o matematicas, conviene validar contra el BF16.
- El checkpoint esta disenado para Tensix; cargarlo en GPU o CPU requiere la ruta bf16 de transformers, con el coste de memoria de 71,9 GB, o recurrir a otra cuantizacion.
- La model card no documenta sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base; esos datos deben consultarse en la ficha de Qwen/Qwen3.6-35B-A3B.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es inherente al modelo base.
- La longitud de contexto no se declara; la mencion a `traced_128k` en la demo sugiere soporte de hasta 128k tokens en Tensix, pero no esta confirmado como especificacion oficial.
- El soporte de la torre visual en Tensix no esta documentado, pese a que la pipeline declarada sea image-text-to-text.
- El repositorio ocupa 71,9 GB en total, aunque la descarga selectiva con `--include "bfp4/*"` reduce el peso a unos 21 GB.
- El modelo fue renombrado el 2026-11-27 (antes Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4, ahora con los ficheros en `bfp4/`); enlaces antiguos pueden apuntar a rutas obsoletas.
- Requiere compilar tt-metal v0.81.1 y definir `MESH_DEVICE`; no es un despliegue de un solo comando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/345d467b117d1fd5eda9b879a5988de9ae5f47a7
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
