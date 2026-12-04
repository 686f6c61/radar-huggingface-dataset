# temp-anon/glotlid-v3-sinhala-script-lid-target-only

## Resumen

GlotLID v3 Sinhala-script LID (target-only) es un modelo de identificacion de idioma (LID) basado en fastText, obtenido mediante ajuste fino del modelo base `cis-lmu/glotlid` (GlotLID v3). Lo desarrolla el autor anonimo `temp-anon` en el contexto de un benchmark para la identificacion de lenguas escritas en alfabeto sinhala. El problema que resuelve es concreto: el modelo base etiqueta como sinhala (`sin_Sinh`) todo texto escrito en ese alfabeto, sin distinguir entre sinhala, pali y sanscrito, que comparten sistema de escritura y aparecen mezclados en corpus religiosos, filologicos y digitalizados.

La relevancia es practica para pipelines de curacion de datos multilingues: sin una separacion fiable de estas tres lenguas, los filtros de calidad y los conjuntos de entrenamiento de modelos multilingues contaminan sus particiones. Este checkpoint aplica una adaptacion "target-only" (solo datos de las tres lenguas objetivo) y conserva las etiquetas de salida del modelo base, anadiendo las que faltaban.

El modelo es un clasificador de texto ligero (fastText) con 151.979 filas de entrenamiento y 18.999 de validacion, y reporta una exactitud de 0,9991 en el conjunto de test objetivo. El repositorio ocupa 1,7 GB y hereda la licencia `other` del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fastText (clasificador de texto lineal con embeddings de subpalabras), ajuste fino de `cis-lmu/glotlid` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (fastText no usa ventana de contexto transformer; opera sobre n-gramas de caracteres) |
| Tipos de cuantizacion | no disponible (formato binario nativo de fastText) |
| Idiomas soportados | si, pi, sa, en, ta, hi, bn, ar, fr, de (etiquetas de salida: `sin_Sinh`, `pli_Sinh`, `san_Sinh` como objetivo; `san_Deva`, `eng_Latn`, `tam_Taml`, `hin_Deva`, `ben_Beng`, `arb_Arab`, `fra_Latn`, `deu_Latn` como replay) |
| Licencia | other (heredada de `cis-lmu/glotlid`) |
| Formato de pesos | `model.bin` (fastText binario) |

## Arquitectura y entrenamiento

El modelo es un clasificador fastText, es decir, una arquitectura lineal sobre representaciones medias de n-gramas de caracteres y palabras, sin atencion ni capas transformer. Se parte del checkpoint `cis-lmu/glotlid` (revision `85cd6716494360367b75f642b5bc78667605d0b4`) y se aplica un regimen de adaptacion "target-only": el entrenamiento utiliza unicamente datos de sinhala, pali y sanscrito, sin mezclar el resto de lenguas del modelo base. El modelo conserva las etiquetas de salida originales y anade las que faltaban.

La seleccion de hiperparametros se documento de forma explicita: semilla 42, busqueda de learning rate en la rejilla [0,02; 0,05; 0,2], con lr seleccionado 0,2 y epoca seleccionada 2 de un maximo de 3. El criterio fue maximizar la metrica `macro_target3` en validacion, que alcanzo 0,9976; en caso de empate se conserva el primer resultado encontrado (menor lr y epoca mas temprana). El registro completo de la rejilla esta en `training/selection_log.csv`. No se mencionan fases de RLHF ni DPO, algo coherente con un clasificador supervisado.

## Capacidades

- Identificacion de idioma a nivel de fragmento de texto para las tres lenguas del alfabeto sinhala: sinhala (`sin_Sinh`), pali (`pli_Sinh`) y sanscrito (`san_Sinh`).
- Distincion entre sanscrito en escritura devanagari (`san_Deva`) y sanscrito en escritura sinhala (`san_Sinh`), ademas de las lenguas de replay incluidas.
- Clasificacion de texto multilingue entre las etiquetas disponibles: ingles, tamil, hindi, bengali, arabe, frances y aleman, junto con las anteriores.
- Devuelve etiqueta y probabilidad de confianza (`predict` de fastText), lo que permite umbrales de decision en produccion.
- Inferencia muy rapida y con huella de memoria reducida, apta para procesar corpus a gran escala.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es un clasificador de texto, no un modelo generativo.
- Requiere normalizacion previa del texto segun la funcion `lidpipe.text.normalise` (NFC, eliminacion de caracteres invisibles salvo ZWJ/ZWNJ, colapso de espacios).

## Casos de uso

- Curacion de corpus multilingues: filtrar y separar documentos sinhala, pali y sanscrito antes de construir conjuntos de entrenamiento, evitando que el pali o el sanscrito se etiqueten erroneamente como sinhala.
- Procesamiento de canon filologico y religioso: clasificar pasajes del canon pali, comentarios y textos sanscritos transcritos en sinhala, donde la mezcla de lenguas es habitual.
- Digitalizacion de bibliotecas y archivos: etiquetar automaticamente lotes de OCR en alfabeto sinhala para enrutar cada documento al equipo o pipeline de catalogacion correcto.
- Control de calidad de traduccion automatica: verificar que el idioma de origen de un segmento coincide con el esperado antes de evaluar o entrenar un sistema de traduccion.
- Enrutamiento en buscadores y sistemas de recuperacion: dirigir consultas y documentos a indices o modelos especializados segun la lengua detectada dentro del alfabeto sinhala.
- Analisis de redes sociales y foros: separar contenido sinhala de citas en pali o sanscrito, frecuentes en contextos religiosos y culturales, para estudios sociolinguisticos.
- Preprocesado de pipelines de NLP: paso previo barato y rapido (fastText) antes de modelos mas costosos, reduciendo el volumen que llega a etapas posteriores.

