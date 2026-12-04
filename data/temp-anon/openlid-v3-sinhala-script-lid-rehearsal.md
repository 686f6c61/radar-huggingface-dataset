# temp-anon/openlid-v3-sinhala-script-lid-rehearsal

## Resumen

OpenLID-v3 Sinhala-script LID (rehearsal) es un ajuste fino del modelo de identificacion de idioma HPLT/OpenLID-v3, desarrollado por el autor anonimo "temp-anon". El problema que resuelve es concreto: el modelo base etiqueta como sinhala cualquier texto escrito en alfabeto sinhala, lo que confunde el sinhala propiamente dicho con el pali y el sanscrito cuando se transcriben en ese mismo sistema de escritura. Este checkpoint separa las tres lenguas (`sin_Sinh`, `pli_Sinh`, `san_Sinh`) manteniendo las etiquetas originales del modelo base y anadiendo las que faltaban.

Tecnicamente es un clasificador de texto basado en fastText, no un modelo generativo. El repositorio ocupa 1,2 GB y se distribuye con pesos en formato `model.bin` de fastText. Se entreno con un regimen de "rehearsal" multilingue: los datos objetivo (sinhala, pali y sanscrito en escritura sinhala) se mezclaron con los 8 idiomas de replay de OpenLID-v2 (`san_Deva`, `eng_Latn`, `tam_Taml`, `hin_Deva`, `ben_Beng`, `arb_Arab`, `fra_Latn`, `deu_Latn`) para evitar el olvido catastrofico de las clases originales.

Es relevante para pipelines de procesamiento de corpus historicos, religiosos y filologicos, donde grandes volumenes de texto en alfabeto sinhala contienen mezcla de las tres lenguas y la identificacion automatica previa fallaba sistematicamente. El modelo alcanza una exactitud de 0,9994 en su conjunto de test objetivo y mantiene el rendimiento en los benchmarks de replay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fastText (clasificador lineal con n-gramas de caracteres) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion a nivel de linea o documento) |
| Tipos de cuantizacion | no disponible (formato binario nativo de fastText) |
| Idiomas soportados | si, pi, sa, en, ta, hi, bn, ar, fr, de (etiquetas: sin_Sinh, pli_Sinh, san_Sinh, san_Deva, eng_Latn, tam_Taml, hin_Deva, ben_Beng, arb_Arab, fra_Latn, deu_Latn) |
| Licencia | GPL-3.0 (heredada del modelo base HPLT/OpenLID-v3) |
| Formato de pesos | `model.bin` de fastText |
| Modelo base | HPLT/OpenLID-v3 (revision 6b9560483e17e42f48d86cebf22b4b58dffeaa70) |
| Tamano del repositorio | 1,2 GB |
| Tarea | text-classification (language identification) |

## Arquitectura y entrenamiento

El modelo es un clasificador fastText, es decir, una capa lineal sobre representaciones medias de n-gramas de caracteres. No es un transformer ni un modelo generativo; su funcion es asignar una etiqueta de idioma a una cadena de texto con una probabilidad asociada. Al heredar la arquitectura y las etiquetas de OpenLID-v3, el checkpoint conserva la capacidad de clasificar los idiomas originales del modelo base y anade tres etiquetas nuevas para las variantes en escritura sinhala.

El entrenamiento siguio un regimen de rehearsal con semilla 42. Se selecciono una tasa de aprendizaje de 0,2 sobre una rejilla de [0,02, 0,05, 0,2] y la epoca 3 de un maximo de 3, usando como metrica de seleccion `macro_all` sobre validacion, con un valor de 0,9968. El conjunto de entrenamiento tuvo 231.979 filas y el de validacion 28.999. La regla de seleccion fue maxima metrica de validacion, con desempate a favor de la tasa de aprendizaje menor y luego de la epoca mas temprana. El registro completo de la rejilla esta en `training/selection_log.csv`. Los textos de entrada deben normalizarse segun el paper (NFC, eliminacion de caracteres invisibles salvo ZWJ/ZWNJ, colapso de espacios en blanco) mediante `lidpipe.text.normalise`.

## Capacidades

- Identificacion de idioma a nivel de texto para 11 etiquetas: sinhala, pali y sanscrito en escritura sinhala, mas sanscrito en devanagari, ingles, tamil, hindi, bengali, arabe, frances y aleman.
- Separacion fina entre lenguas que comparten alfabeto sinhala, tarea que el modelo base no resuelve.
- Clasificacion con probabilidad asociada por etiqueta, apta para umbrales de confianza en produccion.
- Conservacion de las clases originales del modelo base gracias al regimen de rehearsal, sin degradacion significativa en los benchmarks de replay.
- Procesamiento por lotes mediante la libreria `lidpipe` o directamente con fastText.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio; es un clasificador puro.

## Casos de uso

- Curaduria de corpus filologicos: separar automaticamente textos en pali y sanscrito de textos en sinhala dentro de colecciones digitalizadas en alfabeto sinhala, usando la probabilidad de salida para marcar casos ambiguos.
- Limpieza de corpus web para entrenamiento de LLM: filtrar documentos mal etiquetados en crawls multilingues donde el alfabeto sinhala agrupa tres lenguas distintas, evitando contaminacion del dataset de sinhala.
- Digitalizacion de canon religioso: clasificar pasajes de textos budistas (pali) frente a comentarios en sinhala y tratados en sanscrito, con umbrales de confianza configurables.
- Enrutamiento en pipelines de traduccion: enviar cada documento al motor de traduccion o al modelo de procesamiento adecuado segun la lengua detectada, con la ventaja de distinguir pali y sanscrito del sinhala.
- Analisis de mezcla linguistica en documentos historicos: cuantificar la proporcion de cada lengua en manuscritos multilingues linea a linea mediante la salida por fragmento.
- Control de calidad en datasets de investigacion: validar etiquetas de idioma existentes en corpus academicos y detectar errores sistematicos alli donde el modelo base asignaba sinhala por defecto.
- Preprocesamiento para busqueda y recuperacion: indexar documentos por lengua real para mejorar la precision de busquedas restringidas a sinhala o a pali.

