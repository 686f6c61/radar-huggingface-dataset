# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F2s_v1_o3-lr5e-6-letter-full_SFT

## Resumen

Este repositorio contiene un ajuste fino por supervisión (SFT) del modelo multimodal Qwen2.5-VL-3B-Instruct, publicado por el usuario rsoohyun213. El modelo base, desarrollado por Alibaba Qwen, es un transformer de 3.000 millones de parámetros con capacidad de entrada imagen-texto y salida de texto, orientado a tareas de visión y lenguaje. El ajuste se ha realizado con TRL sobre el modelo base, según los metadatos del repositorio.

El nombre del checkpoint sugiere un entrenamiento orientado a razonamiento espacial (el run de Weights & Biases se llama "spatial_reasoning@SFT-full"), con hiperparámetros como learning rate 5e-6 y una configuración experimental identificada como "v7_tx_F2s_v1_o3". No obstante, la model card no documenta el dataset, la composición de los datos ni los resultados obtenidos.

Es relevante como ejemplo de adaptación de un VLM pequeño (3B) mediante SFT, pero el repositorio carece de información suficiente para evaluar su calidad: no hay licencia declarada, no se publican benchmarks, no se especifican idiomas y el tamaño del repositorio (75,1 GB) es desproporcionado respecto a un modelo de 3B, lo que sugiere la presencia de múltiples checkpoints o artefactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL), entrada imagen-texto y salida de texto |
| Parametros totales | 3B (según el nombre del modelo base; no verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Metodo de entrenamiento | SFT con TRL 1.3.0 |
| Tamano del repositorio | 75,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-3B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para procesar imágenes y texto de forma conjunta. El ajuste se ha realizado mediante SFT (supervised fine-tuning) usando la librería TRL versión 1.3.0, con Transformers 4.57.6, PyTorch 2.8.0+cu128 y Datasets 4.8.5.

El identificador del checkpoint ("v6+s2_exp+s4_exp2+s5_exp1_only_blocks_ver7_tx_F2s_v1_o3_cfalse_g1_lr5e-6_letter@full_SFT") y el nombre del proyecto en Weights & Biases ("spatial_reasoning@SFT-full") indican que el entrenamiento se centró en razonamiento espacial, probablemente con datos de tipo "letter" (posiblemente tareas de reconocimiento o razonamiento sobre letras). El learning rate empleado fue 5e-6. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. La model card no documenta ninguna innovación técnica específica más allá del propio ajuste SFT.

## Capacidades

- Generación de texto a partir de entradas de imagen y texto (image-text-to-text).
- Procesamiento de imágenes y razonamiento visual, heredado del modelo base Qwen2.5-VL-3B-Instruct.
- Conversación multi-turno en formato chat (etiqueta "conversational").
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidades de razonamiento espacial, presumiblemente reforzadas por el ajuste SFT (según el nombre del run de entrenamiento), aunque no hay evaluación publicada que lo confirme.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Razonamiento espacial sobre imágenes: el modelo puede recibir una imagen y preguntas sobre relaciones espaciales entre objetos, aprovechando el ajuste específico sugerido por el nombre del entrenamiento. Adecuado para prototipos de investigación en percepción visual.
- Descripción y análisis de imágenes en entornos de investigación: al ser un VLM de 3B, cabe en GPUs de consumo y permite experimentar con pipelines de visión-lenguaje sin infraestructura de gran escala.
- Clasificación o extracción de información visual en documentos: el modelo puede procesar imágenes de documentos y responder preguntas sobre su contenido, aunque la falta de benchmarks impide garantizar su fiabilidad en producción.
- Prototipado de asistentes multimodales: integrable mediante transformers pipeline y text-generation-inference para construir demos conversacionales con entrada de imagen.
- Investigación académica en SFT multimodal: el repositorio sirve como referencia de una configuración de entrenamiento concreta (TRL, lr 5e-6) para reproducir o comparar experimentos de ajuste fino.
- Evaluación comparativa de checkpoints: el modelo puede usarse como punto de partida para estudiar el efecto del SFT sobre el razonamiento espacial frente al modelo base Qwen2.5-VL-3B-Instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 3B en precisión bf16, se suele requerir del orden de 6-8 GB de VRAM, pero este dato no está confirmado en la documentación del repositorio.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (3B), sería desplegable en GPUs de consumo como RTX 3090 o RTX 4090, y en GPUs de datacenter como A100 o H100, pero no hay confirmación en la model card.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de 3B del modelo base, aunque no está verificado en la documentación.
- Opciones de despliegue: transformers (confirmado), text-generation-inference (etiqueta presente), endpoints compatibles. No se documentan opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (rsoohyun213/Qwen2.5-VL-3B-Instruct-...SFT) | 3B (base) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face |
| Qwen/Qwen2.5-VL-3B-Instruct (modelo base) | 3B | No disponible en esta ficha | Benchmarks oficiales de Qwen no incluidos aquí | Apache 2.0 (según el modelo base, no confirmado en este repo) | Hugging Face |
| Otros VLM de ~3B (p. ej. variantes de PaliGemma o SmolVLM) | ~2-3B | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento del ajuste ni de alternativas evaluadas en la misma información. El ajuste no documenta mejoras medibles sobre el modelo base.

## Limitaciones y advertencias

- No se ha publicado ningún benchmark que valide el rendimiento del ajuste frente al modelo base; el SFT podría degradar capacidades generales del modelo original.
- La licencia no está especificada ("licence: license"), lo que impide determinar si se permite uso comercial. Es imprescindible consultar la licencia del modelo base Qwen2.5-VL-3B-Instruct antes de cualquier uso en producción.
- No se documentan los idiomas soportados; el ajuste podría haber sesgado el modelo hacia el idioma de los datos de entrenamiento (posiblemente inglés o coreano, dado el nombre del autor).
- El tamaño del repositorio (75,1 GB) es muy superior al esperado para un modelo de 3B en safetensors, lo que sugiere la inclusión de múltiples checkpoints o artefactos de entrenamiento; conviene revisar los archivos antes de descargar.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje, agravado por la ausencia de evaluación.
- El nombre del checkpoint indica una configuración experimental muy específica ("only_blocks", "letter"), lo que sugiere un ajuste restringido a un subconjunto de bloques y a una tarea concreta; su generalización a otras tareas no está garantizada.
- No hay información sobre sesgos conocidos ni sobre el dataset de entrenamiento.
- La model card no incluye instrucciones de uso completas (el ejemplo de pipeline usa model="None").

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F2s_v1_o3-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Run de entrenamiento en Weights & Biases: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/2us66kfo
- Repositorio de TRL: https://github.com/huggingface/trl
