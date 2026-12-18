# RikkaBotan/NexteraBERTv2-JaEn-tiny-gguf

## Resumen

NexteraBERTv2-JaEn-tiny-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-JaEn-tiny, un encoder preentrenado con cabeza de modelado de lenguaje enmascarado (masked-LM) desarrollado por RikkaBotan, un investigador independiente japones. El modelo original es bilingue japones-ingles y esta disenado para tareas de comprension del lenguaje basadas en representaciones de encoder, como fill-mask, clasificacion de secuencias y extraccion de embeddings.

Esta publicacion no contiene pesos nuevos, sino conversiones del modelo base a los formatos de cuantizacion de ggml (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), generadas con la herramienta propia NexteraBERTv2.cpp. La particularidad mas relevante es que el contenedor GGUF es compatible a nivel de formato con el ecosistema llama.cpp, pero la arquitectura no es reconocida por llama.cpp, por lo que estos ficheros no cargan en `llama-server` ni en `llama-embedding`: requieren el cargador Python incluido en el repositorio NexteraBERTv2.cpp, que deserializa y desquantiza los pesos hacia el modelo PyTorch.

El interes practico de esta ficha reside en que ofrece una via de almacenamiento y distribucion muy compacta (desde 43,5 MiB en Q4_K_M) para un encoder bilingue pequeno, con degradacion de precision medida y documentada frente al modelo en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2) con cabeza masked-LM |
| Parametros totales | no disponible (variante "tiny"; el fichero F32 ocupa 204,9 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml), un fichero autocontenido por cuantizacion |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer con cabeza de masked language modeling, etiquetado por el autor como `nexterabert_v2`. La model card no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el volumen o composicion del corpus de entrenamiento, por lo que esos datos deben considerarse no disponibles en la informacion proporcionada. Tampoco se documenta el uso de tecnicas de ajuste como RLHF o DPO, algo esperable en un encoder preentrenado con objetivo MLM.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion: cada fichero GGUF es autocontenido e incluye pesos, hiperparametros, tokenizer y cabeza del modelo. Solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Los tipos K requieren filas con un numero de pesos multiplo de 256, y las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. La carga se realiza mediante `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza los pesos al modelo PyTorch original.

## Capacidades

- Relleno de mascaras (fill-mask) en japones e ingles mediante la cabeza masked-LM incluida en cada fichero.
- Generacion de representaciones contextuales de tokens y frases, aprovechables para embeddings y tareas de similitud semantica.
- Base para ajuste fino en clasificacion de texto, etiquetado de secuencias y extraccion de informacion, al conservar la arquitectura completa del encoder.
- Soporte bilingue japones-ingles en un unico modelo.
- Distribucion en ficheros autocontenidos (tokenizer e hiperparametros incluidos), lo que simplifica el despliegue en entornos sin acceso al repositorio original.
- No dispone de generacion autoregresiva de texto, tool calling, modo de razonamiento ni capacidades multimodales.

## Casos de uso

- Relleno de huecos en textos japoneses e ingleses: el modelo predice el token enmascarado en frases con `[MASK]`, util para autocompletado asistido, correccion de texto o generacion de ejercicios linguisticos.
- Extraccion de embeddings para busqueda semantica: las representaciones del encoder permiten indexar documentos bilingues y recuperar pasajes por similitud coseno en un espacio vectorial compartido entre japones e ingles.
- Clasificacion de textos en produccion con recursos limitados: al ocupar 43,5 MiB en Q4_K_M, puede ejecutarse en CPU o en GPUs de gama baja para tareas de moderacion, etiquetado de tickets o enrutamiento de consultas.
- Prototipado en entornos sin GPU: la version Q4_K_M o Q5_K_M permite cargar el modelo en memoria de forma casi instantanea, adecuada para pruebas de concepto y notebooks.
- Ajuste fino sobre tareas especificas: al cargar los pesos desquantizados en el modelo PyTorch, se puede continuar el entrenamiento con datos propios de dominio (por ejemplo, atencion al cliente en japones).
- Evaluacion de cuantizacion en pipelines de investigacion: los datos de precision publicados (acuerdo con fp32 del 93,31 % en Q4_K_M y 99,06 % en Q8_0) permiten estudiar el impacto de la cuantizacion en tareas downstream de un encoder.
- Almacenamiento y distribucion de modelos en entornos con espacio reducido: el formato GGUF autocontenido simplifica el empaquetado en contenedores o dispositivos embebidos.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la evaluacion de la cuantizacion frente al modelo fp32 original, sobre 2333 ejemplos de validacion con posiciones enmascaradas. Las puntuaciones distintas de la coseno estan multiplicadas por 100.

| Fichero | Tipo | MLM top-1 | Acuerdo con fp32 | Coseno con fp32 |
|---|---|---:|---:|---:|
| PyTorch fp32 | - | 60,61 | - | - |
| F32 | F32 | 60,61 | 99,96 | 1,0000 |
| F16 | F16 | 60,57 | 99,96 | 1,0000 |
| Q8_0 | Q8_0 | 60,69 | 99,06 | 0,9999 |
| Q6_K | Q6_K | 60,69 | 99,06 | 0,9999 |
| Q5_K_M | Q5_K_M | 60,44 | 94,77 | 0,9994 |
| Q4_K_M | Q4_K_M | 60,91 | 93,31 | 0,9993 |

No se han publicado resultados de benchmarks estandar (GLUE, JGLUE, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; el fichero mas grande (F32) ocupa 204,9 MiB y el mas pequeno (Q4_K_M), 43,5 MiB, a los que se suma el overhead de PyTorch y del tokenizer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre es suficiente; no se requiere A100, H100 ni RTX 4090. El modelo esta pensado para ejecutarse en CPU o en GPUs consumer de gama baja.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp (`llama-server`, `llama-embedding`), Ollama ni TGI, porque estas herramientas no reconocen la arquitectura NexteraBERTv2. El unico camino documentado es el cargador `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza a PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a otros encoders bilingues en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de encoders tipo BERT pequenos (variante "tiny") con soporte japones-ingles y licencia MIT, pero no hay cifras de rendimiento de alternativas en la documentacion disponible para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-gguf | no disponible (variante tiny) | no disponible | MIT | GGUF | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los ficheros GGUF no cargan en llama.cpp ni en herramientas derivadas (Ollama, llama-server, llama-embedding); requieren el cargador Python de NexteraBERTv2.cpp. Esto limita su integracion en stacks de inferencia estandar.
- El modelo no es generativo: solo realiza fill-mask y representaciones de encoder, por lo que no sirve para generacion de texto libre ni para tareas de chat.
- La cuantizacion Q4_K_M reduce el acuerdo con fp32 al 93,31 %, lo que puede afectar a tareas sensibles a la precision; para produccion conviene evaluar Q8_0 o Q6_K, con un 99,06 % de acuerdo.
- El soporte linguistico se limita a japones e ingles; no hay datos sobre el comportamiento en castellano ni en otros idiomas.
- No se documentan sesgos conocidos, pero al ser un modelo preentrenado sin informacion sobre el corpus, existe riesgo de sesgos no caracterizados.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; la model card no detalla limitaciones de contexto ni de dominio.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del funcionamiento del cargador ni de los ficheros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
