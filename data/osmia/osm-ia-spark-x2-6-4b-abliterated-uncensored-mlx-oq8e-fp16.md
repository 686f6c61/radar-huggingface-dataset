# OSMIA/OSM-IA-Spark-X2.6-4B-Abliterated-Uncensored-MLX-oQ8e-fp16

## Resumen

OSM-IA-Spark-X2.6-4B-Abliterated-Uncensored-MLX-oQ8e-fp16 es una cuantizacion en formato MLX (8 bits, esquema oQ8e) de un modelo de lenguaje de 4.000 millones de parametros derivado de Spark-X2.6-4B, el modelo oficial de la familia SparkLLM desarrollada por el equipo SparkLLM de XHToken. La cadena de derivacion es la siguiente: el modelo oficial XHToken/Spark-X2.6-4B fue modificado mediante ablacion arbitraria de rango (Heretic 2.0.0.dev0 ARA) por el usuario Electroglyph para reducir el comportamiento de rechazo, y posteriormente cuantizado por xunlinkx en formato oMLX; este repositorio, gestionado por OSMIA, es un re-upload de ese checkpoint cuantizado.

El modelo emplea la arquitectura `spark2_5` y esta pensado para ejecucion local en Apple Silicon (M1 a M6) mediante MLX y MLX-LM. Su relevancia radica en que ofrece una variante de baja latencia y huella de memoria reducida (8 bits con group size 64) de un modelo conversacional de 4B, con soporte de ingles y chino, y con un comportamiento de rechazo deliberadamente reducido respecto al modelo original.

La ficha se basa exclusivamente en la informacion disponible en el repositorio de Hugging Face y en la model card; no se han publicado resultados de benchmarks independientes para este checkpoint cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `spark2_5` (transformer, segun la model card) |
| Parametros totales | 4B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, group size 64 (oQ8e); checkpoint fuente en BF16 convertido a FP16 antes de cuantizar |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (heredada de la linea upstream) |
| Formato de pesos | safetensors (checkpoint MLX) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `spark2_5`, correspondiente a la familia Spark-X2.6 de XHToken. No se proporcionan en la informacion disponible detalles sobre el numero de capas, dimensiones de atencion, tipo de atencion (estandar o lineal), ni sobre el dataset de entrenamiento, numero de tokens, composicion o si se aplico RLHF/DPO. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o attention linear.

El proceso de derivacion si esta documentado: el modelo base `electroglyph/Spark-X2.6-4B-uncensored` se obtuvo aplicando Heretic 2.0.0.dev0 Arbitrary-Rank Ablation (ARA) sobre el modelo oficial `XHToken/Spark-X2.6-4B`. La model card del modelo fuente reporta 6 rechazos en 100 prompts y una divergencia KL de 0,0027 frente al modelo original; estas son mediciones declaradas por el autor del modelo fuente y no han sido verificadas de forma independiente sobre este checkpoint cuantizado. La cuantizacion oQ8e se realizo con 128 muestras de calibracion, longitud de secuencia 512 y cuantizacion afin (group size 64); el checkpoint fuente en BF16 se convirtio a FP16 antes de cuantizar, de ahi el sufijo `-fp16`.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comportamiento de rechazo reducido respecto al modelo original (abliterated/uncensored), orientado a usuarios que necesitan menos negativas del modelo.
- Soporte de plantilla de chat y ajuste de presupuesto de razonamiento ("thinking budget") segun el runtime utilizado, segun indica la model card upstream.
- Ejecucion local en Apple Silicon mediante MLX y MLX-LM.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso especificas.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en Apple Silicon (M1 a M6) con MLX-LM para mantener conversaciones multi-turno en ingles o chino sin depender de la nube, gracias a su tamano de 4B y cuantizacion de 8 bits.
- Prototipado rapido de aplicaciones de chat en macOS: la cuantizacion oQ8e reduce el peso en disco y en memoria respecto a un checkpoint FP16, lo que permite iterar sobre prompts y plantillas de chat en un portatil.
- Investigacion sobre comportamiento de rechazo: util para estudios comparativos entre el modelo oficial y su derivado abliterated, midiendo tasas de rechazo y divergencia KL, siempre que se valide de forma independiente sobre este checkpoint.
- Generacion de texto en entornos con recursos limitados: al caber en memoria unificada de equipos Apple Silicon, sirve para tareas de resumen, redaccion o generacion creativa en local.
- Evaluacion de tecnicas de cuantizacion: el checkpoint permite comparar oQ8e frente a oQ4e u oQ5e de la misma familia en terminos de calidad percibida y huella de memoria.
- Despliegue en aplicaciones de escritorio para macOS: integrable via MLX-LM en herramientas locales que requieran generacion de texto sin conexion, con la advertencia de anadir moderacion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una prueba de humo local: carga y generacion de 24 tokens con un pico de memoria de 4,530 GB segun MLX. Esta medicion confirma la carga y generacion basica, pero no constituye un benchmark de calidad ni una encuesta de compatibilidad de hardware.

