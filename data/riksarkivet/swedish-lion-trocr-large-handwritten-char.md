# Riksarkivet/swedish-lion-trocr-large-handwritten-char

## Resumen

Swedish Lion es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) para documentos historicos en sueco, desarrollado por el Archivo Nacional de Suecia (*Riksarkivet*) en el marco de una iniciativa de infraestructura de investigacion financiada por el Consejo Sueco de Investigacion (*Vetenskapsradet*). Su objetivo es hacer que los fondos de archivo sean legibles por maquina y plenamente consultables, tanto para la investigacion como para el publico general.

La variante descrita aqui, `swedish-lion-trocr-large-handwritten-char`, es un modelo a nivel de linea basado en `microsoft/trocr-large-handwritten` (arquitectura vision-encoder-decoder), afinado para sueco historico con tokenizacion a nivel de caracter. Cuenta con aproximadamente 507 millones de parametros, una entrada de imagen fija de 1024 x 192 pixeles (anchura x altura) y una longitud maxima de secuencia de 128 tokens durante el entrenamiento. Se publica bajo licencia CC BY 4.0, lo que permite uso comercial con atribucion.

El modelo forma parte de una familia de tres variantes (dos *base* y una *large*, con tokenizacion por tokens o por caracteres) que ofrecen distintos compromisos entre velocidad y precision. La variante *large* con tokenizacion por caracteres prioriza la exactitud sobre la velocidad de decodificacion, y esta pensada para integrarse en pipelines completos de transcripcion como HTRflow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder-decoder (TrOCR, tipo transformer) |
| Parametros totales | 507.021.312 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Maximo de 128 tokens en entrenamiento (secuencia de salida); entrada de imagen fija de 1024 x 192 pixeles |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sueco (sv), orientado a sueco historico (siglos XVII-XIX) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Safetensors (tamano del repo: 2.0 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR de tipo vision-encoder-decoder: un codificador de vision procesa la imagen de una linea de texto manuscrito y un decodificador autoregresivo genera la transcripcion. En esta variante el decodificador opera a nivel de caracter, transcribiendo un caracter por paso, lo que resulta mas lento que la tokenizacion por tokens pero generalmente mas preciso. La entrada se fija en 1024 x 192 pixeles, una resolucion mayor y con mejor relacion de aspecto para HTR que los 384 x 384 de los TrOCR originales y de versiones previas de Swedish Lion.

El entrenamiento empleo 31.000 paginas (aproximadamente 1,7 millones de lineas) de escritura manuscrita sueca historica, datada principalmente entre los siglos XVII y XIX, con transcripciones manuales del Archivo Nacional de Suecia e instituciones asociadas. El conjunto se dividio a nivel de pagina en 29.254 paginas de entrenamiento y 1.746 de evaluacion interna, resultando en unos 1,6 millones de lineas de entrenamiento y unas 90.000 de evaluacion. Cada linea se recorto mediante su poligono y se coloco sobre fondo blanco. Se aplico aumento de datos combinando aleatoriamente ajuste de brillo, ajuste de contraste, simulacion de *bleed-through*, ruido, desenfoque e intercambio de espacios de color. La longitud maxima se fijo en 128 para todas las variantes.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de linea sobre imagenes de documentos de archivo.
- Transcripcion de sueco historico de los siglos XVII a XIX, incluyendo caligrafias y ortografias antiguas.
- Generacion autoregresiva caracter a caracter con mayor precision que las variantes basadas en tokens.
- Integracion en pipelines de segmentacion y transcripcion (HTRflow) para procesar paginas completas.
- Entrada de imagen de alta resolucion relativa (1024 x 192) adaptada a lineas de texto largas.
- No dispone de tool calling, function calling, modo agente, vision general, audio ni modo de razonamiento: es un modelo especializado exclusivamente en image-to-text.

## Casos de uso

- Digitalizacion masiva de fondos de archivo: transcripcion automatica de millones de lineas manuscritas de los siglos XVII-XIX para crear indices consultables, usando el modelo dentro de un pipeline HTRflow que segmenta lineas con un modelo YOLO y transcribe cada una con esta variante *large*.
- Investigacion historica y genealogica: busqueda full-text sobre documentos que antes solo eran consultables manualmente, aprovechando la mayor precision de la tokenizacion por caracteres en caligrafias dificiles.
- Extraccion de datos para humanidades digitales: generacion de corpus estructurados (por ejemplo, en Page XML o JSON) a partir de actas, registros parroquiales o correspondencia, con trazabilidad por linea.
- Servicios publicos de consulta de archivos: transcripcion bajo demanda de documentos solicitados por ciudadanos, donde prima la exactitud sobre la latencia.
- Control de calidad y revision asistida: transcripcion automatica previa que un paleografo revisa y corrige, reduciendo el esfuerzo manual gracias a la menor tasa de error de caracteres de la variante *large*.
- Procesamiento por lotes en infraestructura de investigacion: ejecucion nocturna sobre volumenes grandes de paginas en servidores con GPU, donde el coste computacional de la decodificacion por caracteres es asumible frente al beneficio en precision.

## Benchmarks y rendimiento

La model card describe una evaluacion mediante tasa de error de caracteres (CER) sobre el conjunto `Riksarkivet/eval_htr_out_of_domain_lines`, compuesto por lineas muestreadas de 19 volumenes de archivo no presentes en el entrenamiento. Las transcripciones se generaron con busqueda por haces (*beam search*) de tamano 4, se normalizo el espacio en blanco y los errores se calcularon con `jiwer`. La model card cita como linea base el modelo previo `Riksarkivet/trocr-base-handwritten-hist-swe-2`.

No obstante, la informacion proporcionada corta la tabla comparativa de CER antes de mostrar los valores numericos, por lo que no se dispone de cifras concretas.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 507 millones de parametros en precision completa (fp32) el peso ronda los 2 GB, y en fp16/bf16 aproximadamente 1 GB, mas el coste de las activaciones del codificador de vision para imagenes de 1024 x 192.
- GPU recomendadas: no especificadas por el autor; por tamano, el modelo cabe holgadamente en GPU de consumo modernas (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPU de centro de datos (A100, H100) para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, dado el tamano del modelo (unos 2 GB de pesos en el repositorio).
- Opciones de despliegue: `transformers` (TrOCRProcessor + VisionEncoderDecoderModel) es la via documentada; para paginas completas, HTRflow con segmentacion YOLO previa. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card solo indica cualitativamente que la tokenizacion por caracteres es mas lenta que la basada en tokens porque requiere mas pasos de decodificacion.

## Comparativa con modelos similares

| Modelo | Tamano | Tokenizacion | Contexto/secuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Riksarkivet/swedish-lion-trocr-large-handwritten-char` (este) | large | Por caracteres | Max. 128; imagen 1024 x 192 | CC BY 4.0 | Hugging Face |
| `Riksarkivet/swedish-lion-trocr-base-handwritten-char` | base | Por caracteres | Max. 128; imagen 1024 x 192 | CC BY 4.0 | Hugging Face |
| `Riksarkivet/swedish-lion-trocr-base-handwritten-token` | base | Por tokens | Max. 128; imagen 1024 x 192 | CC BY 4.0 | Hugging Face |
| `Riksarkivet/trocr-base-handwritten-hist-swe-2` | base | No disponible | No disponible | No disponible | Hugging Face (linea base) |
| `microsoft/trocr-large-handwritten` | large | No disponible | Entrada 384 x 384 | No disponible | Hugging Face (modelo base) |

La diferencia principal dentro de la familia Swedish Lion es el compromiso velocidad-precision: la variante *large* por caracteres es la mas precisa pero tambien la mas lenta en decodificacion; las variantes *base* y la basada en tokens son mas rapidas. Las cifras concretas de CER no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en sueco historico (siglos XVII-XIX); no es un OCR general ni soporta otros idiomas de forma fiable.
- Procesa una sola linea de texto por imagen; para paginas completas requiere un paso de segmentacion previo (por ejemplo, con `Riksarkivet/yolov9-lines-within-regions-1` en HTRflow).
- La decodificacion caracter a caracter implica mayor latencia que las variantes basadas en tokens, lo que puede penalizar el rendimiento en volumenes muy grandes.
- La resolucion de entrada es fija (1024 x 192); imagenes con otras proporciones requieren redimensionado o el uso de `interpolate_pos_encoding=True`.
- La longitud maxima de secuencia es de 128, lo que limita la longitud de las lineas transcribibles.
- No se han publicado datos numericos de CER en la informacion disponible, por lo que no se puede cuantificar la precision frente a la linea base.
- Los datos de entrenamiento aportados por socios externos no se publican por restricciones de procedencia y alojamiento, lo que limita la reproducibilidad completa del entrenamiento.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribucion al Archivo Nacional de Suecia.
- Riesgo de errores en caligrafias no representadas en el corpus de entrenamiento (dominios fuera de distribucion) y ausencia de informacion sobre sesgos especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Riksarkivet/swedish-lion-trocr-large-handwritten-char
- Variante base por caracteres: https://huggingface.co/Riksarkivet/swedish-lion-trocr-base-handwritten-char
- Variante base por tokens: https://huggingface.co/Riksarkivet/swedish-lion-trocr-base-handwritten-token
- Modelo base original: https://huggingface.co/microsoft/trocr-large-handwritten
- Linea base previa: https://huggingface.co/Riksarkivet/trocr-base-handwritten-hist-swe-2
- Modelo de segmentacion de lineas: https://huggingface.co/Riksarkivet/yolov9-lines-within-regions-1
- Conjunto de evaluacion: https://huggingface.co/datasets/Riksarkivet/eval_htr_out_of_domain_lines
- Imagen de ejemplo: https://huggingface.co/Riksarkivet/swedish-lion-char-large/resolve/main/example_line_192_1024.jpg
