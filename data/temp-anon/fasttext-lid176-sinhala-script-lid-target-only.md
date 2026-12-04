# temp-anon/fasttext-lid176-sinhala-script-lid-target-only

## Resumen

fastText LID-176 Sinhala-script LID (target-only) es un modelo de identificacion de idioma derivado del clasico fastText LID-176 de Facebook AI, reentrenado para resolver un problema concreto: distinguir entre sinhala, pali y sanscrito cuando los tres aparecen escritos en alfabeto sinhala. El modelo base etiqueta sistematicamente las tres lenguas como sinhala, lo que degrada tareas de procesamiento de lenguaje natural sobre textos budistas, epigraficos o academicos en escritura sinhala.

El modelo se ha adaptado con un regimen "target-only": solo se ha entrenado con datos de las tres lenguas objetivo, manteniendo las etiquetas originales del modelo base y anadiendo las que faltaban. El checkpoint resultante tiene 176 etiquetas de salida, ocupa aproximadamente 0,1 GB y se distribuye en formato PyTorch a traves de la libreria `lidpipe` del autor.

Es relevante porque ataca un caso de confusion linguistica que las herramientas LID genericas no resuelven, y lo hace con un coste computacional minimo (fastText es un clasificador lineal con hashing de n-gramas, no un transformer). Los resultados reportados en la model card son muy altos: 0,9984 de accuracy en el conjunto de test objetivo y 0,9979 de macro-F1 sobre las tres lenguas diana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fastText (clasificador lineal con bolsa de n-gramas y hashing de features) |
| Parametros totales | no disponible (el repo ocupa 0,1 GB; el modelo base LID-176 tiene ~176 clases de salida) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (fastText procesa n-gramas de caracteres; no hay ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos del modelo base fastText; no se documentan variantes cuantizadas) |
| Idiomas soportados | si, pi, sa, en, ta, hi, bn, ar, fr, de (176 etiquetas heredadas del modelo base) |
| Licencia | cc-by-sa-3.0 |
| Formato de pesos | checkpoint PyTorch cargado via `lidpipe` (no se publican safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es la de fastText LID-176: un clasificador lineal sobre representaciones de bolsa de n-gramas de caracteres con hashing, entrenado originalmente por Facebook AI para identificacion de idioma a nivel de frase. No es un transformer ni un modelo neuronal profundo; su coste de inferencia es del orden de microsegundos por frase en CPU.

El reentrenamiento sigue un regimen "target-only" con semilla 42. Se selecciono un learning rate de 2,0 (sobre una rejilla de [0,1, 0,5, 2,0]) y 3 epocas de un maximo de 3, con metrica de seleccion `macro_target3` sobre validacion (0,9954). El conjunto de entrenamiento tiene 151.979 filas y el de validacion 18.999. La regla de seleccion es maximo de la metrica de validacion, con desempate por lr menor y luego epoca anterior. El registro completo de la rejilla esta en `training/selection_log.csv` del repositorio de codigo. Las etiquetas del modelo base se conservan y se anaden las que faltaban (`sin_Sinh`, `pli_Sinh`, `san_Sinh`).

## Capacidades

- Identificacion de idioma a nivel de frase o documento corto entre 176 etiquetas, con enfasis en la distincion sinhala/pali/sanscrito en escritura sinhala.
- Clasificacion de texto en escritura sinhala con etiquetas especificas de script (`sin_Sinh`, `pli_Sinh`, `san_Sinh`).
- Replay de etiquetas del modelo base para lenguas como sanscrito en devanagari (`san_Deva`), ingles (`eng_Latn`), tamil (`tam_Taml`), hindi (`hin_Deva`), bengali (`ben_Beng`), arabe (`arb_Arab`), frances (`fra_Latn`) y aleman (`deu_Latn`).
- Normalizacion de entrada documentada: NFC, eliminacion de caracteres invisibles salvo ZWJ/ZWNJ, colapso de espacios en blanco.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No tiene modo thinking, vision ni audio.

## Casos de uso

- Filtrado y enrutado de corpus budistas: digitalizacion de textos en pali y sanscrito escritos en alfabeto sinhala; el modelo permite separar las tres lenguas antes de enviar cada documento a un pipeline de traduccion o analisis morfologico especifico.
- Preprocesamiento de datasets multilingues: en la construccion de corpus para entrenamiento de modelos generativos, sirve para etiquetar automaticamente frases en escritura sinhala y evitar que pali o sanscrito se mezclen con sinhala moderno.
- Analisis de colecciones epigraficas y academicas: catalogacion de inscripciones y manuscritos donde conviven las tres lenguas, con una precision reportada de 0,9984 en el test objetivo.
- Moderacion y clasificacion de contenido en plataformas que sirven comunidades sinhala-parlantes: detectar el idioma real de un texto para aplicar la politica linguistica correcta.
- Investigacion linguistica comparada: cuantificar la proporcion de pali, sanscrito y sinhala en un corpus sin anotacion manual, usando las probabilidades de salida del clasificador.
- Pipeline de traduccion automatica: como paso previo a un sistema de traduccion, identificar si el texto de entrada es sinhala moderno, pali o sanscrito para seleccionar el modelo o el diccionario adecuado.
- Verificacion de calidad de datos: auditar corpus etiquetados manualmente y detectar errores de etiquetado entre las tres lenguas de escritura sinhala.

## Benchmarks y rendimiento

Resultados reportados en la model card. Las etiquetas evaluadas son las objetivo (`sin_Sinh`, `pli_Sinh`, `san_Sinh`) y las de replay (`san_Deva`, `eng_Latn`, `tam_Taml`, `hin_Deva`, `ben_Beng`, `arb_Arab`, `fra_Latn`, `deu_Latn`). Los conjuntos hibridos sustituyen las filas en escritura sinhala por el split de test objetivo. Los valores son estimaciones puntuales con intervalos de confianza bootstrap al 95 %.

| Conjunto de evaluacion | n | Accuracy | Macro-F1 (11) | Macro-F1 (target 3) | Macro-F1 (replay 8) |
|---|---|---|---|---|---|
| Target test (sinhala/pali/sanscrito) | 18.982 | 0,9984 [0,9978; 0,9989] | 0,9979 [0,9969; 0,9988] | 0,9979 [0,9969; 0,9988] | n/a |
| FLORES+ hybrid | 27.078 | 0,9988 [0,9984; 0,9992] | 0,9994 [0,9991; 0,9996] | 0,9979 [0,9970; 0,9987] | 0,9999 [0,9998; 1,0000] |
| CommonLID hybrid | 89.874 | 0,9744 [0,9734; 0,9755] | 0,9788 [0,9769; 0,9804] | 0,9979 [0,9968; 0,9987] | 0,9716 [0,9690; 0,9739] |
| WiLI-2018 hybrid | 22.469 | 0,9943 [0,9933; 0,9952] | 0,9818 [0,9783; 0,9853] | 0,9979 [0,9969; 0,9987] | 0,9749 [0,9699; 0,9799] |

No se han publicado comparaciones directas con otros modelos LID en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; fastText es un modelo lineal que corre en CPU con huella de memoria del orden de cientos de MB (repo de 0,1 GB).
- GPU recomendadas: no requiere GPU; funciona en CPU estandar. Si se desea aceleracion, cualquier GPU consumer sirve, pero el cuello de botella no es el modelo.
- Cabe en cualquier GPU consumer y en entornos sin GPU (Raspberry Pi, contenedores ligeros).
- Opciones de despliegue: la via documentada es la libreria `lidpipe` del autor (`from lidpipe.models import load`), cargando el checkpoint desde Hugging Face con `snapshot_download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza de fastText se espera un throughput alto en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastText LID-176 Sinhala-script (este) | Clasificador lineal fastText | 176 etiquetas, foco si/pi/sa en escritura sinhala | n/a (n-gramas) | cc-by-sa-3.0 | Hugging Face, 26 descargas |
| fastText LID-176 base | Clasificador lineal fastText | 176 idiomas | n/a | cc-by-sa-3.0 | dl.fbaipublicfiles.com |
| fastText LID-176 original | Clasificador lineal fastText | 176 idiomas | n/a | cc-by-sa-3.0 | Referencia de Facebook AI |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada. La diferencia clave frente al modelo base es la separacion de las tres lenguas en escritura sinhala, que el base colapsa en sinhala.

## Limitaciones y advertencias

- El modelo solo ha sido adaptado con datos de las tres lenguas objetivo; el rendimiento sobre las 173 etiquetas restantes depende del modelo base y puede degradarse respecto a este.
- Es un clasificador de idioma, no un modelo generativo: no produce texto, no razona y no soporta instrucciones.
- Riesgo de confusion en frases muy cortas o con mezcla de lenguas dentro del mismo documento, donde el contexto disponible para el clasificador es minimo.
- La licencia cc-by-sa-3.0 obliga a compartir bajo la misma licencia las obras derivadas y exige atribucion; conviene revisar las implicaciones para uso comercial en productos propietarios.
- El autor figura como "temp-anon" y la publicacion es anonima; no hay garantias de mantenimiento, soporte ni actualizaciones.
- El modelo se publica con fecha de creacion de 2026-11-29, lo que sugiere un checkpoint reciente con poca validacion externa independiente.
- No se documentan sesgos especificos, pero al heredar el modelo base puede arrastrar los sesgos de su corpus original (principalmente web y noticias).
- La integracion requiere la libreria `lidpipe` del autor; no hay API estandar de transformers ni de fastText directamente documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/temp-anon/fasttext-lid176-sinhala-script-lid-target-only
- Codigo del proyecto: https://anonymous.4open.science/r/Sinhala-LangID/
- Modelo base fastText LID-176: https://dl.fbaipublicfiles.com/fasttext/supervised-models/lid.176.bin
- Cita (BibTeX) en la model card: "A Benchmark for Sinhala-Script Language Identification: Sinhala, Pali, and Sanskrit", Anonymous, 2026.
