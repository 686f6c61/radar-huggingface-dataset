# zakariachirah/burhan-semantic-pack

## Resumen

BURHAN Semantic Pack es un paquete de artefactos ONNX publicado por zakariachirah para la aplicacion Android BURHAN, orientada a la busqueda semantica en el Coran y en colecciones de hadices. El paquete no es un modelo generativo: contiene un encoder de frases cuantizado en int8 derivado de `intfloat/multilingual-e5-small`, junto con tokenizador, indices vectoriales precalculados y un manifiesto con hashes SHA-256. El problema que resuelve es la recuperacion de versiculos o hadices conceptualmente proximos a una consulta aunque no compartan palabras clave, ejecutandose integramente en el dispositivo sin enviar datos del usuario a ningun servidor.

La base es `intfloat/multilingual-e5-small`, un modelo transformer de embeddings multilingue de la familia E5 con vectores de 384 dimensiones. El autor lo cuantiza dinamicamente a int8 con `onnxruntime.quantization.quantize_dynamic`, lo que reduce el tamano del repositorio a 0,1 GB y permite inferencia en movil. Los indices cubren texto arabe normalizado de Tanzil, traducciones al frances (Hamidullah) y al ingles (Saheeh International, edicion Noor) de QuranEnc, el contenido de HadeethEnc y 14 736 hadices de Sahih al-Bukhari y Sahih Muslim procedentes de Sunnah.com.

