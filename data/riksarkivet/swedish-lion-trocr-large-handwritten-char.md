# Riksarkivet/swedish-lion-trocr-large-handwritten-char

## Resumen

Swedish Lion es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) para documentos historicos en sueco, desarrollado por el Archivo Nacional de Suecia (*Riksarkivet*) dentro de una iniciativa de infraestructura de investigacion financiada por el Consejo Sueco de Investigacion (*Vetenskapsrådet*). El objetivo es hacer que los fondos documentales sean legibles por maquina y completamente consultables, tanto para investigadores como para el publico general.

Tecnicamente es un ajuste fino (*fine-tuning*) de `microsoft/trocr-large-handwritten`, un modelo vision-encoder-decoder de 507 millones de parametros que transcribe lineas de texto manuscrito a partir de imagenes. La variante aqui descrita es la de mayor tamano y utiliza tokenizacion a nivel de caracter, lo que la hace mas lenta que la variante basada en tokens pero generalmente mas precisa. Todas las variantes trabajan con imagenes de 1024 x 192 pixeles, una resolucion y relacion de aspecto adaptadas a lineas de texto respecto al 384 x 384 del TrOCR original.

Su relevancia actual radica en que cubre un nicho muy especifico y poco atendido: escritura manuscrita sueca historica de los siglos XVII a XIX, con un dataset de entrenamiento de unas 31 000 paginas (aproximadamente 1,7 millones de lineas) transcritas manualmente. Se publica bajo licencia CC BY 4.0, lo que facilita su reutilizacion en investigacion y en productos comerciales con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR, ViT + decoder tipo Transformer) |
| Parametros totales | 507 021 312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto textual; secuencia maxima de decodificacion fijada en 128 tokens durante el entrenamiento |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Sueco (`sv`), enfocado a sueco historico manuscrito |
| Licencia | CC BY 4.0 |
| Formato de pesos | Safetensors (`VisionEncoderDecoderModel`, compatible con `transformers`) |
| Entrada de imagen | 1024 x 192 pixeles (ancho x alto), una linea de texto por imagen |
| Tokenizacion de salida | A nivel de caracter (variante `char`) |
| Tamano del repositorio | 2,0 GB |
| Modelo base | `microsoft/trocr-large-handwritten` |
| Pipeline | `image-to-text` |
| Region | EU |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR: un codificador de vision que procesa la imagen de la linea de texto y un decodificador autorregresivo tipo Transformer que genera la transcripcion caracter a caracter. Se parte de los pesos de `microsoft/trocr-large-handwritten` y se realiza un ajuste fino sobre datos propios. La entrada se redimensiona a 1024 x 192 pixeles, y en generacion se usa `interpolate_pos_encoding=True` para acomodar esa resolucion.

El entrenamiento emplea 31 000 paginas (unas 1,7 millones de lineas) de escritura manuscrita sueca historica, principalmente de los siglos XVII a XIX, transcritas manualmente por el Archivo Nacional de Suecia e instituciones colaboradoras. El split se hizo a nivel de pagina: 29 254 paginas de entrenamiento (aproximadamente 1,6 millones de lineas) y 1 746 paginas de evaluacion interna (aproximadamente 90 000 lineas). Cada linea se recorta mediante su poligono y se coloca sobre fondo blanco. Como aumento de datos se aplica una combinacion aleatoria de ajuste de brillo, ajuste de contraste, simulacion de *bleed-through*, ruido, desenfoque e intercambio de espacios de color. La longitud maxima de secuencia se fijo en 128 para todas las variantes. Los datos de entrenamiento procedentes de los fondos del propio archivo se publicaran en formato Page XML en Zenodo; los aportados por socios externos no se publicaran por restricciones de procedencia y alojamiento.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de linea sobre documentos historicos en sueco.
- Transcripcion caracter a caracter, lo que permite manejar grafias historicas y caracteres especiales del sueco.
- Robustez frente a variaciones de calidad de imagen gracias al aumento de datos (ruido, desenfoque, *bleed-through*, cambios de contraste).
- Integracion en pipelines HTR completos mediante HTRflow, combinando segmentacion de lineas (por ejemplo, `Riksarkivet/yolov9-lines-within-regions-1`) con reconocimiento.
- Procesamiento de imagenes de linea de 1024 x 192 pixeles, con mejor relacion de aspecto para lineas de texto que el TrOCR original.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales mas alla de imagen-a-texto.
- No es un modelo de chat ni de generacion de texto libre: su unica funcion es transcribir imagenes de lineas manuscritas.