## Requisitos de hardware

- VRAM/memoria estimada: el pico reportado en la prueba de humo es de 4,530 GB en memoria unificada de Apple Silicon (checkpoint de 4,4 GB en disco). No se dispone de estimaciones para otras cuantizaciones de la misma familia.
- GPU recomendadas: Apple Silicon M1 a M6 (requiere MLX y una version reciente de oMLX o MLX-LM con soporte para la arquitectura `spark2_5`). La model card indica que los modelos cuantizados derivados de FP16 son adecuados tambien en M3 y posteriores.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente (el pico medido es de ~4,5 GB).
- Opciones de despliegue: MLX-LM (comando `mlx_lm.generate`), oMLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card recomienda temperature 1.0 y top-p 0.95, valores heredados de la card upstream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSM-IA-Spark-X2.6-4B-Abliterated-Uncensored-MLX-oQ8e-fp16 | 4B (no verificado) | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face (MLX) |
| electroglyph/Spark-X2.6-4B-uncensored | 4B (no verificado) | no disponible | 6 rechazos/100 prompts, KL 0,0027 (declarado por el autor) | Apache-2.0 | Hugging Face |
| XHToken/Spark-X2.6-4B | 4B (no verificado) | no disponible | no disponible | Apache-2.0 | Hugging Face / GitHub |

No se dispone de datos suficientes para comparar con modelos de otras familias (por ejemplo, Llama o Qwen de tamano similar) en parametros, contexto o rendimiento, ya que la informacion proporcionada no incluye esos datos.

## Limitaciones y advertencias

- La abliteracion reduce el comportamiento de rechazo, pero no garantiza que el modelo responda a todas las solicitudes; el autor recomienda anadir moderacion, controles de acceso y revision propios si se expone a terceros.
- Las metricas de rechazo (6/100) y divergencia KL (0,0027) son declaraciones del autor del modelo fuente y no se han evaluado de forma independiente sobre este checkpoint cuantizado.
- La cuantizacion de 8 bits puede introducir degradacion de calidad respecto al checkpoint BF16/FP16 original; no hay benchmarks que cuantifiquen esa perdida.
- El modelo solo declara soporte para ingles y chino; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no esta disponible, lo que limita la planificacion de casos de uso con ventanas largas.
- Requiere Apple Silicon y una version reciente de MLX-LM/oMLX con soporte para `spark2_5`; no es portable a GPUs NVIDIA sin conversion adicional no documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y es un re-upload de terceros (OSMIA) de un checkpoint de xunlinkx; no es una release oficial de XHToken.
- Aunque la licencia es Apache-2.0, el uso comercial debe revisarse contra las condiciones de la linea upstream y las implicaciones de un modelo deliberadamente "uncensored".

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Spark-X2.6-4B-Abliterated-Uncensored-MLX-oQ8e-fp16
- Checkpoint fuente cuantizado (xunlinkx): https://huggingface.co/xunlinkx/Spark-X2.6-4B-Abliterated-Uncensored-MLX-oQ8e-fp16
- Modelo base abliterated (Electroglyph): https://huggingface.co/electroglyph/Spark-X2.6-4B-uncensored
- Modelo oficial (XHToken): https://huggingface.co/XHToken/Spark-X2.6-4B
- Proyecto oficial en GitHub: https://github.com/XHToken/Spark-X2.6
- Discord del autor del re-upload: https://discord.gg/hKrYsatX9X
