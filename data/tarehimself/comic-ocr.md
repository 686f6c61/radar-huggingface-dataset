# TareHimself/comic-ocr

## Resumen

`comic-ocr` es un modelo de reconocimiento optico de caracteres (OCR) especializado en bocadillos de dialogo y cartelas de comics, manga, manhwa y manhua. Lo desarrolla el usuario TareHimself y forma parte del ecosistema del proyecto `comic-localizer`, donde se combina con `comic-detector` para localizar primero los recortes de texto y transcribirlos despues.

El modelo adopta una arquitectura vision-encoder-decoder: un codificador DINOv2-small (Meta) y un decodificador GPT-2 de 4 capas, con unos 35 millones de parametros en total. Su tarea concreta es recibir el recorte de un solo bocadillo y devolver el texto junto con la etiqueta de idioma (`ja`, `en`, `es`, `ko` o `zh`), generando caracter a caracter a partir de un vocabulario de 9.845 caracteres.

Su relevancia radica en que cubre cinco idiomas y un dominio muy especifico (rotulacion de comics) con un modelo pequeno, licencia Apache 2.0 y un peso de repositorio de apenas 0,1 GB, lo que permite ejecutarlo en hardware modesto dentro de pipelines de traduccion y localizacion automatica de comics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (codificador DINOv2-small + decodificador GPT-2 de 4 capas) |
| Parametros totales | 34.983.168 (~35M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el decodificador genera hasta ~200 caracteres; la entrada tiene resolucion fija 252x252) |
| Tipos de cuantizacion | No especificados por el autor; compatible con cuantizaciones dinamicas de PyTorch/ONNX por ser un modelo pequeno |
| Idiomas soportados | japones (ja), ingles (en), espanol (es), coreano (ko), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 0,1 GB), libreria transformers |
| Modelo base | facebook/dinov2-small |
| Pipeline | image-to-text |
| Vocabulario de salida | 9.845 caracteres |
| Entrada | Recorte RGB de un bocadillo, reescalado con padding a 252x252 |
| Salida | Texto + etiqueta de idioma (`ja`, `en`, `es`, `ko`, `zh`) |

## Arquitectura y entrenamiento

El modelo es un `VisionEncoderDecoderModel` de Hugging Face. El codificador es DINOv2-small de Meta (pesos originales bajo Apache 2.0) y el decodificador es un GPT-2 de 4 capas. La generacion es autoregresiva, caracter a caracter, desde un vocabulario de 9.845 simbolos; el primer token de la salida codifica el idioma detectado y el resto es la transcripcion.

El entrenamiento se realizo exclusivamente con datos sinteticos: mas de 20 millones de recortes generados, sin paginas reales de comics. Las frases proceden de Tatoeba (CC BY 2.0 FR), renderizadas con 91 fuentes libres (OFL o Apache 2.0) sobre imagenes CC0 y de dominio publico. No se menciona el uso de RLHF ni DPO, ni el numero de tokens de entrenamiento o el detalle del optimizador; esa informacion no esta disponible en la model card.

## Capacidades

- OCR de texto en bocadillos de dialogo y cartelas de comics, manga, manhwa y manhua.
- Deteccion automatica del idioma del recorte entre japones, ingles, espanol, coreano y chino.
- Generacion autoregresiva caracter a caracter a partir de imagenes RGB de 252x252.
- Manejo de fuentes tipograficas variadas (91 fuentes en entrenamiento) y texto sobre fondos de color uniforme o suave.
- Soporte de multiples lineas: en ingles, espanol y coreano los saltos de linea se convierten en espacios; en japones se omite el furigana.
- Entrenado especificamente para recortes individuales, no para paginas completas.

## Casos de uso

- Traduccion automatica de manga en local: el modelo se combina con `comic-detector` para obtener recortes de cada bocadillo, transcribirlos con `comic-ocr` y enviar el texto a un traductor; el modelo encaja porque devuelve texto y idioma en una sola pasada y pesa 35M.
- Localizacion de comics para editoriales: como parte del plugin `ComicOCR` de `comic-localizer`, el modelo extrae el texto original de cada bocadillo para alimentar memorias de traduccion o glosarios terminos recurrentes.
- Pipelines de automatizacion editorial: generacion de subtitulos o transcripciones texto-plano a partir de paginas escaneadas, separando por recorte el OCR del modelo OCR y el detector de bocadillos.
- Digitalizacion de archivos de comics para investigacion linguistica: el modelo etiqueta cada recorte con su idioma, lo que permite segmentar corpus multilingues (ja, en, es, ko, zh) a partir de un mismo volumen o serie.
- Sistemas de lectura accesible: transcripcion de bocadillos para lectores con discapacidad visual, integrandose en un lector de comics donde los recortes pasan por `comic-detector` y luego por `comic-ocr`.
- Control de calidad en flujos OCR: uso del modelo como segunda opinion o verificador sobre recortes que otros motores OCR genericos fallan, dado su rendimiento especifico en manga japones y coreano.
- Prototipado rapido en entornos sin GPU: al ser un modelo de 35M y 0,1 GB, puede ejecutarse en CPU o en GPUs modestas dentro de notebooks y demos interactivas de transcripcion de comics.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre recortes de comics reales localizados por `comic-detector` con el fondo limpio. Se considera acierto solo si todo el texto es correcto; en ingles y espanol se ignoran mayusculas, tildes, espacios y puntuacion.

