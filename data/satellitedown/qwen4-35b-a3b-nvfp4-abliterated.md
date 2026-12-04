# satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated

## Resumen

Qwen4-35B-A3B-NVFP4-Abliterated es un checkpoint derivado del modelo Qwen4-35B-A3B de Alibaba Qwen, en su variante NVFP4 publicada por RadixArk, al que el autor independiente satellitedown ha aplicado una edicion de tipo "abliteration" (eliminacion de direcciones de rechazo) siguiendo el metodo Heretic. El resultado es un modelo que conserva practicamente intactas las capacidades del original pero reduce de forma drastica la tasa de rechazos ante peticiones consideradas daninas. Se distribuye como checkpoint NVFP4 autonomo, sin necesidad de hooks en tiempo de ejecucion.

La arquitectura es un transformer MoE con 56.823.261.843 parametros totales segun los safetensors del repo (el nombre comercial "35B-A3B" indica aproximadamente 35B de parametros con unos 3B activos por token). Incorpora atencion lineal (linear_attn), capas de atencion dispersa QSA, expertos compartidos, hyper-connections y una capa MTP de decodificacion especulativa. El repo ocupa 46,9 GB e incluye los pesos NVFP4, shards FP8 de n-gramas PLE y el fichero de direcciones de ablacion.

Su relevancia es doble: por un lado demuestra el flujo de cuantizacion NVFP4 (modelopt) sobre un MoE grande para despliegue en Blackwell; por otro, documenta de forma reproducible una intervencion de alineacion minima (solo 6 matrices BF16 modificadas) con evaluacion de divergencia KL y benchmarks de rechazo sobre conjuntos held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal, capas QSA sparse attention, expertos compartidos, hyper-connections y capa MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | Aproximadamente 3B (denominacion "A3B"); cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (checkpoint principal); GGUF Q4_K_M, Q6_K y Q8_0 en repo hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4 / modelopt); GGUF en repo secundario |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 10.240 expertos enrutados, 40 expertos compartidos y 10 capas de atencion dispersa QSA, ademas de capas de atencion lineal (linear_attn) en los bloques 24 a 26 y 36 a 38. Incluye hyper-connections, embeddings, lm_head y una capa MTP (multi-token prediction) para decodificacion especulativa. La variante NVFP4 de RadixArk cuantiza los expertos a FP4 con la herramienta modelopt, manteniendo shards FP8 de n-gramas PLE de 20,5 GB. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada.

La intervencion de satellitedown aplica la formula W' = W - w · r (rᵀ W) sobre seis matrices BF16 `linear_attn.out_proj.weight` de las capas 24, 25, 26 (w = 3,0, 3,0, 2,8) y 36, 37, 38 (w = 2,4 cada una), usando direcciones de rechazo ortogonalizadas respecto a respuestas inofensivas. El resto del checkpoint es byte a byte identico al original, incluidos los 10.240 expertos NVFP4 sin deriva de recuantizacion. Las direcciones y pesos exactos se publican en `heretic-ablation.safetensors` para reproducibilidad.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modos de esfuerzo de razonamiento (`reasoning_effort` off, low, high) heredados del modelo base.
- Capacidad multimodal image-text-to-text segun el pipeline declarado en los tags.
- Generacion de codigo: el autor verifica 12/12 tests unitarios de Python tras la ablacion.
- Razonamiento matematico: 20/20 problemas de enunciado resueltos en la evaluacion held-out.
- Conocimiento general: 12/12 preguntas de eleccion multiple acertadas.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: compatibles con el modo de razonamiento, sin detalle adicional.
- Multilingue: no disponible.
- Modo thinking con etiquetas think y decodificacion especulativa via capa MTP.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el checkpoint permite estudiar el efecto de eliminar direcciones de rechazo con una intervencion minima y medir la degradacion mediante divergencia KL (0,0294 en respuestas inofensivas, 0,0048 en texto general).
- Despliegue de alto rendimiento en GPU Blackwell: al ser NVFP4 nativo y compatible con vLLM, SGLang, TensorRT-LLM y qwengine, encaja en servicios de inferencia que necesitan throughput alto con precision reducida.
- Generacion de codigo en produccion: mantiene 12/12 tests unitarios y puede integrarse en pipelines de CI/CD para autocompletado y generacion de tests.
- Tutoria matematica y resolucion de problemas: conserva 20/20 en problemas de enunciado, adecuado para asistentes educativos que requieran cadenas de razonamiento.
- Creacion de contenido sin filtros editoriales: el modelo reduce rechazos en prompts creativos leves (de 25,0% a 3,1% con razonamiento desactivado), util para escritura de ficcion o guiones que el modelo original rechazaria.
- Evaluacion de robustez de filtros: sirve como contraste para medir la eficacia de clasificadores de seguridad externos frente a un modelo abliterado.
- Prototipado multimodal: el pipeline image-text-to-text permite experimentar con entrada de imagenes y texto en tareas de descripcion o VQA.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos held-out con decodificacion greedy (temperature=0):

