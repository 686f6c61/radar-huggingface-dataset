# target4860/VisTrekCoder-9B

## Resumen

VisTrekCoder-9B es un modelo de lenguaje multimodal desarrollado por el usuario target4860, orientado a la generacion y edicion de codigo fuente para artefactos visuales a partir de instrucciones textuales e imagenes de referencia opcionales. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B, con 9.409.813.744 parametros, entrenado sobre el dataset propio VisTrek-180K.

El modelo resuelve un problema concreto: la generacion iterativa de visualizaciones (graficos, SVG, HTML interactivo) donde cada turno debe devolver un archivo de codigo completo que pueda ser revisado en la siguiente interaccion, preservando requisitos anteriores como colores y tooltips. La salida incluye siempre el codigo fuente integro, sin explicaciones ni bloques Markdown, lo que facilita su integracion en pipelines automatizados.

Es relevante por su enfoque en "visual coding", una tarea poco cubierta por modelos generalistas, y por su soporte de edicion multi-turno con imagenes de referencia. El modelo se publica con tags de transformers, safetensors, region us y compatibilidad con endpoints, y comparte familia con las variantes VisTrekCoder-4B y VisTrekCoder-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-9B, tag qwen3_5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en los metadatos; el ejemplo de la model card usa max_model_len=16384 |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precision completa) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

VisTrekCoder-9B parte de Qwen/Qwen3.5-9B y se ha ajustado mediante finetune sobre el dataset VisTrek-180K. La arquitectura corresponde a un transformer multimodal con soporte de entrada image-text-to-text, con tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) que permiten incorporar imagenes de referencia en el prompt del usuario. Los metadatos del Hub indican un total de 9.409.813.744 parametros y un tamano de repositorio de 18,8 GB en safetensors.

La model card detalla el formato de prompting esperado: mensajes con etiquetas de chat tipo `im_start`/`im_end`, un bloque de sistema que define al modelo como agente de codigo de visualizacion, e indicaciones explicitas de fichero de salida. Los ejemplos muestran el uso de etiquetas think vacias en el prompt del asistente, lo que sugiere compatibilidad con el modo de razonamiento del modelo base. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset VisTrek-180K ni si se aplico RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo fuente para artefactos visuales: HTML, SVG y graficos interactivos a partir de instrucciones en texto.
- Edicion multi-turno: cada respuesta devuelve un archivo completo y el turno siguiente puede revisar el resultado previo manteniendo requisitos anteriores.
- Comprension de imagenes como referencia: admite entradas image-text-to-text para ediciones guiadas por imagenes.
- Razonamiento conversacional: pipeline etiquetado como conversational, con soporte de historial de peticiones en el prompt.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no documentadas de forma explicita, aunque el flujo de edicion iterativa es compatible con agentes.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no se documentan vision generalista, audio ni modo de razonamiento extendido mas alla de las etiquetas think del modelo base.

## Casos de uso

- Generacion de graficos interactivos en HTML/SVG: el modelo produce un archivo completo a partir de una descripcion de datos y estilos, util para prototipado rapido de visualizaciones en aplicaciones web.
- Edicion iterativa de visualizaciones: en un pipeline de varios turnos se puede pedir cambiar el orden de las categorias manteniendo colores y tooltips, devolviendo el modelo el codigo actualizado completo.
- Edicion guiada por imagenes de referencia: al adjuntar una imagen con tokens de vision, el modelo puede reproducir o adaptar el diseno mostrado en la imagen a codigo fuente.
- Automatizacion de cuadernos y dashboards: integrable en entornos tipo Jupyter o informes reproducibles donde cada peticion genera un artefacto HTML verificable.
- Pruebas de generacion de codigo visual en CI/CD: al ejecutarse en entorno aislado y comprobar el renderizado tras cada edicion, encaja en pipelines de validacion automatica de visualizaciones.
- Asistentes para analistas de datos: un analista puede describir en lenguaje natural un grafico y refinar el resultado por turnos sin escribir codigo.
- Investigacion sobre visual coding: el modelo y su benchmark asociado (VisTrekBench) sirven como referencia para evaluar tareas de generacion de codigo visual.

## Benchmarks y rendimiento

La model card incluye enlaces a dos tablas de resultados en VisTrekBench (Table 3 para tareas centricas en texto y Table 4 para tareas centricas en vision), pero los valores numericos no aparecen en la informacion textual proporcionada. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 18,8 GB en safetensors; en precision completa se requiere aproximadamente esa cantidad de VRAM mas overhead. Con cuantizacion a 4 bits el requisito bajaría aproximadamente a 5-6 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: el ejemplo oficial usa vLLM con un solo GPU y ajuste de tensor_parallel_size; para precision completa seria necesaria una GPU de 24 GB o superior (por ejemplo A100 40GB, H100 80GB o una RTX 4090 24GB con margen limitado).
- Cabe en consumer GPU: si se cuantiza, si cabe en GPUs de 24 GB o incluso 12-16 GB; en precision completa, no cabe en GPUs de 12 GB.
- Opciones de despliegue: vLLM (usado en el ejemplo oficial con max_model_len=16384), transformers; no se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VisTrekCoder-9B | 9,4 B | no disponible (ejemplo usa 16384) | Visual coding multimodal | no disponible | Hugging Face (target4860) |
| VisTrekCoder-4B | no disponible | no disponible | Visual coding multimodal | no disponible | Hugging Face (target4860) |
| VisTrekCoder-27B | no disponible | no disponible | Visual coding multimodal | no disponible | Hugging Face (target4860) |
| Qwen/Qwen3.5-9B | no disponible | no disponible | Modelo base multimodal general | no disponible | Hugging Face |

La comparativa se limita a la familia VisTrekCoder y al modelo base; no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar antes de desplegar en produccion.
- Idiomas no disponibles: no se documenta que idiomas soporta el modelo, lo que afecta a tareas multilingues.
- Riesgo de alucinacion: como modelo generativo de codigo, puede producir codigo incorrecto o visualizaciones que no cumplan la peticion; la model card recomienda ejecutar los programas generados en un entorno aislado y comprobar el resultado renderizado tras cada edicion.
- Seguridad: el modelo puede generar HTML, SVG o codigo con contenido ejecutable; debe ejecutarse en sandbox.
- Contexto no documentado: aunque el ejemplo usa 16384 tokens, no se especifica la ventana maxima oficial del modelo.
- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Uso de los tokenizadores: el formato de prompt debe respetar exactamente las etiquetas de chat y los tokens de vision indicados; un formato incorrecto puede degradar los resultados.
- Datos de rendimiento: las tablas de benchmarks no estan disponibles en texto, por lo que no se puede cuantificar su rendimiento respecto a otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/target4860/VisTrekCoder-9B
- Dataset VisTrek-180K: https://huggingface.co/datasets/target4860/VisTrek-180K
- Benchmark VisTrekBench-Harbor: https://huggingface.co/datasets/target4860/VisTrekBench-Harbor
- Variante 4B: https://huggingface.co/target4860/VisTrekCoder-4B
- Variante 27B: https://huggingface.co/target4860/VisTrekCoder-27B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
