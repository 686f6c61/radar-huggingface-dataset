# pleasen/Gemma-4-E4B-QAT

## Resumen

Gemma-4-E4B-QAT es una variante optimizada del modelo Gemma 4 E4B, publicada por el usuario pleasen en Hugging Face bajo licencia Apache 2.0. Se trata de una version cuantizada y podada orientada a despliegue en entornos con recursos limitados y en dispositivos moviles, con un total de 7.463.013.674 parametros segun los pesos en safetensors. El repositorio ocupa 7,6 GB y se distribuye principalmente en formato GGUF, lo que facilita su ejecucion en motores de inferencia locales.

La model card indica tres intervenciones concretas sobre el modelo base: eliminacion de los encoders de audio para reducir el peso total, cuantizacion de las capas de vision a Q4_0 y conversion de los embeddings posicionales de FP32 a FP16. Estas modificaciones buscan rebajar el requisito de memoria sin renunciar por completo a las capacidades multimodales de vision, aunque sacrificando la entrada de audio.

El modelo resulta relevante para desarrolladores que necesitan ejecutar un modelo conversacional de ~7,5 mil millones de parametros en hardware de consumo o en el borde, manteniendo compatibilidad con endpoints y un formato de pesos ampliamente soportado por llama.cpp y derivados. La informacion publica disponible es escasa: no se detallan idiomas, pipeline, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (capas de vision); embeddings posicionales en FP16; formatos GGUF adicionales no detallados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 7,6 GB); safetensors referenciados para el conteo de parametros |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna mas alla de su pertenencia a la familia Gemma 4 en la variante E4B. No se especifican el numero de capas, la dimension oculta, el mecanismo de atencion ni si incorpora componentes tipo MoE o hibridos. Tampoco se detallan los datos de entrenamiento, el volumen de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

Las innovaciones documentadas son de caracter de optimizacion para despliegue, no de entrenamiento: se han eliminado los encoders de audio, se han cuantizado las capas de vision a Q4_0 y se han convertido los embeddings posicionales de FP32 a FP16. Esta ultima decision preserva mas precision que la cuantizacion aplicada a las capas de vision, lo que sugiere un compromiso deliberado entre tamano y calidad de representacion posicional. No se indica si el proceso QAT (quantization-aware training) implico reentrenamiento o calibracion post-entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el tag "conversational" del repositorio.
- Procesamiento de vision: las capas de vision se conservan, aunque cuantizadas a Q4_0, por lo que la entrada de imagenes sigue siendo posible con precision reducida.
- Entrada de audio: eliminada explicitamente al retirar los encoders de audio.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas.
- Modo thinking y otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional en el borde: el modelo puede ejecutarse en dispositivos con memoria limitada gracias a la cuantizacion Q4_0 de las capas de vision y a la reduccion del footprint por la eliminacion del audio, lo que permite integrarlo en aplicaciones moviles de chat sin conexion.
- Procesamiento de imagenes en dispositivos moviles: al conservar las capas de vision (aunque en Q4_0), es adecuado para tareas de descripcion de imagenes o extraccion de texto visual en escenarios donde no se dispone de GPU de datacenter.
- Despliegue local con llama.cpp u Ollama: el formato GGUF y el tamano de 7,6 GB permiten cargar el modelo en estaciones de trabajo con GPU de consumo o incluso en CPU con suficiente RAM, facilitando prototipado rapido.
- Clasificacion y resumen de documentos con componente visual: la combinacion de texto e imagen permite tareas de document understanding en entornos con restricciones de memoria, aceptando la perdida de precision de las capas visuales cuantizadas.
- Backend de endpoints compatibles: el tag "endpoints_compatible" sugiere su uso en servicios que exponen una API compatible con el formato de endpoints de Hugging Face, util para integrar el modelo en infraestructuras existentes sin adaptadores adicionales.
- Evaluacion comparativa de cuantizacion: investigadores pueden usar esta variante para medir el impacto de Q4_0 en vision y de FP16 en embeddings posicionales frente al modelo base, en estudios de degradacion por cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos en Q4_0 para vision y un total de 7,46 mil millones de parametros, una cuantizacion de 4 bits del conjunto rondaria los 4-5 GB; el repo GGUF de 7,6 GB sugiere que no todos los tensores estan a 4 bits. Se recomienda al menos 8 GB de VRAM para inferencia comoda en GPU.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100 o H100 para despliegues concurrentes en servidor.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM, dependiendo de la cuantizacion GGUF elegida.
- Opciones de despliegue: llama.cpp, Ollama, y motores compatibles con GGUF; para safetensors, vLLM o TGI si se dispone de los pesos completos y la arquitectura es soportada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-QAT (este) | 7,46 B | no disponible | Apache 2.0 | GGUF | Vision cuantizada Q4_0, sin audio |
| Gemma 4 E4B base | no disponible | no disponible | no disponible | no disponible | Modelo de referencia sin optimizar |
| Alternativas de ~7-8 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- La eliminacion de los encoders de audio impide cualquier tarea de reconocimiento o comprension de audio.
- La cuantizacion Q4_0 de las capas de vision puede degradar la calidad en tareas visuales finas (OCR, deteccion de detalles pequenos) respecto al modelo base.
- No se documentan sesgos conocidos, pero al no detallarse los datos de entrenamiento no es posible evaluar riesgos de sesgo de genero, idioma o dominio.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan metricas de fidelidad.
- No se especifican los idiomas soportados, por lo que el rendimiento en castellano u otros idiomas distintos del ingles no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no detalla si el modelo base Gemma impone restricciones adicionales que pudieran prevalecer.
- El repositorio tiene muy poca traccion (434 descargas, 1 like) y no se aportan resultados de evaluacion, por lo que su calidad en produccion no esta validada por la comunidad.
- No se indica la longitud de contexto, lo que impide planificar cargas de trabajo con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/pleasen/Gemma-4-E4B-QAT
