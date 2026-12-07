# ruedtim/trocr-zh-ratsmanuale-v3

## Resumen

trocr-zh-ratsmanuale-v3 es un modelo de reconocimiento de texto manuscrito (HTR) desarrollado por el Staatsarchiv des Kantons Zürich (Archivo Estatal del Cantón de Zúrich) para la lectura automatica de los Ratsmanuale zuriqueses, los libros de actas del consejo municipal fechados entre 1484 y 1798. Se trata de un fine-tuning de TrOCR base (333,9 millones de parametros) sobre el modelo dh-unibe/trocr-kurrent-XVI-XVII, especializado en las manos de la cancilleria tardo-medieval, en particular las del periodo 1484-1515, practicamente ausentes (0,2 % de las lineas) en los modelos anteriores de la serie.

El modelo forma parte de una familia de seis variantes orientadas a la relectura del proyecto (1484-1699), donde actua como una de las voces del voto por linea (ROVER) que combina varias lecturas para producir la transcripcion final. Su interes tecnico radica en que aborda un problema poco cubierto: la escritura kurrent alemana de finales de la Edad Media, con convenciones diplomaticas especificas (grafias y mayusculas originales, abreviaturas tal cual, marcas de particion como `uͦ` y `¬`).

Con 333,9 millones de parametros y una licencia MIT, es un modelo ligero y desplegable en hardware de consumo, pensado para digitalizacion de archivos historicos y proyectos GLAM (galerias, bibliotecas, archivos y museos). Su CER declarado en el conjunto de test es del 4,87 %, con mejoras notables en las manos tempranas (10,1 % estricto frente al 16,6 % del modelo v2 en el volumen B II 44 de 1509).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR base): encoder ViT + decoder transformer |
| Parametros totales | 333.921.792 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: un recorte de linea; salida: una linea de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | aleman (de), en grafia historica kurrent |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR base: un encoder de vision tipo ViT que procesa el recorte de imagen de una linea y un decoder transformer autoregresivo que genera la secuencia de caracteres. Es un fine-tuning de dh-unibe/trocr-kurrent-XVI-XVII, a su vez ajustado sobre TrOCR base. El entrenamiento parte de la version v2 de la serie y se ejecuta durante 2 epocas con learning rate 1e-5, batch 16 x 2, precision fp32, aumentacion de datos activada y semilla 42; la seleccion del checkpoint se hace sobre la media del CER de validacion y el CER de validacion del siglo XVI.

El conjunto de entrenamiento suma 91.751 lineas: 60.692 del split de entrenamiento del dataset staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines, 1.652 lineas de paginas GT/FINAL mas recientes procedentes de Transkribus y 29.407 pseudo-etiquetas para las manos de 1494-1515 (lineas donde dos modelos de un proyecto relacionado coinciden con un CER leniente inferior a 0,10; las letras provienen de su voto y la puntuacion, `¬` y diacriticos de v2). El volumen B II 44 (1509) se reserva integramente como test. El CER de validacion por epoca es de 4,45 % y 4,40 %. El autor documenta una perdida de entropia cruzada propia porque transformers 4.57 desplaza las etiquetas de `VisionEncoderDecoderModel` una segunda vez por defecto.

La entrada es un recorte de linea por llamada, cortado como en el dataset: el poligono de la linea unido a una banda alrededor de la linea base (0,8 x el interlineado de la pagina por arriba, 0,4 x por abajo), porque cerca del 10 % de los poligonos de Transkribus son bandas finas por defecto que cortan ascendentes y descendentes.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre recortes de linea de documentos historicos.
- Lectura de escritura kurrent alemana de los siglos XV a XVIII, con enfasis en las manos de 1484-1515.
- Transcripcion con convencion diplomatica: grafia y mayusculas originales, abreviaturas tal cual, `uͦ`, `¬` en fin de linea con particion.
- Salida de texto plano por linea (image-to-text), integrable en pipelines OCR/HTR.
- Participacion en esquemas de voto por linea (ROVER) junto a otros modelos de la familia y modelos externos (kraken-zh-kanzlei-v3, Transkribus).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo especializado de vision a texto.
- Capacidad multilingue limitada al aleman historico; no cubre otros idiomas.
- No dispone de modo thinking, vision general, audio ni otras capacidades fuera del HTR.

## Casos de uso

- Digitalizacion de actas municipales historicas: el modelo transcribe linea a linea los Ratsmanuale zuriqueses (1484-1798) y permite generar texto buscable a partir de imagenes de pagina completa segmentadas en lineas, con un CER en torno al 5 %.
- Relectura y correccion asistida de transcripciones previas: al formar parte del voto ROVER del proyecto (1484-1699), se usa como una de las voces que, combinadas por linea, reducen el error respecto a una unica lectura.
- Proyectos GLAM de archivos: bibliotecas y archivos pueden aplicar el modelo a fondos con escritura kurrent alemana y obtener transcripciones diplomaticas que respetan la grafia original para edicion documental.
- Investigacion historica y linguistica: la salida con convencion diplomatica (abreviaturas, `uͦ`, `¬`) sirve para estudios de paleografia y linguistica historica sin necesidad de normalizar el texto.
- Procesamiento por lotes en infraestructura modesta: con 334 millones de parametros y licencia MIT, se puede desplegar en estaciones de trabajo o servidores sin GPU de gama alta para digitalizar colecciones completas.
- Extraccion de entidades sobre documentos historicos: combinado con modelos de lenguaje posteriores, el texto transcrito alimenta pipelines de extraccion de fechas, cargos y nombres en actas del consejo.
- Entrenamiento y ajuste de modelos relacionados: al ser un fine-tuning documentado y con licencia permisiva, sirve como punto de partida para otras colecciones con escritura kurrent de la misma epoca.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card), sobre el split de test de staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines (7.813 lineas, volumenes completos reservados), CER con texto normalizado NFC y espacios colapsados, beam 4:

| Metrica | Valor |
|---|---|
| CER (beam 4), test completo | 4,87 % |

Desglose por periodo (CER, %) frente a otros modelos de la familia:

| Modelo | Todos | 1500s | 1600s | 1700s | Portadas |
|---|---:|---:|---:|---:|---:|
| v5 | 4,74 | 3,21 | 4,33 | 4,97 | 2,26 |
| v2 | 4,80 | 4,07 | 4,34 | 5,01 | 2,57 |
| v3 | 4,87 | 3,83 | 4,50 | 5,07 | 2,52 |
| v4wr | 4,88 | 3,85 | 4,73 | 4,99 | 2,35 |
| e6 | 5,04 | 4,93 | 4,62 | 5,20 | 2,70 |

Manos tempranas (CER estricto / leniente):

| Medicion | Lineas | v2 | v3 |
|---|---:|---:|---:|
| B II 44 (1509), reservado del entrenamiento | 80 | 16,6 / 12,9 | 10,1 / 6,1 |
| Paginas FINAL B II 7 p. 22 y B II 22 p. 35 | 138 | 15,8 | 7,3 |

Muestra corregida sobre la imagen (test ciego, 2026-11, intervalos del 95 % por bootstrap):

| Periodo | Lineas | Transkribus | v3 | v5 | v5 - v3 (95 %) |
|---|---:|---:|---:|---:|---|
| 1484-1515 | 35 | 6,4 | 7,2 | 6,3 | [-2,7; +0,6] |
| 1545-1551 | 35 | 15,7 | 19,4 | 19,0 | [-4,2; +2,6] |
| 1552-1574 | 98 | 14,2 | 6,9 | 5,6 | [-2,2; -0,4] |
| 1575-1599 | 34 | 9,8 | 4,8 | 3,3 | [-2,6; -0,6] |
| 1700-1774 | 34 | 6,6 | 3,2 | 3,5 | [-0,5; +1,3] |
| 1775-1798 | 112 | 4,2 | 2,0 | 1,9 | [-0,6; +0,2] |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, en torno a 1,3-1,5 GB para los pesos (333,9 millones de parametros); en fp16, aproximadamente 0,7 GB, mas memoria para el encoder de vision y los estados intermedios.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; A100, H100, RTX 4090 o RTX 3090 sobran para inferencia. El autor entreno el modelo en un Apple M2 Max con MPS.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en equipos con GPU integrada si se usa cuantizacion.
- Opciones de despliegue: transformers (TrOCRProcessor + VisionEncoderDecoderModel), vLLM, TGI, llama.cpp u Ollama si se convierte a GGUF; el modelo es compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada; al operar linea a linea, el coste por pagina depende del numero de lineas y del batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trocr-zh-ratsmanuale-v3 | 333,9 M | no disponible (linea a linea) | 4,87 % | MIT | Hugging Face |
| trocr-zh-ratsmanuale-v5 | 333,9 M | no disponible | 4,74 % | MIT (familia) | Hugging Face |
| trocr-zh-ratsmanuale-v2 | 333,9 M | no disponible | 4,80 % | MIT (familia) | Hugging Face |
| dh-unibe/trocr-kurrent-XVI-XVII | TrOCR base | no disponible | no disponible | no disponible | Hugging Face |
| kraken-zh-kanzlei-v3 | no disponible | no disponible | no disponible | no disponible | proyecto relacionado |

La comparativa se limita a la familia del propio proyecto y al modelo base, ya que no se dispone de datos de benchmarks de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado en un unico corpus y tradicion escrituraria (Ratsmanuale de Zúrich, kurrent aleman); el rendimiento fuera de ese dominio no esta documentado.
- El CER de referencia mezcla errores del modelo con errores de las transcripciones de referencia (estado GT o FINAL), por lo que las cifras no son un limite inferior puro del error del modelo.
- Las paginas FINAL se corrigieron a partir de un voto que incluye v3, lo que favorece al modelo en esa medicion.
- Riesgo de alucinacion en lineas danadas, ilegibles o con segmentacion incorrecta; el modelo puede generar texto plausible no presente en la imagen.
- Depende de un recorte de linea concreto (poligono mas banda alrededor de la linea base); otros recortes funcionan, pero degradan el rendimiento respecto a lo visto en entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; al tratarse de un corpus historico, puede reproducir convenciones y sesgos de la epoca en la grafia.
- Limitacion idiomatica: solo aleman historico; no cubre otros idiomas ni escritura moderna.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del dataset y del modelo base dh-unibe/trocr-kurrent-XVI-XVII antes de un despliegue en produccion.
- Para produccion se recomienda combinarlo con otras lecturas (voto ROVER) en lugar de usarlo como unica fuente, dado el CER cercano al 5 %.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruedtim/trocr-zh-ratsmanuale-v3
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines
- Dataset del proyecto (definicion de GT y FINAL): https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii
- Modelo base del fine-tuning: https://huggingface.co/dh-unibe/trocr-kurrent-XVI-XVII
- Version anterior de la serie: https://huggingface.co/ruedtim/trocr-zh-ratsmanuale-v2
