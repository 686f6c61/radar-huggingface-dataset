# prayasabhinav/aadha

## Resumen

aadha es un modelo de clasificación de texto de tipo encoder, derivado de `microsoft/MiniLM-L12-H384-uncased`, desarrollado por prayasabhinav. Su función es asignar a cada frase una de cuatro marcas discretas (0: ruido no deseado, 1: "el buen ruido", 2: historia, 3: "moneda común"), sin generar texto: es un clasificador de cuatro vías que actúa como lector de frases para una herramienta de análisis de escritura llamada *teetar aadhi bater*. El modelo se enmarca en una categoría propia del autor, los NSMnum (Narrow Small Model, numerating), caracterizados por dar respuestas cerradas en lugar de texto libre.

Con 33,4 millones de parámetros, un contexto de 96 tokens por frase y licencia CC BY 4.0 para los pesos, aadha es un modelo muy pequeño orientado a una tarea de nicho: etiquetar oraciones según su grado de abstracción, si son frases hechas o si carecen de sustancia. Es relevante como ejemplo de modelo ultraespecializado y de bajo coste computacional que puede ejecutarse en cualquier entorno, incluido CPU, y como caso de estudio de destilación de criterios de anotación (las etiquetas de entrenamiento provienen de lecturas de Claude, según indica la model card).

La versión publicada corresponde a la última servida en producción (*o4x3* con el adaptador *reflect*), activa del 3 al 9 de noviembre de 2026. El modelo no genera texto ni razona: solo emite una marca, y es el código de la aplicación el que interpreta esas marcas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), basado en MiniLM-L12-H384-uncased con cabeza de clasificación de 4 clases |
| Parámetros totales | 33.361.540 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens por frase |
| Tipos de cuantización | no disponible (pesos safetensors en fp32; cuantización no documentada) |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 (pesos); el código del repositorio es AGPL-3.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

aadha parte de `microsoft/MiniLM-L12-H384-uncased`, un encoder BERT de 12 capas y 384 dimensiones ocultas, al que se le añade una nueva cabeza de clasificación de cuatro vías. El entrenamiento consistió en tres pasadas con tasa de aprendizaje 5e-5 y tamaño de lote 16, sobre tres semillas cuyos pesos se promedian en uno solo (técnica de *souping*). Las frases se truncan a 96 tokens. Los scripts de generación de filas (`gen.py` y los constructores de filas) y el de entrenamiento (`train.py`) están en el repositorio; el adaptador *reflect* es un adaptador LoRA entrenado con `adapter.py` sobre el lector base.

Las etiquetas de entrenamiento son la lectura de Claude sobre las filas generadas, según declara el autor, no sus propias claves. Los conjuntos de test fueron anotados manualmente por el autor antes del entrenamiento. Las filas de entrenamiento no se publican. La innovación principal no es arquitectónica sino de enfoque: un modelo diminuto que destila un criterio de anotación subjetivo y lo convierte en una señal numérica reproducible, con dos lectores (base y *reflect*) que el usuario elige manualmente.

## Capacidades

- Clasificación de frases en cuatro categorías: 0 (ruido no deseado), 1 (buen ruido: abstracción, analogía, significado estratificado), 2 (historia: significado llano) y 3 (moneda común: frases hechas o paremias en circulación).
- Procesamiento frase a frase, con truncamiento a 96 tokens.
- Dos modos de lectura: el lector base y el adaptador *reflect*, orientado a textos argumentativos o reflexivos.
- No genera texto: la salida es siempre una de las cuatro marcas.
- No soporta tool calling, agentes, razonamiento multi-paso ni visión.
- Capacidad multilingüe limitada al inglés.
- Integración con la librería transformers y con text-embeddings-inference; compatible con endpoints.

## Casos de uso

