# nhaZzz/kiriocr-handwriting

## Resumen

kiriocr-handwriting es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto manuscrito en jemer (khmer), desarrollado por el usuario nhaZzz como ajuste fino de mrrtmob/kiri-ocr. Resuelve un problema concreto: la transcripción automática de líneas manuscritas en jemer, un idioma con baja disponibilidad de modelos OCR de calidad y con una escritura compleja. El modelo procesa una línea de texto por imagen y devuelve la transcripción.

Arquitectura de encoder transformer de 6 capas con anchura 384, cabeza CTC y decoder autorregresivo, con entrada en escala de grises de 48 × 640 píxeles y decodificación por búsqueda en haz (beam search). El modelo tiene 22.687.812 parámetros y un tamaño de repositorio de 0,1 GB. Se distribuye con licencia Apache 2.0 y soporta únicamente el idioma jemer.

Es relevante ahora porque demuestra que un ajuste fino económico (60 épocas en Kaggle) sobre un modelo base pequeño puede alcanzar un CER del 10,08 % en validación y del 13,30 % en test en manuscrito jemer, con inferencia en CPU de portátil a unos 0,65 s por línea. Esto lo hace viable para digitalización de documentos manuscritos en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (6 capas, anchura 384) con cabeza CTC y decoder autorregresivo |
| Parametros totales | 22.687.812 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa una línea de texto por imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Jemer (km) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) + model_meta.json + vocab.json |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 6 capas con anchura 384, seguido de una cabeza CTC y un decoder autorregresivo. La entrada es una imagen en escala de grises de 48 × 640 píxeles que contiene una única línea de texto, y la salida se genera mediante decodificación beam search. El modelo base mrrtmob/kiri-ocr fue entrenado con los conjuntos mrrtmob/km_en_image_line y mrrtmob/khmer_english_ocr_image_line.

El ajuste fino se realizó durante 60 épocas en Kaggle con batch 32, learning rate de 1e-4 para el encoder y 3e-4 para la cabeza, pesos de pérdida CTC y decoder de 0,5, y semilla 42. Las líneas de entrenamiento de la clase se repitieron dos veces por época. Los datos de entrenamiento incluyen un conjunto de clase de 1.606 líneas de entrenamiento, 194 de validación y 217 de test, más tres conjuntos públicos de manuscrito añadidos solo a entrenamiento tras deduplicación: Thareah Khmer handwriting (2.813 líneas, MIT), SoyVitou Khmer handwritten 4.2k (3.365 líneas, MIT) y LaySopanha Khmer handwritten (3.882 líneas, CC BY 4.0). Se eliminaron copias y cualquier imagen similar a las de validación o test de la clase. No se menciona RLHF ni DPO.

## Capacidades

- Reconocimiento de texto manuscrito en jemer, una línea de texto por imagen.
- Decodificación beam search (más precisa) o decodificación solo CTC (más rápida y menos precisa).
- Salida de transcripción de texto (image-to-text).
- Procesamiento de imágenes en escala de grises de 48 × 640 píxeles.
- Inferencia en CPU viable (aproximadamente 0,65 s por línea con beam search en un portátil).
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni audio.
- Capacidad multilingüe limitada: solo jemer.

## Casos de uso

- Digitalización de apuntes y documentos manuscritos en jemer: el modelo transcribe líneas individuales de manuscrito, adecuado para proyectos de archivo o digitalización de material académico con recursos de cómputo modestos.
- Procesamiento por lotes en CPU: al requerir solo unos 0,65 s por línea en CPU de portátil, permite procesar grandes volúmenes de líneas sin GPU dedicada, por ejemplo en servidores modestos o entornos educativos.
- Investigación en OCR de lenguas de bajos recursos: sirve como punto de partida reproducible (ajuste fino en Kaggle con hiperparámetros documentados) para experimentos con manuscrito jemer.
- Integración en pipelines de preprocesado documental: combinado con un detector de líneas previo, el modelo transcribe cada línea recortada, formando un pipeline completo de OCR para documentos manuscritos.
- Evaluación y benchmarking de manuscrito jemer: sus métricas CER/WER publicadas (10,08 % / 57,34 % en validación; 13,30 % / 65,32 % en test) permiten usarlo como referencia en comparativas.
- Prototipado de aplicaciones de accesibilidad o educación: transcripción de ejercicios manuscritos de estudiantes en jemer para corrección automática o búsqueda de texto.
- Aplicaciones de bajo consumo: al ser un modelo de 22,7 M de parámetros y 0,1 GB, puede desplegarse en dispositivos con memoria limitada para tareas de OCR puntuales.

## Benchmarks y rendimiento

Resultados publicados en la model card (CER y WER, menor es mejor; una línea por imagen):

| Split | CER | WER (separado por espacios) |
|---|---:|---:|
| Validación | 10,08 % | 57,34 % |
| Test | 13,30 % | 65,32 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,7 M de parámetros y pesos en safetensors de 0,1 GB, la huella es mínima y cabe en CPU.
- GPU recomendadas: no se especifican; el modelo está diseñado para funcionar en CPU.
- Cabe en GPU consumer: sí, con enorme margen (cualquier GPU consumer moderna).
- Opciones de despliegue: paquete kiri-ocr (pip install --no-deps kiri-ocr==0.2.15) junto con torch, opencv-python-headless, safetensors y regex; descarga de pesos con huggingface_hub snapshot_download y variable de entorno KIRI_DIR. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,65 s por línea en CPU de portátil con beam search; la decodificación solo CTC es mucho más rápida pero menos precisa.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El único modelo relacionado mencionado es el modelo base mrrtmob/kiri-ocr, del que este es un ajuste fino:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nhaZzz/kiriocr-handwriting | 22.687.812 | No disponible | Apache 2.0 | Hugging Face |
| mrrtmob/kiri-ocr (base) | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo procesa líneas de texto individuales; no realiza análisis de layout ni segmentación de documentos.
- Entrenado con un conjunto pequeño de escritura de estudiantes; se espera un error mayor con otros escritores, escaneos o fotografías.
- El WER es elevado (57,34 % en validación, 65,32 % en test), lo que indica que la segmentación por espacios en jemer es problemática y la transcripción a nivel de palabra es poco fiable.
- Riesgo de alucinación y errores de reconocimiento en caracteres poco representados en el conjunto de entrenamiento.
- Solo soporta el idioma jemer (km); no es multilingüe.
- Uso comercial permitido bajo Apache 2.0, pero el modelo se proporciona "as is" sin garantía; verificar la atribución al modelo base y a los conjuntos de datos (MIT y CC BY 4.0) si se redistribuye.
- La decodificación solo CTC es mucho menos precisa que beam search; no usarla en producción si la exactitud es crítica.
- Dependencia de una versión concreta del paquete kiri-ocr (0.2.15) y de la clase recognizer del repositorio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhaZzz/kiriocr-handwriting
- Modelo base: https://huggingface.co/mrrtmob/kiri-ocr
- Repositorio del proyecto: https://github.com/Nhaaa4/Khmer-Handwritten-OCR
- Repositorio de Kiri OCR: https://github.com/mrrtmob/kiri-ocr
- Paquete PyPI kiri-ocr: https://pypi.org/project/kiri-ocr
- Dataset Thareah Khmer handwriting: https://huggingface.co/datasets/Thareah/khmer-handwriting
- Dataset SoyVitou Khmer handwritten 4.2k: https://huggingface.co/datasets/SoyVitou/khmer-handwritten-dataset-4.2k
- Dataset LaySopanha Khmer handwritten: https://github.com/LaySopanha/Khmer-Handwritten-Dataset
