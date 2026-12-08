# vishnujha/qwen3-vl-8b-tirhuta-ocr-lora

## Resumen

El modelo `vishnujha/qwen3-vl-8b-tirhuta-ocr-lora` es un adaptador LoRA de OCR historico construido sobre el modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Qwen. Lo desarrolla el usuario vishnujha y esta especializado en el reconocimiento de escritura Tirhuta (tambien llamada Mithilakshar), un sistema de escritura historico utilizado para el maithili y el sanscrito en la region de Mithila, en el norte de la India y Nepal. El adaptador pesa 210 MB y contiene 52,49 millones de parametros LoRA entrenados con QLoRA sobre el LLM cuantizado a 4 bits NF4, manteniendo la torre de vision SigLIP2 en FP16.

El modelo resuelve un problema muy concreto: el OCR de manuscritos historicos en Tirhuta, un dominio con practicamente cero cobertura en modelos comerciales. La innovacion principal es una estrategia de transcodificacion en dos pasos (genera primero Devanagari y luego translitera de forma determinista a Tirhuta Unicode mediante Aksharamukha), que reduce el CER sobre el conjunto de test bloqueado de 47,59 % a 42,78 %. Ademas, el autor distribuye junto al adaptador un script de ensemble multi-paradigma que combina cuatro modelos de OCR (TrOCR, SVTRv2, PARSeq y el propio Qwen3-VL LoRA) y baja el CER hasta el 36,36 %.

Es relevante porque demuestra que un VLM generalista de 8B, adaptado con LoRA y una estrategia de decodificacion adecuada, supera a arquitecturas de OCR especializadas (CRNN, CTC 2D, seq2seq) en un dominio de escritura historica de bajos recursos, y todo ello cabe en una GPU de 16 GB. El repo tiene 0 descargas y 1 like en el momento de la consulta, por lo que se trata de un artefacto de investigacion muy reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer multimodal (Qwen3-VL-8B-Instruct) + adaptador LoRA PEFT; vision SigLIP2 + DeepStack mergers en FP16, LLM en 4-bit NF4 |
| Parametros totales | 8B en el modelo base; adaptador LoRA de 52,49 M (210 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | LLM en 4-bit NF4 (QLoRA); vision en FP16; adaptador en safetensors |
| Idiomas soportados | mai (maithili), sa (sanscrito); salida intermedia en devanagari y transliteracion a Tirhuta Unicode |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3-VL-8B-Instruct |
| Tamano del repo | 0,2 GB |
| Etiquetas | peft, lora, ocr, historical-ocr, tirhuta, mithilakshar, maithili, qwen3-vl, ensemble, image-text-to-text |
| Hardware de referencia | GPU de 16 GB |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA hibrido: el LLM de 8B se cuantiza a 4 bits NF4 mientras la torre de vision SigLIP2 y los mergers DeepStack se mantienen en FP16, con rango LoRA r=16 y alpha=32. El entrenamiento se realiza sobre un corpus sintetico de 38.000 lineas individuales de archivo historico. La evaluacion se hace estrictamente sobre un split bloqueado `real_test.tsv` (N=74: 60 aksharas sueltos y 14 palabras/lineas historicas), con hiperparametros seleccionados unicamente en `real_adapt.tsv` (N=24), lo que evita fuga de datos del test.

La innovacion tecnica clave es la transcodificacion dual Devanagari-first: el modelo genera primero texto en devanagari y despues se translitera de forma determinista a Tirhuta Unicode con Aksharamukha, con un 100 % de fidelidad de ida y vuelta en `real_adapt`. Esto reduce el CER bloqueado en 4,81 puntos frente a la decodificacion directa a Tirhuta. Ademas, una segunda etapa de WiSE-FT solo visual (alpha=0,50) congela los pesos LoRA del LLM y actualiza unicamente 8,85 M de parametros de vision y DeepStack con un 80 % de replay sintetico (pad_y=0,40), lo que evita el sobreajuste con solo 24 ejemplos reales. El ensemble Top-4 combina cuatro paradigmas (VLM LoRA, TrOCR seq2seq, SVTRv2 CTC 2D y PARSeq perm-AR) mediante MBR consensus o voto mayoritario.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de manuscritos historicos en Tirhuta/Mithilakshar.
- Transduccion de escritura: genera devanagari y translitera a Tirhuta Unicode de forma determinista.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text) heredado de Qwen3-VL-8B-Instruct.
- Manejo de aksharas aislados, palabras y lineas historicas.
- Ensemble multi-paradigma mediante script incluido: modo `top4` en GPU (Qwen3-VL + TrOCR + SVTRv2 + PARSeq) y modo `cpu3` en CPU (TrOCR + SVTRv2 + PARSeq, sin Qwen3-VL).
- Soporte de inferencia en GPU de 16 GB y en portatiles solo CPU (modo cpu3).
- Capacidades generales del modelo base (razonamiento, codigo, tool calling, contexto largo) no documentadas especificamente para este adaptador; se heredan del modelo base pero no estan validadas para el dominio OCR.

