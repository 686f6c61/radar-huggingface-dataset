# Xylolabs/Qwen3-VL-2B-Thinking-QC

## Resumen

Qwen3-VL-2B-Thinking-QC es una cuantización del modelo multimodal Qwen3-VL-2B-Thinking de Qwen (Alibaba), empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo original combina un codificador visual y un decodificador de texto para tareas de imagen-a-texto (image-text-to-text), y en esta versión se distribuye en formato ONNX Runtime con el backend QNN, lo que permite ejecutar la inferencia directamente sobre hardware Hexagon (HTP v68 en QCS6490 DragonWing) sin depender de GPU convencional.

El interés de esta ficha radica en que demuestra cómo modelos de visión-lenguaje de 2B parámetros pueden ejecutarse en plataformas de borde (edge) con NPUs Qualcomm. El paquete incluye un codificador visual en W8A16 de 384x384 píxeles y un decodificador de texto en W4A16 con longitud de contexto de 1024 tokens, con un tamaño total de repositorio de 3,0 GB. Está publicado bajo licencia Apache-2.0, mantiene las capacidades multilingües del modelo base (inglés, chino, coreano y multilingüe) y soporta el modo de razonamiento del modelo original (etiquetas think).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3-VL-2B-Thinking; codificador visual + decodificador de texto) |
| Parámetros totales | 2B (según el nombre del modelo base) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (ctx\_len=1024 en el decodificador de texto) |
| Tipos de cuantización | Visión: W8A16; texto: W4A16 con KV UINT8 |
| Idiomas soportados | en, zh, ko, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-2B-Thinking es un modelo de visión-lenguaje que procesa entradas de imagen y texto para generar respuestas textuales. La model card de esta cuantización no detalla la arquitectura interna del original (tipo de transformer, mecanismo de atención, composición del dataset de entrenamiento ni si hubo RLHF/DPO), por lo que esos datos se consideran no disponibles en la información proporcionada.

La innovación técnica destacable de esta versión es el pipeline de cuantización y despliegue para Qualcomm Hexagon: codificador visual W8A16 a 384x384, decodificador de texto W4A16 con KV en UINT8, y binarios QNN compilados para el HTP v68. El runner `run_qwen3_vl_qc.py` añade la etiqueta think de apertura al final del prompt para activar el modo de razonamiento del modelo original. En la entrada del decodificador se reporta `AR=1`. El texto en la model card menciona etiquetas think (apertura) en el prompt.

## Capacidades

- Generación de texto a partir de descripciones de imagen (image-text-to-text).
- Razonamiento en modo think, heredado del modelo base Thinking.
- Capacidades multilingües: inglés, chino, coreano y soporte multilingüe declarado.
- Procesamiento de imágenes a 384x384 píxeles en el codificador visual.
- Inferencia sobre NPU Hexagon de Qualcomm mediante ONNX Runtime QNN.
- No se indica soporte de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Asistencia visual en dispositivos de borde: describir imágenes capturadas por una cámara en una placa QCS6490 sin GPU dedicada, aprovechando los 1024 tokens de contexto para respuestas breves.
- Descripción automática de imágenes en aplicaciones industriales: etiquetar o resumir fotografías de inspección en tiempo casi real (719,4 ms en la torre visual según el benchmark del autor).
- Pruebas de concepto de visión-lenguaje en NPUs Qualcomm: validar pipelines ONNX Runtime QNN antes de escalar a modelos mayores.
- Procesamiento de documentos escaneados en local: extracción de texto descriptivo de capturas o formularios con contexto corto.
- Automatización de tareas de accesibilidad: generar texto alternativo para imágenes en aplicaciones de escritorio o embebidas.
- Evaluación comparativa de cuantizaciones: usar los binarios W4A16/W8A16 como referencia para medir latencia y consumo en HTP v68.

## Benchmarks y rendimiento

Resultados medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, visión 384x384 y texto con ctx\_len=1024):

| Componente | Hardware | Precisión | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---:|---|
| Torre de visión | QCS6490 DragonWing | W8A16 | 551,7 MB | 719,4 ms | 268 MB / 63,7 °C |
| Decodificador de texto | QCS6490 DragonWing | W4A16 + KV UINT8 | 1076 MB (AR=1) | pp128: 197,03 tokens/s; tg32: 8,79 tokens/s | 261 MB / 63,7 °C |

## Requisitos de hardware

- VRAM equivalente: el despliegue está orientado a NPU Hexagon, no a GPU; el paquete ocupa 3,0 GB en disco y los binarios QNN suman aproximadamente 551,7 MB (visión) + 1076 MB (texto).
- Hardware objetivo: QCS6490 DragonWing con Hexagon HTP v68 en modo `burst`.
- GPU (CUDA, TensorRT, ROCm): no soportada en esta distribución; el backend es ONNX Runtime QNN.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con el script `run_qwen3_vl_qc.py`; requiere `fastrpc` 1.0.7 y, en la placa, `fastrpc-dev`.
- Latencia y throughput: 719,4 ms para la torre visual y 197,03 tokens/s en prefill `pp128` / 8,79 tokens/s en generación `tg32` sobre HTP v68.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos de otros modelos comparables para construir una comparativa fiable.

## Limitaciones y advertencias

- Problema conocido (2026-12-23): las respuestas largas en coreano pueden repetir frases hasta alcanzar el límite de tokens.
- Problema conocido: en ocasiones se lee incorrectamente un dígito presente en una imagen. El autor indica que está en curso una build con pesos del decodificador a 8 bits.
- La ventana de contexto es de 1024 tokens, muy inferior a modelos de texto puro, lo que limita conversaciones multi-turno extensas.
- Es una cuantización W4A16 del decodificador; la pérdida de precisión frente al modelo base no está documentada.
- La distribución es específica para ONNX Runtime QNN y Hexagon; no es portable a GPUs convencionales.
- Restricciones de licencia: Apache-2.0, uso comercial permitido; no es un producto oficial de Qualcomm y no está respaldado por Qualcomm Incorporated.
- El rendimiento reportado depende de `AR=1` en el decodificador y del modo `burst`; otros modos pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Thinking-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Thinking/tree/33e0ad94c327808ebc7d3bbc97e78e600f1eeecd
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-2b-thinking-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del paquete: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Detalles de benchmarks: BENCHMARKS.md (dentro del repositorio de Hugging Face)
