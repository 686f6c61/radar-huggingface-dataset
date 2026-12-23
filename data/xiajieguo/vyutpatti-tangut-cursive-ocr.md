# XiajieGuo/vyutpatti-tangut-cursive-ocr

## Resumen

Vyutpatti-Tangut-Cursive-OCR es un modelo de reconocimiento optico de caracteres (OCR) especializado en manuscritos de tangut en escritura cursiva (*caoshu*), una lengua y escritura historica de la dinastia Xia Occidental practicamente sin recursos de OCR de calidad. Lo desarrolla Xiajie Guo (Universitat Hamburg) y se publica como un adaptador residual de 2,3 MB que se apoya sobre el backbone ONNX `tangut-mixocr` (`mixocr-v4.9`, MIT) de FlagRain.

El modelo no es un transformer generativo, sino una capa de adaptacion de dominio: un adaptador lineal residual y un banco de prototipos entrenados sobre 210 especimenes historicos de cursiva tangut que cubren 108 caracteres Unicode, mas 774 controles negativos de texto impreso y xilografico. Un clasificador logistico ("domain gate") decide cuando aplicar la adaptacion, de modo que el rendimiento sobre impresos y xilografos no se degrada.

Su relevancia es doble: demuestra que es posible mejorar de forma sustancial (de 30,64 % a 61,27 % en Top-1) un OCR de lenguas historicas de bajos recursos con tecnicas de adaptacion ligera sobre un modelo existente, y lo hace con material y metodologia reproducibles, incluida validacion LOOCV sin fuga de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone OCR ONNX (`tangut-mixocr` `mixocr-v4.9`) con adaptador lineal residual y banco de prototipos sobre embeddings de 512 dimensiones; gate logistico de dominio |
| Parametros totales | Adaptador residual de 2,3 MB (`cursive_adapter.npz`) sobre el backbone `glyph.onnx` de 66 MB; numero exacto de parametros no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo image-to-text por caracter/region, no secuencial); no disponible |
| Tipos de cuantizacion | No disponible (artefactos ONNX y NPZ en precision original) |
| Idiomas soportados | `txg` (tangut), `zh` (chino), `en` (ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (`glyph_embed.onnx`) y NumPy NPZ (`cursive_adapter.npz`) |

## Arquitectura y entrenamiento

Sobre el backbone `mixocr-v4.9` se construye un flujo en tres piezas. Primero, se parchea `glyph.onnx` para exponer dos capas de embedding de 512 dimensiones con normalizacion L2 (`/base/Div_output_0` y `/expert/Div_output_0`) junto a los logits originales, con una diferencia maxima de 0,0000 respecto al modelo sin parchear (`glyph_embed.onnx`, 66 MB). Segundo, se entrena un adaptador lineal residual con un banco de prototipos (`cursive_adapter.npz`, 2,3 MB) sobre 210 especimenes historicos de glifos cursivos correspondientes a 108 caracteres Unicode tangut, ampliados con 2.100 variaciones geometricas y de trazo, mas 774 controles negativos de texto impreso y xilografico degradado (`Tangut N4694` y `Noto Serif Tangut`). Tercero, un clasificador logistico de dominio curvisa frente a impreso regula la fusion residual: obtiene una puntuacion media de 0,9237 en especimenes cursivos no vistos frente a 0,2365 en controles impresos.

La evaluacion se realiza con validacion cruzada dejando uno fuera (LOOCV) sin fuga de datos y con un conjunto de retencion de impresos y xilografos no vistos. Los datos de entrenamiento proceden de fuentes filologicas publicas: los ejemplos de cursiva tangut de Andrew West (BabelStone), Arakawa Shintaro y Ono Hiroko (2016, *Hàinián Xīnfǎ*), Kolokolov y Kyčanov (1966) y los manuscritos de la Pagoda Cuadrada de Baisigou. No se redistribuyen imagenes de terceros; solo un indice de metadatos (`cursive_atlas.json`).

## Capacidades

- Reconocimiento de caracteres tangut en escritura cursiva (*caoshu*) sobre imagenes de manuscritos.
- Reconocimiento de tangut impreso y xilografico (*kaishu*) mediante el backbone `mixocr-v4.9` sin degradacion (100,00 % Top-1 en el conjunto de retencion).
- Modos de inferencia configurables mediante el parametro `--cursive-mode auto | cursive | off`, que activan o desactivan el adaptador residual.
- Clasificacion implicita del tipo de escritura mediante el gate de dominio para decidir si se aplica la adaptacion cursiva.
- Salida Top-K (Top-1, Top-5, Top-10, Top-24) util para desambiguacion filologica.
- Flujo image-to-text compatible con el pipeline `image-to-text` de Hugging Face.
- Soporte de idiomas `txg`, `zh` y `en` a nivel de etiquetas de modelo; la transcripcion principal es de caracteres tangut.

## Casos de uso

- Digitalizacion de manuscritos tangut en cursiva: aplicar el modo `cursive` sobre imagenes de rollos y folios para obtener transcripciones Unicode preliminares que reduzcan el tiempo de catalogacion manual en archivos y bibliotecas.
- Edicion filologica asistida: usar las salidas Top-5, Top-10 y Top-24 como candidatos para que el investigador confirme lecturas ambiguas en lugar de partir de cero.
- Procesamiento mixto de corpus: con `--cursive-mode auto`, el gate de dominio separa paginas impresas o xilograficas de las cursivas y aplica el adaptador solo cuando corresponde, sin degradar la precision sobre textos impresos.
- Integracion en pipelines de humanidades digitales: el formato ONNX y el adaptador NPZ permiten ejecutar la inferencia en servidores sin GPU dedicada dentro de flujos de digitalizacion masiva.
- Construccion de corpus de entrenamiento para modelos de lengua tangut: generar transcripciones etiquetadas de forma semi-automatica para alimentar modelos posteriores de NLP historico.
- Verificacion de lecturas en investigacion: comparar la salida del modo `off` (backbone base) y del modo `cursive` para identificar pasajes donde la adaptacion cambia la lectura y revisar esos casos manualmente.
- Docencia y divulgacion: demostrar en cursos de filologia o humanidades digitales como un adaptador de 2,3 MB mejora un OCR existente sobre una escritura historica de bajos recursos.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Muestras | Baseline `mixocr-v4.9` | `mixocr-v4.9-cursive-v1` | Diferencia |
|---|---:|---:|---:|---:|
| Manuscritos cursivos no vistos (LOOCV, Top-1) | 173 | 30,64 % | 61,27 % | +30,63 pts |
| Manuscritos cursivos no vistos (LOOCV, Top-5) | 173 | 47,40 % | 82,66 % | +35,26 pts |
| Manuscritos cursivos no vistos (LOOCV, Top-10) | 173 | 54,91 % | 85,55 % | +30,64 pts |
| Manuscritos cursivos no vistos (LOOCV, Top-24) | 173 | 65,90 % | 89,02 % | +23,12 pts |
| Retencion de impresos y xilografos no vistos (Top-1) | 387 | 100,00 % | 100,00 % | 0,00 pts |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros); las metricas anteriores son especificas de la tarea OCR sobre tangut.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo pesa unos 68 MB en disco (66 MB de `glyph_embed.onnx` mas 2,3 MB del adaptador), por lo que la huella en memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no se especifican; dado el tamano, cualquier GPU consumer es suficiente y la ejecucion en CPU es viable.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual; el cuello de botella sera el preprocesado de imagen, no el modelo.
- Opciones de despliegue: inferencia via el script CLI `flagrain_cursive_ocr.py` con ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo OCR ONNX).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Idiomas | Licencia | Rendimiento cursiva Top-1 | Disponibilidad |
|---|---|---|---|---|---|---|
| Vyutpatti-Tangut-Cursive-OCR | Adaptador residual sobre OCR ONNX | 2,3 MB adaptador + 66 MB backbone | txg, zh, en | MIT | 61,27 % (LOOCV) | Hugging Face y GitHub |
| `tangut-mixocr` (`mixocr-v4.9`, FlagRain) | Backbone OCR | Backbone `glyph.onnx` de 66 MB | txg | MIT | 30,64 % (LOOCV) | Upstream MIT citado en la model card |
| Otros OCR de tangut | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion disponible otras alternativas comparables especificas de OCR de tangut cursivo.