## Casos de uso

- Digitalizacion masiva de fondos de archivo: se integra en un pipeline HTRflow con segmentacion previa de lineas para transcribir paginas completas de documentos historicos y exportar el resultado a JSON u otros formatos, haciendo consultables colecciones que antes solo existian en papel.
- Investigacion historica y linguistica: permite buscar y analizar automaticamente corpus manuscritos suecos de los siglos XVII a XIX sin transcripcion manual, acelerando estudios sobre evolucion del idioma, onomastica o demografia historica.
- Busqueda full-text en archivos publicos: al convertir imagenes en texto indexable, los ciudadanos e investigadores pueden localizar nombres, lugares o fechas en documentos escaneados mediante un buscador.
- Servicios de genealogia y archivos personales: transcripcion de registros parroquiales y documentos civiles manuscritos para plataformas de historia familiar, donde la precision a nivel de caracter es critica para nombres propios.
- Preservacion y accesibilidad: generacion de transcripciones alternativas para personas con discapacidad visual o para publicar ediciones digitales de documentos historicos.
- Procesamiento por lotes en infraestructura de archivo: ejecucion desatendida sobre grandes volumenes de paginas escaneadas, con la variante `char` priorizando la precision frente a la velocidad cuando la calidad de la transcripcion es el requisito principal.
- Evaluacion comparativa de modelos HTR: uso como referencia en experimentos academicos sobre reconocimiento de escritura historica, dado que el proyecto publica un dataset de evaluacion fuera de dominio (`Riksarkivet/eval_htr_out_of_domain_lines`).

## Benchmarks y rendimiento

La model card describe una evaluacion mediante *character error rate* (CER) sobre el dataset `Riksarkivet/eval_htr_out_of_domain_lines`, compuesto por lineas muestreadas de 19 volumenes de archivo no presentes en el entrenamiento. Las transcripciones se generaron con busqueda por haz (*beam search*) de tamano 4, normalizando espacios en blanco y calculando los errores con `jiwer`. La tabla comparativa incluye las tres variantes de Swedish Lion y el modelo anterior `Riksarkivet/trocr-base-handwritten-hist-swe-2` como linea base.

Sin embargo, en la informacion proporcionada la tabla de resultados aparece truncada (solo se muestra el encabezado y el inicio de la fila del modelo), por lo que no se dispone de las cifras concretas de CER.

