# TICO0112/vlm-ocr-r03

## Resumen

vlm-ocr-r03 es un adaptador LoRA (PEFT) publicado por el usuario TICO0112 sobre el modelo base unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit. Se trata, por tanto, de un ajuste fino supervisado (SFT) de un modelo vision-lenguaje de 2 mil millones de parametros orientado, segun el nombre del repositorio, a tareas de reconocimiento optico de caracteres (OCR). El modelo se distribuye unicamente como pesos del adaptador en formato safetensors, no como un modelo completo, por lo que requiere cargar el modelo base para su uso.

El modelo base Qwen2-VL-2B-Instruct, desarrollado por Alibaba Qwen, es un transformer multimodal que procesa imagenes y texto con una ventana de contexto de 32 768 tokens y soporte para resolucion dinamica de imagenes. El adaptador anade un ajuste especifico para OCR sobre esa arquitectura, aunque la model card del autor no documenta el conjunto de datos, los hiperparametros ni los resultados de evaluacion.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y con una model card que es esencialmente la plantilla por defecto de Hugging Face sin rellenar. Cualquier evaluacion de su calidad en produccion requeriria una validacion empirica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen2-VL-2B-Instruct |
| Parametros totales | no disponible (adaptador; el modelo base tiene 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el adaptador; el modelo base soporta 32 768 tokens |
| Tipos de cuantizacion | no disponible en el adaptador; el modelo base se distribuye en bnb-4bit |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft 0.22.0 |
| Tamano del repositorio | 0.1 GB |
| Modelo base | unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA (Low-Rank Adaptation) implementada a traves de la libreria PEFT, con entrenamiento de tipo SFT (supervised fine-tuning) segun las etiquetas del repositorio. El modelo base es Qwen2-VL-2B-Instruct, un transformer multimodal de 2 mil millones de parametros que combina un codificador visual con un decodificador de lenguaje, capaz de procesar imagenes de resolucion variable y texto en una unica secuencia. La version del modelo base utilizada esta pre-cuantizada en 4 bits mediante bitsandbytes y empaquetada por Unsloth, lo que sugiere que el ajuste se realizo con esa misma configuracion de cuantizacion.

No se dispone de informacion sobre el conjunto de datos de entrenamiento, el numero de tokens, la composicion del dataset, la existencia de RLHF o DPO, ni los hiperparametros utilizados. La model card no documenta ninguno de estos aspectos y se limita a la plantilla por defecto con marcadores "[More Information Needed]". Tampoco se especifica si el adaptador entrena solo las capas de lenguaje, solo las proyecciones del codificador visual o ambas.

## Capacidades

- Generacion de texto condicionada por imagen, heredada del modelo base Qwen2-VL-2B-Instruct.
- Reconocimiento optico de caracteres (OCR): el nombre del repositorio sugiere un ajuste especifico para extraccion de texto a partir de imagenes, aunque no se documenta el alcance ni la calidad.
- Procesamiento de imagenes de resolucion dinamica, segun las capacidades del modelo base.
- Conversacion multi-turno con entrada multimodal, segun el modelo base.
- Soporte de tool calling y function calling: no documentado en el adaptador; el modelo base Qwen2-VL lo soporta parcialmente.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas.
- Modo thinking, vision o audio: no documentado en el adaptador.

## Casos de uso

- Digitalizacion de documentos escaneados: el adaptador podria emplearse para extraer texto de facturas, formularios o documentos historicos, aprovechando el ajuste especifico para OCR sobre un modelo vision-lenguaje de 2B que cabe en GPU de consumo.
- Procesamiento por lotes de imagenes en pipelines ETL: al ser un modelo de 2B parametros en 4 bits, permite desplegarse en una sola GPU consumer para procesar volumenes moderados de imagenes sin depender de APIs externas.
- Extraccion de texto en entornos con requisitos de privacidad: al ejecutarse localmente, evita enviar documentos sensibles a servicios en la nube, siempre que se valide la calidad del adaptador.
- Prototipado rapido de aplicaciones OCR: sirve como punto de partida para experimentar con ajuste fino de OCR sobre Qwen2-VL antes de invertir en datasets y entrenamientos mayores.
- Investigacion sobre adaptadores LoRA multimodales: util como artefacto de referencia para estudiar como se comporta un adaptador SFT de bajo rango sobre un modelo vision-lenguaje cuantizado.
- Preprocesamiento de imagenes para sistemas RAG: podria convertir imagenes en texto indexable para bases de datos vectoriales, aunque la fiabilidad del adaptador no esta validada.
- Educacion y demostraciones: permite mostrar en un portatil con GPU el funcionamiento de un pipeline OCR basado en VLM sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion con datos, y no se dispone de metricas de OCR (CER, WER), MMLU, HumanEval ni ninguna otra.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 1,5-2 GB de pesos; con el adaptador y overhead de activaciones y cache KV, se estima un consumo de 4-6 GB de VRAM para contextos moderados, aunque esta cifra no esta confirmada por el autor.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 6-8 GB de VRAM, dado el tamano del modelo base.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM (previa fusion del adaptador con el modelo base), llama.cpp u Ollama (requiere conversion a GGUF y fusion previa), TGI con soporte de adaptadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TICO0112/vlm-ocr-r03 | 2B (base) + LoRA | no disponible (base: 32k) | no disponible | Hugging Face, 0 descargas | Adaptador OCR sin documentar |
| Qwen2-VL-2B-Instruct | 2B | 32 768 tokens | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado | Modelo base multimodal oficial |
| Qwen2.5-VL-3B-Instruct | 3B | 32 768 tokens | Apache 2.0 | Hugging Face | Sucesor con mejoras en OCR y video |
| Florence-2-base | 0,23B | 1 024 tokens | MIT | Hugging Face | Modelo especializado en vision, buen OCR |
| Donut (base) | 0,2B | 2 048 tokens | MIT | Hugging Face | Especifico para comprension de documentos |

La comparativa es orientativa: el adaptador no publica metricas, por lo que no puede establecerse una comparacion de rendimiento real con las alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgos ni limitaciones; se desconoce el comportamiento del adaptador fuera del dominio de entrenamiento.
- Riesgo de alucinacion: al ser un modelo de 2B parametros ajustado con SFT sin evaluacion publicada, la probabilidad de generar texto inexistente en la imagen es alta y no esta cuantificada.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor; ademas, la licencia del modelo base (Apache 2.0 en Qwen2-VL) no cubre automaticamente el adaptador.
- Idiomas no especificados: se desconoce si el ajuste OCR cubre castellano, ingles u otros idiomas.
- Sin datos de entrenamiento ni evaluacion: imposible estimar la calidad del OCR (CER, WER) o su robustez ante imagenes ruidosas, rotadas o de baja resolucion.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validacion externa.
- El adaptador requiere cargar el modelo base pre-cuantizado de Unsloth, lo que anade dependencia de esa version concreta y de bitsandbytes.
- Fecha de creacion futura (2026-12-11) en los metadatos: posible inconsistencia que conviene verificar antes de confiar en el artefacto.
- Para produccion se recomienda validar empiricamente contra un conjunto propio de imagenes antes de cualquier despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TICO0112/vlm-ocr-r03
- Modelo base: https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit
- Modelo original Qwen2-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Repositorio Qwen2-VL en GitHub: https://github.com/QwenLM/Qwen2-VL
- Paper Qwen2-VL: https://arxiv.org/abs/2409.12191
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de Unsloth: https://docs.unsloth.ai
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
