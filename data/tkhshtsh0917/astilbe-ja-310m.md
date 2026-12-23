# tkhshtsh0917/astilbe-ja-310m

## Resumen

astilbe-ja-310m es un modelo de recuperacion de informacion en japones basado en representaciones multi-vector (estilo ColBERT) y puntuacion por late interaction (MaxSim). Lo desarrolla el usuario de Hugging Face tkhshtsh0917 y se construye afinando cl-nagoya/ruri-v3-pt-310m, un encoder ModernBERT de 315 millones de parametros, al que se anade una proyeccion lineal de 768 a 128 dimensiones sin sesgo. El resultado es un recuperador que genera un vector de 128 dimensiones por cada token del texto, en lugar de un unico vector por documento.

El modelo resuelve el problema de la recuperacion de documentos japoneses con alta precision y coste de almacenamiento controlado: al puntuar con MaxSim token a token, captura coincidencias finas que los modelos densos de vector unico pierden, y admite compresion a int8 o indexado aproximado PLAID con 4 bits por componente sin degradar la media de nDCG@10. Su relevancia actual radica en que compite con modelos densos y multi-vector de tamano similar en el benchmark JMTEB-lite (media de 0.748 en 11 tareas de recuperacion a 512 tokens y 0.901 en 5 conjuntos de documentos largos leidos a 8.192 tokens), con licencia Apache 2.0 y sin requerir `trust_remote_code`.

Se distribuye como pesos safetensors de 314.611.968 parametros (2,5 GB de repositorio), se carga con `MultiVectorEncoder` de Sentence Transformers 6.3 o superior y esta orientado exclusivamente al idioma japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (cl-nagoya/ruri-v3-pt-310m) con proyeccion lineal 768 a 128 sin sesgo; representacion multi-vector con late interaction (MaxSim, estilo ColBERT) |
| Parametros totales | 314.611.968 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Consultas: 256 tokens. Documentos: 512 tokens por defecto, configurable hasta 8.192 mediante `model[0].document_length` |
| Tipos de cuantizacion | Vectores int8 (aprox. 51 % de los bytes de float16); indexado aproximado PLAID con 4 bits por componente; reduccion de vectores por clustering Ward (no recomendada a un tercio) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte del encoder ModernBERT cl-nagoya/ruri-v3-pt-310m (315 millones de parametros) y le anade una proyeccion lineal de 768 a 128 dimensiones sin sesgo. Cada token del texto, incluidos el prompt y los tokens especiales, produce un vector unitario de 128 dimensiones. La similitud entre consulta y documento se calcula con MaxSim: para cada token de la consulta se toma su mejor coseno con algun token del documento y se suman esos valores. Los prompts `検索クエリ: ` y `検索文書: ` estan registrados como `query` y `document` y los anaden automaticamente `encode_query` y `encode_document`.

El ajuste fino utiliza tres conjuntos de datos: cl-nagoya/ruri-v3-dataset-ft (120.184 filas en el fichero empleado, frente a las aproximadamente 632.000 del afinado de ruri-v3-310m), hpprc/mqa-ja y hotchpotch/JFWIR. La model card indica que las filas de entrenamiento no contienen texto derivado de MS MARCO y proceden de conjuntos cuyas tarjetas no prohiben el uso comercial; tambien incluyen los conjuntos de entrenamiento de MIRACL y Mr. TyDi. El entrenamiento se realizo con Sentence Transformers 6.3.0, transformers 5.27.1 y PyTorch 2.15.0, a una longitud de 512 tokens, y el codigo esta publicado en el repositorio tkhshtsh0917/astilbe v0.2.0. Los pesos corresponden a la version 0.2.0 y sus vectores no son compatibles con los de la version 0.1.0: un indice construido con 0.1.0 debe reconstruirse.

## Capacidades

- Recuperacion de informacion en japones mediante representaciones multi-vector con late interaction (MaxSim).
- Generacion de un vector unitario de 128 dimensiones por token, incluidos prompt y tokens especiales.
- Procesamiento de documentos largos de hasta 8.192 tokens configurando `document_length`.
- Puntuacion de relevancia consulta-documento con `model.similarity`.
- Integracion con Sentence Transformers mediante `MultiVectorEncoder` sin `trust_remote_code`.
- Compresion de indices: cuantizacion int8 de vectores y indexado aproximado PLAID con 4 bits por componente.
- Combinacion con modelos dispersos (por ejemplo, muscari-ja-310m-sae) para mejorar la recuperacion a 512 tokens.
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun las etiquetas del Hub.
- No dispone de generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo de extraccion de caracteristicas.

