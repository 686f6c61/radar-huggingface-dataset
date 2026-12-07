# ruedtim/trocr-zh-ratsmanuale-v5

## Resumen

trocr-zh-ratsmanuale-v5 es un modelo de reconocimiento de texto manuscrito (HTR) especializado en los Ratsmanuale del Archivo Estatal del Cantón de Zúrich (Staatsarchiv des Kantons Zürich), un corpus de actas del consejo municipal escritas en alemán entre 1484 y 1798 en escritura Kurrent. Lo desarrolla el propio archivo, y se distribuye como un fine-tune de TrOCR base (333,9 millones de parámetros) sobre el modelo `dh-unibe/trocr-kurrent-XVI-XVII`.

El modelo resuelve un problema muy concreto: la transcripción automática de documentos históricos manuscritos con ortografía y convenciones diplomáticas originales (mayúsculas y minúsculas tal cual, el carácter `uͦ`, el signo `¬` al final de línea con guion, abreviaturas sin expandir). Se trata del mejor modelo individual de una familia de siete, con un CER del 4,74 % sobre las 7.813 líneas del conjunto de test.

Es relevante para el ámbito GLAM (galerías, bibliotecas, archivos y museos) porque demuestra que un archivo puede entrenar y desplegar su propio modelo HTR con recursos modestos (un Apple M2 Max) y publicarlo con licencia MIT, ofreciendo una alternativa abierta a servicios comerciales de transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR base (VisionEncoderDecoder: encoder ViT + decoder transformer) |
| Parametros totales | 333.921.792 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa una línea de imagen por llamada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | alemán (de) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | ruedtim/trocr-zh-ratsmanuale-v3 |
| Tarea | image-to-text (reconocimiento de texto manuscrito) |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR en su variante base: un encoder de visión tipo ViT que procesa el recorte de una línea de imagen y un decoder transformer autorregresivo que genera la secuencia de caracteres. Con 333,9 millones de parámetros, es un modelo compacto pensado para inferencia línea a línea, no para páginas completas.

El entrenamiento parte de `trocr-zh-ratsmanuale-v3` y aplica una época adicional con learning rate 1e-5, batch 16 × 2, precisión fp32, aumento de datos activado y semilla 42, seleccionando el checkpoint por la media del CER de validación y el CER de validación del siglo XVI. El conjunto de entrenamiento suma 147.344 líneas: 60.692 del split de train del dataset `staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines`, 1.652 líneas de páginas GT/FINAL más recientes y 85.000 pseudo-etiquetas de 1484–1599 generadas por un voto de cinco modelos (se aceptan líneas donde el voto y al menos 3 de las otras 4 lecturas coinciden con un CER lenient inferior a 0,10; las letras provienen del voto y el signo `¬` y la puntuación de v3). El CER de validación resultante es del 4,37 % (3,33 % en el siglo XVI). El autor documenta un detalle técnico relevante: usa su propia pérdida de entropía cruzada porque transformers 4.57 desplaza las etiquetas de `VisionEncoderDecoderModel` una segunda vez por defecto.

## Capacidades

- Reconocimiento de texto manuscrito histórico en escritura Kurrent alemana, línea a línea.
- Reproducción de la convención diplomática del proyecto: ortografía y uso de mayúsculas originales, el carácter `uͦ`, el signo `¬` al final de línea con guion y abreviaturas tal como están escritas.
- Entrada de imagen (recorte de una línea) y salida de texto; una línea por llamada.
- Cobertura de tres siglos de escritura (1484–1798), con mejor rendimiento en el siglo XVI.
- Capacidad de servir como una de las voces en un esquema de votación por líneas (ROVER) junto a otros modelos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni audio; su alcance es exclusivamente HTR.

## Casos de uso

- Digitalización masiva de actas municipales históricas: el modelo transcribe línea a línea los Ratsmanuale del archivo de Zúrich con un CER por debajo del 5 %, lo que permite generar borradores de transcripción que el personal revisa y corrige en lugar de teclear desde cero.
- Búsqueda full-text sobre fondos manuscritos: al convertir las imágenes en texto, se habilita la indexación y búsqueda de nombres, fechas y decisiones del consejo en corpus de los siglos XVI a XVIII.
- Votación por consenso (ROVER) en pipelines HTR: el modelo está pensado para combinarse línea a línea con v3, e6 y otros modelos; en esos esquemas aporta la lectura más precisa para 1552–1599.
- Investigación histórica y lingüística: la preservación de la ortografía original y las abreviaturas permite estudiar la evolución del alemán de la cancillería sin normalización previa.
- Extracción de metadatos de sesión: combinado con los modelos de cabeceras (`trocr-zh-ratsmanuale-heads-v1`) y de números de página (`trocr-zh-ratsmanuale-pagenumbers-v1`) de la misma familia, permite estructurar automáticamente fecha, presidente y consejo de cada sesión.
- Archivística GLAM con presupuesto limitado: al ser un fine-tune de 334 M entrenado en un Apple M2 Max, otros archivos pueden replicar el flujo con hardware de consumo y publicar sus resultados con licencia MIT.

## Benchmarks y rendimiento

Resultados declarados por el autor (CER sobre texto normalizado NFC con espacios colapsados, beam 4, 7.813 líneas de test):

