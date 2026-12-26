# Xylolabs/LingSante-3.1-flash-NVFP4

## Resumen

LingSante-3.1-flash-NVFP4 es una cuantización NVFP4 (formato FP4 E2M1 con grupo de 16, empaquetado mediante `compressed-tensors`) del modelo base inclusionAI/LingSante-3.1-flash, publicada por Xylolabs el 12 de diciembre de 2026. El modelo original es un transformer híbrido de tipo MoE de la familia "bailing", y esta versión mantiene la arquitectura intacta: solo cuantiza las proyecciones de los expertos enrutados (capas 4 a 71 y la capa MTP 72) en W4A16 y W4A4, mientras que las capas densas 0 a 3, la atención, los expertos compartidos, los routers, las normalizaciones, los embeddings y el `lm_head` permanecen en BF16.

La relevancia de esta publicación radica en que demuestra una cuantización a 4 bits con precisión casi idéntica al checkpoint FP8 original: según la model card, la variante W4A16 alcanza un KL medio de 0,026936 y un 95,02% de top-1 frente al FP8 de referencia, lo que la sitúa como una opción viable para servir el modelo en GPUs NVIDIA Hopper con vLLM. El repositorio ocupa 345,6 GB y la licencia es MIT.

No es un modelo para consumo local: su tamaño lo orienta a despliegues en H100/H200 o clústeres multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (tag `bailing_hybrid`, `moe`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (`nvfp4-pack-quantized`, FP4 E2M1, grupo 16) en expertos enrutados; BF16 en el resto de módulos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`compressed-tensors`), con shards y expertos en streaming; GGUF en repositorio aparte |

Datos adicionales del repositorio: 410 descargas, 2 likes, tamaño 345,6 GB, pipeline `text-generation`, librería `transformers` con código personalizado (`custom_code`), relación con el modelo base marcada como `quantized` respecto a la revisión `7a6274439e29`.

## Arquitectura y entrenamiento

LingSante-3.1-flash-NVFP4 no introduce cambios arquitectónicos respecto a inclusionAI/LingSante-3.1-flash: es un transformer híbrido con capas MoE cuyos expertos enrutados se distribuyen en las capas 4 a 71, más una capa MTP (multi-token prediction) en la capa 72. Las capas 0 a 3 son densas. Esta versión solo modifica la precisión de los pesos y activaciones de los expertos enrutados, que pasan a NVFP4 con cuantización de grupo de 16; el resto de componentes (atención, expertos compartidos y routers) queda en BF16, lo que reduce la degradación típica de cuantizar routers y capas críticas.

La cuantización se ha realizado con OBS/GPTQ sobre el checkpoint FP8 original descomprimido a BF16, tal como indica la model card. No se proporcionan datos de entrenamiento del modelo original (tokens, composición del dataset, RLHF/DPO) en la información disponible. Como innovación técnica destacable, la metodología OBS/GPTQ aplicada a NVFP4 supera a la cuantización RTN (round-to-nearest) de igual tamaño: el KL medio pasa de 0,031315 a 0,026936 en W4A16, y de 0,053971 a 0,049677 en W4A4. Hay una nota operativa relevante: en las últimas capas, el kernel por defecto de vLLM limita las activaciones de los expertos a 7, cuando el límite propio del modelo es 10; se recomienda usar `--moe-backend marlin` en H100/H200.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modelo MoE con expertos enrutados y capa MTP para predicción multi-token.
- Capacidades de razonamiento, código y matemáticas: no documentadas en la información disponible.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: los idiomas no están especificados en el repositorio.
- Capacidades especiales (modo de razonamiento, visión, audio): no documentadas.

## Casos de uso

- Inferencia de alta concurrencia en GPU Hopper: la cuantización NVFP4 reduce el ancho de banda de pesos a 4 bits por elemento en los expertos, lo que permite servir el modelo con vLLM en H100/H200 con la backend `marlin` y obtener throughput superior al BF16/FP8 de igual huella.
- Despliegue de un MoE de gran tamaño en un solo nodo de H200: los shards suman 345,53 GB y la model card confirma que se pueden hacer streaming de shards de expertos desde RAM del host, lo que facilita configuraciones limitadas de VRAM.
- Componente base para fine-tuning o adaptadores sobre la versión FP8/BF16: al estar liberada con licencia MIT y con la relación `base_model:quantized` explícita, puede usarse como referencia de precisión para estudiar el impacto de NVFP4 en tareas downstream.
- Evaluación de cuantización como caso de estudio: los ficheros `BENCHMARKS.md`, `accuracy-by-size.csv` y `MANIFEST` permiten reproducir la comparativa OBS/GPTQ frente a RTN en WikiText-2, chat y textos fuera de dominio.
- Integración en pipelines de razonamiento o agentes: aunque el soporte de tool calling no está documentado en la información disponible, el formato `transformers` con `custom_code` permite cargarlo con la librería estándar para pruebas de generación multi-turno.
- Alternativa en formato GGUF para entornos no Hopper: el repositorio enlazado `Xylolabs/LingSante-3.1-flash-GGUF` permite ejecutar el modelo en herramientas de inferencia basadas en GGUF cuando no se dispone de GPUs con soporte NVFP4.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en NVIDIA H200 (PyTorch, `transformers`, shards de expertos en streaming desde RAM, W4A4 emulado por software sobre SM90) frente al checkpoint FP8 original descomprimido a BF16:

| Build | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 345,53 GB | 0,039235 | 95,02% | 0,017114 | 95,78% | 0,024458 | 94,26% | 0,026936 | 40/40 (33/33 + 7/7) |
| Xylolabs NVFP4 (W4A4) | 345,53 GB | 0,075445 | 92,91% | 0,028101 | 94,25% | 0,045484 | 91,88% | 0,049677 | 39/40 (33/33 + 6/7) |
| RTN NVFP4 mismo tamaño (W4A16) | 345,53 GB | 0,042818 | 94,69% | 0,021231 | 95,15% | 0,029897 | 93,49% | 0,031315 | - |
| RTN NVFP4 mismo tamaño (W4A4) | 345,53 GB | 0,078658 | 92,51% | 0,032126 | 94,05% | 0,051130 | 91,66% | 0,053971 | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repositorio pesa 345,6 GB, lo que descarta su carga completa en VRAM de GPUs de consumo (RTX 4090 con 24 GB, por ejemplo).
- GPU recomendadas: NVIDIA H100 y H200, según la propia model card y las notas de vLLM. Para W4A4 real (no emulado) se necesita soporte NVFP4 de hardware, disponible en Blackwell y en Hopper solo vía emulación.
- No cabe en consumer GPU. Como referencia, un solo H200 (141 GB HBM) requiere streaming de shards de expertos desde RAM del host, tal como se describe en la model card.
- Opciones de despliegue: vLLM (`vllm-project/vllm`) con `--moe-backend marlin` en H100/H200; `transformers` con `trust_remote_code`; la variante GGUF para entornos con llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño repo | Contexto | Licencia | Formato |
|---|---|---:|---|---|---|
| Xylolabs/LingSante-3.1-flash-NVFP4 (este) | MoE híbrido `bailing`, NVFP4 + BF16 | 345,6 GB | no disponible | MIT | safetensors (compressed-tensors) |
| inclusionAI/LingSante-3.1-flash (base) | MoE híbrido `bailing`, FP8/BF16 | no disponible | no disponible | MIT | safetensors |
| Xylolabs/LingSante-3.1-flash-GGUF | MoE híbrido `bailing`, GGUF | no disponible | no disponible | MIT | GGUF |
| RTN NVFP4 mismo tamaño (referencia interna de la model card) | MoE híbrido `bailing`, NVFP4 RTN | 345,53 GB | no disponible | - | safetensors |

## Limitaciones y advertencias

- El KL medio de W4A4 (0,049677) es aproximadamente el doble que el de W4A16 (0,026936), y el top-1 cae del 95,02% al 92,91% en WikiText-2; para producción sensible a fidelidad conviene preferir W4A16.
- En H100/H200 es obligatorio lanzar vLLM con `--moe-backend marlin`; el kernel por defecto recorta las activaciones de los expertos a 7 frente al límite de 10 del modelo en las últimas capas, lo que degrada la salida.
- Solo se han cuantizado los expertos enrutados; las capas 0 a 3, atención, expertos compartidos, routers, normas, embeddings y `lm_head` siguen en BF16, por lo que el ahorro de memoria y ancho de banda está limitado a esas capas.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no declarados en el repositorio, lo que impide garantizar cobertura multilingüe.
- Requiere soporte de `compressed-tensors` y de código personalizado (`trust_remote_code`), lo que añade dependencia de versiones concretas de `transformers` y vLLM.
- La licencia MIT permite uso comercial con las obligaciones habituales (incluir aviso de copyright y licencia); el repositorio incluye ficheros `LICENSE` y `NOTICE` que deben conservarse.
- Los pesos proceden de la revisión `7a6274439e29` del modelo base; la reproducibilidad de los resultados queda ligada a esa revisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LingSante-3.1-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Revisión concreta del base: https://huggingface.co/inclusionAI/LingSante-3.1-flash/tree/7a6274439e29a425e62f0189dee2b4068ced0301
- Variante GGUF: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/lingsante-3.1-flash-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de referencia en el repo: `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `LICENSE`, `NOTICE` (relativos a la raíz del repositorio en Hugging Face).
