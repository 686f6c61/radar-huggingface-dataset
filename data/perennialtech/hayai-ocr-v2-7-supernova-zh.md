# perennialtech/hayai-ocr-v2.7-supernova-zh

## Resumen
hayai-ocr-v2.7-supernova-zh es un ajuste fino (fine-tune) del modelo de visión-lenguaje hayai-ocr-v2.7-supernova, publicado por perennialtech el 23 de diciembre de 2026. Está especializado en OCR de cómics y manga/manhua, con mejora prioritaria en chino simplificado y tradicional, manteniendo la precisión en japonés, coreano e inglés, y se distribuye bajo licencia Apache 2.0.

El modelo tiene aproximadamente 157 millones de parámetros (158.379.408 según los metadatos del Hub) y combina un codificador visual SigLIP2 NaFlex con un decodificador autorregresivo de 12 capas con atención GQA y un vocabulario de 16.004 tokens. Se publica con pesos en safetensors (FP32, 395 tensores) y exportaciones ONNX en BF16 orientadas a TensorRT-RTX.

Su relevancia actual radica en que corrige un punto débil concreto del modelo base: en el conjunto de validación de cómics chinos (1.055 recortes), reduce el CER del 20,77 % al 3,35 % y eleva el EM del 37,44 % al 87,20 %, con un impacto mínimo en los benchmarks de manga japonés. Está pensado para ejecutarse en GPU de consumo (RTX 3080) con latencias de milisegundos por recorte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language: codificador SigLIP2 NaFlex + decodificador transformer de 12 capas con GQA (`vocab_size = 16004`) |
| Parámetros totales | 158.379.408 (~157 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se especifica `max_patches="auto"` y `max_new_tokens=256` en el ejemplo de uso) |
| Tipos de cuantización | No disponible (se publican pesos FP32 y exportaciones ONNX BF16) |
| Idiomas soportados | zh, ja, ko, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32) y ONNX (BF16, opset 23) |

## Arquitectura y entrenamiento
El modelo hereda íntegramente la arquitectura del modelo base JustANormalTinkerer/hayai-ocr-v2.7-supernova: un codificador visual SigLIP2 NaFlex acoplado a un decodificador de 12 capas con atención de consultas agrupadas (GQA) y vocabulario de 16.004 tokens. La adaptación al chino no modifica la arquitectura, el tokenizador, el vocabulario ni la disposición de tensores: el checkpoint mantiene los mismos 395 tensores en `model.safetensors`, lo que permite sustituirlo directamente por el modelo base ("drop-in").

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que el ajuste se centra en burbujas de diálogo y narración de cómics chinos. Para inferencia se recomienda decodificación voraz (greedy) con `repetition_penalty=1.0`, ya que las repeticiones de caracteres son legítimas en el diálogo CJK. Se incluyen exportaciones ONNX con decodificadores de KV estática (Concat-KV y ScatterElements) y tablas de embeddings en host para TensorRT-RTX.

## Capacidades
- Reconocimiento óptico de caracteres (OCR) sobre recortes de imagen con salida de texto.
- Extracción de texto en chino simplificado y tradicional (objetivo principal del ajuste).
- Mantenimiento de la precisión en japonés, coreano e inglés.
- Procesamiento de burbujas de diálogo, narración y onomatopeyas (SFX) de manga y manhua.
- Entrada a nivel de recorte: requiere un detector previo de texto o burbujas; no admite páginas completas.
- Soporte de inferencia en PyTorch (BF16/FP32) y en ONNX/TensorRT-RTX con KV estática.
- Uso con procesador y código remotos de la librería transformers (`trust_remote_code=True`).

## Casos de uso
- Digitalización de manhua y cómics chinos: aplicar un detector de burbujas y pasar cada recorte al modelo; reduce el CER al 3,35 % en cómics chinos held-out, lo que hace viable la transcripción automática con revisión mínima.
- Traducción automática de manga: extraer texto en zh/ja/ko/en y encadenarlo a un sistema de traducción; la preservación de japonés y coreano permite usar un único modelo en catálogos multilingües.
- Catalogación y archivado de bibliotecas de cómic: procesar lotes de páginas con batching (hasta 335 recortes/s en JMangaBench_Hard con B=12 en RTX 3080) para generar índices de texto buscables.
- Extracción de onomatopeyas (SFX) para edición o estudio: el modelo evalúa específicamente JMangaBench SFX (1-NED 96,86 %, EM 92,63 %), útil para pipelines de localización que tratan SFX por separado.
- Integración en flujos de lectura accesible: convertir viñetas a texto para lectores de pantalla o braille, con latencias de 3 a 15 ms por recorte según el batch.
- Servicio de OCR como API de bajo coste: con ~157 M de parámetros y exportaciones ONNX/TensorRT-RTX, se puede desplegar en una sola GPU de consumo (RTX 3080) con throughput de 118,9 recortes/s en cómics chinos page-batched.
- Análisis de contenido y moderación de plataformas de cómic: extraer texto de forma masiva para búsqueda, clasificación o detección de contenido sensible en catálogos CJK.

## Benchmarks y rendimiento
Evaluado en BF16 sobre NVIDIA GeForce RTX 3080 (`max_new_tokens=256`). JMangaBench usa el scorer oficial RIN v1.2 (`manga_nar_semantic_r10_20261020`).

