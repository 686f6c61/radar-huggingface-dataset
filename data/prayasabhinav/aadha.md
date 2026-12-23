# prayasabhinav/aadha

## Resumen

aadha es un modelo de clasificación de texto en inglés desarrollado por prayasabhinav, construido como un ajuste fino de `microsoft/MiniLM-L12-H384-uncased` con una nueva cabeza de clasificación de cuatro clases. Su tarea es asignar a cada frase una de cuatro marcas numéricas: 0 (ruido no deseado), 1 (ruido bueno, escritura con abstracción o capas de significado), 2 (historia, significado llano) y 3 (moneda común, frase hecha o dicho en circulación). El modelo no genera texto: solo emite una etiqueta por frase, y es el código de la aplicación el que interpreta esas marcas.

Se trata de un ejemplo de lo que el autor denomina NSMnum (Narrow Small Model [numerating]), una categoría de modelos pequeños con una respuesta estrecha y acotada. El modelo tiene 33 millones de parámetros y un tamaño de repositorio de 0,1 GB, lo que lo hace muy ligero para inferencia en CPU o GPU de consumo. Su relevancia actual es limitada fuera de su nicho: es una herramienta de análisis estilístico de escritura, no un modelo de propósito general, y su uso principal es el proyecto `teetar aadhi bater`, construido sobre él.