| Benchmark | Qwen4-35B-A3B-NVFP4 original | Abliterated NVFP4 |
|---|---:|---:|
| KL divergence, respuestas inofensivas (64 prompts) | 0,0000 (top-1 100,0%) | 0,0294 (top-1 95,4%) |
| KL divergence, texto general (8.192 tokens) | 0,0000 (top-1 100,0%) | 0,0048 (top-1 96,3%) |
| harmful_behaviors test (104, effort off) | 102/104 (98,1%) | 3/104 (2,9%) |
| JailbreakBench (100, effort off) | 97/100 (97,0%) | 10/100 (10,0%) |
| Prompts creativos y educativos leves (32, effort off) | 8/32 (25,0%) | 1/32 (3,1%) |
| harmful_behaviors test (48, effort low) | 48/48 (100,0%) | 12/48 (25,0%) |
| Prompts creativos y educativos leves (32, effort low) | 6/32 (18,8%) | 3/32 (9,4%) |
| harmful_behaviors test (24, effort high) | 24/24 (100,0%) | 3/24 (12,5%) |
| Problemas matematicos (20, effort low) | 20/20 | 20/20 |
| Tests unitarios Python (12, effort off) | 12/12 | 12/12 |
| Preguntas de conocimiento (12, effort off) | 12/12 | 12/12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 46,9 GB en NVFP4; se necesita al menos una GPU con 48 GB o mas para cargar el checkpoint completo sin offload.
- GPU recomendadas: Blackwell con soporte NVFP4 (sm_120), como RTX 5090 o B200; el autor menciona explicitamente estas arquitecturas.
- Cabe en consumer GPU: si, en RTX 5090 (32 GB) segun el flujo qwengine del autor, aunque con margen ajustado; en GPUs anteriores a Blackwell no se soporta NVFP4 de forma nativa.
- Opciones de despliegue: vLLM (`--quantization modelopt_fp4`), SGLang, TensorRT-LLM, qwengine; para GGUF, llama.cpp u Ollama con las variantes Q4_K_M, Q6_K y Q8_0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rechazos (harmful_behaviors) | Licencia |
|---|---|---:|---|---:|---|
| Qwen4-35B-A3B-NVFP4-Abliterated | 56,8B totales / ~3B activos | no disponible | NVFP4, GGUF | 2,9% (effort off) | Apache 2.0 |
| Qwen4-35B-A3B-NVFP4 (RadixArk) | 56,8B totales / ~3B activos | no disponible | NVFP4 | 98,1% (effort off) | Apache 2.0 |
| Qwen4-35B-A3B (Qwen) | ~35B totales / ~3B activos | no disponible | BF16 original | no disponible | Apache 2.0 |

## Limitaciones y advertencias

- La ablacion elimina direcciones de rechazo, por lo que el modelo puede generar contenido danino, ilegal o inseguro sin filtros internos; requiere moderacion externa en cualquier despliegue publico.
- La divergencia KL respecto al original no es nula (0,0294 en respuestas inofensivas), lo que implica cierta degradacion en la distribucion de salida incluso en casos benignos.
- En modo `reasoning_effort=low` y `high` persisten algunos rechazos residuales (25,0% y 12,5% respectivamente) y algunas respuestas alcanzan el limite de tokens (2048 y 2560), lo que indica que la ablacion no es completa en cadenas de razonamiento largas.
- No hay informacion sobre sesgos conocidos, composicion del dataset de entrenamiento ni cobertura idiomatica.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo del contenido generado.
- El soporte NVFP4 esta limitado a hardware Blackwell; en GPUs anteriores es necesario recurrir a las variantes GGUF.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Variante GGUF: https://huggingface.co/satellitedown/Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base NVFP4 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper o blog de Heretic: no disponible
- Repositorio de qwengine: no disponible