- Análisis estilístico de manuscritos: pasar cada frase de un texto por aadha para obtener la distribución de marcas y detectar proporciones anómalas de frases hechas o de ruido, útil en edición literaria y revisión de estilo.
- Filtrado de contenido decorativo en corpus: marcar y descartar oraciones clasificadas como ruido no deseado antes de alimentar pipelines de datos o de entrenamiento.
- Detección de clichés y frases hechas: identificar oraciones etiquetadas como moneda común en textos generados o traducidos, para su reescritura.
- Herramienta de escritura asistida: integrar el modelo en un editor que resalte frases abstractas o vacías y sugiera revisión, con el código de la aplicación decidiendo la presentación.
- Investigación sobre estilometría: usar las marcas como variable cuantitativa en estudios de estilo, comparando el perfil de distintos autores o géneros.
- Evaluación de textos generados por LLM: medir la proporción de frases hechas y de ruido en salidas de modelos generativos como indicador indirecto de calidad estilística.
- Despliegue en entornos con recursos mínimos: al tener 33 millones de parámetros, puede ejecutarse en CPU o en GPUs de gama baja para procesar lotes grandes de frases con bajo coste.

## Benchmarks y rendimiento

| Métrica | Resultado | Referencia de comparación | Conjunto de test |
|---|---|---|---|
| Todas las frases | 576 de 603 marcadas igual que el autor | Haiku 441, Sonnet 456 | 603 frases anotadas el 30 de octubre de 2026; versión anterior, no la publicada |
| El buen ruido (detección) | 62 de 72 encontradas | Haiku 72, Sonnet 67 | Las mismas 603 frases, misma versión anterior |
| Marcas presentes | 176 de 182 correctas | no disponible | Conjuntos anotados bajo las marcas presentes (datos incompletos en la información disponible) |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. Los datos anteriores corresponden a una versión anterior del modelo, no a la publicada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (33 millones de parámetros); en la práctica cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs de consumo como GTX 1650 o superiores, y en cualquier A100/H100 sin aprovechar su capacidad.
- Cabe en cualquier GPU de consumo, incluidas las integradas, y en entornos sin GPU.
- Opciones de despliegue: transformers (con torch y peft para el adaptador *reflect*), text-embeddings-inference, y cualquier servidor compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en CPU para lotes de frases.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aadha | 33,4 M | 96 tokens | Clasificación de 4 clases | CC BY 4.0 (pesos), AGPL-3.0 (código) | Hugging Face |
| microsoft/MiniLM-L12-H384-uncased | 33,4 M | 512 tokens | Modelo base encoder | MIT | Hugging Face |
| Modelos de clasificación de estilo (p. ej. clasificadores de toxicidad o de calidad) | Variable | Variable | Clasificación binaria o multietiqueta | Variable | Hugging Face |

No se dispone de comparaciones directas con modelos de la misma tarea específica en la información proporcionada; la categoría NSMnum es propia del autor y no tiene equivalentes públicos documentados.

## Limitaciones y advertencias

- Sesgos de anotación: las etiquetas de entrenamiento provienen de la lectura de Claude, según declara el autor, lo que introduce el sesgo del modelo anotador en el criterio aprendido.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificación errónea en frases ambiguas o fuera de distribución.
- Limitación de contexto: solo 96 tokens por frase; frases más largas se truncan, lo que puede alterar la marca.
- Solo inglés: no se ha entrenado ni evaluado en otros idiomas.
- Licencia: los pesos son CC BY 4.0 (permite uso comercial con atribución), pero el código del repositorio es AGPL-3.0, lo que impone obligaciones de copyleft si se usa el código en un servicio en red.
- Las filas de entrenamiento no se publican, lo que dificulta la reproducibilidad completa.
- Los resultados de benchmarks corresponden a una versión anterior, no a la publicada.
- El modelo no genera texto ni razona: cualquier interpretación de las marcas depende del código de la aplicación, no del modelo.
- Uso en producción: la herramienta original fue retirada el 9 de noviembre de 2026; el modelo se publica como pieza aislada sin garantía de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prayasabhinav/aadha
- Modelo base: https://huggingface.co/microsoft/MiniLM-L12-H384-uncased
- Repositorio de código: https://github.com/syntax-context/aadha
- Releases: https://github.com/syntax-context/aadha/releases/latest
- Licencia del código: https://github.com/syntax-context/aadha/blob/main/LICENSE
- Página del proyecto NSMnum: https://syntax.prayasabhinav.net/nsmnum/
- Herramienta ungli: https://ungli.syntax.prayasabhinav.net/#aadha
- Proyecto SYNTAX: https://syntax.prayasabhinav.net/
