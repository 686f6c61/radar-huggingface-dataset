# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_v3_o4-lr5e-6-letter-full_SFT

## Resumen

Qwen2.5-VL-3B-Instruct-v7_tx_F1s_v3_o4-lr5e-6-letter-full_SFT es un ajuste fino (SFT) del modelo multimodal Qwen2.5-VL-3B-Instruct, publicado por el usuario rsoohyun213 en Hugging Face. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer multimodal de 3.000 millones de parametros que acepta imagenes y texto como entrada y genera texto, con una ventana de contexto de 32.000 tokens (ampliable a 128.000 en la familia Qwen2.5-VL). El ajuste se ha realizado con TRL 1.3.0 y Transformers 4.57.6 sobre un dataset de SFT cuyo nombre interno sugiere enfasis en razonamiento espacial y tareas de tipo "letter".

La relevancia de esta ficha es limitada: se trata de un checkpoint experimental de un unico autor, sin descargas ni "likes", sin licencia declarada de forma explicita y con una model card generada automaticamente por TRL que no documenta el dataset de entrenamiento, los hiperparametros completos ni los resultados. El nombre del run de Weights & Biases ("spatial_reasoning@SFT-full") apunta a un experimento de razonamiento espacial, pero no hay evaluacion publicada que lo respalde. Se recomienda tratarlo como material de investigacion reproducible, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL): vision encoder + LLM decoder con atencion causal |
| Parametros totales | 3B (heredados del modelo base Qwen2.5-VL-3B-Instruct; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-VL-3B-Instruct (hasta 128K en la familia, no confirmado para este checkpoint) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el modelo base admite cuantizacion estandar: bf16, fp16, int8, int4 via GPTQ/AWQ/GGUF) |
| Idiomas soportados | No disponibles (el modelo base Qwen2.5-VL soporta chino, ingles y otros idiomas, pero este checkpoint no lo declara) |
| Licencia | No disponible (la model card incluye un campo "licence: license" sin especificar; el modelo base Qwen2.5-VL usa Apache 2.0 con condiciones) |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repo | 75,1 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Framework de entrenamiento | TRL 1.3.0, Transformers 4.57.6, PyTorch 2.8.0+cu128, Datasets 4.8.5, Tokenizers 0.22.2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-VL, un transformer multimodal compuesto por un encoder de vision (ViT con atencion windowed y normalizacion RMSNorm) y un decoder de lenguaje con atencion causal, RoPE y SwiGLU. El modelo base fue preentrenado por Alibaba con un corpus multimodal masivo y posteriormente alineado con instrucciones. La ventana de contexto nativa es de 32.768 tokens, y la familia Qwen2.5-VL soporta hasta 128K mediante tecnicas de extension de contexto.

Sobre este checkpoint se ha aplicado un ajuste fino supervisado (SFT) con TRL. El nombre del run en Weights & Biases ("spatial_reasoning@SFT-full") y el identificador del checkpoint ("v7_tx_F1s_v3_o4-lr5e-6-letter-full_SFT") indican un experimento centrado en razonamiento espacial y tareas de tipo "letter", con una tasa de aprendizaje de 5e-6 y un entrenamiento "full" (todos los parametros, no LoRA). No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional respecto al modelo base. El badge de Weights & Biases enlaza a un run alojado en forge.coreweave.com, lo que sugiere un entorno de entrenamiento gestionado.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) y por texto puro.
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y extraccion de informacion de documentos.
- Razonamiento espacial, presumiblemente reforzado por el ajuste SFT (segun el nombre del run).
- Razonamiento multi-paso y cadenas de pensamiento (heredado del modelo base Qwen2.5-VL).
- Generacion de codigo y matematicas (capacidades del modelo base, no verificadas tras el ajuste).
- Soporte de tool calling / function calling (el modelo base Qwen2.5-VL lo soporta; no confirmado para este checkpoint).
- Capacidades multilingues del modelo base (chino, ingles y otros); no declaradas para este checkpoint.
- Formato conversacional con roles (user/assistant) segun el ejemplo de la model card.
- No se declara soporte de audio ni de modo "thinking" explicito.

## Casos de uso

