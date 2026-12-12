# Qwester1488228/Huihui-Qwen3.5-2B-abliterated

## Resumen

Huihui-Qwen3.5-2B-abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen3.5-2B de Alibaba Qwen, publicada por el usuario Qwester1488228 en Hugging Face. La model card remite al trabajo original de huihui-ai, que aplicó una tecnica de abliteracion para eliminar las respuestas de rechazo del modelo base sin recurrir a TransformerLens. El modelo conserva la arquitectura y los pesos del Qwen3.5-2B original, con 2.274.069.824 parametros segun los safetensors del repositorio.

El pipeline declarado es image-text-to-text, lo que indica que el modelo base Qwen3.5-2B es multimodal (acepta imagen y texto como entrada). La abliteracion actua sobre las capas del transformer para reducir la direccion de activacion asociada a los rechazos, de modo que el modelo responde a practicamente cualquier peticion sin filtros de seguridad aprendidos.

Es relevante ahora como ejemplo de la practica de abliteracion aplicada a modelos pequenos y multimodales: permite estudiar el comportamiento del modelo sin alineamiento, pero conlleva riesgos importantes de contenido sensible. La licencia es Apache 2.0, heredada del modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 11 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-2B |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion (existe version Ollama `qwen3.5-abliterated:2b`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es una finetune del Qwen/Qwen3.5-2B, un transformer multimodal de 2.274 millones de parametros que procesa entradas de imagen y texto (pipeline image-text-to-text). La modificacion respecto al base no es un reentrenamiento con datos nuevos, sino una abliteracion: una intervencion sobre los pesos o activaciones que elimina la direccion responsable de las respuestas de rechazo. La model card describe el proceso como una implementacion "cruda" y de prueba de concepto, basada en el repositorio remove-refusals-with-transformers de Sumandora, que no utiliza TransformerLens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base. Tampoco se detalla la innovacion tecnica concreta de la abliteracion aplicada en este caso (que capas se modificaron, que metodo de proyeccion se uso). La model card solo indica que reduce significativamente el filtrado de seguridad.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base.
- Procesamiento de imagenes junto con texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y conversacion multimodal.
- Razonamiento y respuesta a instrucciones sin los rechazos tipicos del modelo alineado.
- Respuesta a practicamente cualquier peticion, incluidas las que el modelo base rechazaria.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como se comporta un LLM sin filtros de rechazo, comparando sus respuestas con las del Qwen3.5-2B original en tareas controladas de red teaming.
- Analisis de sesgos y contenido sensible: util para auditar que tipo de contenido genera un modelo abliterated y documentar los riesgos antes de desplegar sistemas similares.
- Prototipado de asistentes multimodales sin restricciones: en entornos de laboratorio, para explorar respuestas a imagenes y texto en escenarios donde el modelo alineado se niega a responder.
- Generacion de descripciones de imagenes en pipelines internos: aprovecha la entrada image-text-to-text para tareas de etiquetado o analisis visual en entornos controlados.
- Experimentacion con tecnicas de abliteracion: sirve como referencia para reproducir el metodo remove-refusals-with-transformers sobre modelos pequenos y comparar resultados.
- Pruebas de robustez de filtros propios: usar el modelo como generador adversarial para validar los clasificadores de seguridad de un sistema de produccion antes de desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 4,5 GB solo para pesos, mas memoria para el procesador de vision y el KV cache; en la practica se recomienda al menos 8-10 GB.
- Cuantizacion a 8 bits: en torno a 2,3-2,5 GB de pesos; a 4 bits: aproximadamente 1,2-1,5 GB, lo que permite ejecucion en GPU consumer.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores para inferencia comoda; A100/H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, especialmente con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (libreria declarada), Ollama (version `huihui_ai/qwen3.5-abliterated:2b`, requiere ollama v0.17.5 o superior). vLLM, llama.cpp o TGI no se mencionan en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-2B-abliterated | 2.274 M | no disponible | Si (image-text-to-text) | Apache 2.0 | Sin filtros de rechazo; 0 descargas |
| Qwen/Qwen3.5-2B (base) | 2.274 M | no disponible | Si | Apache 2.0 | Modelo original alineado, con rechazos |
| Otras variantes abliterated de huihui-ai | no disponible | no disponible | no disponible | Apache 2.0 | Familia de modelos sin rechazos de distintos tamanos |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El filtrado de seguridad esta significativamente reducido: puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para todas las audiencias: las salidas pueden ser inapropiadas para entornos publicos, menores o aplicaciones que exijan alta seguridad.
- Responsabilidad legal y etica del usuario: el contenido generado puede conllevar riesgos legales; el usuario es el unico responsable de su uso.
- Uso recomendado solo para investigacion, pruebas o entornos controlados; se desaconseja su uso directo en produccion o en aplicaciones comerciales de cara al publico.
- Se recomienda monitorizar las salidas en tiempo real y hacer revision manual para evitar la difusion de contenido inapropiado.
- Sin garantias de seguridad por defecto: el autor original (huihui.ai) declina responsabilidad por las consecuencias de su uso.
- La model card no documenta sesgos especificos, idiomas soportados ni limites de contexto, por lo que no se pueden evaluar esos aspectos.
- La abliteracion puede degradar capacidades del modelo base (coherencia, razonamiento) al alterar sus activaciones; no se aportan datos que lo cuantifiquen.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qwester1488228/Huihui-Qwen3.5-2B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Repositorio de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Version Ollama: https://ollama.com/huihui_ai/qwen3.5-abliterated:2b
- Release de Ollama v0.17.5: https://github.com/ollama/ollama/releases/tag/v0.17.5
- Ko-fi de huihui-ai: https://ko-fi.com/huihuiai
