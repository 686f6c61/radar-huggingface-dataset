# tinylens/tiny-manga-ocr-base

## Resumen

tiny-manga-ocr-base es un modelo de reconocimiento optico de caracteres (OCR) especializado en globos de dialogo y bloques de texto de manga japones. Lo desarrolla tinylens y se publica bajo licencia Apache-2.0. Su funcion es recibir un recorte de un unico globo o bloque de texto, en orientacion vertical u horizontal, y devolver la cadena de caracteres japonesa correspondiente. No localiza texto en una pagina completa: para eso requiere un detector previo.

El modelo combina un codificador de imagen ConvNeXt-nano, preentrenado en ImageNet-12k y ajustado, con un decodificador Transformer de 6 capas y anchura 384, y un vocabulario de 6.144 caracteres heredado del tokenizador de manga-ocr-base. Con 24,3 millones de parametros y un peso de 33 MB en ONNX int8, esta disenado para ejecutarse en entornos con recursos muy limitados, incluido un navegador web.

Su relevancia actual radica en que ofrece una alternativa mas ligera al referente del sector, kha-white/manga-ocr-base (111 M de parametros, 424 MB), con un CER ligeramente inferior en el conjunto de evaluacion publicado por el autor. La comparacion, no obstante, debe leerse con cautela: manga-ocr-base fue entrenado con aproximadamente el 90% de los recortes de prueba, mientras que este modelo nunca vio los titulos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-nano (codificador) + Transformer decoder de 6 capas, anchura 384 |
| Parametros totales | 24.285.680 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; salida limitada a 62 caracteres por recorte |
| Tipos de cuantizacion | int8 (ONNX cuantizado); fp32 (ONNX y safetensors) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (fp32 e int8) |
| Entrada | imagen 224x224 en escala de grises, replicada a 3 canales, normalizada a [-1, 1] |
| Vocabulario | 6.144 caracteres (tokenizador de manga-ocr-base) |
| Tamano del repo | 0,2 GB |
| Modelo base | timm/convnext_nano.in12k_ft_in1k |

## Arquitectura y entrenamiento

La arquitectura es un codificador-visual mas decodificador-de-texto. El codificador es ConvNeXt-nano de timm, inicializado desde `convnext_nano.in12k_ft_in1k` (pesos Apache-2.0). El decodificador es un Transformer de 6 capas con anchura 384 que genera un caracter por paso mediante decodificacion greedy, con tokens BOS (id 2) y EOS (id 3). La capa de salida comparte pesos con el embedding de tokens, por lo que la carga en PyTorch requiere `strict=False` para restaurar el atado de pesos. La imagen de entrada se convierte a escala de grises, se redimensiona a 224x224 sin preservar la relacion de aspecto y se normaliza.

El entrenamiento se realizo en dos etapas. La primera uso exclusivamente datos sinteticos: fragmentos de japones extraidos de CC-100, renderizados con 25 fuentes con licencia SIL Open Font License de google/fonts, en orientacion vertical y horizontal, de 1 a 3 lineas, con fondos de tramado, degradados y lineas de velocidad, contornos, desenfoque, ruido y reescalado. Fueron 90.000 pasos de 64 imagenes. La segunda etapa mezclo cada lote al 50% entre recortes reales de los 72 titulos de entrenamiento de Manga109-s (103.377 cajas de texto) y datos sinteticos, durante 40.000 pasos de 64 imagenes, con AdamW, tasa de aprendizaje 0,0003 y schedule coseno. El checkpoint se selecciono sobre 5 titulos adicionales reservados. Todo el entrenamiento se ejecuto en una unica RTX 5070 Ti.

## Capacidades