- Investigacion en razonamiento espacial: el checkpoint esta disenado para experimentos de SFT sobre tareas espaciales; util como punto de partida reproducible para comparar tecnicas de ajuste con TRL.
- Extraccion de informacion de documentos escaneados: el modelo base Qwen2.5-VL-3B-Instruct es competente en OCR y comprension de documentos; este ajuste podria usarse para tareas de lectura de cartas o formularios si el dataset "letter" lo respalda.
- Clasificacion y descripcion de imagenes en pipelines de vision: al ser un modelo de 3B, cabe en GPUs de consumo y permite procesar lotes de imagenes en entornos con recursos limitados.
- Prototipado de asistentes multimodales: para demos y pruebas de concepto que requieran entrada de imagen y salida de texto conversacional.
- Evaluacion comparativa de checkpoints SFT: util para estudiar el efecto de hiperparametros (lr 5e-6, "full SFT") frente al modelo base en un benchmark interno.
- Fine-tuning posterior: al estar en formato transformers/safetensors, puede servir como base para nuevos ajustes con LoRA o QLoRA en tareas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de evaluacion (MMLU, HumanEval, GSM8K, MMMU, DocVQA, etc.) ni comparaciones con el modelo base. El unico enlace de seguimiento es el run de Weights & Biases, cuyos resultados no se han proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6-8 GB para los pesos (3B parametros) mas overhead de activaciones y KV cache; en la practica, 8-12 GB para contextos moderados.
- Cuantizacion int8: ~3-4 GB de pesos; int4 (GPTQ/AWQ/GGUF): ~2-2,5 GB.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia comoda; RTX 4070 (12 GB) o RTX 3060 (12 GB) para cuantizacion int8/int4.
- Cabe en GPU de consumo: si, con cuantizacion int4 o int8 en GPUs de 8-12 GB; en bf16 requiere al menos 12-16 GB.
- Opciones de despliegue: transformers (pipeline), vLLM, TGI (el repo incluye el tag text-generation-inference y endpoints_compatible), llama.cpp/Ollama si se convierte a GGUF (no se proporciona GGUF en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia orientativa del modelo base de 3B en una RTX 4090, cabria esperar decenas de tokens por segundo en bf16, pero no hay medicion publicada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen2.5-VL-3B-Instruct SFT) | 3B | 32K (base) | Si (imagen+texto) | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | 3B | 32K (hasta 128K en la familia) | Si | Apache 2.0 (con condiciones) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | 32K (hasta 128K) | Si | Apache 2.0 (con condiciones) | Hugging Face |
| InternVL2.5-4B | ~4B | 32K (segun variante) | Si | MIT (segun variante) | Hugging Face |
| LLaVA-OneVision-7B | 7B | 32K | Si | Apache 2.0 | Hugging Face |

La comparativa se basa en datos publicos de los modelos base y alternativas; no hay benchmarks de este checkpoint que permitan afirmar mejoras o degradaciones frente a ellos. El checkpoint es, en la practica, una variante experimental del Qwen2.5-VL-3B-Instruct con licencia y evaluacion no documentadas, por lo que el modelo base sigue siendo la opcion recomendada para uso general.

## Limitaciones y advertencias

- Licencia no declarada de forma explicita ("licence: license" en la model card): no se puede asumir uso comercial sin consultar al autor y verificar la licencia del modelo base (Apache 2.0 con condiciones para Qwen2.5-VL).
- Sin evaluacion publicada: no hay benchmarks que demuestren que el ajuste SFT mejora al modelo base; el riesgo de regresion en capacidades generales es real.
- Dataset de entrenamiento no documentado: se desconoce la composicion, el tamano y la procedencia de los datos, lo que impide evaluar sesgos y riesgo de contaminacion.
- Riesgo de alucinacion: inherente a los modelos de 3B, especialmente en tareas de razonamiento visual complejo y OCR de documentos densos.
- Contexto: la ventana de 32K del modelo base puede degradarse en contextos muy largos; no hay verificacion para este checkpoint.
- Idiomas: no se declaran; el ajuste SFT podria haber sesgado el modelo hacia el idioma del dataset (probablemente ingles o coreano, dado el nombre del autor), reduciendo el rendimiento multilingue.
- Repo de 75,1 GB: el tamano sugiere la presencia de multiples checkpoints o artefactos de entrenamiento; descargar el repo completo puede ser innecesario y costoso.
- Cero descargas y cero "likes": no hay evidencia de uso comunitario ni de validacion independiente.
- Para produccion se recomienda usar el modelo base Qwen2.5-VL-3B-Instruct o una version con licencia y evaluacion claras, y reservar este checkpoint para experimentacion.

## Enlaces

- Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_v3_o4-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- TRL: https://github.com/huggingface/trl
- Run de Weights & Biases: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/iel5ga86
- Repositorio de Qwen2.5-VL (familia): https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