## Limitaciones y advertencias

- La adaptacion cursiva cubre unicamente 108 caracteres Unicode tangut con 210 especimenes historicos; los caracteres fuera de ese conjunto recaen en `mixocr-v4.9` y pierden la mejora.
- Las salidas sobre manuscritos danados o con trazos ligados requieren verificacion filologica manual.
- El conjunto de evaluacion cursivo es pequeno (173 muestras en LOOCV), por lo que las cifras pueden tener alta varianza y no garantizan el mismo rendimiento en otros corpus o manos.
- El modo `auto` depende de un clasificador logistico de dominio; una clasificacion erronea puede aplicar el adaptador a texto impreso o no aplicarlo a cursiva.
- Riesgo de alucinacion o de transcripcion plausible pero incorrecta en glifos ambiguos; conviene revisar casos con baja confianza o con discrepancias entre modos.
- No se redistribuyen imagenes de terceros; los datos de entrenamiento provienen de fuentes con sus propias condiciones de uso, que deben respetarse al reutilizar derivados.
- La licencia MIT cubre los artefactos publicados, pero el backbone upstream `tangut-mixocr` tambien es MIT; verificar atribuciones al redistribuir.
- No hay informacion sobre sesgos linguisticos especificos ni sobre comportamiento en dominios distintos al filologico.

## Enlaces

- Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-cursive-ocr
- Repositorio GitHub del modelo: https://github.com/LeonieGUO/vyutpatti-tangut-cursive-ocr
- Proyecto complementario Vyutpatti: https://github.com/LeonieGUO/vyutpatti
- Proyecto complementario Vyutpatti-Tangut: https://github.com/LeonieGUO/vyutpatti-tangut
- BabelStone, Cursive Tangut Examples (Andrew West): https://www.babelstone.co.uk/Tangut/CursiveExamples.html
- BabelStone, Cursive Tangut (Andrew West): https://www.babelstone.co.uk/Tangut/CursiveTangut.html