## Benchmarks y rendimiento

Los resultados publicados en la model card, con estimaciones puntuales e intervalos de confianza bootstrap al 95 %:

| Conjunto de evaluacion | n | Exactitud | Macro-F1 (11) | Macro-F1 (objetivo 3) | Macro-F1 (replay 8) |
|---|---|---|---|---|---|
| Test objetivo (sinhala/pali/sanscrito) | 18982 | 0,9991 [0,9986; 0,9995] | 0,9989 [0,9982; 0,9995] | 0,9989 [0,9982; 0,9995] | n/a |
| FLORES+ hibrido | 27078 | 0,9939 [0,9931; 0,9949] | 0,9923 [0,9910; 0,9935] | 0,9989 [0,9982; 0,9995] | 0,9898 [0,9881; 0,9915] |
| CommonLID hibrido | 89874 | 0,9206 [0,9189; 0,9223] | 0,9669 [0,9648; 0,9689] | 0,9988 [0,9981; 0,9994] | 0,9549 [0,9520; 0,9577] |
| WiLI-2018 hibrido | 22469 | 0,9907 [0,9895; 0,9919] | 0,9724 [0,9682; 0,9763] | 0,9989 [0,9982; 0,9995] | 0,9610 [0,9550; 0,9667] |

Los conjuntos hibridos combinan las filas propias de cada benchmark para las etiquetas de replay con las filas de test objetivo en lugar de las filas sinhala originales. Las predicciones no estan restringidas al conjunto de etiquetas evaluado. No se proporcionan comparaciones directas con otros modelos LID en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: fastText no requiere GPU; puede ejecutarse en CPU con memoria RAM moderada para el modelo binario.
- VRAM: no aplica en despliegue estandar; no se especifica el consumo de memoria del `model.bin` de 1,7 GB de repositorio (el binario cargado puede ser menor, pero el dato no esta disponible).
- GPU: no necesaria. Cualquier GPU (incluidas RTX 4090, A100 o H100) solo aportaria ventaja si se procesan lotes masivos y se paraleliza a nivel de proceso.
- Cabe en cualquier equipo consumer: portatiles y servidores modestos son suficientes.
- Opciones de despliegue: libreria `fastText` de Python (`fasttext.load_model`), descarga via `huggingface_hub`, o el cargador `lidpipe.models.load` del repositorio de codigo para reproducir la evaluacion del paper.
- Latencia y throughput: no se publican cifras concretas; por la naturaleza de fastText se espera un coste por prediccion muy bajo y un throughput alto, pero no hay mediciones en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| temp-anon/glotlid-v3-sinhala-script-lid-target-only | fastText ajustado | 10 etiquetas (3 objetivo + 8 replay) | n/a | other | Hugging Face, 20 descargas |
| cis-lmu/glotlid (modelo base) | fastText | Cobertura amplia (GlotLID v3) | n/a | other | Hugging Face |
| fastText lid.176 de Facebook | fastText | 176 idiomas | n/a | MIT (segun publicacion original) | Disponible publicamente |
| CLD3 de Google | Red neuronal ligera | ~80 idiomas | n/a | Apache 2.0 (segun publicacion original) | Disponible publicamente |

La comparacion cuantitativa con estos modelos no esta disponible: la model card solo reporta resultados frente a conjuntos de evaluacion, no frente a otros clasificadores LID. La ventaja declarada de este checkpoint es la separacion fina dentro del alfabeto sinhala, que los clasificadores generalistas no ofrecen.

## Limitaciones y advertencias

- El modelo solo fue ajustado con datos de las tres lenguas objetivo; su comportamiento en las etiquetas de replay depende de lo heredado del modelo base y puede degradarse respecto a este.
- La evaluacion en CommonLID hibrido muestra una exactitud notablemente menor (0,9206) que en el resto de conjuntos, lo que sugiere sensibilidad a la distribucion y dominio del texto.
- Riesgo de confusion en fragmentos muy cortos o con prestamos entre sinhala, pali y sanscrito, dado que comparten alfabeto y lexico.
- Requiere normalizacion de entrada segun la funcion del paper; omitirla puede alterar las predicciones.
- Licencia `other` heredada de `cis-lmu/glotlid`: es imprescindible revisar los terminos del modelo base antes de cualquier uso comercial.
- El autor figura como anonimo y el modelo tiene un uso muy bajo (20 descargas, 0 likes), sin validacion independiente conocida.
- No es un modelo generativo: no debe emplearse para traduccion, resumen ni tareas que requieran comprension profunda.
- Las etiquetas de salida conservan el esquema del modelo base; integrarlo exige mapear correctamente los codigos (`sin_Sinh`, `pli_Sinh`, `san_Sinh`, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/temp-anon/glotlid-v3-sinhala-script-lid-target-only
- Modelo base: https://huggingface.co/cis-lmu/glotlid
- Codigo del proyecto (repositorio anonimo): https://anonymous.4open.science/r/Sinhala-LangID/
- Cita del benchmark: "A Benchmark for Sinhala-Script Language Identification: Sinhala, Pali, and Sanskrit", autor anonimo, 2026 (BibTeX incluido en la model card)
