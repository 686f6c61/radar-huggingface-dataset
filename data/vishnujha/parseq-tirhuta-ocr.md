# vishnujha/parseq-tirhuta-ocr

## Resumen

PARSeq Tirhuta es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura Tirhuta (también llamada Mithilakshar), el sistema de escritura histórico utilizado para el maithili y el sánscrito en la región de Mithila. Lo desarrolla el usuario de Hugging Face vishnujha como parte de una familia de modelos dedicados al OCR histórico de esta escritura poco representada, y se distribuye con licencia Apache 2.0.

El modelo es un ajuste fino del checkpoint oficial `parseq-bb5792a6`, un reconocedor de texto basado en Permutation Language Modeling (Perm-AR) con backbone ViT. Con 24,01 millones de parámetros y un peso de aproximadamente 96 MB, está diseñado explícitamente para inferencia autónoma en CPU o en GPU de consumo, sin dependencias de repositorios externos, y para actuar como miembro votante del ensemble MBR Top-4 del mismo autor.

Su relevancia actual radica en que aborda un nicho con muy pocos recursos: la digitalización de manuscritos e inscripciones históricas en Tirhuta, para la que los OCR comerciales (EasyOCR en hindi o bengalí) fallan de forma severa, con tasas de error de carácter superiores al 69 % según los datos del propio autor. El modelo se entrenó sobre un corpus sintético de 38.000 líneas y se evaluó sobre un conjunto de test histórico bloqueado de 74 muestras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PARSeq (Permutation Language Modeling, Perm-AR) con backbone ViT y decodificador de 1 capa |
| Parametros totales | 24,01 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de línea única, no generativo de contexto largo) |
| Tipos de cuantizacion | no disponible (pesos de ~96 MB, aptos para CPU sin cuantización) |
| Idiomas soportados | maithili (mai), sánscrito (sa), en escritura Tirhuta/Mithilakshar |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,1 GB; incluye `infer_parseq.py`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura PARSeq, un reconocedor de texto de escena que combina un codificador visual tipo ViT con un decodificador autorregresivo basado en Permutation Language Modeling. En lugar de decodificar estrictamente de izquierda a derecha, el modelo aprende a predecir tokens en órdenes permutados, lo que le permite aprovechar contexto bidireccional durante el entrenamiento y mejorar en secuencias con dependencias no triviales, como las ligaduras y los aksharas del Tirhuta. El ajuste fino incorpora ViT LayerNorm y una etapa de decodificador de 1 capa con WiSE-FT (alpha = 0,50), con `pad_y = 0.0` fijado y `refine_iters = 0`.

El entrenamiento se realizó sobre un corpus sintético de archivo de 38.000 líneas únicas, y la selección de hiperparámetros se hizo exclusivamente sobre el split `real_adapt.tsv` (N = 24), mientras que la evaluación final se reservó para el split bloqueado `real_test.tsv` (N = 74: 60 aksharas simples y 14 palabras o líneas históricas). No se especifica en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO, algo esperable en un modelo discriminativo de OCR.

## Capacidades

- Reconocimiento de texto en escritura Tirhuta/Mithilakshar sobre imágenes de línea única (recortes de palabras, aksharas o líneas).
- Transcripción de material histórico y de archivo, incluyendo grafías no normalizadas.
- Manejo de aksharas individuales y de palabras o líneas completas (el benchmark distingue CER de akshara y CER de palabra/línea).
- Inferencia autónoma en CPU y GPU sin clonar repositorios externos.
- Integración como miembro votante (Perm-AR) del ensemble MBR Top-4 y del modo mayoritario del autor.
- Soporte de pipeline de normalización mediante Aksharamukha para conversión entre escrituras relacionadas.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo OCR puro, no un modelo conversacional.

## Casos de uso

- Digitalización de manuscritos históricos en Tirhuta: el modelo transcribe recortes de línea de material de archivo, un escenario para el que los OCR genéricos fallan con CER superiores al 69 %; su tamaño de 96 MB permite procesar lotes grandes en una máquina de escritorio.
- Creación de corpus lingüísticos para maithili y sánscrito: investigadores pueden convertir imágenes de textos históricos en texto editable para análisis filológico, aprovechando que el modelo está entrenado específicamente sobre aksharas y palabras de archivo.
- Preservación digital en bibliotecas y archivos regionales: despliegue en CPU sin GPU dedicada, lo que reduce el coste de infraestructura para instituciones con presupuestos limitados.
- Preprocesado en pipelines de investigación NLP de bajos recursos: generar transcripciones que alimenten modelos de lenguaje o traducción para maithili, un idioma con escasez de datos digitalizados.
- Ensemble de alta precisión en GPU de 16 GB: usar este modelo como miembro Perm-AR dentro del script `tirhuta_ensemble_ocr.py` en modo `top4` para reducir el CER del conjunto al 36,36 % (frente al 47,59 % en solitario).
- Validación y control de calidad de transcripciones: comparar la salida de este modelo con la de otros paradigmas (SVTRv2, TrOCR, Qwen3-VL) para detectar discrepancias y priorizar la revisión manual.
- Aplicaciones educativas o de divulgación: transcripción interactiva de inscripciones y textos históricos en entornos con hardware modesto, como portátiles, gracias a la inferencia en CPU.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test histórico bloqueado de Tirhuta (`real_test.tsv`, N = 74), según la model card del autor:

| Modelo / sistema | Paradigma | CER real (%) ↓ | CER sin espacios (%) ↓ | WER (%) ↓ | Exacto (%) ↑ | CER akshara ↓ | CER palabra/línea ↓ |
|---|---|---|---|---|---|---|---|
| EasyOCR-hi (Deva directo) | Off-the-shelf | 96,79 | 93,51 | 110,53 | 2,70 | — | — |
| EasyOCR-bn -> Aksharamukha | Off-the-shelf | 69,52 | 64,86 | 93,42 | 18,92 | — | — |
| CRNN v2 (S2 adaptado) | CTC | 55,08 | 53,51 | 64,47 | 39,19 | 63,04 | 47,37 |
| vishnujha/svtrv2-tirhuta-ocr | 2D-CTC | 46,52 | 44,32 | 56,58 | 50,00 | 54,35 | 38,95 |
| **vishnujha/parseq-tirhuta-ocr** | **Perm-AR** | **47,59** | **45,41** | **52,63** | **51,35** | **51,09** | **44,21** |
| vishnujha/trocr-base-tirhuta-ocr | Seq2Seq | 45,99 | 43,78 | 52,63 | 56,76 | 41,30 | 50,53 |
| vishnujha/qwen3-vl-8b-tirhuta-ocr-lora | VLM LoRA | 42,78 | 38,92 | 48,68 | 60,81 | 46,74 | 38,95 |
| Top-4 MBR Ensemble | Multi-paradigma | 36,36 | 32,97 | 47,37 | 62,16 | 35,87 | 36,84 |
| Top-4 Majority Vote | Multi-paradigma | 37,43 | 33,51 | 44,74 | 64,86 | 38,04 | 36,84 |

El modelo individual queda ligeramente por detrás de TrOCR-base y del LoRA de Qwen3-VL en CER, pero supera a ambos en WER (52,63 frente a 52,63 y 48,68 respectivamente, con empate con TrOCR) y ofrece el mejor equilibrio entre coste computacional y precisión dentro de los modelos ligeros.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; los pesos ocupan aproximadamente 96 MB y el modelo completo puede ejecutarse en CPU con memoria RAM mínima (menos de 1 GB en la práctica).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en tarjetas integradas y en GPU de consumo como RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad completa.
- Cabe en cualquier GPU de consumo, incluidos portátiles y sistemas embebidos.
- Opciones de despliegue: inferencia directa con el script incluido `infer_parseq.py` (PyTorch + timm + OpenCV); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo OCR.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 24 M de parámetros sobre línea única, se espera latencia de milisegundos por recorte en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Paradigma | Parámetros | CER real (%) | Licencia | Hardware |
|---|---|---|---|---|---|
| parseq-tirhuta-ocr (este) | Perm-AR | 24,01 M | 47,59 | Apache 2.0 | CPU/GPU |
| svtrv2-tirhuta-ocr | 2D-CTC | no disponible | 46,52 | no disponible | CPU/GPU |
| trocr-base-tirhuta-ocr | Seq2Seq | base (~334 M típico) | 45,99 | no disponible | CPU/GPU |
| qwen3-vl-8b-tirhuta-ocr-lora | VLM LoRA | 8 B | 42,78 | no disponible | GPU 16 GB |

La comparativa se limita a la familia del mismo autor, ya que no se dispone de datos de otros modelos OCR públicos evaluados sobre este conjunto de test histórico de Tirhuta. Frente a sus alternativas, este modelo destaca por su reducido tamaño (24 M frente a los cientos de millones de TrOCR o los 8 B de Qwen3-VL) y por su capacidad de ejecución en CPU, a costa de un CER entre 1 y 5 puntos superior.

## Limitaciones y advertencias

- El CER real del 47,59 % implica que aproximadamente la mitad de los caracteres se transcriben incorrectamente en el conjunto de test; no es un modelo apto para producción sin revisión humana.
- El conjunto de evaluación es muy pequeño (N = 74), por lo que las métricas tienen alta varianza y pueden no generalizar a otros corpus o estilos caligráficos.
- El entrenamiento se basa en un corpus sintético de 38.000 líneas; el dominio real de manuscritos históricos puede diferir sustancialmente del sintético.
- Solo cubre escritura Tirhuta/Mithilakshar para maithili y sánscrito; no reconoce otras escrituras ni idiomas.
- No es un modelo generativo ni conversacional: no admite instrucciones, tool calling ni razonamiento; su única tarea es la transcripción de imágenes.
- Riesgo de alucinación inherente a los modelos autorregresivos de OCR: puede producir caracteres plausibles pero ausentes en la imagen, especialmente en recortes de baja calidad.
- No se han publicado análisis de sesgos ni evaluación de robustez frente a ruido, rotación o degradación de imagen.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la precisión en dominios distintos al evaluado; conviene validar sobre datos propios antes de desplegar.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishnujha/parseq-tirhuta-ocr
- Dataset y benchmark bloqueado: https://huggingface.co/datasets/vishnujha/tirhuta-mithilakshar-historical-ocr
- Modelo SVTRv2 Tirhuta: https://huggingface.co/vishnujha/svtrv2-tirhuta-ocr
- Modelo TrOCR-base Tirhuta: https://huggingface.co/vishnujha/trocr-base-tirhuta-ocr
- Modelo Qwen3-VL-8B Tirhuta LoRA y script de ensemble: https://huggingface.co/vishnujha/qwen3-vl-8b-tirhuta-ocr-lora