| Benchmark | Stock v2.7 Supernova | v2.7 Supernova ZH |
|---|---|---|
| Cómics chinos (held-out, 1.055 recortes) — CER / EM | 20,77 % / 37,44 % | 3,35 % / 87,20 % (3,25 % con parches extendidos) |
| JMangaBench_Read v1.3.3 Main (7.789) — Compuesto / 1-NED / EM / CER | 98,77 / 99,16 / 95,60 % / 0,83 % | 98,58 / 99,05 / 95,03 % / 0,95 % |
| JMangaBench_Read v1.3.3 SFX (380) — 1-NED / EM / CER / EM NFKC | 97,22 / 92,63 % / 2,75 % / 87,63 % | 96,86 / 92,63 % / 3,16 % / 87,63 % |
| JMangaBench_Hard v1.1 (2.980) — Score / EM / CER | 97,06 / 91,38 % / 3,30 % | 96,82 / 90,91 % / 3,50 % |
| hayai-synth-multilingual (ja / ko / en / zh CER) | 1,97 % / 2,10 % / 3,34 % / 2,31 % | 1,68 % / 2,30 % / 2,94 % / 2,99 % |

Rendimiento ONNX / TensorRT-RTX con KV estática (Rust + TensorRT-RTX 1.8.2.18, RTX 3080 SM 8.6, BF16):

| Carga de trabajo | Throughput (recortes/s) | Latencia | Paridad de tokens vs. PyTorch BF16 |
|---|---|---|---|
| Cómics chinos (256 páginas, 1.115 recortes, page-batched) | 118,9 | 36,64 ms/página | — |
| Cómics chinos (B=1 / B=12 dense) | 64,7 / 202,7 | 15,5 / 4,9 ms/recorte | 99,0 % |
| JMangaBench_Read (B=1 / B=12 dense) | 78,7 / 211,4 | 12,7 / 4,7 ms/recorte | 100,0 % |
| JMangaBench_Hard (B=1 / B=12 dense) | 118,9 / 335,1 | 8,4 / 3,0 ms/recorte | 98,7 % |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con ~157 M de parámetros en FP32 ocupa aproximadamente 0,6 GB de pesos, más activaciones y parches visuales de SigLIP2 NaFlex.
- GPU recomendada por el autor: NVIDIA GeForce RTX 3080 (SM 8.6) para las cifras publicadas de los benchmarks.
- Compatibilidad con GPU de consumo: sí, cabe holgadamente en tarjetas consumer como RTX 3080, RTX 4090 o inferiores con suficiente VRAM.
- Despliegue: PyTorch con transformers (`trust_remote_code=True`), ONNX Runtime y TensorRT-RTX con los archivos `onnx/hayai-ocr-vision-bf16.onnx`, `onnx/hayai-ocr-decoder-bf16.onnx`, `onnx/hayai-ocr-decoder-static-bf16.onnx` y `onnx/hayai-ocr-tables.safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,0-15,5 ms por recorte en ONNX/TensorRT-RTX según batch (B=12 / B=1); hasta 335,1 recortes/s en JMangaBench_Hard; 36,64 ms por página en cómics chinos.
- Repositorio: 2,0 GB en total, que incluye pesos FP32 y exportaciones ONNX.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas (OCR) | Licencia | Capacidad destacada |
|---|---|---|---|---|
| perennialtech/hayai-ocr-v2.7-supernova-zh | ~157 M | zh, ja, ko, en | Apache 2.0 | Ajuste específico para chino: CER 3,35 % en cómics chinos |
| JustANormalTinkerer/hayai-ocr-v2.7-supernova (base) | ~157 M | zh, ja, ko, en | Apache 2.0 | Referencia general; CER 20,77 % en cómics chinos |
| Otros modelos de OCR de manga/VLM CJK | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

El modelo base es el único comparable documentado directamente en la ficha; ambos comparten arquitectura, tokenizador y vocabulario, diferenciándose únicamente en los pesos ajustados. No se han identificado en la información disponible otros modelos comparables en la misma categoría con datos verificables.

## Limitaciones y advertencias
- Entrada solo a nivel de recorte: no admite páginas completas; es obligatorio un detector previo de texto o burbujas.
- Enfoque en diálogo: la adaptación al chino se centra en burbujas de diálogo y narración; otros tipos de texto (carteles, fondos) pueden degradarse.
- Ligero retroceso en algunos benchmarks respecto al base: JMangaBench_Read Main pasa de 98,77 a 98,58, JMangaBench_Hard de 97,06 a 96,82 y el CER en chino sintético sube de 2,31 % a 2,99 %.
- Decodificación recomendada en modo voraz con `repetition_penalty=1.0`; otros ajustes pueden introducir repeticiones o errores.
- Requiere `trust_remote_code=True`: ejecuta código Python remoto (`modeling_hayai.py`, `processing_hayai.py`, `configuration_hayai.py`), por lo que conviene auditar antes de usarlo en producción.
- Riesgo de alucinación y de errores en caracteres ideográficos poco frecuentes: no disponible como dato cuantitativo; los CER reportados (3,35 % en cómics chinos, 0,95 % en JMangaBench_Read) indican que persiste una tasa residual.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; procede del modelo base.
- No se documentan sesgos específicos del modelo en la información disponible.
- Advertencia sobre el tamaño de contexto y la longitud máxima de salida: se ejemplifica con `max_new_tokens=256`, sin cifra de contexto máximo publicada.

## Enlaces
- Hugging Face: https://huggingface.co/perennialtech/hayai-ocr-v2.7-supernova-zh
- Modelo base: https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova
- Revisión del modelo base: b00317ed69fccee5f787187d913fcf8a96f37f65
- Gráfico comparativo de calidad frente a velocidad: `assets/quality_vs_speed.svg` (en el repositorio del modelo)
