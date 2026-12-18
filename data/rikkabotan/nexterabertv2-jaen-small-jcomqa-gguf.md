# RikkaBotan/NexteraBERTv2-JaEn-small-jcomqa-gguf

## Resumen

NexteraBERTv2-JaEn-small-jcomqa-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-small-jcomqa, un encoder afinado para clasificacion de texto (concretamente, seleccion multiple) en japones e ingles. Lo desarrolla RikkaBotan, un investigador independiente japones especializado en NLP, y se publica bajo licencia CC-BY-SA-4.0.

La relevancia de esta publicacion es practica: ofrece el modelo en seis niveles de cuantizacion (desde F32 sin cuantizar hasta Q4_K_M de 4 bits, con 59,5 MiB de peso) para reducir el espacio en disco y el coste de inferencia manteniendo una alta fidelidad respecto al modelo original en fp32 (98,00% de acuerdo en Q4_K_M y 100,00% en F16).

Un caveat importante: los ficheros usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero llama.cpp no reconoce esta arquitectura, por lo que no cargan en `llama-server` ni en `llama-embedding`. La carga se realiza mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descompone los pesos y los carga en el modelo PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), con cabeza de clasificacion para seleccion multiple |
| Parametros totales | no disponible (el repo GGUF ocupa 0,8 GB; el fichero F32 pesa 333,4 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor ggml; carga via `nexterabert_v2_gguf.py` de NexteraBERTv2.cpp) |

## Arquitectura y entrenamiento

El modelo base es NexteraBERTv2-JaEn-small-jcomqa, un encoder bifuncional para japones e ingles afinado sobre la tarea jcomqa (seleccion multiple). La arquitectura es de tipo encoder transformer (familia BERT), con una cabeza de clasificacion para elegir entre opciones candidatas. El sufijo "small" indica una variante de tamano reducido dentro de la familia NexteraBERTv2.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas mas alla de la propia arquitectura NexteraBERTv2 y del proceso de cuantizacion.

En cuanto a la cuantizacion, solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, sesgos y otros tensores pequenos permanecen en coma flotante de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; el resto de filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

## Capacidades

- Clasificacion de texto mediante seleccion multiple: el modelo recibe una o dos frases y devuelve logits para elegir entre opciones candidatas.
- Procesamiento bilingue japones-ingles (etiquetas ja y en).
- Inferencia sobre pares de frases (sentence pair) o frase unica, segun la firma del tokenizer mostrada en la model card.
- Carga autocontenida: cada fichero GGUF incluye pesos, hiperparametros, tokenizer y cabeza del modelo.
- No es un modelo generativo: no soporta generacion de texto libre, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de razonamiento.

## Casos de uso

- Clasificacion de preguntas de opcion multiple en japones e ingles: el modelo evalua un enunciado con varias respuestas candidatas y devuelve logits para seleccionar la correcta, siendo util en sistemas de evaluacion automatica o bancos de preguntas.
- Enrutamiento de consultas en atencion al cliente: dado un mensaje del usuario y un conjunto de categorias predefinidas, el modelo puntua cada categoria y permite asignar la consulta al departamento adecuado.
- Filtrado de contenido y moderacion: clasificar pares de frases o textos breves en categorias predefinidas para detectar contenido no deseado en plataformas bilingues ja-en.
- Deduplicacion y emparejamiento de registros: comparar dos frases (por ejemplo, titulos o descripciones) y puntuar si son equivalentes o pertenecen a la misma entidad, util en tareas de resolucion de entidades.
- Clasificacion de intenciones en asistentes conversacionales: con la variante Q4_K_M (59,5 MiB) el modelo cabe en entornos muy limitados y puede ejecutarse en CPU para clasificar intenciones en tiempo real.
- Evaluacion de calidad de traduccion o parafrasis: usar pares de frases japones-ingles para puntuar si una traduccion o parafrasis es aceptable frente a alternativas candidatas.
- Prototipado en entornos sin GPU: las cuantizaciones Q5_K_M y Q4_K_M permiten desplegar el modelo en maquinas con poca memoria, manteniendo mas del 98% de acuerdo con el modelo fp32.

## Benchmarks y rendimiento

La model card proporciona una tabla de fidelidad de cada cuantizacion frente al modelo en fp32, evaluada sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Los valores distintos del coseno estan multiplicados por 100.

| Tipo de fichero | Acuerdo con fp32 | Coseno con fp32 | Tamano |
|---|---:|---:|---:|
| PyTorch fp32 | - | - | - |
| F32 | 100,00 | 1,0000 | 333,4 MiB |
| F16 | 100,00 | 1,0000 | 170,3 MiB |
| Q8_0 | 99,60 | 0,9999 | 93,8 MiB |
| Q6_K | 99,40 | 0,9995 | 76,5 MiB |
| Q5_K_M | 99,60 | 0,9989 | 67,8 MiB |
| Q4_K_M | 98,00 | 0,9971 | 59,5 MiB |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 59,5 MiB (Q4_K_M) y 333,4 MiB (F32) solo para los pesos; el modelo se descomprime a PyTorch, por lo que el consumo real en memoria es mayor que el tamano del fichero GGUF.
- GPU recomendadas: no se especifican; por el tamano reducido del modelo, cualquier GPU consumer moderna es sobrada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual, e incluso en CPU.
- Opciones de despliegue: no se puede usar llama.cpp (`llama-server`, `llama-embedding`) porque no reconoce esta arquitectura. La carga se realiza con `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descompone los pesos y los carga en el modelo PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-small-jcomqa-gguf | no disponible (F32: 333,4 MiB) | no disponible | Clasificacion / seleccion multiple ja-en | CC-BY-SA-4.0 | GGUF via NexteraBERTv2.cpp |
| NexteraBERTv2-JaEn-small-jcomqa (base) | no disponible | no disponible | Clasificacion / seleccion multiple ja-en | CC-BY-SA-4.0 | Pesos originales en HF |
| Otros encoders bilingues ja-en | no disponible | no disponible | Clasificacion de texto | variable | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar el rendimiento con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo generativo: no sirve para generacion de texto, chat, codigo ni razonamiento; su unica salida son logits de clasificacion.
- Alcance linguistico limitado a japones e ingles; no se garantiza comportamiento en otros idiomas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas o sesgadas segun los datos de entrenamiento, de los que no se dispone informacion.
- Restriccion de licencia: CC-BY-SA-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas; es importante revisar las implicaciones para uso comercial y para modelos derivados.
- Los ficheros GGUF no son compatibles con llama.cpp ni con herramientas estandar basadas en ggml; requieren el script de carga especifico de NexteraBERTv2.cpp.
- La cuantizacion Q4_K_M pierde un 2,00% de acuerdo respecto a fp32; para tareas sensibles a la precision conviene usar Q5_K_M o superior.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica de su comportamiento en produccion.
- No se dispone de informacion sobre longitud de contexto, datos de entrenamiento ni evaluaciones de sesgo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jcomqa-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jcomqa
- Proyecto NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