## Casos de uso

- Busqueda documental en japones: indexar un corpus con `encode_document` y recuperar con `encode_query` puntuando por MaxSim; la precision token a token es adecuada para consultas cortas sobre articulos, FAQ y paginas web.
- Preguntas frecuentes de administracion publica: el modelo se evaluo en JaGovFaqs (nDCG@10 de 0.742), por lo que sirve para portales institucionales, aunque conviene validar esta tarea frente a alternativas densas.
- Recuperacion aumentada en generacion (RAG) sobre documentacion tecnica larga: con `document_length` a 8.192 tokens obtiene una media de 0.901 en los cinco conjuntos largos de JMTEB-lite, lo que permite indexar informes y articulos cientificos sin trocearlos.
- Busqueda academica en revistas japonesas: los conjuntos NLP Journal (title-abs, title-intro, abs-intro, abs-article) forman parte de la evaluacion, de modo que el modelo esta ajustado para emparejar titulos y resumenes con articulos completos.
- Despliegue con presupuesto de memoria reducido: la cuantizacion int8 conserva las medias de nDCG@10 con aproximadamente el 51 % de los bytes de float16, y un indice PLAID de 4 bits por componente mantiene 0.749 frente a 0.748 con puntuacion exacta usando cerca del 32 % de los bytes.
- Recuperacion hibrida: combinar la puntuacion del modelo con una decima parte de la puntuacion escalada de muscari-ja-310m-sae eleva la media a 0.762 en textos de 512 tokens.
- Filtrado y deduplicacion de corpus japoneses: la similitud MaxSim entre pares de textos permite detectar documentos casi duplicados o medir relevancia tematica en pipelines de curación de datos.

## Benchmarks y rendimiento

Los datos publicados son medias de nDCG@10 sobre los conjuntos de prueba de JMTEB-lite.

| Tarea o conjunto | astilbe-ja-310m | Referencia |
|---|---|---|
| Media en 11 tareas de recuperacion (512 tokens) | 0.748 (rango 0.743-0.751 en tres semillas) | mLateOn 0.735; Sazanami-ColBERT-310m 0.731; ruri-v3-310m 0.738 |
| Media en 5 conjuntos largos (8.192 tokens) | 0.901 (rango 0.891-0.901 en semillas) | mLateOn 0.895; Sazanami-ColBERT-310m 0.886; muscari-ja-310m-sae 0.857 |
| JaGovFaqs | 0.742 | ruri-v3-310m 0.773; Sazanami-ColBERT-310m 0.782 |
| Mintaka | 0.287 | ruri-v3-310m 0.336 |
| MultiLongDoc (512 tokens) | 0.300 (rango 0.285-0.341 en semillas) | ruri-v3-310m 0.359 |
| MultiLongDoc (8.192 tokens) | 0.668-0.725 en semillas | mLateOn 0.734 |
| Hibrido con muscari-ja-310m-sae (512 tokens) | 0.762 | No disponible |
| Indice PLAID 4 bits (512 tokens) | 0.749 | Exacto: 0.748 |