| Modelo | CER (%) |
|---|---|
| `Riksarkivet/swedish-lion-trocr-large-handwritten-char` | No disponible (tabla truncada en la informacion proporcionada) |
| `Riksarkivet/swedish-lion-trocr-base-handwritten-char` | No disponible (tabla truncada en la informacion proporcionada) |
| `Riksarkivet/swedish-lion-trocr-base-handwritten-token` | No disponible (tabla truncada en la informacion proporcionada) |
| `Riksarkivet/trocr-base-handwritten-hist-swe-2` (linea base) | No disponible (tabla truncada en la informacion proporcionada) |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 507 millones de parametros en precision completa (fp32) los pesos ocupan aproximadamente 2 GB; en fp16/bf16 alrededor de 1 GB, mas el coste de activaciones y del proceso de decodificacion.
- GPU recomendadas: no se especifican en la model card. Por tamano, el modelo es ejecutable en GPU de consumo; una RTX 4090 o similar ofrece margen amplio, y tarjetas de gama media con 8-12 GB de VRAM deberian ser suficientes en fp16.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en fp16, aunque no hay cifras oficiales confirmadas.
- Opciones de despliegue: `transformers` (`TrOCRProcessor` + `VisionEncoderDecoderModel`) de forma directa; HTRflow para pipelines completos de pagina con segmentacion previa. No se mencionan soportes especificos para vLLM, llama.cpp, Ollama o TGI, que no estan orientados a este tipo de modelo vision-encoder-decoder.
- Latencia y throughput: no disponibles. La model card indica cualitativamente que las variantes basadas en caracter son mas lentas que la basada en tokens porque requieren mas pasos de decodificacion, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Riksarkivet/swedish-lion-trocr-large-handwritten-char` | 507 M | Imagen 1024 x 192, salida max. 128 tokens | HTR sueco historico, caracter | CC BY 4.0 | Hugging Face |
| `Riksarkivet/swedish-lion-trocr-base-handwritten-char` | No disponible (variante base) | Imagen 1024 x 192 | HTR sueco historico, caracter | CC BY 4.0 | Hugging Face |
| `Riksarkivet/swedish-lion-trocr-base-handwritten-token` | No disponible (variante base) | Imagen 1024 x 192 | HTR sueco historico, tokens (mas rapido) | CC BY 4.0 | Hugging Face |
| `Riksarkivet/trocr-base-handwritten-hist-swe-2` | No disponible | Imagen 384 x 384 (version anterior) | HTR sueco historico, linea base | No disponible en la informacion | Hugging Face |
| `microsoft/trocr-large-handwritten` | No disponible en la informacion | Imagen 384 x 384 | HTR generico en ingles, modelo base | No disponible en la informacion | Hugging Face |

La comparativa se limita a las variantes del propio proyecto y al modelo base de Microsoft, ya que la informacion proporcionada no incluye otros modelos HTR comparables con datos verificables.

## Limitaciones y advertencias

- Ambito restringido: el modelo esta entrenado para sueco historico manuscrito y no debe esperarse buen rendimiento en otros idiomas, en texto impreso o en escritura contemporanea.
- Entrada de una sola linea: espera imagenes que contengan una unica linea de texto; para paginas completas es necesario un paso previo de segmentacion (por ejemplo, con el modelo YOLO del propio archivo).
- Longitud maxima de 128 tokens: las lineas muy largas pueden truncarse o degradar la transcripcion.
- Riesgo de alucinacion en HTR: como cualquier modelo generativo, puede producir caracteres o palabras plausibles pero incorrectas, especialmente en zonas danadas, borrosas o con grafias inusuales; se recomienda revision humana en contextos criticos.
- Sesgos de dominio: el entrenamiento procede de fondos de archivo suecos y socios concretos, por lo que puede haber sesgo hacia ciertos tipos documentales, manos, epocas y estilos de escritura.
- Datos de entrenamiento parcialmente no publicos: los datos aportados por socios externos no se publican por restricciones de procedencia, lo que limita la reproducibilidad completa del entrenamiento.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribucion al Archivo Nacional de Suecia y el cumplimiento de las condiciones de la licencia.
- Sin datos publicados de cuantizacion, latencia ni requisitos de hardware en la informacion disponible; conviene medir el rendimiento en el entorno de despliegue real.
- No es un modelo conversacional ni soporta tool calling; no debe emplearse para tareas distintas de la transcripcion de lineas manuscritas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Riksarkivet/swedish-lion-trocr-large-handwritten-char
- Variante base con tokenizacion por caracter: https://huggingface.co/Riksarkivet/swedish-lion-trocr-base-handwritten-char
- Variante base con tokenizacion por tokens: https://huggingface.co/Riksarkivet/swedish-lion-trocr-base-handwritten-token
- Modelo base original: https://huggingface.co/microsoft/trocr-large-handwritten
- Modelo linea base anterior: https://huggingface.co/Riksarkivet/trocr-base-handwritten-hist-swe-2
- Dataset de evaluacion fuera de dominio: https://huggingface.co/datasets/Riksarkivet/eval_htr_out_of_domain_lines
- Modelo de segmentacion de lineas asociado: https://huggingface.co/Riksarkivet/yolov9-lines-within-regions-1
- Imagen de ejemplo: https://huggingface.co/Riksarkivet/swedish-lion-char-large/resolve/main/example_line_192_1024.jpg
- Archivo Nacional de Suecia (Riksarkivet): https://riksarkivet.se/
- Riksarkivet en ingles: https://riksarkivet.se/en