## Benchmarks y rendimiento

Resultados publicados en la model card. Las metricas son estimaciones puntuales con intervalos de confianza bootstrap del 95 %. Los conjuntos "hybrid" sustituyen las filas en escritura sinhala del benchmark por el split de test objetivo.

| Conjunto de evaluacion | n | Exactitud | Macro-F1 (11) | Macro-F1 (objetivo 3) | Macro-F1 (replay 8) |
|---|---|---|---|---|---|
| Target test (sinhala/pali/sanscrito) | 18.982 | 0,9994 [0,9990, 0,9997] | 0,9996 [0,9993, 0,9998] | 0,9996 [0,9993, 0,9998] | n/a |
| FLORES+ hybrid | 27.078 | 0,9992 [0,9988, 0,9995] | 0,9989 [0,9983, 0,9995] | 0,9996 [0,9993, 0,9998] | 0,9986 [0,9978, 0,9994] |
| CommonLID hybrid | 89.874 | 0,9650 [0,9637, 0,9662] | 0,9654 [0,9629, 0,9677] | 0,9891 [0,9881, 0,9902] | 0,9565 [0,9530, 0,9596] |
| WiLI-2018 hybrid | 22.469 | 0,9951 [0,9942, 0,9960] | 0,9817 [0,9780, 0,9853] | 0,9995 [0,9992, 0,9997] | 0,9740 [0,9688, 0,9792] |

No se han publicado en la informacion disponible resultados comparativos directos frente al modelo base en los mismos conjuntos, mas alla de la descripcion cualitativa de que el base etiqueta como sinhala las tres lenguas en escritura sinhala.

## Requisitos de hardware

- Inferencia en CPU: fastText esta disenado para ejecutarse en CPU sin GPU; el modelo de 1,2 GB cabe en memoria RAM de cualquier maquina de desarrollo moderna.
- VRAM: no requiere GPU. Si se desea, puede ejecutarse en GPU mediante wrappers, pero no es necesario.
- GPU recomendadas: no aplica; cualquier CPU multinucleo es suficiente.
- Cabe en hardware de consumo: si, en practicamente cualquier portatil o servidor con al menos 2 GB de RAM libre.
- Opciones de despliegue: libreria `fastText` de Python, `lidpipe` (loader del paper), o servicios de inferencia propios que carguen `model.bin`. No aplica vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada; fastText suele procesar miles de lineas por segundo en CPU, pero no se aporta una cifra medida para este checkpoint.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas / etiquetas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| temp-anon/openlid-v3-sinhala-script-lid-rehearsal | fastText | 11 etiquetas, con separacion sin/pli/san en escritura sinhala | n/a | GPL-3.0 | Hugging Face, 18 descargas |
| HPLT/OpenLID-v3 (base) | fastText | Amplio conjunto de idiomas, pero agrupa las tres lenguas sinhala como sinhala | n/a | GPL-3.0 | Hugging Face |
| OpenLID-v2 | fastText | Conjunto de idiomas de OpenLID, sin las etiquetas sinhala especificas | n/a | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada. La diferencia funcional principal frente al base es la separacion de las tres lenguas en escritura sinhala, con un coste de rendimiento no cuantificado en los conjuntos de replay.

## Limitaciones y advertencias

- Modelo anonimo: el autor figura como "temp-anon" y la publicacion parece asociada a un envio anonimo a revision; no hay garantia de mantenimiento ni de soporte a largo plazo.
- Licencia GPL-3.0: impone obligaciones de copyleft si se distribuye el modelo o se integra en software propietario; conviene revisar la compatibilidad antes de uso comercial.
- Ambito restringido: solo clasifica las 11 etiquetas entrenadas; cualquier otro idioma o variante de escritura no esta cubierto y puede recibir una etiqueta incorrecta con alta confianza.
- Riesgo de confusion en textos cortos o mixtos: la clasificacion depende de la normalizacion previa (NFC, eliminacion de caracteres invisibles) y puede degradarse en fragmentos muy breves o con transliteraciones.
- Sesgos del dataset: el rendimiento en CommonLID hybrid (0,9650 de exactitud) es notablemente inferior al de los conjuntos objetivo, lo que sugiere sensibilidad a la distribucion y dominio del texto de entrada.
- Sin datos de sesgo demografico ni de calibracion por dominio; las probabilidades de salida no deben interpretarse como calibradas fuera de los conjuntos evaluados.
- No apto para generacion de texto, razonamiento ni tareas que requieran comprension semantica; es exclusivamente un clasificador de idioma.
- El repositorio ocupa 1,2 GB, lo que puede ser excesivo para despliegues con restricciones de almacenamiento en comparacion con clasificadores mas ligeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/temp-anon/openlid-v3-sinhala-script-lid-rehearsal
- Modelo base HPLT/OpenLID-v3: https://huggingface.co/HPLT/OpenLID-v3
- Codigo del proyecto (repositorio anonimo): https://anonymous.4open.science/r/Sinhala-LangID/
- Citation del paper (referencia en la model card): "A Benchmark for Sinhala-Script Language Identification: Sinhala, Pali, and Sanskrit", autor anonimo, 2026.
