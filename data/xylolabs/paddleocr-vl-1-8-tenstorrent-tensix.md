# Xylolabs/PaddleOCR-VL-1.8-Tenstorrent-Tensix

## Resumen

PaddleOCR-VL-1.8-Tenstorrent-Tensix es una exportación cuantizada de PaddleOCR-VL-1.8, un modelo de lenguaje y visión (VLM) orientado al análisis de documentos y al reconocimiento óptico de caracteres (OCR), publicada por Xylolabs para hardware Tenstorrent Tensix. El modelo original lo desarrolla PaddlePaddle, y esta variante redistribuye los pesos en formatos de bloque empaquetados en mosaicos (`bfloat8_b` y `bfloat4_b`) pensados para ejecutarse en chips Blackhole mediante el runtime `tensix-runner`.

El modelo subyacente es un VLM de aproximadamente 0,9 mil millones de parámetros con codificador visual NaViT y decodificador ERNIE-4.5, entrenado para extraer texto y estructura de documentos. La cuantización de Xylolabs convierte 237 matrices lineales empaquetadas, mientras que los embeddings, la cabeza del modelo (LM head), los MLP de visión de anchura 4304, las normalizaciones y los sesgos permanecen en BF16.

Su relevancia radica en que demuestra la portabilidad de un VLM de documentos a aceleradores alternativos a GPU sin renunciar por completo a la fidelidad: la variante BFP8 mantiene un 89,12 % de coincidencia top-1 en WikiText-2 frente a BF16, mientras que BFP4 cae al 53,07 % y se reserva para casos donde el espacio es crítico.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM transformer con codificador visual NaViT y decodificador ERNIE-4.5 |
| Parámetros totales | ~0,9B (modelo base PaddleOCR-VL-1.8) |
| Parámetros activos | no disponible (no es un MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat8_b (bfp8-packed) y bfloat4_b (bfp4-packed); BFP4 solo en el decodificador de texto |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en mosaicos Tenstix (`bfp8-packed/`, `bfp4-packed/`); conversión a BF16 vía `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base PaddleOCR-VL-1.8 es un VLM de ~0,9B parámetros que combina un codificador visual NaViT con un decodificador ERNIE-4.5, diseñado para tareas de OCR y análisis de documentos. La ficha del modelo no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; tampoco especifica la longitud de contexto. La model card indica que el entrenamiento de la versión 1.8 parte de PaddleOCR-VL-1.6.

La variante Tenstorrent-Tensix aplica una cuantización de bloques con empaquetado en mosaicos (`tile-packed`) para el backend Tensix de Tenstorrent. Se cuantizan 237 matrices lineales: en `bfp8-packed/` todas usan `bfloat8_b`, y en `bfp4-packed/` las 126 matrices del decodificador de texto emplean `bfloat4_b` calibrado por activaciones, mientras que las 111 matrices de visión y conector mantienen `bfloat8_b`. Los embeddings, la LM head, los MLP de visión de anchura 4304, las normalizaciones y los sesgos se conservan en BF16. El repositorio incluye herramientas de verificación y desempaquetado a BF16 (`tensix-bfp-gptq`) y un runtime de ejecución (`tensix-runner` v0.4.0 o posterior) para chips Blackhole.

## Capacidades

- Generación de texto y decodificación autoregresiva (pipeline `text-generation`).
- OCR y análisis de documentos: extracción de texto y estructura a partir de imágenes, según la orientación del modelo base.
- Comprensión visual integrada mediante el codificador NaViT.
- Cuantización adaptada a hardware Tenstorrent Tensix (Blackhole).
- Conversión y verificación de pesos a BF16 con `tensix-bfp-gptq`.
- Ejecución mediante `tensix-runner` en modo texto entrada/salida.
- Soporte de tool calling, agentes, modo think, audio: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de archivos administrativos: el modelo base está orientado a OCR de documentos, por lo que puede procesar escaneos y extraer texto estructurado en entornos con aceleradores Tenstorrent.
- Procesamiento de facturas y albaranes en despliegues on-premise sin GPU: la variante BFP8 de 1,53 GB permite ejecutar el VLM en un chip Blackhole, útil cuando no se dispone de hardware NVIDIA.
- Validación de fidelidad de cuantización en pipelines internos: `tensix-bfp-gptq` permite verificar y desempaquetar los pesos a BF16 antes de integrarlos en producción.
- Prototipado de OCR en entornos de investigación con hardware alternativo: el repositorio ofrece un flujo de inicio rápido con `tensix-runner` para pruebas de inferencia texto a texto.
- Evaluación comparativa de degradación por cuantización: las métricas KL y top-1 publicadas permiten decidir entre BFP8 y BFP4 según la tolerancia a errores del caso de uso.
- Integración en pipelines de análisis documental con requisitos de licencia permisiva: al ser Apache-2.0, puede incorporarse a productos comerciales sin restricciones copyleft.

## Benchmarks y rendimiento

Métricas de cuantización medidas en NVIDIA H200 (PyTorch 2.15.0+cu132, TF32 desactivado) frente a BF16, sobre WikiText-2 (40x512) y texto retenido (40x512):

| Carpeta | Tamaño | WikiText-2 KL | Wiki top-1 | Retenido KL | Retenido top-1 | KL medio |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs BFP8 `bfp8-packed/` | 1,53 GB | 0,014634 | 89,12 % | 0,017107 | 90,29 % | 0,015870 |
| Xylolabs BFP4 `bfp4-packed/` | 1,40 GB | 0,486887 | 53,07 % | 0,482881 | 52,74 % | 0,484884 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica como GPU; el modelo está empaquetado para Tensix. Tamaño en disco: 1,53 GB (BFP8) y 1,40 GB (BFP4); el repositorio completo ocupa 2,9 GB.
- GPU recomendadas: no disponible para ejecución nativa; las métricas de cuantización se midieron en NVIDIA H200.
- Consumer GPU: no disponible; el formato tile-packed está pensado para Tenstorrent Tensix.
- Despliegue: `tensix-runner` v0.4.0 o posterior sobre un chip Blackhole; verificación y desempaquetado a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput: no disponibles; la primera ejecución compila los kernels y tarda más.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PaddleOCR-VL-1.8-Tenstorrent-Tensix (BFP8/BFP4) | ~0,9B | no disponible | Apache-2.0 | HF, runtime tensix-runner |
| PaddleOCR-VL-1.8 (base BF16) | ~0,9B | no disponible | Apache-2.0 | HF (PaddlePaddle) |
| PaddleOCR-VL-1.6 (referencia de entrenamiento) | no disponible | no disponible | Apache-2.0 (según cards oficiales) | HF (PaddlePaddle) |

## Limitaciones y advertencias

- BFP4 degrada notablemente la fidelidad: KL medio 0,484884 y top-1 del 53,07 %, frente a 0,015870 y 89,12 % en BFP8.
- No hay datos de idiomas soportados ni de longitud de contexto en la información disponible.
- El modelo está empaquetado para Tensix; no es directamente ejecutable en PyTorch estándar sin desempaquetar a BF16.
- La model card incluye notas `TODO` sobre la confirmación de la licencia y del modelo base.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación en OCR no cuantificado en la información disponible.
- No se han publicado métricas de rendimiento por tarea (precisión OCR, benchmarks estándar), solo métricas de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/paddleocr-vl-1.8-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramientas `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Paper referenciado (arXiv:2612.04209): https://arxiv.org/abs/2612.04209
- Archivos de métricas: `BENCHMARKS.md`, `quant_report.json`, `MANIFEST` en el repositorio
