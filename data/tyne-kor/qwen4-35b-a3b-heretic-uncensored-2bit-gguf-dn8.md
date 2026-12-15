# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-2bit-GGUF-Dn8

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-2bit-GGUF-Dn8 es una version modificada del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con vision, publicado por el usuario Tyne-kor. La modificacion se realizo con la herramienta Heretic 2.1.0 (ARA) sobre los pesos BF16 originales, aplicando una edicion LoRA de rango 24 en las capas 20-38 (19 capas) para reducir drásticamente las negativas del modelo ante peticiones que el modelo base rechazaria. El resultado se ha cuantizado a GGUF de 2 bits (Q2_K) con precision mixta, ocupando 26,43 GB los ficheros principales.

El modelo conserva la arquitectura y capacidades del base (procesamiento de texto e imagen, pipeline image-text-to-text), pero con un ajuste que reduce las frases de rechazo de 88 a 8 sobre 100 prompts dañinos, manteniendo una divergencia KL media de 0,029/0,022/0,023 en el inicio, mitad y final de las respuestas. Esta version es la sucesora de la publicacion del 4 de diciembre de 2026 (Basalt NVFP4 y GGUF de 4 bits) y anade la cuantizacion de 2 bits, un 24,9% mas pequena, ademas de un control mas estricto sobre los cambios respecto al modelo original.

Es relevante ahora porque ofrece una alternativa de despliegue muy ligera (26,43 GB) para un modelo MoE de 35B con vision, orientada a entornos donde se necesita reducir negativas sin reentrenar el modelo, y porque la metodologia de seleccion (tres puntos de control KL, 319 pruebas de busqueda) es mas rigurosa que en la version anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, vision-language |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | A3B (3B activos, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q2_K (2 bits, precision mixta); el autor menciona tambien 4-bit GGUF, Basalt NVFP4 y Basalt MXFP8 en el ecosistema de la release |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con arquitectura MoE de 35B parametros totales y 3B activos, con capacidad de vision (pipeline image-text-to-text). Sobre esos pesos BF16 originales se aplico Heretic 2.1.0 (ARA), una tecnica de edicion de pesos orientada a reducir negativas mediante una adaptacion LoRA de rango 24 aplicada a las capas 20-38 (19 capas), afectando a 31 matrices de pesos (un 26,2% menos que la release anterior). La modificacion se fusiono en los pesos BF16 y despues se cuantizo a GGUF Q2_K.

La seleccion de la variante Dn8 se realizo entre 319 pruebas de busqueda completadas en diez estudios con configuraciones distintas; nueve cumplieron los criterios finales con el modo thinking desactivado. Los criterios exigian que las tres medias de divergencia KL (inicio, mitad y final de la respuesta, sobre 100 prompts inofensivos) fueran inferiores a 0,04 y que como maximo 10 de los 100 prompts dañinos fueran rechazados. Los valores finales medidos antes de fusionar y cuantizar fueron 0,0288 (primer token), 0,0222 (token medio) y 0,023 (ultimo token de contenido). La release anterior usaba solo la medicion KL del primer token de Heretic, por lo que los valores numericos no son directamente comparables entre releases.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades heredadas, no verificadas en esta ficha).
- Procesamiento de imagen y texto (pipeline image-text-to-text, vision-language).
- Reduccion de negativas: 8 de 100 prompts dañinos rechazados frente a 88 del modelo original, segun mediciones con frases de rechazo y thinking desactivado.
- Soporte de tool calling / function calling: heredado del modelo base, no verificado en la model card.
- Soporte de agentes y razonamiento multi-paso: heredado del modelo base, no verificado; el autor indica que la estabilidad en conversaciones largas, codigo, uso de herramientas y agentes queda por establecer en uso practico.
- Capacidades multilingues limitadas a en y ko segun la model card.
- Modo thinking: la model card menciona que las mediciones se hicieron con thinking desactivado; el modelo base probablemente lo soporta, pero no se detalla en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (longitud exacta no disponible) y, al reducir negativas, responde a consultas que el modelo base rechazaria, aunque la longitud de contexto no esta documentada.
- Generacion de codigo en produccion: hereda las capacidades de codigo del Qwen4-35B-A3B y su soporte de tool calling (no verificado); la cuantizacion Q2_K reduce la huella a 26,43 GB, lo que permite desplegarlo en GPUs de gama alta consumer o profesional.
- Asistentes con vision: el pipeline image-text-to-text permite procesar imagenes junto con texto, por ejemplo para descripcion de capturas, extraccion de informacion de documentos escaneados o analisis de imagenes en flujos de soporte.
- Despliegue en entornos con VRAM limitada: al ser un GGUF Q2_K de 26,43 GB, puede ejecutarse con llama.cpp en GPUs de 32 GB o en configuraciones multi-GPU, siendo la opcion mas ligera de la familia de releases del autor.
- Investigacion sobre edicion de pesos y seguridad: el modelo sirve como caso de estudio de la tecnica Heretic ARA, con metricas KL documentadas en tres posiciones de la respuesta y 319 pruebas de busqueda, util para estudiar el equilibrio entre reduccion de negativas y preservacion del comportamiento.
- Evaluacion de riesgos y red teaming: al reducir negativas de 88 a 8 sobre 100 prompts dañinos, puede usarse en entornos controlados para estudiar el comportamiento de modelos sin filtros de rechazo y calibrar sistemas de moderacion.
- Prototipado rapido en local: la combinacion de GGUF, llama.cpp y 2 bits facilita pruebas en estaciones de trabajo sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de la busqueda de Heretic sobre el modelo BF16 editado, antes de fusionar y cuantizar:

| Metrica | Qwen4-35B-A3B | Este modelo (Dn8) |
|---|---|---|
| Negativas en 100 prompts dañinos de Heretic (frases de rechazo, thinking desactivado) | 88 / 100 | 8 / 100 |
| Divergencia KL en el primer token de respuesta (100 prompts inofensivos) | 0 (por definicion) | 0,0288 |
| Divergencia KL en el token medio de respuesta | 0 | 0,0222 |
| Divergencia KL en el ultimo token de respuesta | 0 | 0,023 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco hay datos de rendimiento tras la cuantizacion a 2 bits.

## Requisitos de hardware

- VRAM estimada para inferencia: los ficheros principales del GGUF Q2_K ocupan 26,43 GB, por lo que se necesita al menos esa cantidad de VRAM o memoria unificada, mas overhead del runtime (estimacion no disponible en la model card).
- GPU recomendadas: no disponible de forma explicita. Por tamano, encaja en GPUs de 32 GB o superiores (por ejemplo, A100 40 GB, H100, RTX 5090 si se dispone de 32 GB) y en configuraciones multi-GPU consumer.
- Cabe en consumer GPU: previsiblemente en GPUs de 32 GB o en combinaciones de dos GPUs de 16-24 GB, aunque el autor no lo confirma.
- Opciones de despliegue: llama.cpp (formato GGUF, tags llama.cpp e imatrix); el autor menciona tambien Basalt NVFP4 y Basalt MXFP8 como formatos de la release, lo que sugiere soporte en el runtime Basalt.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Negativas (100 prompts) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Uncensored-2bit-GGUF-Dn8 (este) | 35B totales / 3B activos | no disponible | 8 / 100 | apache-2.0 | GGUF Q2_K (26,43 GB) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 88 / 100 | apache-2.0 | BF16 |
| Qwen4-35B-A3B-Heretic-GGUF (release dic. 2026, trial 78) | 35B totales / 3B activos | no disponible | 5 / 100 | apache-2.0 | GGUF 4-bit (35,18 GB) |
| Qwen4-35B-A3B-NVFP4-Heretic-Basalt (release dic. 2026) | 35B totales / 3B activos | no disponible | 5 / 100 | apache-2.0 | Basalt NVFP4 |

La comparativa se limita a la propia familia del autor y al modelo base, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica que la subida y verificacion de archivos estaba en curso en el momento de la publicacion; algunos ficheros podrian faltar y no se recomienda su uso hasta que desaparezca el aviso.
- El modelo esta disenado para reducir negativas: 8 de 100 prompts dañinos siguen siendo rechazados, pero la reduccion respecto al base (88 a 8) implica que puede generar contenido que el modelo original rechazaria, con los riesgos asociados en produccion.
- La cuantizacion a 2 bits (Q2_K) puede degradar la calidad respecto al BF16 original; no se han publicado evaluaciones de calidad tras la cuantizacion.
- Las mejoras en conversaciones largas, codigo, uso de herramientas y estabilidad de agentes "quedan por establecer en uso practico", segun el propio autor.
- Las metricas KL y de negativas se midieron antes de fusionar y cuantizar, y con thinking desactivado; no reflejan el comportamiento final del GGUF en produccion.
- Los valores KL de esta release no son comparables numericamente con los de la release anterior porque usan conjuntos de prompts y procedimientos de puntuacion distintos.
- Idiomas soportados limitados a ingles y coreano segun la model card; el rendimiento en castellano no esta documentado.
- La licencia apache-2.0 se hereda del modelo base Qwen/Qwen4-35B-A3B; conviene revisar los terminos del modelo base antes de uso comercial.
- No hay informacion sobre sesgos conocidos ni sobre riesgo de alucinacion especifico de esta version.
- El modelo se publica en homenaje a Philipp Emanuel Weidmann (p-e-w), creador de Heretic, fallecido en noviembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-2bit-GGUF-Dn8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic (repositorio): https://github.com/p-e-w/heretic
- Release anterior Basalt NVFP4: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de compatibilidad de Basalt: https://github.com/jesdga95/basalt/issues/1540