Es relevante para desarrolladores que construyen buscadores semanticos offline o componentes de recuperacion (RAG) en entornos de bajos recursos, porque muestra un patron completo de despliegue: cuantizacion ONNX, formato binario de vectores propio (BVEC v1) y publicacion de indices sin redistribuir el texto fuente, solo representaciones numericas. La licencia del paquete es MIT, aunque los contenidos subyacentes tienen licencias propias (Tanzil CC BY 3.0, traducciones y hadices con atribucion a sus editores).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo base `intfloat/multilingual-e5-small`), exportado a ONNX y cuantizado dinamicamente a int8 |
| Parametros totales | No disponible en la informacion proporcionada (corresponde al modelo base `intfloat/multilingual-e5-small`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 dinamica (`onnxruntime.quantization.quantize_dynamic`); vectores almacenados en int8 con escalas float32 |
| Idiomas soportados | Arabe (ar), frances (fr), ingles (en) |
| Licencia | MIT (paquete); contenidos fuente con licencias propias: Tanzil CC BY 3.0, traducciones y hadices con atribucion a QuranEnc, HadeethEnc y Sunnah.com |
| Formato de pesos | ONNX (`model-int8.onnx`), tokenizador en TSV (`vocab.tsv`), indices en formato binario BVEC v1 |
| Dimension del embedding | 384 valores int8 por vector |
| Tamano del repositorio | 0,1 GB |
| Pipeline declarado | No disponible |

## Arquitectura y entrenamiento

El componente de codificacion es `intfloat/multilingual-e5-small`, un transformer encoder de la familia E5 disenado para generar representaciones de frase con vectores de 384 dimensiones. El pack toma la exportacion ONNX oficial del modelo y aplica cuantizacion dinamica a int8 mediante `onnxruntime.quantization.quantize_dynamic`, lo que permite ejecutar el encoder en CPU de telefono. El tokenizador es SentencePiece, con las piezas extraidas de `tokenizer.json` y publicadas como `vocab.tsv`.

Los indices vectoriales se construyen con `tools/build_semantic.py` del repositorio de la aplicacion. Hay vectores para el texto arabe normalizado del Coran (Tanzil), para las traducciones francesa e inglesa (Hamidullah y Saheeh International, edicion Noor), para hadices de HadeethEnc en los tres idiomas y para 14 736 hadices de Sahih al-Bukhari y Sahih Muslim calculados sobre el texto ingles y arabe de Sunnah.com. El formato BVEC v1 se compone de la cabecera «BVEC», version, dimension, numero de elementos (uint32 little-endian), identificadores int32, escalas float32 y valores int8. No se publica texto fuente en los indices, solo representaciones numericas; el texto mostrado procede siempre de las fuentes en la aplicacion.

No se documenta en la informacion proporcionada ningun reentrenamiento, ajuste fino ni proceso de RLHF/DPO sobre el modelo base: el pack es un artefacto de cuantizacion e indexado, no un modelo entrenado especificamente para el dominio.

## Capacidades

- Generacion de embeddings de frase multilingues (arabe, frances, ingles) con vectores de 384 dimensiones.
- Busqueda semantica sobre versiculos del Coran en arabe y en traducciones al frances y al ingles.
- Busqueda semantica sobre hadices de HadeethEnc (arabe, frances e ingles) y sobre Sahih al-Bukhari y Sahih Muslim (14 736 hadices, texto ingles y arabe).
- Recuperacion de pasajes conceptualmente similares a una consulta sin coincidencia lexica, complementando la busqueda por palabras clave.
- Ejecucion completamente local en dispositivo Android, sin envio de datos de usuario al servidor.
- Verificacion de integridad de los archivos mediante `manifest.json` con tamanos y SHA-256.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Buscador semantico offline en aplicacion movil: el encoder int8 se ejecuta en el telefono para vectorizar la consulta del usuario y compararla contra los indices BVEC ya precalculados, sin conexion a red ni fuga de datos personales.
- Recuperacion conceptual en textos religiosos en tres idiomas: un usuario puede formular una pregunta en frances o ingles y recuperar versiculos o hadices en arabe cuyo significado sea proximo, gracias a los vectores multilingues de E5.
- Complemento de busqueda lexica: los indices actuan como segunda etapa de ranking sobre resultados ya filtrados por coincidencia de palabras, mitigando el problema de vocabulario cerrado en consultas parafraseadas.
- Indice de bajo coste en dispositivos con recursos limitados: al ocupar 0,1 GB el pack completo y usar int8, cabe en terminales Android de gama media sin GPU dedicada.
- Verificacion de integridad en produccion: el manifiesto con SHA-256 permite validar en el arranque de la aplicacion que los archivos ONNX y los indices no han sido alterados.
- Prototipo de RAG sobre corpus arabes: el encoder puede vectorizar documentos propios y combinarse con el formato BVEC para construir indices ligeros en entornos sin infraestructura de servidor.
- Integracion en pipelines de busqueda multilingue: el modelo base `intfloat/multilingual-e5-small` es ampliamente conocido, lo que facilita sustituir los indices precalculados por otros corpus sin cambiar la arquitectura de recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada, ya que el paquete no es un modelo generativo.

El autor reporta una metrica propia medida en el repositorio de la aplicacion: sobre 39 parafrasis del Coran, el versiculo correcto aparece en los cinco primeros resultados en el 46 % de los casos. El propio autor advierte de que la busqueda por el sentido complementa a la busqueda por palabras y no la sustituye.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo esta cuantizado a int8 y disenado para ejecucion en CPU de telefono, no requiere GPU.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU seria puede ejecutar el ONNX int8 con `onnxruntime`.
- Dispositivos objetivo: telefonos Android con CPU ARM; no hay requisito de GPU consumer publicada.
- Opciones de despliegue: `onnxruntime` (runtime principal del pack), aplicacion Android BURHAN con los indices BVEC v1; no se documenta uso con vLLM, Ollama o TGI, que no aplican a un encoder de embeddings.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Almacenamiento: 0,1 GB para el repositorio completo, incluidos modelo, tokenizador e indices.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BURHAN Semantic Pack | Base `multilingual-e5-small` (cuantizado a int8) | No disponible | 384 | MIT (paquete); fuentes con licencias propias | Hugging Face (zakariachirah) |
| `intfloat/multilingual-e5-small` | No disponible en la informacion proporcionada | No disponible | 384 | MIT | Hugging Face (intfloat) |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | No disponible | No disponible | 384 | Apache 2.0 segun su model card (no verificado en esta ficha) | Hugging Face (sentence-transformers) |
| `intfloat/multilingual-e5-base` | No disponible | No disponible | 768 | MIT | Hugging Face (intfloat) |

La diferencia clave del pack de BURHAN frente a los encoders genericos es que incluye indices precalculados para corpus concretos (Coran y hadices) y un formato binario documentado, lo que evita que el usuario tenga que construir el indice. Frente a `multilingual-e5-base`, el small cuantizado a int8 prioriza el tamano y la ejecucion en movil sobre la precision.

## Limitaciones y advertencias

- Los indices solo cubren Coran y determinados corpus de hadices en arabe, frances e ingles; no sirven para otros dominios sin reindexar.
- El rendimiento en la tarea propia es modesto: 46 % de aciertos en top-5 sobre 39 parafrasis, medido por el autor. Es una muestra pequena.
- La busqueda semantica complementa, no sustituye, a la busqueda lexical.
- El autor declara explicitamente que el modelo no constituye un aviso o dictamen religioso.
- Los vectores publicados no permiten reconstruir el texto fuente, pero las licencias de las fuentes (Tanzil CC BY 3.0, QuranEnc, HadeethEnc, Sunnah.com) exigen atribucion y pueden restringir la redistribucion del contenido mostrado en produccion.
- Los idiomas no incluidos (por ejemplo espanol) no estan garantizados por el autor, aunque el modelo base E5 sea multilingue.
- La cuantizacion int8 puede degradar ligeramente la calidad de los embeddings frente al modelo en float32; no se proporcionan datos de esa variacion.
- El paquete no genera texto ni razona: no debe usarse como modelo conversacional ni para tool calling.
- La fecha de publicacion es muy reciente y el repositorio no tiene descargas ni likes; no hay validacion externa publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zakariachirah/burhan-semantic-pack
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Texto del Coran (Tanzil): https://tanzil.net
- Traducciones del Coran (QuranEnc): https://quranenc.com
- Enciclopedia de hadices (HadeethEnc): https://hadeethenc.com
- Sahih al-Bukhari y Sahih Muslim (Sunnah.com): https://sunnah.com
