# temp-anon/fasttext-lid176-sinhala-script-lid-rehearsal

## Resumen

fastText LID-176 es un clasificador de identificacion de idioma (LID) basado en fastText, desarrollado originalmente por Facebook AI Research. Este checkpoint concreto es un ajuste fino realizado por un autor anonimo (temp-anon) sobre el modelo base, orientado a un problema muy especifico: separar sinhala, pali y sanscrito cuando estan escritos en escritura sinhala. El modelo base tiende a etiquetar las tres lenguas como sinhala, y este ajuste corrige esa confusion.

El modelo resuelve una tarea de clasificacion de texto multilingue con 11 etiquetas de salida: las tres lenguas objetivo en escritura sinhala (sin_Sinh, pli_Sinh, san_Sinh) y ocho lenguas de replay (san_Deva, eng_Latn, tam_Taml, hin_Deva, ben_Beng, arb_Arab, fra_Latn, deu_Latn). Se entreno con un regimen de rehearsal, mezclando datos objetivo con datos de las lenguas de replay para preservar el rendimiento del modelo base.

Es relevante por su caracter especializado: la desambiguacion entre lenguas que comparten escritura es un caso dificil para los LID genericos, y este modelo reporta una precision de 0,9984 en su conjunto de test objetivo con intervalos de confianza bootstrap al 95%. El repositorio ocupa 0,1 GB y la libreria asociada es PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fastText (clasificador lineal con embeddings de n-gramas de caracteres) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (fastText procesa texto de longitud variable sin ventana fija) |
| Tipos de cuantizacion | no disponible (formato binario nativo de fastText) |
| Idiomas soportados | si, pi, sa, en, ta, hi, bn, ar, fr, de (etiquetas de salida: sin_Sinh, pli_Sinh, san_Sinh, san_Deva, eng_Latn, tam_Taml, hin_Deva, ben_Beng, arb_Arab, fra_Latn, deu_Latn) |
| Licencia | cc-by-sa-3.0 (heredada del modelo base) |
| Formato de pesos | binario de fastText (lid.176.bin ajustado); repositorio de 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es fastText LID-176, un clasificador lineal sobre representaciones bag-of-n-grams de caracteres. No es un transformer ni un modelo generativo: produce directamente una distribucion de probabilidad sobre etiquetas de idioma. Este checkpoint hereda la estructura del modelo base y anade las etiquetas que este carecia (las variantes en escritura sinhala), manteniendo las etiquetas originales de salida.

El entrenamiento siguio un regimen de rehearsal: los datos objetivo (sinhala, pali y sanscrito en escritura sinhala) se mezclaron con datos de las ocho lenguas de replay provenientes de OpenLID-v2. La seleccion de hiperparametros uso semilla 42, una rejilla de learning rate [0,1, 0,5, 2,0] y hasta 3 epocas, con metrica de seleccion macro_all sobre validacion (0,9897). Se eligio lr 2,0 y epoca 3. El conjunto de entrenamiento tuvo 231.979 filas y el de validacion 28.999. La regla de seleccion fue maxima metrica de validacion, con desempate por menor lr y luego epoca mas temprana.

## Capacidades

- Identificacion de idioma a nivel de texto o fragmento, con salida de etiqueta y confianza.
- Desambiguacion de sinhala, pali y sanscrito cuando comparten escritura sinhala.
- Clasificacion de ocho lenguas adicionales de replay: sanscrito en devanagari, ingles, tamil, hindi, bengali, arabe, frances y aleman.
- Salida de etiquetas en formato BCP-47 con sufijo de escritura (por ejemplo, sin_Sinh).
- Predicciones sin restriccion (unrestricted), es decir, el modelo puede asignar cualquier etiqueta de su conjunto.
- Procesamiento rapido y ligero, adecuado para grandes volumenes de texto.
- Requiere normalizacion de entrada segun la funcion lidpipe.text.normalise: NFC, eliminacion de caracteres invisibles salvo ZWJ/ZWNJ y colapso de espacios en blanco.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento linguistico en pipelines de NLP: clasificar documentos entrantes para dirigirlos al modelo de procesamiento adecuado (por ejemplo, separar textos en sinhala de textos en pali o sanscrito antes de aplicar un analizador morfologico especifico).
- Curaduria de corpus para investigacion en lenguas clasicas: filtrar grandes colecciones de textos budistas o literarios escritos en escritura sinhala para separar las tres lenguas y construir subcorpus etiquetados de forma fiable.
- Preprocesamiento de motores de traduccion o TTS: detectar el idioma real de un fragmento antes de invocar un modelo de traduccion, evitando que textos en pali o sanscrito se traduzcan erroneamente como sinhala.
- Moderacion y analisis de contenido multilingue: clasificar comentarios o publicaciones en plataformas que operan en el sur de Asia, donde conviven varias lenguas y escrituras.
- Indexacion y busqueda documental: asignar metadatos de idioma a documentos para habilitar busquedas filtradas por lengua en repositorios academicos o bibliotecas digitales.
- Evaluacion de calidad de datos de entrenamiento: auditar datasets multilingues para verificar que las muestras etiquetadas como sinhala, pali o sanscrito corresponden realmente a la lengua declarada.
- Investigacion en identificacion de idioma: servir como linea base o componente de comparacion en estudios sobre LID en lenguas de baja recursos y escrituras compartidas.

