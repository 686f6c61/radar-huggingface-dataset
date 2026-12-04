# sahenjp/qsa-kit

## Resumen

qsa-kit es un kit de herramientas publicado por el desarrollador independiente sahenjp que permite añadir atención dispersa por bloques (Qwen Sparse Attention, QSA) a modelos existentes en formato GGUF sin reentrenar los pesos originales. El método QSA se describe en el artículo *On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability* (arXiv:2608.30320) y agrupa los tokens previos en bloques de cuatro, puntuándolos con una pequeña red indexadora para leer solo los bloques relevantes dentro de un presupuesto fijo de tokens.

El repositorio no contiene un modelo completo, sino tres componentes: módulos PyTorch para entrenar indexadores sobre un modelo causal de Hugging Face, una herramienta de línea de comandos (`qsa-graft`) que inyecta tensores indexadores FP32 y metadatos en un GGUF existente, y un parche de inferencia para `llama.cpp` que extiende el kernel CUDA de atención dispersa a dimensiones de cabeza 64, 128 y 256 y habilita QSA para las arquitecturas `llama`, `qwen2`, `qwen3` y `qwen35`.

El pack preentrenado incluido en el repositorio corresponde a Ternary-Bonsai-2.5-27B, un modelo derivado de Qwen3.8-27B. Los benchmarks publicados muestran una mejora sustancial de velocidad de decodificación en contexto largo con un consumo de VRAM prácticamente idéntico, lo que convierte a este kit en una pieza relevante para quien despliegue modelos de 27B con ventanas de 128K-256K en GPUs de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención dispersa por bloques (QSA) sobre modelo base Qwen3.8-27B |
| Parametros totales | 27B (modelo base); los indexadores añadidos son un conjunto pequeño de tensores FP32 (archivo de 200 MiB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K (medido en benchmarks); smoke test con `-c 131072` |
| Tipos de cuantizacion | Base en PTQ1_0 (ternario, GGUF); KV cache en Q8_0; indexadores en FP32 |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (base y salida del grafting); safetensors (indexadores) |

## Arquitectura y entrenamiento

La atención ordinaria permite que cada token lea todos los tokens anteriores. QSA agrupa los tokens previos en bloques de cuatro, usa una red indexadora pequeña en cada capa seleccionada para puntuar dichos bloques y lee únicamente los bloques con mayor puntuación hasta un presupuesto fijo de tokens. Los pesos originales del modelo se copian sin modificar; el kit añade pesos indexadores en FP32 y metadatos que indican al runtime parcheado cómo utilizarlos.

El entrenamiento de los indexadores se realiza con los módulos `qsa_kit.indexer`, `qsa_kit.hf_adapter` y `qsa_kit.distill`, que adjuntan los indexadores a un modelo causal de Hugging Face y los entrenan contra los mapas de atención ordinarios del modelo (destilación de atención). La herramienta `qsa-graft` solo usa la biblioteca estándar de Python: copia el GGUF, añade los tensores indexadores y escribe los metadatos `<arch>.attention.*` sin recuantizar los tensores base. El parche de `llama.cpp` extiende el kernel CUDA `qwen35` de `qsa-attn.cu` y permite volver a atención completa con `LLAMA_QSA_DENSE=1`.

## Capacidades

- Generación de texto con contexto largo: ventana efectiva de hasta 256K tokens con atención dispersa.
- Razonamiento y respuesta multi-turno sobre documentos extensos gracias al presupuesto de bloques de QSA.
- Compatibilidad con arquitecturas `llama`, `qwen2`, `qwen3` y `qwen35` mediante el parche de runtime.
- Inferencia en CUDA y CPU (el parche habilita ambas rutas).
- Conmutación entre atención dispersa y atención completa con la variable de entorno `LLAMA_QSA_DENSE=1`.
- Soporte de cuantización ternaria del modelo base (PTQ1_0) y caché KV en Q8_0.
- Idiomas: inglés y japonés.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: con 256K tokens de contexto y atención dispersa, el modelo puede resumir o extraer información de contratos, informes o expedientes completos sin truncar el texto, manteniendo el consumo de VRAM en torno a 16 GiB en una A10G.
- Asistentes de código sobre repositorios extensos: la ventana de 256K permite incluir varios archivos y el historial de cambios en una sola pasada, útil para revisión de código y generación de parches contextualizados.
- Despliegue en GPUs de gama media: la cuantización ternaria PTQ1_0 y la caché KV en Q8_0 reducen la huella de memoria, lo que permite servir un modelo de 27B en tarjetas de 16-24 GiB.
- Servicio de chat con latencia ajustada: la decodificación a 44 tok/s en A10G con QSA frente a 18,64 tok/s con atención completa hace viable la conversación interactiva en contextos de 256K.
- Análisis de logs y trazas de sistemas: la ventana larga permite ingerir series de eventos completas y responder preguntas sobre correlaciones sin preprocesado agresivo.
- Investigación sobre atención dispersa: el kit incluye utilidades de destilación y benchmarks reproducibles, lo que facilita experimentar con QSA sobre otros modelos GGUF compatibles.
- Inferencia en CPU sin GPU: el parche habilita QSA también en CPU, permitiendo desplegar el modelo en servidores sin acelerador, aunque con menor throughput.

## Benchmarks y rendimiento

Datos medidos publicados en `model-packs/ternary-bonsai-2.5-27b/benchmarks/`:

| GPU | Contexto | Ruta de atención | KV cache | VRAM pico | Velocidad de decodificación |
|---|---:|---|---|---:|---:|
| NVIDIA A10G 24 GB | 256K | atención completa | Q8_0 | 16.305 MiB | 18,64 tok/s |
| NVIDIA A10G 24 GB | 256K | QSA | Q8_0 | 16.227 MiB (15,85 GiB) | 44,06 tok/s |
| Tesla T4 16 GB | 128K | atención completa | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GiB para contexto de 256K con KV cache Q8_0 en el modelo Ternary-Bonsai-2.5-27B cuantizado en PTQ1_0.
- GPU recomendadas: NVIDIA A10G 24 GB (medido), Tesla T4 16 GB (medido a 128K), H100 y A100 para mayor throughput y contextos completos.
- Cabe en GPU de consumo: no confirmado en la información disponible; la huella de 16 GiB sugiere que tarjetas de 24 GiB (RTX 3090, RTX 4090) podrían albergarlo, pero no hay medición publicada.
- Opciones de despliegue: `llama.cpp` parcheado (rama `prism` de PrismML-Eng en el commit `910442b0ce1128ef85d7730cbcae835cce60cdd4`), con binarios `llama-cli`, `llama-server` y `llama-perplexity`; compilación con CMake y Ninja, opción `-DGGML_CUDA=ON` para CUDA.
- Latencia y throughput: 44,06 tok/s en A10G con QSA a 256K frente a 18,64 tok/s con atención completa; el resto de configuraciones no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Atención | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| qsa-kit sobre Ternary-Bonsai-2.5-27B | 27B | 256K | Dispersa por bloques (QSA) | Apache 2.0 | Hugging Face y GitHub |
| Qwen3.8-27B (base) | 27B | no disponible | Completa | no disponible | Hugging Face |
| Ternary-Bonsai-2.5-27B (sin QSA) | 27B | 256K (medido) | Completa | no disponible | Hugging Face (prism-ml) |

No se dispone de datos de benchmarks de calidad para establecer una comparación de rendimiento frente a alternativas; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El repositorio no es un modelo autónomo: requiere descargar el GGUF base, aplicar el grafting y compilar un `llama.cpp` parcheado.
- Solo se han publicado indexadores preentrenados para Ternary-Bonsai-2.5-27B; otros modelos requerirían entrenar indexadores propios con las utilidades incluidas.
- Idiomas limitados a inglés y japonés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente al modelo base; QSA no corrige este comportamiento.
- La atención dispersa puede degradar la calidad en tareas que dependan de recuperar tokens distantes de bajo score; se recomienda validar con `LLAMA_QSA_DENSE=1` como referencia.
- El parche está fijado a un commit concreto de la rama `prism`; actualizaciones de `llama.cpp` pueden romper la compatibilidad.
- No hay datos publicados sobre sesgos del modelo base en la información disponible.
- La licencia Apache 2.0 se aplica al kit; conviene verificar la licencia del modelo base y del GGUF de origen antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/sahenjp/qsa-kit
- GitHub: https://github.com/sahenjp/qsa-kit
- Artículo: https://arxiv.org/abs/2608.30320
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo QSA BF16: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-BF16
- Runtime parcheado: https://github.com/PrismML-Eng/llama.cpp