Las 11 tareas de recuperacion a 512 tokens son Jaqket, Mr. TyDi, MIRACL, Mintaka, JaGovFaqs, JaCWIR, NLP Journal title-abs, title-intro, abs-intro, abs-article y MultiLongDoc. Los 5 conjuntos largos son Jaqket, NLP Journal title-intro, abs-intro, abs-article y MultiLongDoc. La model card advierte que la ventaja sobre ruri-v3-310m depende de una sola tarea, JaCWIR, y que los datos de entrenamiento difieren entre los modelos comparados.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 314,6 millones de parametros; en float16 los pesos ocupan aproximadamente 0,63 GB y en bfloat16 lo mismo, por lo que el consumo total con activaciones y lotes pequenos se mantiene por debajo de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; resultan adecuadas RTX 3060, RTX 4060, RTX 4090, A100 y H100. Para indexacion a gran escala conviene A100 u H100 por el mayor ancho de banda de memoria.
- Cabe en GPU de consumo: si, en tarjetas consumer desde 4 GB de VRAM.
- Opciones de despliegue: Sentence Transformers 6.3 o superior con `MultiVectorEncoder`, text-embeddings-inference y endpoints compatibles con el Hub. No se menciona soporte de llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Almacenamiento del indice: los vectores int8 ocupan aproximadamente el 51 % de los bytes de float16 y un indice PLAID de 4 bits por componente cerca del 32 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 medio (11 tareas, 512 tokens) | nDCG@10 medio (5 conjuntos largos, 8.192 tokens) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| astilbe-ja-310m | 314,6 M | 256 consulta / 512 documento (hasta 8.192) | 0.748 | 0.901 | Apache 2.0 | Hugging Face, sentence-transformers |
| mLateOn | No disponible | No disponible | 0.735 | 0.895 | No disponible | No disponible |
| Sazanami-ColBERT-310m | 310 M (segun nombre) | No disponible | 0.731 | 0.886 | No disponible | No disponible |
| cl-nagoya/ruri-v3-310m | 310 M (segun nombre) | No disponible | 0.738 | No disponible | No disponible | Hugging Face |
| muscari-ja-310m-sae | 310 M (segun nombre) | No disponible | No disponible | 0.857 | No disponible | Hugging Face |

La model card senala que los datos de entrenamiento difieren: Sazanami-ColBERT-310m uso una traduccion japonesa de MS MARCO, mLateOn lista MIRACL y MLDR, y ruri-v3-310m se afino con unas 632.000 filas de ruri-v3-dataset-ft frente a las 120.184 de este modelo.

## Limitaciones y advertencias

- Solo soporta japones; no hay evaluacion ni soporte declarado para otros idiomas.
- Rendimiento inferior a alternativas en JaGovFaqs (0.742 frente a 0.773 de ruri-v3-310m y 0.782 de Sazanami-ColBERT-310m), Mintaka (0.287 frente a 0.336) y MultiLongDoc a 512 tokens (0.300 frente a 0.359).
- En MultiLongDoc a 8.192 tokens la variabilidad entre semillas es amplia (0.668-0.725) y queda por debajo de mLateOn (0.734).
- La ventaja sobre ruri-v3-310m en la media de 512 tokens depende de una unica tarea, JaCWIR.
- Los vectores de la version 0.2.0 no son compatibles con los de 0.1.0: cualquier indice previo debe reconstruirse.
- La reduccion de vectores a un tercio mediante clustering Ward degrada las medias en 0.062 y 0.043 y no se recomienda; a la mitad, JaGovFaqs cae 0.049.
- La combinacion con el modelo disperso muscari-ja-310m-sae mejora a 512 tokens pero empeora la media a 8.192 tokens.
- El codigo de entrenamiento se verifico contra los scripts ejecutados, pero no se volvio a ejecutar en GPU, segun la propia model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los conjuntos de datos de ajuste fino (ruri-v3-dataset-ft, mqa-ja, JFWIR) antes de un despliegue en produccion.
- No es un modelo generativo: no produce texto ni responde preguntas, solo genera representaciones para recuperacion.
- El modelo tiene 42 descargas y 0 likes en el Hub, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/astilbe-ja-310m
- Pesos de la version anterior (v0.1.0): https://huggingface.co/tkhshtsh0917/astilbe-ja-310m/tree/v0.1.0
- Repositorio de codigo astilbe v0.2.0: https://github.com/tkhshtsh0917/astilbe/tree/v0.2.0
- Documentacion: https://tkhshtsh0917.github.io/astilbe/
- Changelog: https://github.com/tkhshtsh0917/astilbe/blob/v0.2.0/CHANGELOG.md
- Guia de reproduccion del entrenamiento: https://github.com/tkhshtsh0917/astilbe/blob/v0.2.0/docs/reproduce.md
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- Modelo disperso complementario: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Conjunto de datos cl-nagoya/ruri-v3-dataset-ft: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Conjunto de datos hpprc/mqa-ja: https://huggingface.co/datasets/hpprc/mqa-ja
- Conjunto de datos hotchpotch/JFWIR: https://huggingface.co/datasets/hotchpotch/JFWIR
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
