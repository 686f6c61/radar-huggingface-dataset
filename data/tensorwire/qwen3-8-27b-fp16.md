# tensorwire/Qwen3.8-27B-fp16

## Resumen

Qwen3.8-27B-fp16 es una conversion a FP16 de los pesos del modelo multimodal Qwen3.8-27B de Qwen (Alibaba Cloud), realizada por el usuario tensorwire y publicada en Hugging Face. El modelo original es un modelo de vision-lenguaje (image-text-to-text) de 27.000 millones de parametros con arquitectura híbrida que combina capas de atencion lineal y capas de atencion completa, segun se deduce de la presencia del archivo `vision.safetensors` y de las cuatro decenas de capas (`L00000.safetensors` a `L00063.safetensors`) que componen el checkpoint.

El valor de esta publicacion es limitado y muy especifico: no es una version oficial, sino un reformateo de los pesos BF16 originales a FP16 con una disposicion de archivos por capa pensada exclusivamente para el motor propietario Tensorwire. Los archivos `.safetensors` pueden abrirse con cualquier lector de safetensors, pero no son cargables como modelo por transformers ni por vLLM.

Es relevante ahora sobre todo como ejemplo de distribucion de pesos para un runtime propio y porque introduce diferencias no triviales respecto al original: se ha eliminado la capa draft (`mtp.*`), se ha perdido rango dinamico al pasar de BF16 a FP16 y faltan los ficheros de preprocesado de imagen y video. Cualquiera que evalue este checkpoint debe ser consciente de que los benchmarks del modelo base no aplican a estos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas de atencion lineal y capa de vision; 64 capas en el checkpoint |
| Parametros totales | 27B segun el nombre del modelo (recuento no verificado en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (992 tensores, 54,71 GB) y FP32 (192 tensores, 0,01 GB); sin cuantizacion por debajo de 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un archivo por capa mas `skeleton.safetensors` y `vision.safetensors`); requiere el motor Tensorwire, no es GGUF |

## Arquitectura y entrenamiento

La model card de esta publicacion no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. Los unicos datos disponibles son estructurales: el checkpoint se divide en 64 archivos de capa (`L00000.safetensors` a `L00063.safetensors`), un `skeleton.safetensors` con los tensores ajenos a capa (embedding y head de salida) y un `vision.safetensors` con la torre de imagen. La mencion a "four small tensors of each linear-attention layer" en FP32 indica la existencia de capas de atencion lineal conviviendo con capas de atencion completa, lo que apunta a una arquitectura hibrida, aunque no se detalla su proporcion ni el mecanismo concreto.

En cuanto a la modificacion introducida por Tensorwire: los valores BF16 del original se truncan a FP16, se omite la capa draft del modelo base (tensores `mtp.*`), aunque `config.json` sigue nombrando ese modulo en `mtp_num_hidden_layers`, y se reorganizan los tensores en un archivo por capa. El `config.json`, la plantilla de chat, el tokenizador y la configuracion de generacion se conservan sin cambios respecto al original, en la revision `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`. No hay informacion sobre tokens de entrenamiento, composicion del dataset ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline `image-text-to-text`).
- Conversacion multi-turno (`conversational` en los tags del modelo).
- Razonamiento y generacion de codigo: capacidad esperable en la familia Qwen, pero no se documenta en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Uso como agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas aparece vacio.
- Modo de vision: si, hay torre de imagen separada en `vision.safetensors`.
- Modo de audio: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal con el motor Tensorwire: el unico caso de uso directamente soportado por este publicacion, ya que el formato de archivos esta disenado para ese engine y no para transformers ni vLLM.
- Evaluacion comparativa FP16 frente a BF16: el checkpoint permite medir experimentalmente la degradacion que introduce el truncado de BF16 a FP16 en un modelo de 27B, util en investigacion sobre formatos de precision.
- Pruebas de integracion de runtimes alternativos: sirve para validar cargadores de safetensors capaces de leer el formato generico, aunque no se cargue el modelo completo.
- Archivado de pesos en precision reducida: FP16 ahorra espacio respecto a BF16 y facilita copias de trabajo en almacenamiento de 55,28 GB, aunque sin beneficio frente al original si el runtime soporta BF16.
- Integracion en pipeline de vision: el modelo admite entrada de imagen y texto, lo que permitiria tareas de description de imagenes o respuesta a preguntas sobre imagenes, siempre que se use un runtime compatible.
- Verificacion de integridad de distribucion: el archivo `MANIFEST.md5` permite comprobar cada fichero con `md5sum -c`, util como ejemplo de checklist de entregas en repositorios de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explicitamente de que las puntuaciones del modelo original corresponden a los pesos originales ejecutados con el software del autor, no a esta conversion.

## Requisitos de hardware

- VRAM estimada para inferencia: 55,28 GB solo para los pesos en FP16, sin contar memoria para KV cache ni imagenes. En la practica se necesita un dispositivo con mas de 56 GB de memoria disponible.
- GPU recomendadas: una GPU de 80 GB (A100, H100) puede albergar los pesos con margen para las activaciones y el KV cache; no cabe en ninguna GPU de 48 GB sin estrategias de descarga a CPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 32 GB. Cualquier despliegue en entorno domestico exigiria descarga de capas a CPU o al almacenamiento, con caida de throughput.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No es compatible con vLLM, llama.cpp, Ollama ni TGI. La model card indica explicitamente que no es un GGUF y que transformers y vLLM no pueden cargar esta disposicion como modelo.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Runtime | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B (original) | 27B (nombre) | no disponible | BF16 safetensors | transformers, vLLM | Apache-2.0 |
| tensorwire/Qwen3.8-27B-fp16 | 27B (nombre) | no disponible | FP16 safetensors por capas | solo Tensorwire | Apache-2.0 |
| Otros modelos de 27B | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente al modelo base, esta version pierde rango dinamico (BF16 a FP16), omite la capa draft del modulo `mtp`, no incluye los ficheros de preprocesado de imagen y video y no es compatible con los runtimes estandar. En cambio, cambia el layout de archivos y conserva la licencia Apache-2.0. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un runtime propietario: los pesos solo son funcionales en el motor Tensorwire. No cargan en transformers ni vLLM como modelo completo.
- Perdida de rango numerico: FP16 tiene menos rango que BF16; los valores muy pequenos pierden bits en el truncado y las respuestas pueden diferir de las del original.
- Capa draft eliminada: los tensores `mtp.*` no estan presentes, aunque `config.json` sigue referenciandolos en `mtp_num_hidden_layers`, lo que puede provocar comportamiento inesperado en herramientas que lean esa configuracion.
- Faltan `preprocessor_config.json` y `video_preprocessor_config.json` del autor original; el motor Tensorwire dice incluir la misma configuracion de imagen, pero otros consumidores de los archivos no dispondrian de esos ajustes.
- Ausencia de benchmarks propios: los resultados publicados del modelo base no aplican a esta conversion.
- Sesgos y riesgos del modelo base: la model card remite a las advertencias del original, que no se detallan aqui; no hay informacion especifica sobre sesgos concretos en la informacion disponible.
- Repositorio sin traccion: cero descargas y cero likes en la fecha de publicacion, sin revision externa por parte de Qwen ni verificacion de terceros.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; Tensorwire declara que los cambios son suyos y que Qwen no los ha revisado.

## Enlaces

- Hugging Face: https://huggingface.co/tensorwire/Qwen3.8-27B-fp16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Revision de origen: `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0` (Qwen/Qwen3.8-27B)
- Repositorio o documentacion de Tensorwire: no disponible
- Paper o blog tecnico: no disponible
