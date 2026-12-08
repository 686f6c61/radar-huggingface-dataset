# vishnujha/trocr-base-tirhuta-ocr

## Resumen

TrOCR-Base Tirhuta (Mithilakshar) es un modelo de reconocimiento optico de caracteres (OCR) especializado en escritura historica Tirhuta, tambien conocida como Mithilakshar, utilizada historicamente para el maithili y el sanscrito. Lo desarrolla el usuario vishnujha y parte del checkpoint `microsoft/trocr-base-handwritten`, un modelo vision-encoder-decoder preentrenado en escritura manuscrita, sobre el que se ha realizado un ajuste fino con un corpus sintetico de archivo de 38.000 lineas.

El modelo resuelve un problema muy concreto: el OCR de aksharas y ligaduras historicas aisladas, un escenario en el que las herramientas genericas de OCR fallan estrepitosamente (EasyOCR en hindi directo alcanza un CER del 96,79% en el conjunto de test bloqueado). Con 282,53 millones de parametros, un decodificador podado a 80 tokens especificos del alfabeto Tirhuta y un formato nativo de safetensors, el modelo esta pensado para ejecutarse en CPU o GPUs pequenas.

Su relevancia actual radica en que es el ancla Seq2Seq dentro de un ensemble multiparadigma (junto a SVTRv2, PARSeq y un LoRA de Qwen3-VL) que logra los mejores resultados globales en el benchmark historico bloqueado. Con decodificacion beam-4 alcanza un 59,46% de exact match y un CER de akshara del 40,22%, lo que lo convierte en una pieza clave para digitalizacion de manuscritos en escrituras indias minoritarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR, transformer Seq2Seq) |
| Parametros totales | 282.532.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (decodificador podado a 80 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | mai (maithili), sa (sanscrito) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR: un encoder de vision tipo ViT que procesa la imagen de la linea o akshara y un decoder transformer autorregresivo que genera la secuencia de texto. Parte del checkpoint `microsoft/trocr-base-handwritten`, preentrenado en escritura manuscrita, y se ajusta finamente sobre un corpus sintetico de archivo de 38.000 lineas de una sola linea. El decodificador se poda a un vocabulario de 80 tokens especificos del alfabeto Tirhuta, lo que reduce el espacio de salida y acelera la decodificacion.

El entrenamiento se realizo en una unica etapa (Stage 1 Zero-Shot EMA best checkpoint) con un parametro `pad_y` bloqueado a 0,25. La seleccion de hiperparametros se hizo exclusivamente sobre el split `real_adapt.tsv` (N=24) y la evaluacion final sobre el split bloqueado `real_test.tsv` (N=74, con 60 aksharas aisladas y 14 palabras/lineas historicas). No se menciona el uso de RLHF ni DPO; el paradigma es Seq2Seq supervisado clasico.

## Capacidades

- Reconocimiento optico de caracteres (OCR) de escritura historica Tirhuta/Mithilakshar.
- Transcripcion de aksharas aisladas y ligaduras (conjuntos de consonantes).
- Transcripcion de palabras y lineas historicas completas.
- Decodificacion greedy y beam search (beam-4 mejora el exact match de 56,76% a 59,46%).
- Ejecucion en CPU o GPUs de baja capacidad.
- Integracion con el ecosistema transformers mediante pipeline `image-to-text`.
- Conversión opcional a escritura devanagari mediante Aksharamukha en el pipeline de ensemble.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo puramente OCR.

## Casos de uso

- Digitalizacion de manuscritos historicos en Tirhuta: el modelo transcribe lineas y palabras de documentos de archivo, adecuado por su entrenamiento especifico en un corpus sintetico de archivo y su bajo coste computacional.
- Reconocimiento de aksharas aisladas en estudios epigraficos: con un CER de akshara del 40,22% en beam-4, es el mejor modelo standalone para caracteres sueltos y ligaduras, util para catalogacion de inscripciones.
- Ancla Seq2Seq en ensembles de OCR: se integra en el ensemble Top-4 MBR, donde su diversidad de paradigma contribuye a reducir el CER global al 36,36%.
- Procesamiento por lotes en servidores sin GPU: al caber en CPU, permite digitalizar grandes volumenes de recortes de imagen en infraestructura economica.
- Preservacion digital de patrimonio maithili y sanscrito: transcripcion de textos religiosos y literarios historicos para su inclusion en corpus digitales.
- Investigacion en OCR de escrituras minoritarias: sirve como baseline reproducible (checkpoint, dataset y script de ensemble publicados) para comparar nuevos enfoques.
- Preprocesamiento para pipelines de traduccion o busqueda: la salida OCR puede convertirse a devanagari con Aksharamukha y alimentar sistemas posteriores de NLP.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test bloqueado `real_test.tsv` (N=74), segun la model card:

| Modelo / sistema | Paradigma | CER real (%) | CER sin espacios (%) | WER (%) | Exact (%) | CER akshara | CER palabra/linea |
|---|---|---|---|---|---|---|---|
| EasyOCR-hi (devanagari directo) | Off-the-shelf | 96,79 | 93,51 | 110,53 | 2,70 | — | — |
| EasyOCR-bn -> Aksharamukha | Off-the-shelf | 69,52 | 64,86 | 93,42 | 18,92 | — | — |
| CRNN v2 (S2 adaptado) | CTC | 55,08 | 53,51 | 64,47 | 39,19 | 63,04 | 47,37 |
| svtrv2-tirhuta-ocr | 2D-CTC | 46,52 | 44,32 | 56,58 | 50,00 | 54,35 | 38,95 |
| parseq-tirhuta-ocr | Perm-AR | 47,59 | 45,41 | 52,63 | 51,35 | 51,09 | 44,21 |
| **trocr-base-tirhuta-ocr** | Seq2Seq | 45,99 | 43,78 | 52,63 (B4: 48,68) | 56,76 (B4: 59,46) | **41,30** (B4: 40,22) | 50,53 |
| qwen3-vl-8b-tirhuta-ocr-lora | VLM LoRA | **42,78** | **38,92** | 48,68 | **60,81** | 46,74 | **38,95** |
| Top-4 MBR Ensemble | Multi-paradigma | **36,36** | **32,97** | 47,37 | 62,16 | **35,87** | **36,84** |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp32 para los 282,53 M de parametros; en la practica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; no requiere A100 ni H100. Funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050 en adelante, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: transformers (pipeline `image-to-text`), script `infer_trocr.py` incluido, integracion en `tirhuta_ensemble_ocr.py` (modos `top4` en GPU y `cpu3` en CPU).
- Latencia y throughput: no disponible en la informacion proporcionada; al ser un modelo de 282 M de parametros con decodificador de 80 tokens, se espera baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Paradigma | CER real (%) | Exact (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| trocr-base-tirhuta-ocr | 282,53 M | Seq2Seq | 45,99 (B4: 45,99) | 56,76 (B4: 59,46) | MIT | HF, CPU/GPU |
| svtrv2-tirhuta-ocr | no disponible | 2D-CTC | 46,52 | 50,00 | no disponible | HF, CPU/GPU |
| parseq-tirhuta-ocr | no disponible | Perm-AR | 47,59 | 51,35 | no disponible | HF, CPU/GPU |
| qwen3-vl-8b-tirhuta-ocr-lora | ~8 B | VLM LoRA | 42,78 | 60,81 | no disponible | HF, GPU 16 GB |

Frente a los modelos CTC y Perm-AR del mismo autor, TrOCR ofrece el mejor CER de akshara (41,30% greedy) y el mejor exact match standalone con beam-4. El LoRA de Qwen3-VL obtiene mejores metricas globales pero exige una GPU de 16 GB, mientras que TrOCR se ejecuta en CPU.

## Limitaciones y advertencias

- El conjunto de evaluacion es muy pequeno (N=74), por lo que las metricas tienen alta varianza y deben interpretarse con cautela.
- El entrenamiento usa exclusivamente datos sinteticos; el rendimiento en manuscritos reales fuera del split bloqueado puede degradarse.
- CER de palabra/linea relativamente alto (50,53%), lo que limita su uso en transcripcion de lineas completas frente a aksharas aisladas.
- Vocabulario del decodificador podado a 80 tokens: no cubre caracteres fuera del alfabeto Tirhuta ni variantes no vistas.
- Riesgo de alucinacion en secuencias largas o imagenes de baja calidad, comun en modelos Seq2Seq de OCR.
- Idiomas limitados a maithili y sanscrito en escritura Tirhuta; no soporta otras escrituras ni idiomas.
- Licencia MIT permite uso comercial, pero no se documentan sesgos especificos ni evaluaciones de robustez.
- No hay informacion sobre cuantizacion ni sobre latencia/throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishnujha/trocr-base-tirhuta-ocr
- Modelo base: https://huggingface.co/microsoft/trocr-base-handwritten
- Dataset: https://huggingface.co/datasets/vishnujha/tirhuta-mithilakshar-historical-ocr
- SVTRv2 Tirhuta OCR: https://huggingface.co/vishnujha/svtrv2-tirhuta-ocr
- PARSeq Tirhuta OCR: https://huggingface.co/vishnujha/parseq-tirhuta-ocr
- Qwen3-VL-8B Tirhuta OCR LoRA (incluye `tirhuta_ensemble_ocr.py`): https://huggingface.co/vishnujha/qwen3-vl-8b-tirhuta-ocr-lora
