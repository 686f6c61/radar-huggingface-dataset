# SLM-Quant/Supra2.5-Pro-Base-GGUF

## Resumen
SLM-Quant/Supra2.5-Pro-Base-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo SupraLabs/Supra2.5-Pro-Base para su uso con llama.cpp. Lo publica SLM-Quant, una cuenta dedicada a empaquetar en el formato de llama.cpp pesos de terceros con distintas cuantizaciones (Q4_K_M, Q5_K_M y Q8_0), bajo licencia Apache 2.0, la misma que el modelo base. El repositorio no redistribuye el modelo base sin cuantizar, sino únicamente versiones cuantizadas y sus manifiestos de cuantizacion.

El modelo base, segun los metadatos del Hub, tiene 67.028.096 posiciones de tensor, con un total de 0.2 GB en el repositorio. Las cuantizaciones resultantes van desde los 51.4 MB de Q4_K_M hasta los 68.5 MB de Q8_0. Por tanto, se trata de un modelo pequeño en el rango de decenas de parametros, muy por debajo de los 100M de parametros reales; los datos completos de arquitectura, contexto, idiomas y calidad del modelo base no estan disponibles en esta informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 67.028.096 (posiciones de tensor de pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura del modelo base SupraLabs/Supra2.5-Pro-Base: no se especifica si es un transformer denso, MoE, SSM o hibrido, ni el numero de capas, dimension de hidden o cabezas de atencion. Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF, DPO o SFT.

La model card solo documenta el proceso de cuantizacion: los pesos se convirtieron con el pre-tokenizer `qwen35` de llama.cpp, los token IDs coinciden con los de Hugging Face en las entradas de prueba (sin garantia universal) y algunos tensores pueden usar un tipo distinto al del nombre del fichero, detalle recogido en `quant_manifest.json`.

## Capacidades
- Generacion de texto autoregresiva en formato conversacional, segun las etiquetas del Hub (`conversational`).
- Compatibilidad con llama.cpp, lo que permite inferencia local en CPU sin dependencias de GPU.
- Ejecucion mediante el endpoint de llama-completion y mediante la libreria Python `llama_cpp`.
- Soporte de cuantizaciones con distintos niveles de precision y tamanos de fichero.
- Capacidades de codigo, matematicas, razonamiento, tool calling o vision: no disponible en la informacion.
- Idiomas soportados: no disponible.

## Casos de uso
- Prototipado de aplicaciones de generacion de texto en local: con un fichero de 51.4 MB en Q4_K_M se puede cargar el modelo en equipos modestos para validar tuberias de inferencia y prompts antes de escalar a modelos mayores.
- Entornos con CPU exclusiva o CI/CD sin GPU: llama.cpp ejecuta la cuantizacion en CPU; con 2 hilos en un Xeon a 2.20 GHz se midieron entre 68 y 106.6 tokens/s de generacion, suficiente para pruebas automatizadas de prompts.
- Desarrollo de wrappers con `llama_cpp`: el ejemplo de la model card permite integrar el modelo en scripts Python para tareas de completado de texto y comparar el comportamiento entre cuantizaciones.
- Pruebas de integracion de tokenizer y plantillas: al declarar la coincidencia de token IDs con Hugging Face en entradas de prueba, sirve para validar conversiones de modelos a GGUF en pipelines de publicacion.
- Laboratorio educativo de cuantizacion: las diferencias de tamano (51.4 MB en Q4_K_M frente a 68.5 MB en Q8_0) permiten estudiar el compromiso entre precision y memoria en modelos muy pequenos.
- Asistentes conversacionales basicos en aplicaciones de demostracion: la etiqueta `conversational` indica que el modelo base esta orientado a interacciones de chat; no obstante, al desconocerse su calidad, solo es adecuado para demos y no para produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye mediciones de velocidad de la cuantizacion con `llama-bench`, pero no miden calidad de salida:

| Cuantizacion | Tamano | Generacion (tokens/s) | Prompt (tokens/s) |
|---|---|---|---|
| Q4_K_M | 51.4 MB | 71.8 | 231.1 |
| Q5_K_M | 54.2 MB | 68.0 | 131.5 |
| Q8_0 | 68.5 MB | 106.6 | 312.2 |

Estas cifras se midieron solo en CPU (Intel Xeon a 2.20 GHz, 2 hilos) y variaran segun el hardware.

## Requisitos de hardware
- VRAM estimada: no es necesaria GPU; los ficheros ocupan entre 51.4 MB y 68.5 MB, por lo que caben en cualquier GPU consumer (incluso integradas) y en practicamente cualquier RAM.
- GPU recomendadas: ninguna especifica; el modelo puede ejecutarse integramente en CPU. Cualquier GPU RTX 20xx o superior es suficiente por memoria si se desea aceleracion.
- Caben en GPU consumer: si, en todas; el modelo es tan pequeno que el cuello de botella sera la latencia de kernel y no la memoria.
- Opciones de despliegue: llama.cpp (llama-completion, `llama_cpp` en Python); no hay informacion de soporte en vLLM, TGI ni Ollama, aunque al ser GGUF es plausible cargarlo en Ollama si se enlaza con el modelo base.
- Latencia y throughput: segun la tabla anterior, 68.0-106.6 tokens/s de generacion y 131.5-312.2 tokens/s de prompt en CPU con 2 hilos.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria y tamano, ni datos de rendimiento de calidad que permitan establecer una comparativa rigurosa.

## Limitaciones y advertencias
- El modelo base tiene decenas de millones de parametros; su calidad de generacion y utilidad no estan documentadas y son inferiores al rango de modelos utilizables en produccion.
- No hay informacion sobre sesgos del modelo base ni sobre el dataset de entrenamiento.
- Riesgo de alucinacion: desconocido, si bien los modelos de tamano tan reducido tienden a producir texto incoherente; no se puede evaluar con los datos disponibles.
- Idiomas soportados y longitud de contexto: no disponibles; la conversion con pre-tokenizer `qwen35` no garantiza el comportamiento del tokenizer en todas las entradas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe mantener la atribucion al modelo base de SupraLabs y a la conversion de SLM-Quant.
- Algunos tensores pueden emplear tipos distintos al que indica el nombre del fichero; revisar `quant_manifest.json` en produccion.
- La cuantizacion no ha sido evaluada en calidad; no asumir que los resultados coinciden con el modelo base en los pesos originales.
- Repositorio recien creado (0 descargas, 0 likes), sin senales de validacion por parte de la comunidad.

## Enlaces
- Repositorio GGUF: https://huggingface.co/SLM-Quant/Supra2.5-Pro-Base-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra2.5-Pro-Base
- Grafica de tamano y velocidad: https://huggingface.co/SLM-Quant/Supra2.5-Pro-Base-GGUF/resolve/main/size_vs_speed.png