## Casos de uso

- Digitalizacion de archivos historicos en Mithila: procesar lotes de imagenes de manuscritos en Tirhuta con el adaptador y el script de ensemble para producir transcripciones Unicode listas para catalogos y repositorios digitales.
- Investigacion en linguistica historica: generar transcripciones en devanagari y Tirhuta para corpus de maithili y sanscrito, con CER de referencia (~36-43 %) que permite estimar la calidad de la transcripcion antes de la revision humana.
- Revision asistida por humanos: usar el ensemble Top-4 con voto mayoritario (64,86 % de exactitud) como primera pasada y reservar la correccion manual solo para los casos de baja confianza.
- Despliegue en estaciones de trabajo modestas: el adaptador y el modo `cpu3` permiten montar un pipeline de OCR en un portatil sin GPU, util para talleres de digitalizacion con recursos limitados.
- Benchmarking de OCR historico: el dataset bloqueado y las metricas (CER, WER, exactitud, CER por akshara) sirven para comparar nuevos modelos contra una linea base reproducible.
- Docencia y formacion: el repositorio incluye scripts de inferencia y ensemble que ilustran tecnicas de QLoRA, WiSE-FT y decodificacion MBR sobre un caso real de escritura de bajos recursos.
- Preservacion cultural: transcripcion de inscripciones y documentos en Tirhuta para su inclusion en bases de datos de patrimonio linguistico.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test bloqueado de Tirhuta historico (N=74), con el mismo corpus sintetico de 38.000 lineas para todos los modelos entrenados.

| Modelo / sistema | Paradigma | CER real (%) | CER NoSp (%) | WER (%) | Exact (%) | CER akshara | CER palabra/linea |
|---|---|---|---|---|---|---|---|
| EasyOCR-hi (Deva directo) | Off-the-shelf | 96,79 | 93,51 | 110,53 | 2,70 | — | — |
| EasyOCR-bn -> Aksharamukha | Off-the-shelf | 69,52 | 64,86 | 93,42 | 18,92 | — | — |
| CRNN v2 (S2 adaptado) | CTC | 55,08 | 53,51 | 64,47 | 39,19 | 63,04 | 47,37 |
| svtrv2-tirhuta-ocr | 2D-CTC | 46,52 | 44,32 | 56,58 | 50,00 | 54,35 | 38,95 |
| parseq-tirhuta-ocr | Perm-AR | 47,59 | 45,41 | 52,63 | 51,35 | 51,09 | 44,21 |
| trocr-base-tirhuta-ocr | Seq2Seq | 45,99 | 43,78 | 52,63 | 56,76 | 41,30 | 50,53 |
| qwen3-vl-8b-tirhuta-ocr-lora | VLM LoRA | 42,78 | 38,92 | 48,68 | 60,81 | 46,74 | 38,95 |
| Top-4 MBR Ensemble | Multi-paradigma | 36,36 | 32,97 | 47,37 | 62,16 | 35,87 | 36,84 |
| Top-4 Majority Vote | Multi-paradigma | 37,43 | 33,51 | 44,74 | 64,86 | 38,04 | 36,84 |

