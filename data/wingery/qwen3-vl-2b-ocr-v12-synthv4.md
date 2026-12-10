# Wingery/qwen3-vl-2b-ocr-v12-synthv4

## Resumen

Wingery/qwen3-vl-2b-ocr-v12-synthv4 es un adaptador LoRA (PEFT) publicado por el usuario Wingery sobre el modelo base unsloth/Qwen3-VL-2B-Instruct. Se trata, por tanto, de un fine-tuning ligero (SFT) del modelo multimodal Qwen3-VL de 2.000 millones de parametros, orientado segun el nombre del repositorio a tareas de OCR (reconocimiento optico de caracteres) con datos sinteticos en su version 4 ("synthv4"). El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no el modelo completo, y requiere cargar el modelo base para su uso.

El modelo hereda del Qwen3-VL-2B-Instruct la capacidad de procesar texto e imagenes, lo que lo hace potencialmente util para extraccion de texto en documentos, digitalizacion de facturas o lectura de formularios en entornos con recursos limitados. Su tamano reducido (2B) permite desplegarlo en GPU de consumo, lo que resulta relevante para proyectos de OCR que necesitan ejecucion local o en el borde.

La model card publicada por el autor es una plantilla sin completar: no incluye informacion sobre datos de entrenamiento, hiperparametros, licencia, idiomas ni evaluacion. Cualquier dato no confirmado se marca como "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda de Qwen3-VL-2B-Instruct) + adaptador LoRA |
| Parametros totales | 2.000 millones (modelo base); el adaptador LoRA ocupa 0,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base unsloth/Qwen3-VL-2B-Instruct |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA entrenado mediante SFT (supervised fine-tuning) sobre el modelo base unsloth/Qwen3-VL-2B-Instruct, segun los tags del repositorio (lora, sft, transformers, trl, unsloth). El modelo base es un transformer multimodal de la familia Qwen3-VL con 2.000 millones de parametros, capaz de procesar entradas de texto e imagen. El adaptador modifica un subconjunto de pesos del modelo base sin alterar su arquitectura.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset sintetico ("synthv4" sugiere una cuarta iteracion de datos generados sinteticamente para OCR), los hiperparametros (rango LoRA, alpha, learning rate, epocas) ni el regimen de precision. Tampoco se documenta si hubo etapas de RLHF o DPO posteriores al SFT. La version de PEFT utilizada es 0.22.0.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-VL-2B-Instruct.
- Procesamiento de imagenes y extraccion de texto (OCR), objetivo declarado del fine-tuning segun el nombre del repositorio.
- Comprension de documentos con contenido textual embebido en imagenes (potencial, no verificado por el autor).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Razonamiento multi-paso y uso como agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio adicionales: no disponible.

## Casos de uso

- Digitalizacion de facturas y recibos: el adaptador puede extraer campos de texto de imagenes de documentos; su tamano de 2B permite ejecutarlo en local sin depender de APIs externas.
- Lectura de formularios escaneados: extraccion de texto estructurado en entornos de oficina con GPU de gama media, gracias a la herencia multimodal del modelo base.
- Procesamiento por lotes de documentos en servidores modestos: al ser un adaptador LoRA sobre un modelo de 2B, el coste de inferencia es bajo y permite procesar volumenes altos en una sola GPU.
- Prototipado rapido de pipelines OCR: util para validar la viabilidad de un caso de uso antes de invertir en modelos mayores, dado el bajo coste de despliegue.
- Extraccion de texto en aplicaciones de escritorio o edge: el modelo base de 2B cabe en GPU de consumo, lo que facilita integraciones locales.
- Investigacion sobre fine-tuning multimodal: sirve como ejemplo de adaptador LoRA para OCR con datos sinteticos, replicable en otros dominios.
- Preprocesado de datos para RAG sobre documentos escaneados: el texto extraido puede alimentar un indice vectorial, con la ventaja de ejecucion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B en precision bf16 requiere aproximadamente 4-5 GB de VRAM; en cuantizacion de 8 bits, unos 2-3 GB; en 4 bits, alrededor de 1,5-2 GB. El adaptador LoRA anade un consumo marginal (0,1 GB en disco).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues de mayor throughput. Cualquier GPU con 6 GB o mas deberia poder ejecutar el modelo en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en bf16, y en tarjetas de 4 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el modelo base), vLLM (soporte de adaptadores LoRA), llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF, y TGI con soporte de adaptadores.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wingery/qwen3-vl-2b-ocr-v12-synthv4 | 2B (base) + LoRA | no disponible | no disponible | Hugging Face (adaptador) |
| Qwen3-VL-2B-Instruct (modelo base) | 2B | no disponible | no disponible | Hugging Face |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible | no disponible | Hugging Face |
| PaddleOCR-VL | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- La model card es una plantilla sin completar: no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en extraccion de texto donde puede inventar caracteres o campos.
- El adaptador esta entrenado sobre datos sinteticos ("synthv4"), lo que puede provocar un rendimiento inferior en documentos reales con ruido, rotaciones o calidades variables.
- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base y del adaptador antes de usarlo en produccion.
- Idiomas soportados no documentados; el OCR puede degradarse en idiomas distintos de los usados en el entrenamiento.
- Al ser un adaptador PEFT, requiere cargar el modelo base unsloth/Qwen3-VL-2B-Instruct, lo que anade dependencias y pasos de despliegue.
- Sin resultados de benchmarks publicados: no hay evidencia cuantitativa de su calidad en OCR frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wingery/qwen3-vl-2b-ocr-v12-synthv4
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