## Benchmarks y rendimiento

Resultados reportados en la model card. Los conjuntos hibridos usan las filas propias de cada benchmark para las etiquetas de replay, sustituyendo las filas en escritura sinhala por el split de test objetivo. Los valores son estimaciones puntuales con intervalos de confianza bootstrap al 95%.

| Conjunto de evaluacion | n | Accuracy | Macro-F1 (11) | Macro-F1 (objetivo 3) | Macro-F1 (replay 8) |
|---|---|---|---|---|---|
| Test objetivo (sinhala/pali/sanscrito) | 18982 | 0,9984 [0,9977, 0,9989] | 0,9979 [0,9969, 0,9988] | 0,9979 [0,9969, 0,9988] | n/a |
| FLORES+ hibrido | 27078 | 0,9986 [0,9982, 0,9990] | 0,9988 [0,9983, 0,9993] | 0,9979 [0,9969, 0,9987] | 0,9992 [0,9985, 0,9997] |
| CommonLID hibrido | 89874 | 0,9771 [0,9762, 0,9782] | 0,9771 [0,9755, 0,9787] | 0,9979 [0,9969, 0,9987] | 0,9693 [0,9672, 0,9714] |
| WiLI-2018 hibrido | 22469 | 0,9943 [0,9933, 0,9953] | 0,9819 [0,9783, 0,9853] | 0,9979 [0,9969, 0,9987] | 0,9750 [0,9699, 0,9800] |

## Requisitos de hardware

- El repositorio ocupa 0,1 GB, por lo que el modelo cabe holgadamente en memoria RAM de cualquier equipo moderno.
- No requiere GPU para inferencia; puede ejecutarse en CPU con latencia muy baja gracias a la naturaleza lineal de fastText.
- GPU recomendadas: no aplica; cualquier GPU es suficiente si se desea acelerar el procesamiento por lotes, pero no es necesaria.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (servidores modestos, contenedores, dispositivos edge).
- Opciones de despliegue: la libreria fastText nativa, el loader lidpipe.models.load del repositorio de codigo asociado, o envoltorios propios sobre el binario. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no se publican cifras concretas en la informacion disponible; por la arquitectura fastText se espera un throughput alto en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Etiquetas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastText LID-176 (base) | fastText | 176 idiomas | longitud variable | cc-by-sa-3.0 | publico (dl.fbaipublicfiles.com) |
| Este checkpoint (rehearsal) | fastText ajustado | 11 etiquetas (3 objetivo + 8 replay) | longitud variable | cc-by-sa-3.0 | Hugging Face |
| Modelos LID basados en transformers (por ejemplo, GlotLID) | transformer | cientos de idiomas | limitado por ventana | variable | Hugging Face |

La comparacion con alternativas basadas en transformers no puede establecerse con numeros porque la informacion proporcionada no incluye resultados de esos modelos en los mismos conjuntos. El modelo base fastText LID-176 es el referente directo: este checkpoint lo especializa anadiendo etiquetas en escritura sinhala que el base no distingue.

## Limitaciones y advertencias

- Es un clasificador de idioma, no un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- El rendimiento cae en el conjunto CommonLID hibrido (accuracy 0,9771), lo que sugiere sensibilidad a la distribucion y dominio de los datos de entrada.
- Las metricas de los conjuntos hibridos combinan filas de benchmarks externos con el split de test objetivo, por lo que no son directamente comparables con evaluaciones puramente externas.
- Riesgo de confusion en fragmentos muy cortos o con mezcla de lenguas, comun en todos los LID.
- La licencia cc-by-sa-3.0 impone compartir bajo la misma licencia las obras derivadas y exige atribucion; conviene revisar las implicaciones para uso comercial.
- El autor figura como anonimo y el modelo tiene muy pocas descargas (23) y ningun like, lo que reduce la evidencia de validacion independiente.
- La seleccion de hiperparametros se hizo sobre un unico split de validacion con una rejilla pequena (tres learning rates, tres epocas), lo que limita la robustez de la eleccion.
- Requiere normalizacion de texto especifica (NFC, eliminacion de caracteres invisibles salvo ZWJ/ZWNJ, colapso de espacios); omitirla puede degradar las predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/temp-anon/fasttext-lid176-sinhala-script-lid-rehearsal
- Codigo del proyecto: https://anonymous.4open.science/r/Sinhala-LangID/
- Modelo base fastText LID-176: https://dl.fbaipublicfiles.com/fasttext/supervised-models/lid.176.bin
- OpenLID-v2 (datos de replay): no disponible en la informacion proporcionada
- Paper citado (benchmark de LID en escritura sinhala): no disponible como enlace directo en la informacion proporcionada
