# temp-anon/openlid-v3-sinhala-script-lid-target-only

## Resumen

OpenLID-v3 sinhala-script LID (target-only) es un ajuste fino del modelo de identificacion de idiomas HPLT/OpenLID-v3, publicado por un autor anonimo bajo el identificador temp-anon. Su proposito concreto es resolver un fallo conocido del modelo base: OpenLID-v3 etiqueta como sinhala todo el texto escrito en alfabeto sinhala, sin distinguir entre sinhala propiamente dicho, pali y sanscrito cuando estos se transcriben en dicho alfabeto. Este checkpoint separa las tres clases (sin_Sinh, pli_Sinh, san_Sinh) manteniendo el resto de etiquetas del modelo original.

El modelo es un clasificador de texto basado en fastText, heredado del checkpoint HPLT/OpenLID-v3 (revision 6b9560483e17e42f48d86cebf22b4b58dffeaa70), y se distribuye en formato binario de fastText (model.bin) con un repositorio de 1,2 GB. La adaptacion se hizo en regimen target-only, es decir, entrenando unicamente con datos de sinhala, pali y sanscrito, sin reentrenar el resto de idiomas, lo que preserva el comportamiento del modelo base en las demas lenguas.

Es relevante para pipelines de limpieza y curaduria de corpus multilingues que trabajan con textos budistas, literatura clasica o documentos historicos del sur de Asia, donde la confusion entre estas tres lenguas en alfabeto sinhala degrada la calidad de los filtros de idioma. Las cifras reportadas por el autor son muy altas en el conjunto de test objetivo (exactitud 0,9995) y en FLORES+ hibrido (0,9983), con un rendimiento mas modesto en CommonLID hibrido (0,9003).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fastText (clasificador lineal con representaciones de n-gramas de subpalabras) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (fastText procesa la entrada como bolsa de n-gramas, sin ventana definida) |
| Tipos de cuantizacion | no disponible (formato binario nativo de fastText; no se documentan variantes cuantizadas) |
| Idiomas soportados | si, pi, sa, en, ta, hi, bn, ar, fr, de (etiquetas: sin_Sinh, pli_Sinh, san_Sinh, san_Deva, eng_Latn, tam_Taml, hin_Deva, ben_Beng, arb_Arab, fra_Latn, deu_Latn) |
| Licencia | GPL-3.0 |
| Formato de pesos | model.bin (fastText) |

## Arquitectura y entrenamiento

El modelo es un clasificador fastText, una arquitectura lineal sobre representaciones medias de n-gramas de caracteres y palabras, pensada para clasificacion de texto de alta velocidad y bajo coste computacional. No es un transformer ni un modelo generativo: produce directamente una distribucion de probabilidad sobre etiquetas de idioma. El checkpoint parte de HPLT/OpenLID-v3 y conserva sus etiquetas de salida originales, anadiendo aquellas que el modelo base no cubria.

El entrenamiento siguio un regimen target-only con semilla 42, tasa de aprendizaje seleccionada de 0,2 dentro de una rejilla [0,02, 0,05, 0,2] y 3 epocas (el maximo permitido). La seleccion se hizo maximizando la metrica macro_target3 sobre validacion, con un valor de 0,9977; los empates se resolvian conservando el primer resultado encontrado (menor learning rate y epoca mas temprana). Se usaron 151.979 filas de entrenamiento y 18.999 de validacion. La innovacion tecnica principal no esta en la arquitectura sino en la estrategia de adaptacion: al entrenar solo con las clases objetivo se evita el olvido catastrofico en el resto de idiomas, que se evaluan mediante conjuntos de replay (san_Deva, eng_Latn, tam_Taml, hin_Deva, ben_Beng, arb_Arab, fra_Latn, deu_Latn).

## Capacidades

- Identificacion de idioma a nivel de documento o fragmento de texto, con salida de etiqueta y probabilidad.
- Distincion especifica entre sinhala, pali y sanscrito escritos en alfabeto sinhala (sin_Sinh, pli_Sinh, san_Sinh).
- Clasificacion de sanscrito en devanagari (san_Deva) y de otras lenguas del repertorio del modelo base.
- Reconocimiento de textos en ingles, tamil, hindi, bengali, arabe, frances y aleman como etiquetas de replay.
- Inferencia de muy baja latencia apta para procesar grandes volumenes de documentos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al conjunto cerrado de 11 etiquetas evaluadas.

## Casos de uso

