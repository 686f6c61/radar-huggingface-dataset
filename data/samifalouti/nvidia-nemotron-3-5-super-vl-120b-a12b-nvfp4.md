# samifalouti/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4 es la versión cuantizada del modelo visión-lenguaje Nemotron 3.5 Super VL de NVIDIA, publicada por el usuario samifalouti en Hugging Face. Se trata de un modelo multimodal que acepta texto, imágenes y vídeo como entrada y genera texto, orientado a razonamiento, generación de código, uso de herramientas, comprensión de documentos y comprensión de vídeo. La cuantización NVFP4 reduce los requisitos de memoria respecto al modelo base en BF16, manteniendo un proceso de destilación con conocimiento de la cuantización (quantization-aware distillation).

La arquitectura combina capas Mamba-2, capas de mezcla de expertos (MoE) y capas de atención en un diseño híbrido, junto con un codificador visual C-RADIO y un conector visión-lenguaje. El modelo declara 120B parámetros totales con 12B parámetros activos por token, lo que lo sitúa en la categoría de modelos MoE de gran escala pero con coste de inferencia contenido. Soporta longitudes de contexto de hasta 1M tokens y dispone de decodificación especulativa nativa mediante Multi-Token Prediction (MTP).

Su relevancia actual radica en que permite desplegar un modelo visión-lenguaje de 120B en hardware relativamente asequible para su tamaño (una DGX Spark, una RTX PRO 6000, una H200, dos H100 o una GB200), con licencia OpenMDW-1.1 que autoriza uso comercial. La versión publicada en este repositorio es una cuantización de terceros (no oficial de NVIDIA), con 65.769.840.138 parámetros almacenados en safetensors y un tamaño de repositorio de 75 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + Transformer MoE con codificador visual C-RADIO |
| Parametros totales | 120B (según model card); 65.769.840.138 en safetensors del repo cuantizado |
| Parametros activos | 12B |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | NVFP4 (mixed-precision, modelopt_mixed, 8-bit en tags) |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que intercala capas Mamba-2 (modelos de espacio de estados), capas de mezcla de expertos (MoE) y capas de atención Transformer. Esta combinación busca reducir el coste computacional del procesamiento de secuencias largas (gracias a Mamba-2) manteniendo la capacidad de modelado de la atención, mientras que la MoE permite escalar el número total de parámetros hasta 120B manteniendo solo 12B activos por token. La parte visual la aporta un codificador C-RADIO junto con un conector visión-lenguaje que proyecta las representaciones visuales al espacio del modelo de lenguaje.