- Lectura de texto japones en recortes de globos de dialogo y bloques de texto de manga, tanto en orientacion vertical como horizontal.
- Manejo de tipografias de manga con contornos, fondos de tramado, degradados, lineas de velocidad, desenfoque, ruido y reescalado, gracias al entrenamiento sintetico con aumentos.
- Reconocimiento de texto de 1 a 62 caracteres por recorte, con precision que mejora en longitudes medias (16-30 caracteres).
- Ejecucion en navegador mediante ONNX Runtime Web, sin subir imagenes a un servidor.
- No realiza deteccion de texto ni segmentacion de globos: requiere un detector externo como ogkalu/comic-text-and-bubble-detector.
- No soporta tool calling, function calling, agentes, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de mangas escaneados: integrado en un pipeline con un detector de globos, el modelo transcribe cada recorte y permite generar subtitulos, indices de busqueda o traducciones asistidas sobre colecciones completas.
- Traduccion automatica de manga para lectores: el modelo extrae el texto japones de cada globo y lo entrega a un traductor; su tamano reducido permite desplegarlo en el mismo servidor que el traductor sin coste adicional significativo de VRAM.
- Aplicaciones web de lectura asistida: al ejecutarse como ONNX int8 en el navegador, permite ofrecer traduccion o transcripcion al vuelo sin enviar las imagenes del usuario a terceros, lo que simplifica el cumplimiento de privacidad.
- Herramientas de accesibilidad: transcripcion a voz del texto de un manga para lectores con discapacidad visual, ejecutandose en dispositivos de gama baja o moviles gracias a sus 33 MB en int8.
- Investigacion sobre OCR de japones: su licencia Apache-2.0 y su codigo de entrenamiento abierto lo hacen util como linea base reproducible para experimentos con Manga109-s y para comparar estrategias de datos sinteticos frente a datos reales.
- Procesamiento por lotes en CPU: con 67 ms por recorte en CPU de 4 hilos (int8), un servidor sin GPU puede transcribir decenas de miles de globos al dia, lo que abarata la catalogacion de archivos de manga.
- Preprocesado para busqueda semantica de dialogos: transcribir los globos de una obra permite construir un indice de texto consultable por personaje o escena, algo util para editoriales y equipos de localizacion.

## Benchmarks y rendimiento

Evaluacion sobre Manga109-s con las cajas de texto de 10 titulos nunca usados en entrenamiento ni seleccion (13.722 recortes, margen de 10 px). CER tras normalizacion NFKC, eliminacion de espacios y plegado de variantes de convencion de escritura; el CER estricto no pliega dichas variantes.

| Modelo | Parametros | Tamano (MB) | Licencia | CER % | Exact match % | CER estricto % | CPU, 4 hilos, por recorte |
|---|---|---|---|---|---|---|---|
| tinylens/tiny-manga-ocr-small | 7,4 M | 11 (int8) / 29 (fp32) | Apache-2.0 | 3,66 | 84,7 | 6,60 | 26 ms (int8 ONNX) |
| tinylens/tiny-manga-ocr-base | 24,3 M | 33 (int8) / 94 (fp32) | Apache-2.0 | 3,05 | 85,9 | 6,09 | 67 ms (int8 ONNX) |
| kha-white/manga-ocr-base | 111 M | 424 | Apache-2.0 | 3,61 | 84,5 | 8,04 | 197 ms (PyTorch) |

El modelo int8 ONNX obtiene CER 3,03% y exact match 86,0% sobre los mismos recortes. CER desglosado por longitud de texto (caracteres):

| Longitud | tiny-manga-ocr-base | manga-ocr-base |
|---|---|---|
| 1-5 | 5,08 | 5,26 |
| 6-15 | 2,60 | 2,91 |
| 16-30 | 1,78 | 2,45 |
| 31+ | 9,85 | 11,12 |

