# Xylolabs/PaddleOCR-VL-1.8-QC

## Resumen

PaddleOCR-VL-1.8-QC es una versión cuantizada para NPU de Qualcomm del modelo de visión-lenguaje PaddleOCR-VL-1.8, desarrollado por PaddlePaddle (análisis documental especializado) principalmente para tareas de OCR y parsing de documentos. El modelo original permite extraer texto, estructuras de tablas y contenido semántico de imágenes de documentos, y esta variante lo adapta a la arquitectura Hexagon HTP (NPU) de Qualcomm mediante binarios de contexto QNN distribuidos a través de ONNX Runtime.

La relevancia de esta ficha radica en que demuestra un flujo completo de despliegue de VLM cuantizado sobre hardware de borde (edge): el repo incluye los binarios QNN, scripts de ejecución (`run_paddleocr_vl_qcs6490.py`) y benchmarks medidos sobre un QCS6490 DragonWing. Este tipo de cuantización W8A16 con encoder NaViT a 392×392 y decoder de 18 capas es relevante para escenarios de OCR en dispositivos sin GPU dedicada, donde el consumo de memoria (207 MB RSS) y la temperatura (46,1 °C) son críticos.

El modelo base pertenece a la familia PaddleOCR-VL, orientada a document parsing multilingüe (inglés, chino y otros idiomas). El repo ocupa 1,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder NaViT (392x392) + proyectores + decoder de 18 capas (transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en los binarios QNN) |
| Tipos de cuantizacion | W8A16 (pesos por canal INT8, activaciones FP16); KV cache UINT8 |
| Idiomas soportados | Ingles, chino y multilingue (segun tags del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (Qualcomm Hexagon); repo en ONNX Runtime QNN |

## Arquitectura y entrenamiento

Según la model card, el modelo combina un codificador visual NaViT a resolución 392×392 con un proyector que produce 196 tokens visuales tras una fusión espacial 2×2. El decoder tiene 18 capas y se ejecuta en un binario de contexto compartido con `AR=64` y `AR=1` (ventanas de atención reducida), con KV cache en UINT8 y LM head W8A16. La cuantización W8A16 se aplica tanto al encoder visual como al decoder.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens, la composición del corpus, ni si hubo fases de RLHF, DPO o entrenamiento por refuerzo. Tampoco se detalla si PaddleOCR-VL-1.8 se entrenó sobre PaddleOCR-VL-1.6 (aunque la model card incluye una nota `TODO` que insinúa esa posibilidad, lo que no constituye confirmación). El modelo base es PaddlePaddle/PaddleOCR-VL-1.8, revisión `7ce6ff8e4aac`.

## Capacidades

- OCR de documentos con salida estructurada (texto, tablas, layout).
- Parsing de imágenes de documentos (pipeline `image-text-to-text`).
- Comprensión multimodal de imágenes y texto en inglés, chino y otros idiomas.
- Extracción y organización de contenido de páginas escaneadas, formularios y facturas.
- Ejecución sobre NPU Hexagon de Qualcomm mediante ONNX Runtime QNN (no requiere GPU).
- Inferencia en modo `burst` con cuantización W8A16 y KV cache UINT8.
- Promptización específica para OCR (por ejemplo, `"OCR:"` en el quickstart).
- Los binarios pueden compartir pesos entre ventanas de atención (`AR=64`/`AR=1`).

No se documentan en la información disponible capacidades de tool calling, function calling, agentes o razonamiento multi-paso.

## Casos de uso

- Digitalización de archivos en dispositivos de borde: el modelo puede procesar imágenes de documentos sobre NPU Hexagon (QCS6490) sin GPU, con 207 MB de RSS y `ctx_len=1024`, adecuado para escáneres inteligentes, terminales de punto de venta o equipos industriales donde el consumo de memoria y temperatura son limitantes.
- Extracción de campos de formularios y facturas: el pipeline `image-text-to-text` con prompt `"OCR:"` permite obtener la transcripción textual y estructurada de documentos en inglés y chino, útil para digitalización administrativa sobre hardware embebido.
- Digitalización de documentos en inglés y chino en entornos multilingües: la cobertura multi-idioma del modelo base permite procesar documentos en ambos idiomas y otros dentro del pipeline OCR, lo que resulta adecuado para oficinas con documentación mixta.
- Procesamiento en entornos sin conexión (edge): dado que el repo contiene los binarios QNN y scripts de ejecución local, el modelo puede desplegarse en dispositivos aislados que no dependen de un servicio en la nube para tareas de OCR.
- Integración en cadenas de automatización documental: el modelo puede combinarse con scripts de ONNX Runtime para alimentar pipelines internos de ingesta de documentos, transformando imágenes en texto reutilizable.
- Prototipado de OCR de bajo coste: el despliegue en QCS6490 DragonWing con 1,3 GB de repo y bajo consumo (46,1 °C) permite validar prototipos de OCR en hardware de bajo coste antes de escalar a soluciones más complejas.

## Benchmarks y rendimiento

| Hardware | Precision | Binaries (V + T) | Vision | Prefill | Decode | RSS / Temp |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W8A16 V + W8A16 T | 681.0 + 366.9 MB | 1,557.7 ms | 776.4 tok/s | 30.15 tok/s | 207 MB / 46.1 °C |

Datos medidos sobre QCS6490 DragonWing con Hexagon HTP v68 en modo `burst`, entrada 392×392, `ctx_len=1024`, con pesos compartidos `AR=64`/`AR=1`. No se han publicado otros benchmarks comparativos en la información disponible.

## Requisitos de hardware

- NPU: Qualcomm Hexagon HTP (probado en QCS6490 DragonWing, HTP v68).
- GPU dedicada: no aplica; el modelo está cuantizado para NPU y se ejecuta mediante ONNX Runtime QNN.
- VRAM estimada: no disponible; se reporta RSS de 207 MB durante la inferencia en el dispositivo de prueba.
- Almacenamiento: binarios de 681,0 MB (visión) + 366,9 MB (texto); repo total de 1,3 GB.
- Capacidad en GPU consumer: no aplica en el formato entregado (binarios QNN para Hexagon); no se documenta una versión ejecutable en GPU consumer.
- Despliegue: ONNX Runtime QNN (`onnxruntime-qnn`), con `fastrpc` 1.0.7 y `fastrpc-dev` en el dispositivo. Requiere `tokenizers<1` y `huggingface-hub` para la descarga y ejecución.
- Latencia y throughput en QCS6490: 1.557,7 ms de visión, 776,4 tok/s en prefill y 30,15 tok/s en decode.
- Modo nativo: `burst` (perfil de ejecución del NPU Hexagon).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| PaddleOCR-VL-1.8-QC (esta ficha) | no disponible | 1024 tokens | Apache 2.0 | Binarios QNN para NPU Hexagon (W8A16) |
| PaddlePaddle/PaddleOCR-VL-1.8 (modelo base) | no disponible | no disponible | Apache 2.0 | Pesos del modelo base (no es cuantizado QNN) |
| PaddleOCR-VL-1.6 | no disponible | no disponible | Apache 2.0 | Pesos del modelo base |
| PaddleOCR-VL-1.5 / 1.0 | no disponible | no disponible | Apache 2.0 | Pesos del modelo base |

La información disponible solo permite distinguir el modelo base y variantes de la familia PaddleOCR-VL; no se dispone de datos de parámetros, contexto ni benchmarks de los modelos comparables. La diferenciación principal de esta ficha es su cuantización W8A16 y empaquetado en binarios QNN para NPU Hexagon, con despliegue local sobre ONNX Runtime QNN.

## Limitaciones y advertencias

- La ventana de contexto está limitada a 1024 tokens, lo que restringe documentos largos y conversaciones extensas.
- La cuantización W8A16 introduce pérdida de precisión frente al modelo base en FP; no se reportan métricas de degradación de calidad en la información disponible.
- El modelo está empaquetado para NPU Hexagon de Qualcomm; no es portable directamente a GPU o CPU sin conversiones adicionales.
- Es un proyecto comunitario e independiente, no afiliado, respaldado ni patrocinado por Qualcomm Incorporated; las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm.
- La model card incluye notas `TODO` sin confirmar sobre la cadena de licencia y sobre el modelo base exacto; conviene verificar antes de uso en producción.
- No se documenta soporte de tool calling, function calling ni otros modos agenticos.
- El repo contiene scripts reemplazados en 2026-12-29 (`run_paddleocr_vl_qcs6490.py` y `qnn_multipd.py`) para evitar cuelgues del dispositivo si el NPU rechaza un fichero de pesos; los pesos no han cambiado.
- Riesgo de alucinación en OCR cuando la calidad de imagen es baja o el documento contiene layout inusual; no hay métricas de exactitud reportadas en la información disponible para cuantificar este riesgo.
- No se dispone de información sobre sesgos del modelo ni sobre evaluación en idiomas distintos del inglés y el chino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-QC
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Modelo base (revisión): https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8/tree/7ce6ff8e4aac
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/paddleocr-vl-1.8-qc/
- Benchmarks de NPU (repositorio): https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de la familia PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Paper de referencia: arxiv:2612.04209