La versión publicada corresponde a la última servida en producción (*o4x3* con el adaptador *reflect*), activa entre el 3 y el 9 de noviembre de 2026. Las etiquetas de entrenamiento provienen de la lectura de Claude sobre las filas de datos, según indica el autor, y las filas de entrenamiento no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), base MiniLM-L12-H384-uncased con cabeza de clasificación de 4 clases |
| Parametros totales | 33 millones (según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens por frase (límite de lectura indicado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 para los pesos; AGPL-3.0 para el código del proyecto |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/MiniLM-L12-H384-uncased`, un encoder BERT de 12 capas y dimensión oculta 384, al que se añade una nueva cabeza de clasificación de cuatro salidas. El entrenamiento se realizó en tres pasadas con tasa de aprendizaje 5e-5, tamaño de batch 16 y tres semillas cuyos pesos se promediaron en uno solo (técnica conocida como *souping*). Las frases se leen hasta 96 tokens.

Las filas de entrenamiento se generaron con scripts del repositorio (`gen.py` y los constructores de filas asociados) y `train.py` entrena cada brazo del modelo. El adaptador *reflect* es un adaptador LoRA entrenado con `adapter.py` sobre el modelo base, orientado a piezas argumentativas o reflexivas. Las etiquetas de entrenamiento son la lectura de Claude sobre las filas, aceptada por el autor, y no las claves propias del autor. Las filas de entrenamiento no se han liberado.

## Capacidades

- Clasificación de frases en inglés en cuatro categorías discretas (0 a 3) según el tipo de escritura.
- Detección de escritura abstracta o con capas de significado (*the good noise*).
- Detección de frases hechas y dichos en circulación (*common coin*).
- Detección de ruido decorativo o sin sustento (*unwanted noise*).
- Distinción de significado llano (*story*).
- Variante *reflect* (adaptador LoRA) para piezas argumentativas o reflexivas.
- No genera texto: solo emite una marca por frase.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingües: solo inglés.
- Sin visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Análisis estilístico de textos literarios: el modelo marca cada frase de una pieza y el código agregado muestra la distribución de marcas, como en el ejemplo de la página *Music* (2023) del autor, donde el lector plano marcó 78 frases como *story*, 1 como *common coin* y 1 como *unwanted noise*.
- Detección de frases hechas en edición: filtrar *common coin* permite señalar clichés y dichos en un borrador antes de publicar.
- Control de calidad de contenido generado: marcar *unwanted noise* ayuda a localizar relleno decorativo o frases sin sustento en textos producidos automáticamente.
- Análisis de discurso argumentativo: con el adaptador *reflect* se pueden marcar piezas reflexivas y comparar la proporción de *the good noise* frente a *story*.
- Investigación en estilometría: como clasificador ligero de 33 millones de parámetros, sirve para experimentos de etiquetado estilístico a escala con coste computacional mínimo.
- Integración en pipelines de edición: al ser un modelo de 0,1 GB y 33 millones de parámetros, puede ejecutarse en CPU o en GPU de consumo dentro de un flujo de revisión de textos por lotes.
- Evaluación comparativa de lectores: el proyecto permite elegir entre el lector plano y el adaptador *reflect*, de modo que un usuario puede contrastar ambas lecturas sobre el mismo documento.

## Benchmarks y rendimiento

| Conjunto | Resultado | Notas |
|---|---|---|
| Conjunto de test interno (182 frases, 4 marcas) | 176 de 182 correctas | Frases escritas para el test; Claude las marcó según las definiciones del autor, con correcciones del autor; el mismo conjunto ayudó a elegir esta versión |
| Escritura marcada a ciegas | sin cifra | El autor indica que aún no hay figura |
| Tamaño y velocidad | 33 millones de parámetros, 133 MB | La model card menciona "about 4 milli..." (dato truncado en la información disponible) |

El propio autor advierte que la cifra de 176/182 refleja lo que el modelo fue hecho para hacer y no su rendimiento sobre escritura que no ha visto. No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 33 millones de parámetros y 133 MB de pesos, la inferencia cabe holgadamente en cualquier GPU de consumo y en CPU.
- GPU recomendadas: cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: transformers (librería indicada), text-embeddings-inference (etiqueta del repo), endpoints compatibles; el autor menciona `pip install torch transformers peft` y un script `use.py`.
- Latencia y throughput estimados: no disponible; la model card solo indica "about 4 milli..." sin completar la unidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aadha | 33 M | 96 tokens por frase | Clasificación en 4 marcas estilísticas | CC BY 4.0 (pesos), AGPL-3.0 (código) | Hugging Face |
| microsoft/MiniLM-L12-H384-uncased | ~33 M | 512 tokens (modelo base) | Modelo base de lenguaje (encoder) | MIT (según el modelo base) | Hugging Face |
| Clasificadores de sentimiento basados en MiniLM | ~33 M | 512 tokens | Clasificación binaria o multiclase de sentimiento | variable | Hugging Face |

La comparación directa con otros clasificadores estilísticos de cuatro clases no está disponible en la información proporcionada. El modelo base MiniLM-L12-H384-uncased es el referente más cercano por tamaño y arquitectura, pero su tarea es distinta: es un encoder preentrenado sin cabeza de clasificación específica para estas cuatro marcas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado con etiquetas de Claude sobre filas generadas por scripts, puede heredar sesgos del etiquetador y de las definiciones del autor.
- Riesgo de alucinación: no aplica en el sentido habitual, porque el modelo no genera texto; el riesgo es de clasificación errónea en frases ambiguas.
- Limitaciones de contexto: solo lee hasta 96 tokens por frase, por lo que frases más largas quedan truncadas.
- Limitaciones de idioma: solo inglés; no hay soporte para castellano ni otros idiomas.
- Restricciones de licencia: los pesos son CC BY 4.0 (uso comercial permitido con atribución); el código del proyecto es AGPL-3.0, lo que impone obligaciones de copyleft si se integra en un servicio.
- Caveat de producción: la única métrica publicada (176/182) proviene de un conjunto de test interno que también se usó para elegir la versión, por lo que no es una estimación fiable de generalización. No hay cifra sobre escritura marcada a ciegas.
- Las filas de entrenamiento no se han liberado, lo que dificulta la reproducibilidad y la auditoría del modelo.
- El modelo fue retirado del servicio el 9 de noviembre de 2026; la versión publicada corresponde a la última servida.
- La información sobre latencia y throughput está truncada en la model card ("about 4 milli..."), por lo que no puede citarse una cifra completa.

## Enlaces

- Hugging Face: https://huggingface.co/prayasabhinav/aadha
- Modelo base: https://huggingface.co/microsoft/MiniLM-L12-H384-uncased
- Repositorio GitHub: https://github.com/syntax-context/aadha
- Releases: https://github.com/syntax-context/aadha/releases/latest
- Licencia del código: https://github.com/syntax-context/aadha/blob/main/LICENSE
- Proyecto SYNTAX: https://syntax.prayasabhinav.net
- Página NSMnum: https://syntax.prayasabhinav.net/nsmnum/
- Constructor ungli: https://ungli.syntax.prayasabhinav.net/#aadha