| Modelo | Global | 1500s | 1600s | 1700s | Portadas |
|---|---:|---:|---:|---:|---:|
| v5 | **4,74** | **3,21** | **4,33** | **4,97** | **2,26** |
| v2 | 4,80 | 4,07 | 4,34 | 5,01 | 2,57 |
| v3 | 4,87 | 3,83 | 4,50 | 5,07 | 2,52 |
| v4wr | 4,88 | 3,85 | 4,73 | 4,99 | 2,35 |
| e6 | 5,04 | 4,93 | 4,62 | 5,20 | 2,70 |

Muestras corregidas sobre la imagen (intervalos de confianza del 95 % por bootstrap):

| Periodo | Líneas | Texto Transkribus | v3 | v5 | v5 − v3 (95 %) |
|---|---:|---:|---:|---:|---|
| 1484–1515 | 35 | 6,4 | 7,2 | 6,3 | [−2,7; +0,6] |
| 1545–1551 | 35 | 15,7 | 19,4 | 19,0 | [−4,2; +2,6] |
| 1552–1574 | 98 | 14,2 | 6,9 | **5,6** | **[−2,2; −0,4]** |
| 1575–1599 | 34 | 9,8 | 4,8 | **3,3** | **[−2,6; −0,6]** |
| 1700–1774 | 34 | 6,6 | 3,2 | 3,5 | [−0,5; +1,3] |
| 1775–1798 | 112 | 4,2 | 2,0 | 1,9 | [−0,6; +0,2] |

Manuscritos tempranos (estricto / lenient):

| Sistema | B II 44 p. 7 (61 líneas) | FINAL B II 7/22 (138 líneas) | FINAL B II 29/38/52 (208 líneas) |
|---|---:|---:|---:|
| v3 | 10,2 / 5,7 | 7,3 / 4,5 | 6,4 / 4,0 |
| v5 | **9,3 / 5,3** | **6,8 / 4,5** | **6,1 / 3,9** |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; con 333,9 M de parámetros, la inferencia en fp32 requiere aproximadamente 1,3 GB de pesos, y en fp16 alrededor de 0,7 GB.
- GPU recomendadas: no disponibles en la información; el modelo se entrenó en un Apple M2 Max vía MPS, lo que indica que hardware de consumo es suficiente.
- Cabe en cualquier GPU de consumo con al menos 2 GB de VRAM libre, dado el tamaño del modelo.
- Opciones de despliegue: transformers (librería declarada), con pipeline `image-to-text`; el tag `endpoints_compatible` sugiere compatibilidad con los endpoints de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trocr-zh-ratsmanuale-v5 | 333,9 M | no disponible | 4,74 % | MIT | Hugging Face |
| trocr-zh-ratsmanuale-v3 | 333,9 M | no disponible | 4,87 % | MIT (misma familia) | Hugging Face |
| trocr-zh-ratsmanuale-v4wr | 333,9 M | no disponible | 4,88 % | MIT (misma familia) | Hugging Face |
| dh-unibe/trocr-kurrent-XVI-XVII | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación externa con modelos HTR de otros proveedores (Transkribus, Kraken) no está disponible en la información proporcionada; el autor solo aporta una referencia al texto de Transkribus en las tablas de evaluación.

## Limitaciones y advertencias

- Especialización extrema: solo transcribe escritura Kurrent alemana de los Ratsmanuale de Zúrich; no es un OCR general ni un modelo multilingüe.
- Entrada de una línea por llamada: requiere un paso previo de segmentación de líneas; el modelo espera recortes con el polígono de línea unido a una banda alrededor de la línea base (0,8 × el interlineado por arriba, 0,4 × por abajo), porque cerca del 10 % de los polígonos de Transkribus son bandas finas que cortan ascendentes y descendentes.
- Las cifras de CER mezclan errores del modelo con errores de las transcripciones de referencia (estado GT o FINAL), según advierte el propio autor.
- Rendimiento desigual por periodo: en 1545–1551 el CER es del 19,0 % en la muestra corregida, muy por encima de la media; en 1484–1515 ronda el 6–7 %.
- Riesgo de alucinación en pasajes degradados: como todo modelo generativo de texto, puede producir lecturas plausibles pero incorrectas en imágenes de baja calidad.
- Sesgos: no se documentan sesgos sociales, pero el corpus refleja la perspectiva de la élite administrativa de Zúrich de los siglos XVI a XVIII.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las condiciones del modelo base `dh-unibe/trocr-kurrent-XVI-XVII` y del dataset de origen.
- Advertencia técnica de implementación: con transformers 4.57, `VisionEncoderDecoderModel` desplaza las etiquetas una segunda vez por defecto; el autor resolvió esto con una pérdida propia, un detalle a tener en cuenta al reproducir el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruedtim/trocr-zh-ratsmanuale-v5
- Modelo base: https://huggingface.co/ruedtim/trocr-zh-ratsmanuale-v3
- Modelo original de la familia: https://huggingface.co/dh-unibe/trocr-kurrent-XVI-XVII
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines
- Documentación del dataset (qué significan GT y FINAL): https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii#what-gt-and-final-mean
- Modelo de cabeceras de sesión: https://huggingface.co/ruedtim/trocr-zh-ratsmanuale-heads-v1
- Modelo de números de página: https://huggingface.co/ruedtim/trocr-zh-ratsmanuale-pagenumbers-v1