| Categoria | Aciertos | Total |
|---|---|---|
| Dialogo en japones | 192 | 206 |
| Coreano | 45 | 47 |
| Chino | 22 | 22 |
| Espanol (hasta 64 letras) | 55 | 58 |
| Ingles (hasta 64 letras) | 37 | 43 |
| Ingles y espanol (mas largos) | 6 | 7 |

Comparativa directa: en los mismos recortes japoneses, `manga-ocr` obtiene 186 de 206 aciertos, ligeramente por debajo de `comic-ocr`. El autor advierte de que estas cifras pueden ser algo optimistas porque los errores observados influyeron en la planificacion de entrenamientos posteriores, y que los recortes de ingles y espanol provienen solo de 12 paginas.

Rendimiento por longitud (texto generado o controlado):

| Idioma | Rango de longitud | Aciertos |
|---|---|---|
| Ingles | 65 a 100 letras | 89% |
| Ingles | 110 a 190 letras | 52% |
| Coreano | texto largo | cae de 43% a 10% |
| Chino | 40 a 80 caracteres | 27% |

Texto mas alla de 200 letras se trunca en la salida.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para los 35M de parametros; en FP16 o cuantizado, cientos de MB. Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU consumer actual (GTX 1660, RTX 3060 o superior) es mas que suficiente; en A100, H100 o RTX 4090 el cuello de botella pasa a ser el preprocesado de imagenes y el numero de recortes, no el modelo.
- Ejecucion en CPU: viable para prototipado; el rendimiento esta limitado por el coste por recorte, dado que el modelo genera caracter a caracter.
- Opciones de despliegue: `transformers` (`VisionEncoderDecoderModel`, `AutoImageProcessor`, `AutoTokenizer`), exportacion a ONNX o TorchScript recomendable para servir; vLLM y Ollama no son el camino natural porque el modelo es vision-encoder-decoder y no un LLM de chat, aunque `llama.cpp` puede soportar vision-encoder-decoder via conversion a GGUF si se necesita. TGI no es la opcion principal.
- Latencia y throughput: no disponibles en la model card. Se recomienda medir por recorte en el hardware objetivo, ya que el coste dominante es la generacion autoregresiva de hasta ~200 caracteres por recorte.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto/entrada | Licencia | Rendimiento en manga japones |
|---|---|---|---|---|---|
| TareHimself/comic-ocr | ~35M | ja, en, es, ko, zh | Recorte 252x252, salida hasta ~200 caracteres | Apache 2.0 | 192/206 |
| kha-white/manga-ocr-base | No disponible | japones (principalmente) | Recorte de bocadillo | Apache 2.0 | 186/206 en los mismos recortes |
| Tesseract (OCR generico) | No es un transformer; no disponible | Multiples | Pagina o recorte | Apache 2.0 | No disponible en esa comparativa |
| TareHimself/comic-detector | No disponible | No aplica (detector) | Pagina completa | Apache 2.0 | Usado como paso previo en los tests |

Nota: no se dispone de comparativas con otros modelos especificos de OCR de comics multilingues en la informacion proporcionada.

## Limitaciones y advertencias

- Texto largo es el punto debil: 89% de aciertos en ingles entre 65 y 100 letras, 52% entre 110 y 190; coreano cae del 43% al 10%; chino se queda en 27% entre 40 y 80 caracteres; por encima de 200 letras hay truncamiento.
- No lee paginas completas: requiere recortes de un solo bocadillo o cartela, idealmente con el fondo limpio, y una etapa previa de deteccion tipo `comic-detector`.
- En fuentes manuscritas confunde `f` con `P` y `O` con `0`.
- Recortes con solo puntuacion (`...`, `!!`) producen un idioma aleatorio; lo mismo puede ocurrir con texto que mezcla dos idiomas.
- No esta entrenado para onomatopeyas dibujadas ni efectos de sonido.
- Los saltos de linea se convierten en espacios en ingles, espanol y coreano, por lo que palabras partidas con guion quedan como `EN- GLAND`; en japones se omite el furigana.
- Datos de entrenamiento 100% sinteticos: no vio paginas reales de comics, lo que puede producir un sesgo hacia tipografias limpias y fondos uniformes y un rendimiento inferior en escaneos ruidosos, papel amarillento o tramas complejas.
- El autor advierte de que los resultados publicados pueden ser optimistas al haberse usado los errores observados para planificar entrenamientos posteriores; los recortes de ingles y espanol provienen de solo 12 paginas.
- Licencia Apache 2.0: uso comercial permitido; el dataset Tatoeba es CC BY 2.0 FR, por lo que conviene revisar obligaciones de atribucion si se redistribuye el modelo o datos derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-30: proyecto muy reciente sin validacion externa.
- Se recomienda fijar la revision (`revision="v1"` en el ejemplo del autor) para evitar roturas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TareHimself/comic-ocr
- Repositorio del plugin y proyecto: https://github.com/TareHimself/comic-localizer
- Detector de bocadillos complementario: https://huggingface.co/TareHimself/comic-detector
- Modelo base del codificador (DINOv2-small): https://github.com/facebookresearch/dinov2
- Dataset de frases original: https://tatoeba.org
- Modelo comparable de referencia (manga-ocr): https://huggingface.co/kha-white/manga-ocr-base
