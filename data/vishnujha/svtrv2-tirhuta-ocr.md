# vishnujha/svtrv2-tirhuta-ocr

## Resumen

SVTRv2 Tirhuta OCR es un modelo especializado en reconocimiento óptico de caracteres (OCR) para escritura Tirhuta (también conocida como Mithilakshar), una escritura histórica utilizada para el maithili y el sánscrito. Lo desarrolla el usuario de Hugging Face vishnujha y se distribuye bajo licencia Apache 2.0. El modelo parte de OpenOCR `svtrv2_ch` y se ha afinado específicamente sobre un corpus sintético de archivo de 38.000 líneas para abordar la transcripción de documentos históricos en esta escritura de baja资源.

La propuesta principal es un OCR ligero y apto para CPU: 21,07 millones de parámetros y 84 MB de pesos, con un paradigma 2D-CTC que elimina el riesgo de repetición autoregresiva típico de los modelos seq2seq. Según la model card, alcanza un CER del 38,95 % en palabras y líneas reales y un CER global del 46,52 % sobre un conjunto de test bloqueado de 74 muestras, superando a alternativas comerciales como EasyOCR en esta escritura.

Es relevante porque cubre un nicho poco atendido (OCR histórico de Tirhuta) con un modelo que cabe en cualquier portátil y que, además, sirve como miembro de voto 2D-CTC dentro de un ensemble MBR de cuatro paradigmas que mejora sustancialmente las métricas globales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SVTRv2 (transformer con atención 2D y cabeza CTC 2D) |
| Parametros totales | 21,07 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto por línea; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos de 84 MB, apto para CPU sin cuantización específica) |
| Idiomas soportados | maithili (mai), sánscrito (sa) en escritura Tirhuta/Mithilakshar |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,1 GB; se descarga vía `huggingface-cli` y se usa con `infer_svtrv2.py`) |

## Arquitectura y entrenamiento

El modelo se basa en SVTRv2, una arquitectura de reconocimiento de texto que combina un extractor visual con atención 2D y una cabeza CTC (Connectionist Temporal Classification) bidimensional. Frente a los modelos seq2seq o autoregresivos, el paradigma CTC no genera tokens de forma secuencial, lo que elimina el riesgo de repetición autoregresiva y reduce la latencia en CPU. El modelo se ha afinado desde el checkpoint `svtrv2_ch` de OpenOCR.

El entrenamiento se realizó sobre un corpus sintético de archivo de 38.000 líneas de una sola línea, con supervisión auxiliar SGM, EMA y una segunda etapa de fine-tuning WiSE-FT con normalización y FRM (alpha=0,50, pad_y=0,25 bloqueado). Los hiperparámetros se seleccionaron exclusivamente sobre el split `real_adapt.tsv` (N=24) y la evaluación se hizo sobre el split bloqueado `real_test.tsv` (N=74: 60 aksharas individuales y 14 palabras/líneas históricas). No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de las 38.000 líneas sintéticas.

## Capacidades

- Reconocimiento de texto impreso en escritura Tirhuta/Mithilakshar, tanto aksharas individuales como palabras y líneas.
- OCR de documentos históricos y material de archivo digitalizado.
- Inferencia en CPU y GPU sin dependencia de decodificación autoregresiva.
- Salida CTC alineada, sin riesgo de repetición de tokens.
- Integración como miembro de voto 2D-CTC en ensembles multi-paradigma (Top-4 MBR y majority vote).
- Soporte de los idiomas maithili y sánscrito en esta escritura.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo thinking.

## Casos de uso

- Digitalización de archivos históricos en Tirhuta: el modelo transcribe líneas de manuscritos y documentos de archivo digitalizados, adecuado por su entrenamiento específico sobre corpus de archivo y su bajo coste computacional.
- Procesamiento por lotes en servidores sin GPU: al ser un modelo de 21 M de parámetros y 84 MB, puede ejecutarse en CPU para grandes volúmenes de imágenes sin necesidad de aceleradores.
- Componente de un ensemble de OCR: se usa como miembro de voto 2D-CTC dentro del script `tirhuta_ensemble_ocr.py` (modo `cpu3` en CPU o `top4` en GPU), donde contribuye a reducir el CER global hasta el 36,36 % en el ensemble MBR.
- Investigación en escrituras de baja资源: sirve como punto de partida para fine-tuning sobre otras escrituras históricas del sur de Asia, dado que parte de OpenOCR y su licencia Apache 2.0 lo permite.
- Preservación digital de patrimonio cultural: permite indexar y buscar texto en colecciones de manuscritos maithili/sánscrito en Tirhuta sin depender de servicios comerciales.
- Transcripción asistida en entornos con recursos limitados: al caber en un portátil, facilita la labor de investigadores de campo que necesitan transcribir fragmentos sobre la marcha.
- Preprocesado para pipelines de NLP histórico: la salida OCR puede alimentar posteriores tareas de normalización, traducción o análisis lingüístico del maithili y el sánscrito.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test bloqueado de Tirhuta histórico (N=74), según la model card:

| Modelo / sistema | Paradigma | Hardware | CER real (%) ↓ | CER sin espacios (%) ↓ | WER (%) ↓ | Exacto (%) ↑ | CER akshara ↓ | CER palabra/línea ↓ |
|---|---|---|---|---|---|---|---|---|
| EasyOCR-hi (Deva directo) | Comercial | CPU/GPU | 96,79 | 93,51 | 110,53 | 2,70 | — | — |
| EasyOCR-bn → Aksharamukha | Comercial | CPU/GPU | 69,52 | 64,86 | 93,42 | 18,92 | — | — |
| CRNN v2 (S2 adaptado) | CTC | CPU/GPU | 55,08 | 53,51 | 64,47 | 39,19 | 63,04 | 47,37 |
| **svtrv2-tirhuta-ocr** | **2D-CTC** | **CPU/GPU** | **46,52** | **44,32** | **56,58** | **50,00** | **54,35** | **38,95** |
| parseq-tirhuta-ocr | Perm-AR | CPU/GPU | 47,59 | 45,41 | 52,63 | 51,35 | 51,09 | 44,21 |
| trocr-base-tirhuta-ocr | Seq2Seq | CPU/GPU | 45,99 | 43,78 | 52,63 (B4: 48,68) | 56,76 (B4: 59,46) | 41,30 (B4: 40,22) | 50,53 |
| qwen3-vl-8b-tirhuta-ocr-lora | VLM LoRA | GPU 16 GB | 42,78 | 38,92 | 48,68 | 60,81 | 46,74 | 38,95 (sin espacios: 31,18) |
| Top-4 MBR Ensemble | Multi-paradigma | GPU 16 GB | 36,36 | 32,97 | 47,37 | 62,16 | 35,87 | 36,84 |
| Top-4 Majority Vote | Multi-paradigma | GPU 16 GB | 37,43 | 33,51 | 44,74 | 64,86 | 38,04 | 36,84 |

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo pesa 84 MB y está diseñado para ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Puede ejecutarse en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) sin problema.
- Cabe en cualquier GPU consumer y en portátiles sin GPU dedicada.
- Opciones de despliegue: inferencia mediante el script incluido `infer_svtrv2.py` sobre el repositorio OpenOCR; también integrable en el script de ensemble `tirhuta_ensemble_ocr.py` (modo `cpu3` en CPU o `top4` en GPU). No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada; la model card destaca inferencia rápida en CPU y ausencia de decodificación autoregresiva.

## Comparativa con modelos similares

| Modelo | Paradigma | Parámetros | CER real (%) | Exacto (%) | Licencia | Hardware |
|---|---|---|---|---|---|---|
| svtrv2-tirhuta-ocr | 2D-CTC | 21,07 M | 46,52 | 50,00 | Apache 2.0 | CPU/GPU |
| parseq-tirhuta-ocr | Perm-AR | no disponible | 47,59 | 51,35 | no disponible | CPU/GPU |
| trocr-base-tirhuta-ocr | Seq2Seq | no disponible (base TrOCR) | 45,99 | 56,76 | no disponible | CPU/GPU |
| qwen3-vl-8b-tirhuta-ocr-lora | VLM LoRA | 8 B (base Qwen3-VL) | 42,78 | 60,81 | no disponible | GPU 16 GB |

Frente a los modelos de la misma familia (parseq, trocr y qwen3-vl LoRA), svtrv2-tirhuta-ocr destaca por su menor tamaño y su capacidad de ejecución en CPU, a costa de un CER global ligeramente superior al de trocr y qwen3-vl. Su mejor métrica es el CER de palabra/línea (38,95 %), el mejor entre los modelos individuales junto con qwen3-vl. Las alternativas comerciales (EasyOCR) quedan muy por detrás en esta escritura.

## Limitaciones y advertencias

- El CER global del 46,52 % sigue siendo alto para producción sin revisión humana; el modelo es más fiable en palabras y líneas (38,95 %) que en aksharas individuales (54,35 %).
- Entrenado sobre un corpus sintético de 38.000 líneas; el dominio real puede diferir y provocar degradación en manuscritos con estilos, ruido o deterioro no representados.
- El conjunto de evaluación es pequeño (N=74), por lo que las métricas tienen alta varianza y deben interpretarse con cautela.
- Especializado exclusivamente en escritura Tirhuta/Mithilakshar; no reconoce otras escrituras ni texto latino.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni conversación.
- Riesgo de alucinación bajo en comparación con modelos autoregresivos (CTC no genera secuencias libres), pero puede producir errores de sustitución, omisión o inserción de aksharas.
- Aunque la licencia es Apache 2.0, conviene verificar las licencias de las dependencias (OpenOCR, Aksharamukha) antes de un uso comercial.
- No se documentan sesgos específicos ni restricciones de uso comercial más allá de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishnujha/svtrv2-tirhuta-ocr
- Dataset: https://huggingface.co/datasets/vishnujha/tirhuta-mithilakshar-historical-ocr
- Modelo parseq relacionado: https://huggingface.co/vishnujha/parseq-tirhuta-ocr
- Modelo trocr relacionado: https://huggingface.co/vishnujha/trocr-base-tirhuta-ocr
- Modelo qwen3-vl LoRA relacionado (incluye script de ensemble): https://huggingface.co/vishnujha/qwen3-vl-8b-tirhuta-ocr-lora
- Repositorio OpenOCR: https://github.com/Topdu/OpenOCR
