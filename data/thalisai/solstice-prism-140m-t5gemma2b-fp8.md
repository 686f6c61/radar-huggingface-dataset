# ThalisAI/solstice-prism-140m-t5gemma2b-fp8

## Resumen

Solstice Prism 140M es un codificador de texto (text encoder) de 140 millones de parametros disenado para actuar como condicionador de prompts en el modelo generativo de pixel art Solstice 62M. Lo desarrolla ThalisAI y deriva de `solstice-prism-140m-t5gemma2b`, una destilacion del encoder de T5Gemma-2b que sustituye al codificador original por una version mucho mas ligera manteniendo la interfaz de embeddings.

Esta ficha corresponde a la variante cuantizada en fp8 (`model_fp8.safetensors`, 140 MB frente a los 552 MB del modelo fp32). La cuantizacion es weight-only: los pesos de capas lineales y embeddings se almacenan en `float8_e4m3fn` con una escala bf16 por fila de salida, mientras que las activaciones se siguen calculando en bf16 o fp32. El resultado es una reduccion de memoria de GPU de 0,52 GB a 0,13 GB sin ganancia de velocidad, solo menor huella y descarga mas pequena.

Es relevante porque permite ejecutar el pipeline completo de generacion de sprites en GPUs de consumo y en CPU, con una perdida medida de calidad muy contenida: sobre 16 captions comparados con el encoder fp32, el solapamiento de silueta es del 97,9% y la diferencia de color media de 6,5 sobre 255. La licencia es Gemma Terms of Use, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de T5Gemma-2b, destilado); codigo propio `solstice_prism` con `custom_code` |
| Parametros totales | 140M (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Weight-only fp8 (`float8_e4m3fn`) con escala bf16 por fila de salida; existen variantes fp32 y bf16 del modelo base |
| Idiomas soportados | No disponible (tokenizer de Gemma sin modificar) |
| Licencia | Gemma Terms of Use (Model Derivative de Gemma) + Gemma Prohibited Use Policy |
| Formato de pesos | safetensors (`model_fp8.safetensors`, 140 MB), metadata `solstice-fp8-rows` |
| Pipeline | feature-extraction / text-encoder |
| Tamano del repo | 0,2 GB |
| Requisitos de carga | PyTorch >= 2.1 y safetensors con soporte `F8_E4M3` |

## Arquitectura y entrenamiento

El modelo es un encoder de texto derivado de T5Gemma-2b mediante destilacion, con 140M de parametros, pensado para producir embeddings de prompt que alimentan al generador de pixel art Solstice 62M. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles.

La innovacion tecnica destacable de esta variante es el esquema de cuantizacion: cada capa lineal y de embedding guarda `<module>.weight` en `float8_e4m3fn` junto a `<module>.weight_scale`, una escala bf16 por fila de salida, de modo que el peso efectivo es `weight × weight_scale`. El resto de tensores (norms, biases y la tabla de remapeo de tokens) conserva su dtype original. Las claves del state dict son las habituales del modelo, lo que permite cargarlo directamente sin paso de conversion. La cuantizacion no acelera la inferencia: las activaciones se computan en bf16 (CUDA) o fp32 (CPU).

## Capacidades

- Extraccion de features y generacion de embeddings de texto para condicionar modelos de difusion o generativos (pipeline `feature-extraction`).
- Codificacion de prompts en ingles para el modelo Solstice 62M de pixel art, con integracion directa via alias `prism-140m-fp8` en `generate.py`.
- Ejecucion en CUDA (computo en bf16) y en CPU (computo en fp32).
- Integracion con ComfyUI mediante el nodo Pixel Art Text Encoder Loader (repositorio `comfyui-pixel-art-nodes`), con descarga automatica opcional.
- Tokenizer de Gemma sin modificar, lo que facilita la compatibilidad con tooling existente.
- No es un modelo generativo de texto: no soporta chat, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generacion de sprites de pixel art: el encoder transforma captions como "a knight in silver armour holding a sword, facing left" en embeddings que condicionan a Solstice 62M; su tamano de 140M y 0,13 GB de VRAM permiten generar lotes grandes en una sola GPU de consumo.
- Despliegue en equipos con VRAM limitada: al ocupar 0,13 GB frente a 0,52 GB en fp32, deja mas memoria libre para el modelo de difusion y para batches mayores en GPUs de 8-16 GB.
- Flujos de trabajo en ComfyUI: se carga como `Solstice Prism 140M fp8` en el Pixel Art Text Encoder Loader, lo que permite construir grafos de generacion de assets 2D sin salir de la interfaz.
- Prototipado rapido de pipelines de generacion de assets para videojuegos indie: la descarga de 140 MB y la carga en 2,1 s hacen viable iterar sobre prompts en sesiones interactivas.
- Inferencia en CPU para entornos sin GPU: el modelo funciona en CPU con computo en fp32, adecuado para pruebas automatizadas o generacion por lotes en servidores sin acelerador.
- Evaluacion comparativa de encoders: al mantener la misma interfaz que el modelo fp32, sirve para medir el impacto de la cuantizacion en la calidad final de las imagenes generadas (silueta, color) antes de adoptar fp8 en produccion.

## Benchmarks y rendimiento

La model card reporta una comparacion cualitativa y cuantitativa frente al encoder fp32, medida en una RTX PRO 5000 Blackwell con el modelo Regular de Solstice 62M (30 pasos Heun, guidance 4), sobre 16 captions y dos bloques de semilla:

| Encoder | Memoria GPU | Tiempo de carga | Solapamiento de silueta | Diferencia de color (de 255) |
|---|---|---|---|---|
| Solstice Prism 140M fp32 | 0,52 GB | 2,1 s | referencia | referencia |
| Solstice Prism 140M fp8 (este repo) | 0,13 GB | 2,1 s | 97,9% | 6,5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 0,13 GB para el encoder en fp8 (frente a 0,52 GB en fp32), segun la medicion del autor.
- GPU recomendadas: cualquier GPU CUDA con soporte de bf16; el autor midio en una RTX PRO 5000 Blackwell. Cabe en GPUs de consumo de gama media y baja (8 GB o menos) junto con el modelo de difusion.
- CPU: soportada, con computo en fp32.
- Opciones de despliegue: `generate.py` del repositorio Solstice 62M (alias `prism-140m-fp8` o ruta local con `--text-encoder-dtype fp8`), ComfyUI via `comfyui-pixel-art-nodes`, y carga directa con `transformers` (requiere `custom_code` y PyTorch >= 2.1).
- Latencia y throughput: tiempo de carga medido de 2,1 s (igual que fp32); no se reportan cifras de latencia por prompt ni throughput. La cuantizacion no aporta ganancia de velocidad porque las activaciones se computan en bf16/fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria GPU (encoder) | Licencia | Notas |
|---|---|---|---|---|---|
| Solstice Prism 140M fp8 (este) | 140M | no disponible | 0,13 GB | Gemma Terms | Cuantizado weight-only fp8; 97,9% solapamiento de silueta vs fp32 |
| Solstice Prism 140M fp32 | 140M | no disponible | 0,52 GB | Gemma Terms | Referencia de calidad; condiciones de entrenamiento exactas |
| T5Gemma-2b encoder (upstream) | ~2B | no disponible | no disponible | Gemma Terms | Encoder original del que deriva por destilacion; mucho mayor |
| Solstice 62M | 62M | no disponible | no disponible | no disponible | Modelo generativo de pixel art que consume este encoder |

No se dispone de datos de benchmarks comparativos con otros encoders de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion fp8 altera algunos pixeles: se conservan sujeto y composicion, pero difieren un pequeno porcentaje de pixeles de silueta y algunos tonos (diferencia de color media de 6,5 sobre 255). Para maxima fidelidad a las condiciones de entrenamiento, usar las variantes fp32 o bf16.
- No hay ganancia de velocidad: solo reduce memoria y tamano de descarga.
- Es un encoder de texto, no un modelo de chat ni de generacion: no admite tool calling, agentes ni razonamiento.
- El tokenizer es el de Gemma sin modificar; no se documentan idiomas soportados y los prompts de ejemplo estan en ingles.
- Licencia Gemma Terms of Use con Gemma Prohibited Use Policy: existen restricciones de uso comercial y usos prohibidos que deben revisarse antes de desplegar en produccion; el modelo es un Model Derivative de Gemma y el archivo `NOTICE` detalla los cambios.
- Requiere PyTorch >= 2.1 y una version de safetensors con soporte `F8_E4M3`; versiones antiguas no podran cargar los pesos.
- Al usar `custom_code`, es necesario confiar en el codigo del repositorio (`configuration_solstice_prism.py`, `modeling_solstice_prism.py`) al cargarlo con `trust_remote_code`.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; al ser un encoder, el riesgo se traslada al modelo generativo que lo consume.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b-fp8
- Modelo base (fp32/bf16): https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Modelo generativo Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Solstice Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
