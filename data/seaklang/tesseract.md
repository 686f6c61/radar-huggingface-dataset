# seaklang/Tesseract

## Resumen

Tesseract fine-tuned for Khmer handwriting es un modelo LSTM de Tesseract 5 ajustado para reconocimiento de texto manuscrito jemer (khmer) a nivel de linea. Lo desarrolla Phon Seaklang en el marco del proyecto del equipo CADT *Fine-Tuning OCR Models for Low-Resource Khmer Handwriting: A Comparative Study*, y parte del modelo oficial `khm` de `tessdata_best` (entrenado en 2017 sobre texto impreso sintetico).

El modelo aborda un problema concreto de recursos bajos: el OCR de escritura manuscrita jemer apenas tiene datos publicos y el modelo base de Tesseract obtiene un CER del 80,0% sobre lineas manuscritas reales. Tras el ajuste fino con unas 12.600 imagenes de lineas manuscritas, el CER baja al 32,4% y el WER al 78,1% en el conjunto de test, con mejora en 213 de las 217 lineas evaluadas.

Es relevante porque demuestra que es posible mejorar sustancialmente el OCR manuscrito de un idioma de bajos recursos usando solo CPU y el flujo oficial `tesstrain`, sin PyTorch ni TensorFlow, y porque documenta un fallo de configuracion (`LANG_TYPE`) que arruina el ajuste fino de modelos `khm`. No es un modelo de lenguaje: es un motor OCR especializado, con pesos en formato `.traineddata` de Tesseract.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de Tesseract 5 (motor OCR, no transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa una linea de texto por imagen |
| Tipos de cuantizacion | no disponible (formato nativo `.traineddata`) |
| Idiomas soportados | jemer (codigo `km`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.traineddata` (Tesseract 5) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del LSTM de Tesseract 5 sobre el modelo base `khm.traineddata` de `tessdata_best`, entrenado originalmente en 2017 con texto impreso sintetico. El ajuste se realizo con Tesseract 5.5.5 mediante `lstmtraining` y el flujo oficial `tesstrain`, sin PyTorch ni TensorFlow, y exclusivamente en CPU (un MacBook).

Los datos de entrenamiento son 12.600 imagenes de lineas manuscritas en jemer, procedentes de cuadernos de estudiantes de CADT (conjunto gold transcrito por dos estudiantes y conservado solo cuando ambos coincidian) y de los datasets publicos `Thareah/khmer-handwriting`, `SoyVitou/khmer-handwritten-dataset-4.2k` y `LaySopanha/Khmer-Handwritten-Dataset`. El conjunto de validacion son 194 lineas gold usadas para elegir la duracion del entrenamiento. Se ejecutaron 150.000 iteraciones (aproximadamente 11,9 epocas) con batch size 1 y learning rate 0,0001. El juego de caracteres paso de 152 a 228 unidades al anadir caracteres nuevos de las etiquetas.

Un detalle tecnico critico: con `LANG_TYPE` vacio, `tesstrain` genera una codificacion de salida comprimida que no coincide con la del modelo base y el entrenamiento colapsa a salida vacia. Es obligatorio usar `LANG_TYPE=Indic`; el log debe mostrar `Code range changed from 152 to 228`. La validacion CER por longitud de entrenamiento muestra la progresion: 75,2% con 0 iteraciones, 39,3% con 10.000, 31,9% con 30.000, 29,5% con 60.000, 27,0% con 100.000 y 26,1% con 150.000.

## Capacidades

- Reconocimiento de texto manuscrito en jemer a nivel de linea individual.
- Salida de texto plano con codificacion Unicode jemer; el autor recomienda normalizar con `khmernormalizer` (NFC, eliminacion de espacios de ancho cero) antes de comparar o puntuar.
- Funciona con el parametro `--psm 13` (linea de texto cruda), que obtuvo 75,2% de CER frente al 87,1% de `--psm 7` en el conjunto de validacion con el modelo original.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un motor OCR, no un modelo generativo.
- No tiene modo de pensamiento, vision general ni audio; la entrada es una imagen de una linea de texto.
- Capacidad multilingue limitada al jemer; no se documenta soporte de otros idiomas.

## Casos de uso

- Digitalizacion de cuadernos de estudiantes: el modelo convierte lineas manuscritas de apuntes en jemer a texto Unicode, con un CER del 32,4%, adecuado como primera pasada que luego se corrige manualmente o con un modelo de lenguaje.
- Archivado de documentos historicos en jemer: para fondos con escritura manuscrita, el modelo reduce el CER del 80,0% al 32,4% respecto al Tesseract oficial, lo que hace viable la indexacion aproximada y la busqueda por palabras clave.
- Preprocesado para pipelines de OCR de pagina completa: cortando la pagina en lineas y ejecutando el modelo con `--psm 13`, se obtiene una transcripcion base que alimenta un corrector ortografico o un modelo de lenguaje jemer.
- Extraccion de campos en formularios manuscritos: al procesar lineas aisladas de formularios (nombre, fecha, direccion), el modelo puede alimentar un flujo de validacion con revision humana para los campos de baja confianza.
- Anotacion asistida de datasets: el modelo genera transcripciones iniciales sobre nuevas lineas manuscritas que un anotador revisa, acelerando la creacion de corpus jemer para futuros ajustes.
- Investigacion en OCR de bajos recursos: sirve como linea base reproducible (con `evaluate.py` y `summary.json` incluidos) para comparar otros motores OCR ajustados sobre el mismo dataset del proyecto CADT.
- Despliegue en entornos sin GPU: al entrenarse y ejecutarse en CPU, es apto para servidores modestos o equipos de escritorio donde no hay acelerador disponible.

## Benchmarks y rendimiento

Resultados sobre 217 lineas manuscritas de test de cuadernos de estudiantes de CADT (no usadas en entrenamiento), normalizadas con `khmernormalizer`:

| Modelo | CER (sin espacios) | WER (palabras khmer-nltk) |
|---|---|---|
| Tesseract `khm` original | 80,0% | 113,8% |
| Este modelo | 32,4% | 78,1% |

Datos adicionales del autor:

- 213 de 217 lineas de test mejoraron; el CER mediano por linea bajo de 80,4% a 31,1%.
- Un WER superior al 100% indica que el modelo inserto palabras extra.
- Validacion CER por iteraciones: 75,2% (0), 39,3% (10.000), 31,9% (30.000), 29,5% (60.000), 27,0% (100.000) y 26,1% (150.000).
- Comparacion de `--psm`: 75,2% de CER con `--psm 13` frente a 87,1% con `--psm 7` en validacion (con el modelo original).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; Tesseract 5 ejecuta el LSTM en CPU.
- GPU recomendadas: no se requiere GPU; el entrenamiento se realizo integramente en CPU (MacBook).
- Cabe en cualquier equipo consumer: el modelo es un unico archivo `.traineddata` de tamano reducido (el repositorio ocupa 0,0 GB segun Hugging Face).
- Opciones de despliegue: Tesseract 5 con `--tessdata-dir` apuntando a la carpeta que contiene `khm_handwriting.traineddata`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.
- Comando de referencia: `tesseract line.png stdout -l khm_handwriting --tessdata-dir /path/to/folder --psm 13`.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | CER en manuscrito jemer | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`khm_handwriting`) | LSTM Tesseract 5 ajustado | Jemer | 32,4% (test CADT) | Apache 2.0 | Hugging Face (`seaklang/Tesseract`) |
| Tesseract `khm` oficial (`tessdata_best`) | LSTM Tesseract 5 | Jemer | 80,0% (mismo test) | Apache 2.0 | Repositorio oficial `tessdata_best` |
| Otros modelos del proyecto CADT | Distintos motores OCR ajustados | Jemer | no disponible en esta ficha | no disponible | no disponible |

No se dispone de datos publicados de otros motores OCR (PaddleOCR, EasyOCR, Kraken, TrOCR) sobre el mismo conjunto de test en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas queda limitada al modelo base de Tesseract.

## Limitaciones y advertencias

- Un CER del 32% implica que aproximadamente uno de cada tres caracteres es incorrecto; la salida no es texto utilizable sin correccion.
- Letras visualmente parecidas se intercambian con frecuencia (por ejemplo, ម/ប, គ/ក, ល/ស).
- Las consonantes subscritas se omiten a menudo: el coeng (្) es el caracter mas fallado, probablemente porque cada linea se escala a 48 px de altura.
- Recortes ruidosos que incluyen partes de lineas vecinas producen resultados pobres.
- Los caracteres raros en entrenamiento (por ejemplo, ឫ, ឮ, ឦ, con 5-8 ejemplos) probablemente se reconocen mal.
- El modelo solo lee lineas individuales; para paginas completas hay que segmentar previamente en lineas.
- La evaluacion se limita a 217 lineas de cuadernos de CADT; otros estilos de escritura pueden obtener puntuaciones distintas.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si hay riesgo de sustituciones e inserciones de caracteres (reflejado en el WER del 78,1%).
- La licencia Apache 2.0 permite uso comercial, pero la precision actual desaconseja uso en produccion sin revision humana o un corrector posterior.
- El dataset de entrenamiento no esta incluido en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seaklang/Tesseract
- Tesseract OCR: https://github.com/tesseract-ocr/tesseract
- Flujo `tesstrain`: https://github.com/tesseract-ocr/tesstrain
- Dataset `Thareah/khmer-handwriting`: https://huggingface.co/datasets/Thareah/khmer-handwriting
- Dataset `SoyVitou/khmer-handwritten-dataset-4.2k`: https://huggingface.co/datasets/SoyVitou/khmer-handwritten-dataset-4.2k
- Dataset `LaySopanha/Khmer-Handwritten-Dataset`: https://github.com/LaySopanha/Khmer-Handwritten-Dataset
