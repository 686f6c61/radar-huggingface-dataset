# tensorwire/Nemotron-3.5-Content-Safety-int8b64

## Resumen

Nemotron-3.5-Content-Safety-int8b64 es una version cuantizada por Tensorwire del modelo Nemotron-3.5-Content-Safety de NVIDIA, concebido como clasificador de seguridad de contenido sobre entradas de imagen y texto. Tensorwire ha convertido las capas lineales y la cabeza de salida del modelo de texto a un formato propietario de 8 bits denominado int8b64, con bloques de 64 pesos y una escala FP16 por bloque, y ha reorganizado los pesos en un fichero safetensors por capa.

El resultado ocupa 6,52 GB en total (4,00 GB en int8b64 y 2,18 GB en FP16) y se reparte en 34 ficheros de capa, `skeleton.safetensors` para embeddings y cabeza de salida, y `vision.safetensors` para la torre de imagen. Se trata de una cuantizacion de una arquitectura derivada de Gemma 3, con capacidades de vision y texto, pensada para evaluar si un contenido es inseguro y no para mantener conversaciones.

Su relevancia practica es acotada: exige el motor Tensorwire, no se puede cargar con transformers ni vLLM, el repositorio no registra descargas ni likes, y el propio autor advierte de que los resultados pueden diferir de los pesos originales. Es una opcion a evaluar solo si el despliegue ya depende del motor Tensorwire y se necesita una version reducida del clasificador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Gemma 3 (modelo base), con torre de vision y modelo de texto; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | No disponible (el autor del repositorio indica que el recuento de parametros de la ficha de Hugging Face no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Peso de texto en int8b64 (enteros de 8 bits con signo en bloques de 64 pesos y una escala FP16 por bloque); embeddings, normas y torre de vision en FP16 |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 y Gemma Terms of Use (openmdw-1.1-and-gemma-terms-of-use) |
| Formato de pesos | safetensors con diseno especifico: 34 ficheros de capa (`L00000.safetensors` a `L00033.safetensors`), `skeleton.safetensors`, `vision.safetensors`, `model.safetensors.index.json`, `chain-freeze.json` y `MANIFEST.md5` |

## Arquitectura y entrenamiento

La ficha del repositorio no describe la arquitectura del modelo original ni su proceso de entrenamiento. Los datos disponibles permiten deducir que el modelo base es un modelo imagen-texto de NVIDIA construido sobre Gemma 3, con una torre de vision independiente y un modelo de texto de 34 capas. La unica descripcion arquitectonica concreta es la derivada de la cuantizacion: el modelo original comparte una matriz para el embedding y la cabeza de salida, mientras que esta version las separa en dos tensores, con el embedding en FP16 y la cabeza de salida cuantizada.

El unico procesamiento descrito es el realizado por Tensorwire: cuantizacion a int8b64 de las capas lineales y la cabeza de salida del texto, truncado de BF16 a FP16 de los tensores que ya usaban 16 bits y reorganizacion en un fichero por capa. No hay informacion sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas como decodificacion especulativa. Tampoco se documenta el preprocesado de imagen en el repositorio, ya que los ficheros `preprocessor_config.json` y `processor_config.json` no se incluyen y el motor incorpora esas opciones internamente.

## Capacidades

- Clasificacion de seguridad de contenido: el modelo emite un juicio sobre si un texto o una imagen resultan seguros o inseguros. Es su funcion principal y no es un modelo conversacional.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con torre de vision en FP16.
- Procesamiento de texto de 34 capas, con tokenizador, plantilla de chat y configuracion de generacion heredadas sin cambios del modelo original.
- No se documentan capacidades de generacion libre de texto, razonamiento, codigo, matematicas, tool calling, agentes ni razonamiento multiturno.
- No se documenta ningun modo especial (thinking, audio, vision generativa) mas alla de la clasificacion multimodal.

## Casos de uso

- Moderacion de contenido en plataformas UGC: el modelo evalua publicaciones con imagen y texto asociado y devuelve un juicio de seguridad que puede registrarse como paso previo a una revision humana. Encaja porque su salida es una etiqueta de seguridad y no una respuesta generativa.
- Filtrado de comentarios en foros y redes sociales: el clasificador puede interponerse entre el formulario de envio y la base de datos para descartar o marcar contenido peligroso antes de publicarlo, siempre dentro de un despliegue con el motor Tensorwire.
- Revision de materiales publicitarios o de marketing: antes de aprobar un anuncio con texto e imagen, el modelo revisa la combinacion y señala los casos dudosos para el equipo editorial, reduciendo la carga de revision manual.
- Clasificacion de tickets de soporte con capturas de pantalla: en un centro de atencion, el modelo revisa la captura adjunta y el texto del ticket para detectar abuso, amenazas o contenido sensible y enrutar el caso al equipo adecuado.
- Moderacion de datos de entrenamiento o de conjuntos de evaluacion: durante la preparacion de un dataset de imagen y texto, el modelo actua como filtro previo para excluir muestras con contenido inapropiado antes de entrenar otros modelos.
- Auditoria de contenido recopilado por scraping: en un proceso por lotes, el modelo revisa imagenes y descripciones asociadas para clasificar el contenido antes de almacenarlo o publicarlo en un catalogo interno.
- Evaluacion comparativa en pruebas internas: si el despliegue ya usa Tensorwire, esta version permite medir calidad frente a los pesos originales de NVIDIA dentro del mismo entorno, siempre que se documenten las diferencias esperadas por la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor del repositorio señala de forma explicita que las puntuaciones que aparecen en la ficha del modelo original corresponden a los pesos originales ejecutados con el software de NVIDIA, no a esta version cuantizada.

## Requisitos de hardware

- El repositorio ocupa 6,52 GB en disco (4,00 GB en int8b64 y 2,18 GB en FP16), cifra que cualquier despliegue debe tener en cuenta.
- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros de la ficha del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Posibilidad de ejecucion en GPU de consumo: no disponible, aunque la cuantizacion a 8 bits reduce el peso del modelo de texto respecto al original.
- Opciones de despliegue: solo el motor Tensorwire. Los ficheros `.safetensors` son legibles por cualquier lector de safetensors, pero transformers y vLLM no pueden cargar esta disposicion como modelo; para ellos debe usarse el repositorio original de NVIDIA. El repositorio no es un GGUF y no esta pensado para llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Content-Safety-int8b64 (este repositorio) | No disponible | No disponible | safetensors propietario, int8b64 en texto y FP16 en vision | OpenMDW-1.1 y Gemma Terms of Use | Repositorio publico con 0 descargas y 0 likes; requiere el motor Tensorwire |
| nvidia/Nemotron-3.5-Content-Safety (modelo base) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Pesos originales del autor, cargables en el software de NVIDIA | OpenMDW-1.1 y Gemma Terms of Use | Repositorio publico de NVIDIA |
| Otras alternativas de clasificacion de seguridad multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada en los datos es con el modelo base de NVIDIA: esta version separa embedding y cabeza de salida, reduce el formato de las capas lineales del texto a 8 bits y reorganiza los pesos en ficheros por capa, pero pierde precision en los tensores BF16 truncados a FP16 y depende de un motor no estandar.

## Limitaciones y advertencias

- Los pesos de 8 bits son aproximaciones de los originales: las respuestas pueden diferir y no existe garantia de equivalencia.
- El modelo clasifica la seguridad de un texto o una imagen; no es un modelo de conversacion y no debe usarse para generar respuestas.
- No puede cargarse con transformers ni con vLLM en esta disposicion: ambos requieren el repositorio original. No es un GGUF y no se ejecuta con llama.cpp.
- Faltan `preprocessor_config.json` y `processor_config.json`; el motor Tensorwire los sustituye con opciones internas, por lo que cualquier diferencia con el preprocesado original debe validarse.
- Las puntuaciones de la ficha del modelo base no son aplicables a esta version.
- Se aplican las restricciones de la seccion 3.2 de las Gemma Terms of Use y la Gemma Prohibited Use Policy a cualquier persona que use o redistribuya los ficheros, ademas de la licencia OpenMDW-1.1.
- La cuantizacion es trabajo de Tensorwire y NVIDIA no lo ha revisado.
- El truncado de BF16 a FP16 provoca perdida de bits en valores muy pequenos.
- No hay datos de sesgos, idiomas soportados ni de riesgo de alucinacion especificos para este clasificador; el autor remite a las limitaciones de la ficha original.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia publica de uso en produccion.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/tensorwire/Nemotron-3.5-Content-Safety-int8b64
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Content-Safety
- Ficha y licencia del modelo base (revision 35645ed): https://huggingface.co/nvidia/Nemotron-3.5-Content-Safety/blob/35645ed3543b7e7ffaed2e788699e57a5051497c/README.md
- Terminos de uso de Gemma: https://gemma.ai/resources/terms
- Politica de usos prohibidos de Gemma: https://gemma.ai/resources/prohibited_use_policy