El modelo base en BF16 (nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) fue entrenado por NVIDIA; esta versión NVFP4 se obtiene mediante destilación con conocimiento de la cuantización desde el modelo BF16, un proceso que busca preservar la precisión del original tras reducir los pesos a 4 bits. Incorpora Multi-Token Prediction (MTP) que habilita decodificación especulativa nativa, y un modo de razonamiento configurable a través de la plantilla de chat (`enable_thinking=True/False`). La model card menciona un informe técnico de NVIDIA sobre la familia Nemotron 3.5 Super y Lightning, aunque no se detallan en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable (desactivado, medio o activado).
- Comprensión de imágenes y vídeo (pipeline image-text-to-text; entrada de texto, imágenes y vídeo).
- Generación y razonamiento sobre código.
- Uso de herramientas y function calling (soporte de `--enable-auto-tool-choice` y parser `qwen3_coder` en vLLM).
- Comprensión de documentos.
- Capacidades multilingües en inglés, español, francés, alemán, italiano y japonés.
- Decodificación especulativa nativa mediante Multi-Token Prediction (MTP).
- Soporte de contexto largo de hasta 1M tokens, adecuado para agentes y conversaciones multi-turno extensas.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) y, si se le proporcionan capturas o documentos del cliente, interpretarlos gracias a su componente visual.
- Análisis de documentos con imágenes: extracción y razonamiento sobre facturas, informes escaneados o capturas, combinando OCR implícito vía codificador visual con razonamiento textual.
- Comprensión de vídeo: resumen y respuesta a preguntas sobre contenido audiovisual, con configuración de muestreo de fotogramas (por ejemplo, 2 fps y 256 fotogramas) en el despliegue con vLLM.
- Agentes autónomos con tool calling: integración en pipelines de agentes que requieren llamadas a funciones externas, con soporte nativo de parser de herramientas y razonamiento multi-paso.
- Asistencia a la generación de código en producción: el modelo puede integrarse en flujos de revisión o generación de código, con soporte de tool calling y contexto largo para repositorios extensos.
- Despliegue en hardware de gama alta para investigación multimodal: al caber en una DGX Spark, una RTX PRO 6000, una H200, dos H100 o una GB200, permite experimentar con un modelo de 120B en entornos de laboratorio.
- Procesamiento multilingüe de contenido: traducción, resumen y análisis en seis idiomas europeos y asiáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una imagen denominada `accuracy_plot.png`, pero no se proporcionan cifras numéricas de MMLU, HumanEval, GSM8K ni otras métricas en el texto disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 75 GB en safetensors; con cuantización NVFP4 el modelo está pensado para desplegarse en una única GPU de 96 GB o superior, o en configuraciones multi-GPU.
- GPU recomendadas según la model card: 1× DGX Spark (GB10), 1× NVIDIA RTX PRO 6000, 1× H200, 2× H100 o 1× GB200.
- ¿Cabe en GPU de consumo? No se indica compatibilidad con GPUs de consumo tipo RTX 4090; el despliegue recomendado parte de hardware profesional o de centro de datos.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:nightly-cf5cea2da37d3dfed27d2e0aa3041c3e553c2d57`), con soporte de backend Mamba FlashInfer, decodificación especulativa (método dflash) y modelo draft LiLiCorr. La model card menciona también ejemplos con SGLang.
- Latencia y throughput: no disponibles en la información proporcionada; la configuración de referencia para DGX Spark usa `--max-num-seqs 1` y 7 tokens especulativos por draft.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3.5-Super-VL-120B-A12B-NVFP4 (este) | 120B totales / 12B activos | 1M tokens | OpenMDW-1.1 | Hugging Face (cuantización de terceros) |
| Nemotron-3.5-Super-VL-120B-A12B-BF16 (base) | 120B totales / 12B activos | 1M tokens | OpenMDW-1.1 | Hugging Face (oficial NVIDIA) |
| Nemotron-3.5-Super-VL-120B-A12B-NVFP4-LiLiCorr (draft) | no disponible | no disponible | no disponible | Hugging Face (modelo draft para decodificación especulativa) |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Esta publicación es una cuantización de terceros (autor samifalouti), no una release oficial de NVIDIA; conviene validar la calidad frente al modelo BF16 original antes de usarla en producción.
- La cuantización NVFP4 puede introducir degradación de precisión respecto al modelo BF16, especialmente en tareas de razonamiento complejo o matemáticas.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se documentan mitigaciones específicas en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados limitados a en, es, fr, de, it, ja; el rendimiento en idiomas no listados no está garantizado.
- La licencia OpenMDW-1.1 permite uso comercial según la model card, pero debe revisarse el texto completo de la licencia para obligaciones concretas.
- El despliegue requiere hardware de gama alta (H200, GB200, RTX PRO 6000, DGX Spark o 2× H100); no está pensado para GPUs de consumo.
- La configuración de vLLM de referencia está pensada para DGX Spark con una sola secuencia concurrente, lo que limita el throughput en ese escenario.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/samifalouti/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Modelo draft LiLiCorr: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-LiLiCorr
- Página de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Informe técnico Nemotron 3.5 Super y Lightning: https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Super-and-Lightning-Technical-Report.pdf
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Datasets de preentrenamiento Nemotron: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