- Curaduria de corpus budistas y clasicos: filtrar grandes colecciones de textos en alfabeto sinhala separando canon pali, comentarios en sinhala y tratados en sanscrito, tarea que el modelo base resolvia erroneamente asignando todo a sinhala.
- Limpieza de datasets para entrenamiento de modelos de lenguaje: eliminar o reetiquetar documentos mal clasificados antes de alimentar pipelines de preentrenamiento multilingue.
- Digitalizacion de bibliotecas y archivos historicos: clasificar automaticamente lotes de documentos escaneados y transcritos del sur de Asia segun su lengua real.
- Enrutamiento en buscadores especializados: dirigir consultas o documentos a indices separados por lengua (pali, sanscrito, sinhala) para mejorar la recuperacion.
- Analisis linguistico y estudios filologicos: cuantificar la proporcion de cada lengua en corpus mixtos con evidencia de probabilidad por documento.
- Preprocesamiento en sistemas de traduccion automatica: seleccionar el modelo o la direccion de traduccion adecuada cuando el texto de entrada esta en alfabeto sinhala pero puede pertenecer a tres lenguas distintas.
- Moderacion y deduplicacion de contenido: detectar y agrupar documentos por lengua en plataformas que reciben contenido multilingue del sur de Asia.

## Benchmarks y rendimiento

Resultados reportados por el autor. Los conjuntos hibridos sustituyen las filas en alfabeto sinhala por el split de test objetivo; las predicciones no estan restringidas.

| Conjunto de evaluacion | n | Exactitud | Macro-F1 (11) | Macro-F1 (objetivo 3) | Macro-F1 (replay 8) |
|---|---|---|---|---|---|
| Target test (sinhala/pali/sanscrito) | 18.982 | 0,9995 [0,9991; 0,9997] | 0,9996 [0,9994; 0,9998] | 0,9996 [0,9994; 0,9998] | no aplica |
| FLORES+ hibrido | 27.078 | 0,9983 [0,9978; 0,9987] | 0,9976 [0,9968; 0,9983] | 0,9996 [0,9994; 0,9999] | 0,9968 [0,9957; 0,9978] |
| CommonLID hibrido | 89.874 | 0,9003 [0,8983; 0,9023] | 0,9482 [0,9456; 0,9507] | 0,9734 [0,9719; 0,9749] | 0,9388 [0,9352; 0,9421] |
| WiLI-2018 hibrido | 22.469 | 0,9930 [0,9920; 0,9940] | 0,9800 [0,9768; 0,9832] | 0,9994 [0,9991; 0,9997] | 0,9717 [0,9671; 0,9763] |

No se han publicado resultados comparativos con otros modelos de identificacion de idioma en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: fastText esta disenado para ejecutarse en CPU sin GPU; el modelo de 1,2 GB cabe en memoria RAM convencional.
- VRAM estimada: no requiere GPU; si se usa GPU, el consumo es minimo (no disponible en la documentacion).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: si, aunque no es necesario; el cuello de botella es la memoria del sistema, no la VRAM.
- Opciones de despliegue: biblioteca fasttext (Python) mediante fasttext.load_model, o el cargador lidpipe.models.load del repositorio de codigo del autor.
- Latencia y throughput: no se publican cifras concretas; por la naturaleza de fastText se espera un throughput muy alto en CPU, pero no hay datos medidos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| temp-anon/openlid-v3-sinhala-script-lid-target-only | fastText | 11 etiquetas (si, pi, sa, en, ta, hi, bn, ar, fr, de) | no disponible | GPL-3.0 | Hugging Face, 20 descargas |
| HPLT/OpenLID-v3 (modelo base) | fastText | repertorio amplio de OpenLID | no disponible | GPL-3.0 | Hugging Face |
| fastText lid.176 (referencia de facto) | fastText | 176 idiomas | no disponible | MIT (según distribucion original) | Disponible publicamente |

El modelo se diferencia de su base unicamente en la separacion de las tres lenguas en alfabeto sinhala; en el resto de etiquetas hereda el comportamiento del checkpoint original. No se dispone de comparaciones de rendimiento con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo se ha adaptado con datos de las tres lenguas objetivo; el rendimiento en el resto de etiquetas depende enteramente del modelo base y de los conjuntos de replay.
- El rendimiento cae de forma notable en CommonLID hibrido (exactitud 0,9003), lo que sugiere sensibilidad a la distribucion y calidad de los textos de ese benchmark.
- Es un clasificador cerrado: no genera texto, no razona y no admite instrucciones; no debe emplearse para tareas generativas.
- La licencia GPL-3.0 impone obligaciones de copyleft que pueden ser incompatibles con el uso comercial propietario; conviene revisar la implicacion antes de integrarlo en productos cerrados.
- El autor es anonimo y el modelo tiene solo 20 descargas y 0 likes, por lo que no hay validacion independiente de los resultados reportados.
- Riesgo de sesgo hacia las variedades y dominios representados en los datos de entrenamiento (probablemente textos religiosos y clasicos); el rendimiento en registros modernos o informales puede ser inferior.
- La entrada debe normalizarse segun el pipeline del autor (NFC, eliminacion de caracteres invisibles salvo ZWJ/ZWNJ, colapso de espacios); no hacerlo puede alterar las predicciones.
- No hay informacion sobre el tamano del vocabulario, la dimension de los embeddings ni la composicion exacta del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/temp-anon/openlid-v3-sinhala-script-lid-target-only
- Modelo base HPLT/OpenLID-v3: https://huggingface.co/HPLT/OpenLID-v3
- Codigo del proyecto: https://anonymous.4open.science/r/Sinhala-LangID/
