# pleasen/Gemma-4-E4B-IT-QAT

## Resumen

Gemma-4-E4B-IT-QAT es una distribucion optimizada del modelo Gemma 4 E4B en su variante instruction-tuned, publicada por el usuario pleasen en Hugging Face bajo licencia Apache 2.0. El modelo parte de la familia Gemma de Google y ha sido sometido a un proceso de cuantizacion consciente del entrenamiento (QAT, quantization-aware training) orientado a despliegues con recursos limitados y en dispositivos moviles.

Las optimizaciones aplicadas son concretas y agresivas: se han eliminado los codificadores de audio para reducir la huella total del modelo, las capas de vision se han cuantizado a Q4_0 y los embeddings posicionales se han convertido de FP32 a FP16, manteniendo mayor precision que las capas de vision cuantizadas. El resultado es un repositorio de 7,6 GB con 7.463.013.674 parametros reales en safetensors, distribuido tambien en formato GGUF.

La relevancia actual del modelo radica en su orientacion a inferencia en el borde: al eliminar audio y cuantizar vision, el consumo de memoria cae de forma significativa, lo que habilita su ejecucion en hardware consumer y en entornos moviles donde un modelo multimodal completo no cabria. No obstante, la informacion publicada por el autor es muy escasa: no se detallan datos de entrenamiento, benchmarks ni composicion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), con codificadores de audio eliminados y capas de vision cuantizadas |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT; vision en Q4_0; embeddings posicionales en FP16; distribucion en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 7,6 GB); safetensors referenciados para el conteo de parametros |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de las modificaciones aplicadas. Se trata de un transformer multimodal de la familia Gemma 4 en variante instruction-tuned, sobre el que se han realizado tres intervenciones: eliminacion de los codificadores de audio, cuantizacion de las capas de vision a Q4_0 y conversion de los embeddings posicionales de FP32 a FP16. Esta ultima decision busca preservar mas precision que las capas de vision cuantizadas, que son las que mas almacenamiento consumen.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El proceso QAT implica que la cuantizacion se integro durante el entrenamiento o el ajuste, lo que suele preservar mejor la calidad que una cuantizacion post-entrenamiento pura, pero no se aportan metricas que lo confirmen.

## Capacidades

- Generacion de texto conversacional en modo instruction-tuned.
- Procesamiento de vision: las capas de vision se conservan, aunque cuantizadas a Q4_0, por lo que la entrada de imagen sigue siendo posible con precision reducida.
- Capacidades de razonamiento y codigo heredadas del modelo base Gemma 4, sin datos especificos publicados.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Capacidades de audio: eliminadas en esta distribucion.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue en dispositivos moviles: la eliminacion de codificadores de audio y la cuantizacion de vision reducen la huella de memoria, lo que permite ejecutar el modelo en telefonos y tablets con aceleracion NPU o GPU integrada.
- Asistentes conversacionales en el borde: al ser instruction-tuned y con licencia Apache 2.0, puede integrarse en aplicaciones de chat sin conexion que requieran privacidad de datos.
- Clasificacion y descripcion de imagenes en entornos con recursos limitados: las capas de vision en Q4_0 permiten tareas de vision basica con menor consumo de almacenamiento.
- Prototipado rapido con llama.cpp u Ollama: el formato GGUF facilita la carga directa en frameworks de inferencia local sin conversion adicional.
- Investigacion sobre QAT y cuantizacion: sirve como referencia para estudiar el impacto de cuantizar vision a Q4_0 y embeddings posicionales a FP16 en la calidad final.
- Sistemas embebidos y edge computing: el tamano de 7,6 GB y la reduccion de modulos lo hacen candidato para gateways o dispositivos industriales con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 7,46 mil millones de parametros, en FP16 requeriria aproximadamente 15 GB; en cuantizaciones de 4 bits, del orden de 4-5 GB, aunque el repositorio GGUF concreto no detalla sus niveles de cuantizacion.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en RTX 4090 (24 GB) en FP16 y en GPUs consumer de 8-12 GB con cuantizacion.
- Cabe en GPU consumer: previsiblemente si, en modelos con 8 GB o mas segun cuantizacion, aunque no hay confirmacion oficial.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM y TGI no confirmados para esta distribucion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-IT-QAT (este) | 7,46 B | no disponible | Apache 2.0 | GGUF | Audio eliminado, vision Q4_0, posicional FP16 |
| Gemma 4 E4B IT (original) | no disponible | no disponible | no disponible | no disponible | Modelo base sin optimizaciones de borde |
| Alternativas de 7-8 B cuantizadas | ~7-8 B | variable | variable | GGUF | No se dispone de datos comparativos especificos en la informacion proporcionada |

No se dispone de informacion suficiente para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no documenta datos de entrenamiento, benchmarks, idiomas ni contexto, lo que dificulta evaluar su calidad real.
- La cuantizacion de vision a Q4_0 puede degradar tareas que dependan de detalle fino en imagenes (OCR, deteccion de objetos pequenos).
- La eliminacion de los codificadores de audio impide cualquier tarea de reconocimiento o comprension de audio.
- La conversion de embeddings posicionales a FP16, aunque mas precisa que Q4_0, sigue siendo una reduccion respecto a FP32 que podria afectar a contextos largos.
- Riesgo de alucinacion inherente a los modelos generativos, sin datos publicados sobre mitigacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero al ser una redistribucion no oficial conviene verificar la procedencia y los terminos del modelo base Gemma.
- Solo 434 descargas y 1 like en el momento de la consulta: baja validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/pleasen/Gemma-4-E4B-IT-QAT
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
