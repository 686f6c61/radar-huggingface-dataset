# tysirai/PBBN-CTC-MJST-STR

## Resumen

PBBN-CTC-MJST-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por tysirai en Hugging Face bajo el pipeline `image-to-text`. Resuelve la transcripcion de palabras y lineas de texto contenidas en imagenes naturales, un paso previo habitual en pipelines de OCR, indexacion de documentos y lectura automatizada de carteles o rotulos. El identificador del modelo sugiere una arquitectura basada en red neuronal profunda con decodificacion CTC (Connectionist Temporal Classification) entrenada sobre los corpus sinteticos MJSynth y SynthText.

El modelo es muy compacto: los metadatos del Hub registran 2.140.773 parametros (aproximadamente 2,14 millones), lo que lo situa en la categoria de modelos ligeros desplegables en CPU o GPU de gama baja. Se publica en formato safetensors con licencia Apache-2.0 para codigo y pesos, y se distribuye mediante la libreria propia `tysirai`, lo que implica que la inferencia depende de ese paquete en lugar de frameworks estandar como Transformers.

Su relevancia actual reside en que el autor reporta resultados de evaluacion en el conjunto de benchmarks clasicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y Union14M-L), lo que permite comparar su comportamiento en texto horizontal, curvo, multi-orientado y artistico. No obstante, los resultados no estan verificados y muestran una brecha muy marcada entre escenarios controlados y escenarios dificiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para STR con decodificacion CTC (detalles internos no disponibles) |
| Parametros totales | 2.140.773 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento con restricciones (ver advertencias) |
| Formato de pesos | safetensors |
| Libreria de inferencia | `tysirai` (libreria propia del autor) |
| Tarea | str/recognition (image-to-text) |
| Datasets de entrenamiento | tysirai/MJSynth-STR, tysirai/SynthText-STR |

## Arquitectura y entrenamiento

La informacion publicada no detalla la arquitectura interna mas alla de la nomenclatura del modelo, que apunta a un reconocedor de texto en escena con decodificacion CTC: un backbone de extraccion de caracteristicas visuales seguido de una cabeza de secuencia y una capa CTC que alinea las predicciones con la transcripcion sin necesidad de segmentacion por caracter. El prefijo "PBBN" no se describe en la model card y no se puede interpretar con rigor sin documentacion adicional. No se especifican el numero de capas, la resolucion de entrada, el tamano del vocabulario ni el mecanismo de atencion, si lo hubiera.

El entrenamiento se realizo sobre dos conjuntos sinteticos: MJSynth-STR y SynthText-STR, ambos alojados por el autor. MJSynth es un corpus sintetico de palabras renderizadas sobre fondos variados y SynthText genera texto incrustado en imagenes naturales sinteticas. No se indica el numero de tokens, imagenes o iteraciones, ni si hubo etapas de ajuste fino supervisado, aumento de datos o entrenamiento con datos reales. Tampoco se documenta el uso de tecnicas como beam search, lexicon-based decoding o modelos de lenguaje externos para corregir la salida.

## Capacidades

- Reconocimiento de texto en escena (STR) a partir de imagenes, devolviendo la transcripcion como texto.
- Especializacion en palabras o cadenas cortas renderizadas o incrustadas en imagenes, segun los datasets de entrenamiento sinteticos.
- Evaluado en benchmarks de texto horizontal, curvo, multi-orientado, artistico y de baja resolucion, aunque con rendimiento muy desigual.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta razonamiento multi-paso, modo de pensamiento ni capacidades multimodales mas alla de la lectura de texto en imagen.
- No se documenta soporte multilingue explicito; los idiomas soportados figuran como no disponibles.
- No se documenta deteccion de cajas de texto ni reconocimiento de parrafos o documentos completos; el pipeline declarado es image-to-text a nivel de reconocimiento de cadenas.

## Casos de uso

- Digitalizacion de rotulos y carteles: el modelo puede transcribir texto corto presente en fotografias de senalizacion o comercios, aprovechando su entrenamiento sobre SynthText para texto incrustado en escenas naturales.
- Indexacion de imagenes en catalogos: en un pipeline que primero detecta regiones de texto y luego pasa cada recorte al modelo, permite anadir metadatos textuales a imagenes de producto o archivo fotografico.
- Lectura de matriculas o etiquetas en entornos controlados: con imagenes frontales y bien iluminadas, el modelo puede extraer cadenas alfanumericas cortas; su tamano de 2,14 millones de parametros facilita el despliegue en dispositivos con recursos limitados.
- Preprocesado para OCR de documentos escaneados: como etapa de reconocimiento de lineas cortas o titulares dentro de un sistema mayor, siempre que la calidad de imagen sea alta y el texto sea horizontal.
- Filtrado y moderacion de contenido visual: para detectar palabras clave en imagenes subidas por usuarios antes de un analisis mas profundo, aunque el bajo rendimiento en escenarios dificiles limita su fiabilidad.
- Prototipado e investigacion en STR: el modelo sirve como linea base ligera para comparar tecnicas de decodificacion CTC o estrategias de aumento de datos sobre los benchmarks publicados por el autor.
- Automatizacion de inventario en almacenes: lectura de etiquetas impresas en cajas o estanterias cuando las condiciones de captura son homogeneas y el texto es corto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados). Todos los conjuntos corresponden a la split de test salvo COCO-Text-V2 (valid) y los subconjuntos de Union14M-L (benchmark_curve, benchmark_multi_oriented, benchmark_artistic).

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 63,87 | 84,80 |
| SVT | 55,64 | 82,37 |
| IC03 | 70,90 | 84,77 |
| IC13 | 68,86 | 85,05 |
| IC15 | 34,04 | 66,52 |
| SVTP | 34,26 | 69,25 |
| CUTE80 | 33,68 | 64,33 |
| SVHN | 26,65 | 27,77 |
| COCO-Text-V2 | 26,21 | 50,99 |
| TextZoom | 59,51 | 77,95 |
| Union14M-L curve | 0,74 | 18,10 |
| Union14M-L multi-oriented | 0,37 | 4,16 |
| Union14M-L artistic | no disponible (truncado en la informacion) | no disponible |