El adaptador Qwen3-VL LoRA es el mejor modelo individual en CER real (42,78 %), CER NoSp (38,92 %) y exactitud (60,81 %), y el ensemble Top-4 baja el CER hasta el 36,36 %. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) para este adaptador en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB de GPU para el modo single-model (QLoRA 4-bit NF4 + vision FP16), segun el autor.
- GPU recomendadas: cualquier GPU con 16 GB o mas (RTX 4090, RTX A4000, A100, H100); el modo `cpu3` funciona sin GPU.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB), RTX 4080 (16 GB) y modelos con 16 GB o mas.
- Opciones de despliegue: transformers >= 4.57.1, peft >= 0.21.2, bitsandbytes >= 0.45.0, accelerate, aksharamukha, opencv-python, pillow y huggingface_hub; script `infer_qwen3vl.py` para inferencia single-model y `tirhuta_ensemble_ocr.py` para ensemble (`--mode top4` en GPU, `--mode cpu3` en CPU).
- Entorno probado: torch 2.11.0, transformers 5.20.2, peft 0.21.2, bitsandbytes 0.50.2.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Paradigma | CER real (%) | Exact (%) | Licencia | Hardware |
|---|---|---|---|---|---|---|
| qwen3-vl-8b-tirhuta-ocr-lora | 8B + LoRA 52,49 M | VLM LoRA | 42,78 | 60,81 | Apache 2.0 | GPU 16 GB |
| trocr-base-tirhuta-ocr | ~334 M (TrOCR base) | Seq2Seq | 45,99 | 56,76 | no disponible | CPU/GPU |
| svtrv2-tirhuta-ocr | no disponible | 2D-CTC | 46,52 | 50,00 | no disponible | CPU/GPU |
| parseq-tirhuta-ocr | no disponible | Perm-AR | 47,59 | 51,35 | no disponible | CPU/GPU |

Frente a los tres modelos especializados del mismo autor, el adaptador Qwen3-VL obtiene el mejor CER individual y la mejor exactitud, a costa de requerir una GPU de 16 GB y del modelo base de 8B. El ensemble Top-4 combina los cuatro y mejora a todos por separado. Los parametros exactos de SVTRv2 y PARSeq no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador esta entrenado exclusivamente para Tirhuta/Mithilakshar historico; no debe usarse como OCR generalista.
- Dataset de test pequeno (N=74) y de adaptacion muy pequeno (N=24): las metricas tienen alta varianza y pueden no generalizar a otros manuscritos o estilos caligraficos.
- Entrenamiento mayoritariamente sintetico (38.000 lineas generadas): el rendimiento sobre documentos reales fuera del split bloqueado no esta validado.
- Riesgo de alucinacion inherente al LLM base: puede generar caracteres o palabras plausibles pero incorrectas en imagenes degradadas.
- Dependencia de Aksharamukha para la transliteracion devanagari -> Tirhuta; un fallo en esa libreria afecta directamente a la salida final.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct tiene sus propios terminos que deben respetarse.
- Repositorio con 0 descargas y 1 like: no hay validacion independiente por parte de la comunidad.
- No se documentan sesgos especificos, pero al ser un modelo entrenado sobre un corpus historico de una region concreta puede infrarepresentar variantes dialectales o epigraficas.
- El modo `cpu3` prescinde de Qwen3-VL y ofrece peor calidad que el modo `top4`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishnujha/qwen3-vl-8b-tirhuta-ocr-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset: https://huggingface.co/datasets/vishnujha/tirhuta-mithilakshar-historical-ocr
- Modelo SVTRv2 Tirhuta: https://huggingface.co/vishnujha/svtrv2-tirhuta-ocr
- Modelo PARSeq Tirhuta: https://huggingface.co/vishnujha/parseq-tirhuta-ocr
- Modelo TrOCR Tirhuta: https://huggingface.co/vishnujha/trocr-base-tirhuta-ocr
- Repositorio OpenOCR (usado por el ensemble): https://github.com/Topdu/OpenOCR
- Script de ensemble: incluido como `tirhuta_ensemble_ocr.py` en el repositorio del modelo
- Script de inferencia: incluido como `infer_qwen3vl.py` en el repositorio del modelo