Advertencia del propio autor: manga-ocr-base fue entrenado con un 90% aleatorio de todas las cajas de texto de Manga109-s, de modo que vio aproximadamente el 90% de estos recortes de prueba durante el entrenamiento, mientras que este modelo nunca vio los titulos de evaluacion. La comparacion directa favorece artificialmente a manga-ocr-base en la practica, pese a los numeros mostrados.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32; unos 200-300 MB en int8 ONNX, incluyendo buffers de activacion.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100. Una RTX 3060 o superior es mas que suficiente.
- Cabe en cualquier GPU de consumo, incluidas GTX 1650, RTX 2050 y graficas integradas modestas; en la practica la CPU es suficiente.
- Despliegue: ONNX Runtime (incluido ONNX Runtime Web en navegador), PyTorch con `model.safetensors` y `model.py`, y exportacion a otros runtimes compatibles con ONNX. No hay soporte nativo documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje generativo.
- Latencia: 67 ms por recorte en CPU de 4 hilos con int8 ONNX; 197 ms para manga-ocr-base en PyTorch en las mismas condiciones. En GPU la latencia seria inferior, aunque no se publican cifras.
- Throughput estimado: aproximadamente 14-15 recortes por segundo por nucleo de CPU de 4 hilos con int8, escalable en paralelo por proceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | CER % (Manga109-s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-manga-ocr-base | 24,3 M | 62 caracteres por recorte | 3,05 | Apache-2.0 | Hugging Face, ONNX y safetensors |
| tiny-manga-ocr-small | 7,4 M | 62 caracteres por recorte | 3,66 | Apache-2.0 | Hugging Face, ONNX y safetensors |
| kha-white/manga-ocr-base | 111 M | no disponible | 3,61 | Apache-2.0 | Hugging Face, PyTorch |

La comparativa se limita a estos tres modelos porque son los unicos con resultados publicados sobre el mismo conjunto de evaluacion en la informacion disponible. El modelo small es la opcion mas rapida y ligera, con una perdida de precision de aproximadamente 0,6 puntos de CER respecto a base. Frente a manga-ocr-base, el modelo base ofrece menor tamano, menor latencia en CPU y mejor CER en el conjunto publicado, aunque la ventaja de CER esta condicionada por la fuga de datos de entrenamiento del competidor.

## Limitaciones y advertencias

- Procesa un unico bloque de texto por recorte; no detecta ni segmenta texto en una pagina. Es obligatorio usar un detector previo.
- Los bloques largos se comprimen a un cuadrado de 224x224 y la salida se corta a 62 caracteres, lo que degrada el CER en textos de 31 o mas caracteres (9,85%).
- Los titulos de Manga109 son mayoritariamente de los anos 70 a 2010; se espera menor precision con rotulacion inusual, efectos de sonido manuscritos, furigana muy pequena y estilos alejados de los datos de entrenamiento.
- Los furigana no se transcriben por separado: el modelo esta entrenado para emitir el texto principal tal como aparece anotado en Manga109-s.
- El vocabulario no cubre caracteres fuera de los 6.144 de manga-ocr-base; kanji poco frecuentes pueden salir mal.
- Riesgo de alucinacion en recortes con poco texto o ruido: la decodificacion greedy puede producir caracteres plausibles pero incorrectos, por lo que conviene validar la salida en produccion.
- Sesgo de dominio: el entrenamiento se apoya en fuentes sinteticas y en Manga109-s, por lo que el rendimiento en otros generos (webtoon, manga digital contemporaneo) no esta medido.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales sobre los pesos. El dataset Manga109-s tiene sus propias condiciones de uso, que deben respetarse si se reentrena.
- No apto para OCR de texto general, documentos, formularios ni otros idiomas distintos del japones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/tiny-manga-ocr-base
- Modelo hermano: https://huggingface.co/tinylens/tiny-manga-ocr-small
- Demo en navegador: https://huggingface.co/spaces/tinylens/tiny-manga-ocr
- Modelo de referencia: https://huggingface.co/kha-white/manga-ocr-base
- Detector de texto recomendado: https://huggingface.co/ogkalu/comic-text-and-bubble-detector
- Codigo de datos, entrenamiento, evaluacion y exportacion: https://github.com/DenDen047/agent-earning/tree/main/manga_ocr
- Modelo base del codificador: https://huggingface.co/timm/convnext_nano.in12k_ft_in1k
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/hal-utokyo/Manga109-s
