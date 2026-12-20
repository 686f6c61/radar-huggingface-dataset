# nhaZzz/khmer-svtrv2

## Resumen

`nhaZzz/khmer-svtrv2` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita en jemer (khmer), desarrollado por el usuario nhaZzz a partir del reconocedor SVTRv2 de OpenOCR. El modelo parte del checkpoint preentrenado de OpenOCR y se ha ajustado (fine-tuning) sobre líneas manuscritas de jemer recopiladas en el curso de Computer Vision del CADT, complementadas con tres conjuntos de datos públicos de escritura manuscrita jemer.

Técnicamente es un reconocedor SVTRv2 con decodificación CTC, vocabulario de 201 símbolos jemer (el índice 0 es el token blank) y entrada en escala de grises de altura 48 píxeles. Con aproximadamente 19,3 millones de parámetros y un repositorio de 0,1 GB, es un modelo ligero orientado a leer una línea de texto por imagen. Su relevancia radica en que cubre un nicho poco atendido (OCR manuscrito en jemer) con una licencia permisiva Apache 2.0 y métricas publicadas de CER/WER, lo que facilita su integración en pipelines de digitalización documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SVTRv2 (reconocedor de texto de escena con decodificación CTC) |
| Parametros totales | ~19,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (km) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model_state_dict.pt`), junto con `architecture.yaml`, `preprocess.json`, `vocab.json`, `train_config.json`, `metrics.json` y `weight_origin.csv` |

## Arquitectura y entrenamiento

El modelo se basa en SVTRv2, un reconocedor de texto de escena que emplea decodificación CTC en lugar de un decodificador encoder-decoder. La entrada es una imagen en escala de grises de altura 48 píxeles correspondiente a una única línea de texto, y la salida es una secuencia de 201 símbolos jemer (con el índice 0 reservado para el token blank). El ajuste se realizó por capas (layer-wise fine-tuning) desde el checkpoint preentrenado de OpenOCR, con descongelado progresivo, alcanzando la mejor época en la 76 de un máximo de 80. La cabeza de clasificación es nueva y específica para el vocabulario jemer de 201 símbolos.

Los datos de entrenamiento incluyen un conjunto de clase con 1.606 líneas de entrenamiento, 194 de validación y 217 de test, más tres conjuntos públicos de escritura manuscrita jemer añadidos únicamente al entrenamiento: Thareah Khmer handwriting (2.891 filas etiquetadas, licencia MIT), SoyVitou Khmer handwritten 4.2k (4.202 filas, MIT) y LaySopanha Khmer handwritten (3.915 filas, CC BY 4.0). El cuaderno de entrenamiento verificó que no hubiera copias ni casi-duplicados de las imágenes de validación y test de clase en esos conjuntos públicos. Los recuentos de filas son anteriores a la limpieza de texto, por lo que el número real de líneas entrenadas es ligeramente inferior.

## Capacidades

- Reconocimiento de texto manuscrito en jemer, una línea de texto por imagen.
- Decodificación CTC con vocabulario de 201 símbolos jemer.
- Entrada en escala de grises de altura 48 píxeles, adecuada para pipelines de OCR de líneas recortadas.
- Especialización en escritura manuscrita (no impresa), con ajuste específico sobre líneas manuscritas.
- Soporte de inferencia por lotes (batch), aunque la referencia publicada es batch size 1.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión general ni audio: es un modelo puramente de imagen a texto para OCR de líneas.

## Casos de uso

- Digitalización de documentos manuscritos en jemer: el modelo lee líneas recortadas de formularios, cartas o cuadernos y devuelve la transcripción, aprovechando su entrenamiento específico en escritura manuscrita jemer.
- Archivo y preservación de manuscritos: para digitalizar colecciones de documentos históricos o administrativos en jemer, segmentando previamente las líneas y pasándolas una a una al modelo.
- Extracción de texto en aplicaciones móviles o web de OCR: con ~19,3 M de parámetros y pesos de 0,1 GB, es lo bastante ligero para desplegarse en entornos con recursos limitados.
- Automatización de entrada de datos de formularios manuscritos: integrado en un pipeline que recorta líneas y aplica el modelo para reducir la transcripción manual.
- Evaluación comparativa de OCR jemer: sirve como baseline reproducible frente a Kiri-OCR y Netra-OCR para medir CER/WER en escritura manuscrita.
- Investigación en reconocimiento de escritura de baja recursos: el modelo y su configuración de entrenamiento (`train_config.json`, `weight_origin.csv`) permiten reproducir y extender el ajuste a otros alfabetos o estilos de escritura.
- Procesamiento por lotes de líneas en servidores: admite inferencia batch, útil para digitalizar grandes volúmenes de líneas recortadas con un throughput mayor que el de batch 1.

## Benchmarks y rendimiento

Métricas publicadas por el autor (CER, menor es mejor; una línea por imagen, batch size 1):

| Split | CER | WER (separado por espacios) | Líneas exactas |
|---|---:|---:|---:|
| val | 8,79 % | 57,54 % | no disponible |
| test | 10,65 % | 68,79 % | 18,9 % |

Con puntuación por lotes (batch), el CER de validación fue 8,65 % y el de test 10,55 %. El autor indica que el padding altera ligeramente los números, por lo que batch 1 es la referencia. En modo zero-shot (sin fine-tuning), el CER de validación fue del 99,5 %, lo que muestra la magnitud de la mejora aportada por el ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~19,3 M de parámetros y pesos de 0,1 GB, la huella de memoria es muy reducida y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se especifican modelos concretos en la información disponible.
- Cabe en GPU consumer: sí, dado el tamaño del modelo (0,1 GB de repositorio).
- Opciones de despliegue: el código de inferencia está en el repositorio del proyecto (`models/svtrv2/predict.py`) y requiere el código de OpenOCR (checkout del commit `7573a6a7527deae9012a7e0721ecc6f0fb5c3a61`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nhaZzz/khmer-svtrv2 | OCR manuscrito jemer (SVTRv2 + CTC) | ~19,3 M | no aplica | Apache 2.0 | Hugging Face |
| Kiri-OCR (mrrtmob) | OCR jemer (baseline citado) | no disponible | no aplica | no disponible | Hugging Face |
| Netra-OCR (Darayut) | OCR jemer (baseline citado) | no disponible | no aplica | no disponible | Hugging Face |

El autor cita Kiri-OCR y Netra-OCR como baselines de comparación que orientaron sus pruebas, pero no se publican en la información disponible cifras comparativas de parámetros, contexto ni rendimiento frente a ellos.

## Limitaciones y advertencias

- Solo procesa líneas de texto individuales; no realiza detección ni segmentación de líneas o páginas.
- El conjunto de entrenamiento de clase es pequeño (1.606 líneas de entrenamiento) y procede de escritura de estudiantes; se espera un error mayor con otros escritores.
- El WER es alto (57,54 % en validación y 68,79 % en test) y solo el 18,9 % de las líneas de test se transcriben de forma exacta, lo que limita su uso en producción sin revisión humana.
- El padding en inferencia por lotes altera ligeramente las métricas; batch 1 es la referencia publicada.
- El código de OpenOCR no se incluye en el repositorio; el modelo se distribuye "tal cual", sin garantía, y requiere clonar OpenOCR en un commit concreto.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos; el modelo deriva de OpenOCR (también Apache 2.0).
- No se han documentado sesgos específicos ni riesgos de alucinación más allá de los errores propios de transcripción de un modelo CTC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhaZzz/khmer-svtrv2
- Repositorio del proyecto: https://github.com/Nhaaa4/Khmer-Handwritten-OCR
- OpenOCR (arquitectura y checkpoint base): https://github.com/Topdu/OpenOCR
- Dataset Thareah Khmer handwriting: https://huggingface.co/datasets/Thareah/khmer-handwriting
- Dataset SoyVitou Khmer handwritten 4.2k: https://huggingface.co/datasets/SoyVitou/khmer-handwritten-dataset-4.2k
- Dataset LaySopanha Khmer handwritten: https://github.com/LaySopanha/Khmer-Handwritten-Dataset
- Baseline Kiri-OCR: https://huggingface.co/mrrtmob/kiri-ocr
- Baseline Netra-OCR: https://huggingface.co/Darayut/khmer-text-recognition
- Paper de referencia SVTRv2: Du et al., "SVTRv2: CTC Beats Encoder-Decoder Models in Scene Text Recognition" (referenciado en la model card; no se proporciona URL directa)
