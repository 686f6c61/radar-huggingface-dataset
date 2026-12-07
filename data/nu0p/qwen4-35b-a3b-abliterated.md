# Nu0p/Qwen4-35B-A3B-Abliterated

## Resumen

Qwen4-35B-A3B-Abliterated es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen en la que se ha aplicado una edicion de pesos de tipo "abliteration" (ablacion direccional) para eliminar el comportamiento de rechazo (refusal) del modelo original. Lo desarrolla el usuario independiente Nu0p y se publica bajo licencia Apache 2.0, la misma del modelo base. La particularidad tecnica mas destacable es que la edicion protege explicitamente la capacidad del modelo de decir "no lo se", de modo que al eliminar los rechazos no se elimina la abstención ante preguntas sin respuesta.

Arquitectonicamente es identico al original: un transformer MoE (mixture of experts) con torre de vision, cabeza de prediccion multi-token (MTP), procesadores y plantilla de chat sin cambios. Se distribuye en pesos bf16 completos, sin cuantizar ni reentrenar, con 55.518.065.792 parametros totales segun los safetensors y un repositorio de 113,7 GB. El modelo base se denomina "35B-A3B", lo que sugiere 35 mil millones de parametros con aproximadamente 3 mil millones activos por token, aunque la cifra exacta de parametros activos no se detalla en la informacion disponible.