La lectura de estos datos muestra un rendimiento aceptable en conjuntos de texto horizontal relativamente limpio (IC03, IC13, IIIT5K, TextZoom) y una caida severa en texto curvo, multi-orientado, artistico y en imagenes de escenas complejas como SVHN o COCO-Text-V2. La metrica 1 - NED, mas tolerante que la exactitud de palabra, indica que el modelo captura parte de la secuencia incluso cuando falla la coincidencia exacta.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 2,14 millones de parametros, el peso en precision completa ocupa del orden de decenas de MB; la VRAM real dependera del tamano de las imagenes de entrada y del batch, y no esta documentada.
- GPU recomendadas: no disponible. Por tamano, el modelo es desplegable en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: si, previsiblemente en practicamente cualquier GPU con al menos 2-4 GB de VRAM, aunque no hay cifras oficiales.
- Opciones de despliegue: la model card declara la libreria `tysirai` como `library_name`, por lo que la inferencia se realiza a traves de ese paquete. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje y no a reconocedores STR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Los reconocedores STR clasicos de referencia (CRNN, ASTER, MORAN, PARSeq, ABINet) no aparecen evaluados en la misma tabla del autor, y el model-index solo incluye los resultados de este modelo. Por tanto, la comparativa cuantitativa con alternativas queda como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PBBN-CTC-MJST-STR | 2.140.773 | no aplica | Ver tabla de benchmarks | Apache-2.0 (pesos y codigo) | Hugging Face, libreria `tysirai` |
| Alternativas STR de referencia | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de los benchmarks estan marcados como no verificados (`verified: false`) y proceden de un tablero propio del autor (TysirAI str board 2026.6), no de una evaluacion independiente.
- Rendimiento muy bajo en texto curvo (0,74 % de word accuracy en Union14M-L curve) y multi-orientado (0,37 %), lo que desaconseja su uso en escenas no horizontales.
- Caida notable en escenas naturales complejas: 26,65 % en SVHN y 26,21 % en COCO-Text-V2, con 1 - NED de solo 27,77 % en SVHN.
- La licencia de los datos de entrenamiento presenta restricciones: MJSynth figura como "unknown" y SynthText se distribuye bajo VGG Terms of Access, grupo 2 (investigacion, sin uso comercial). Aunque los pesos se publican como Apache-2.0, el uso comercial del modelo puede estar condicionado por estas condiciones de los datos.
- La dependencia de la libreria propietaria `tysirai` limita la portabilidad y la integracion con ecosistemas estandar de inferencia.
- No se documentan idiomas soportados, vocabulario ni comportamiento fuera del alfabeto latino, por lo que no se puede asumir cobertura multilingue.
- Riesgo de alucinacion en el sentido de transcripciones plausibles pero incorrectas: la decodificacion CTC sin modelo de lenguaje corrector puede producir cadenas validas en apariencia ante imagenes degradadas.
- No se documenta el preprocesado esperado (resolucion, normalizacion, recorte), lo que complica reproducir los resultados reportados.
- El modelo no realiza deteccion de texto: requiere que la imagen de entrada contenga ya la region de texto a reconocer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/PBBN-CTC-MJST-STR
- Dataset de resultados del tablero STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset de entrenamiento MJSynth-STR: https://huggingface.co/datasets/tysirai/MJSynth-STR
- Dataset de entrenamiento SynthText-STR: https://huggingface.co/datasets/tysirai/SynthText-STR
- Datasets de evaluacion referenciados: tysirai/IIIT5K-STR, tysirai/SVT-STR, tysirai/IC03-STR, tysirai/IC13-STR, tysirai/IC15-STR, tysirai/SVTP-STR, tysirai/CUTE80-STR, tysirai/SVHN-STR, tysirai/COCO-Text-V2-STR, tysirai/TextZoom-STR, tysirai/Union14M-L-STR (todos bajo https://huggingface.co/datasets/)