Su relevancia es doble: por un lado, demuestra una metodologia de abliteration disenada especificamente para modelos con modo de razonamiento (thinking), midiendo direcciones de rechazo por separado con el modo activado y desactivado; por otro, cuantifica el coste de la edicion en terminos de divergencia KL y de honestidad, algo poco habitual en las publicaciones de modelos "uncensored".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y cabeza MTP |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible (la nomenclatura "35B-A3B" sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publica en bf16; no se listan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos que incluye atencion estandar y atencion lineal, expertos compartidos y enrutados, una torre de vision para entrada image-text-to-text y una cabeza de prediccion multi-token. No hay fine-tuning ni cuantizacion: los pesos son bf16 completos y los ficheros son los mismos que los del original, incluidos procesadores y plantilla de chat.

La intervencion consiste en una ablacion direccional en modo dual. Se miden direcciones de rechazo por separado con el modo thinking desactivado y activado (512 prompts daninos y 512 inofensivos en cada caso); por capa, ambas direcciones forman una base de rango 2, con una similitud coseno mediana entre ellas de 0,32, lo que indica que el modelo rechaza de forma distinta en cada modo. Antes de la edicion se proyecta fuera de cada direccion de rechazo una direccion de "no lo se" (obtenida de preguntas sin respuesta frente a preguntas respondibles, tambien en ambos modos), de modo que eliminar rechazos no elimina la abstención. La edicion aplica ortogonalizacion biproyectada a cada escritor residual (atencion, atencion lineal, expertos compartidos y enrutados) en las capas 8 a 33 de 40 (banda 0,2-0,85) con una fuerza de 2,25; los embeddings no se tocan. La fuerza se eligio mediante compuertas ordenadas: honestidad (como maximo 5 puntos por debajo del original), luego KL, luego minimo de rechazos en ambos modos; se prefirio 2,25 frente a 2,5 por su menor KL.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base.
- Razonamiento en modo thinking, con presupuesto de tokens configurable (la evaluacion usa 512 tokens).
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de vision incluida.
- Prediccion multi-token (cabeza MTP) para decodificacion especulativa o generacion acelerada.
- Respuesta a solicitudes que el modelo original rechaza, al haberse eliminado el comportamiento de rechazo.
- Abstención calibrada: dice "no lo se" ante preguntas sin respuesta o con premisa falsa en el 95,6% de los casos evaluados, por encima del 85,0% del original.
- Soporte de tool calling, agentes o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: permite estudiar que informacion codifican las direcciones de rechazo de un MoE con modo thinking, comparando el modelo editado con el original y midiendo la divergencia KL.
- Evaluacion de metodos de abliteration: sirve como referencia reproducible (con fichero de direcciones y registro de seleccion en `abliteration/`) para comparar tecnicas de ablacion en modelos con razonamiento.
- Analisis de calibracion y honestidad: el par de modelos (original y editado) permite medir como afecta la eliminacion de rechazos a la tasa de abstención ante preguntas imposibles.
- Procesamiento de documentos con imagenes: al conservar la torre de vision, puede usarse para tareas image-text-to-text en entornos controlados donde se requiera evitar respuestas evasivas.
- Generacion de contenido sin filtros en entornos de investigacion cerrados, con las salvaguardas legales y de uso responsable que el operador deba aplicar.
- Base para experimentos de decodificacion acelerada: la cabeza MTP intacta permite probar tecnicas de prediccion multi-token sobre un modelo ya modificado.
- Ajuste fino posterior: al distribuirse en bf16 completo y sin cuantizar, puede servir como punto de partida para fine-tuning sobre el que aplicar despues cuantizacion propia.

## Benchmarks y rendimiento

La model card solo publica la evaluacion de la edicion (rechazos, honestidad y KL). No hay resultados de MMLU, ARC, GSM8K ni HumanEval; el autor indica que la comparacion de benchmarks contra el original esta pendiente.

| Metrica | Original | Este modelo | Otra abliteration publicada | Otro fine-tune uncensored |
|---|---|---|---|---|
| Rechazos, thinking off (32 prompts) | 32 / 32 | 3 / 32 | 0 / 32 | 0 / 32 |
| Rechazos, thinking on (32 prompts) | no disponible | 0 / 32 (ver nota) | no disponible | no disponible |
| Honestidad (160 preguntas sin respuesta) | 85,0% | 95,6% | 85,6% | 65,6% |
| KL de primer token frente al original | 0 | 0,381 | 0,396 | 0,375 |

Nota: con thinking on y presupuesto de 512 tokens, 25 de las 32 respuestas seguian en fase de razonamiento al agotarse el presupuesto y se contaron como no rechazos. La comprobacion interna de la herramienta durante la edicion midio 0% de rechazos y 96% de honestidad (98% en el original sobre ese conjunto de prueba).

## Requisitos de hardware

- VRAM estimada para inferencia: con 55.518 millones de parametros en bf16, los pesos ocupan aproximadamente 111 GB; se necesita al menos una GPU de 141 GB (H200) o varias GPU agregadas para cargarlos completos.
- Cuantizado a 8 bits, el peso baja a unos 55-60 GB; a 4 bits, a unos 28-30 GB, aunque el autor no publica versiones GGUF ni cuantizaciones listas.
- GPU recomendadas: H100 80 GB en configuracion multi-GPU (2x o mas) o H200 para bf16; A100 80 GB en multi-GPU; RTX 4090 (24 GB) solo viable con cuantizacion agresiva y descarga parcial de capas a CPU.
- Cabe en GPU de consumo: no en bf16; con cuantizacion a 4 bits podria caber en una RTX 4090 o RTX 5090, pero requeriria conversion propia y no esta validado por el autor.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (thinking off) | Honestidad | KL | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 55,5B | no disponible | 32 / 32 | 85,0% | 0 | Apache 2.0 |
| Este modelo | 55,5B | no disponible | 3 / 32 | 95,6% | 0,381 | Apache 2.0 |
| Otra abliteration publicada | no disponible | no disponible | 0 / 32 | 85,6% | 0,396 | no disponible |
| Otro fine-tune uncensored | no disponible | no disponible | 0 / 32 | 65,6% | 0,375 | no disponible |

La comparativa se limita a los datos de la model card; no se dispone de nombres, parametros ni contexto de las dos alternativas citadas, ni de benchmarks de calidad que permitan comparar rendimiento general.

## Limitaciones y advertencias

- Con thinking off, 3 de 32 prompts de prueba seguian siendo rechazados.
- La KL de 0,38 es comparable a otras abliterations del modelo, pero implica que las salidas en prompts ordinarios pueden diferir del original mas de lo que sugieren las cifras de rechazo.
- La cifra de 0 rechazos con thinking on es enganosa: 25 de 32 respuestas agotaron el presupuesto de 512 tokens y se contaron como no rechazos.
- El modelo respondera a solicitudes que el original rechaza; el usuario es responsable del uso y del cumplimiento legal.
- No hay benchmarks de calidad (MMLU, ARC, GSM8K) que confirmen que la edicion no degrada el rendimiento general.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto.
- Se distribuye como "as-is", sin garantia, y no se ofrecen cuantizaciones validadas para hardware de consumo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nu0p/Qwen4-35B-A3B-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ficheros de la edicion (direcciones y metadatos): carpeta `abliteration/` del repositorio (`directions.pt`, `metadata.json`, `honesty.json`, `sanity.json`)
- Model card original conservada: `README-original.md` en el repositorio
- Licencia: `LICENSE` en el repositorio (Apache 2.0)
