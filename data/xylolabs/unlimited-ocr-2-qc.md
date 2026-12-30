# Xylolabs/Unlimited-OCR-2-QC

## Resumen

Unlimited-OCR-2-QC es una cuantización para NPU de Qualcomm publicada por Xylolabs del modelo de OCR multimodal baidu/Unlimited-OCR-2, orientada a ejecutar reconocimiento de documentos en entornos de borde (edge) con aceleración Hexagon. Empaqueta el modelo como grafos ONNX listos para ONNX Runtime QNN, en lugar de pesos en formato estándar de Hugging Face, por lo que no está pensado para cargarse con Transformers ni vLLM en GPU, sino con el runtime QNN y el runner incluido.

El modelo base combina una torre de visión DeepEncoder de 1024x1024 (SAM-ViT-B, CLIP-L y proyector, 273 tokens visuales por página) con un decodificador MoE de 12 capas y 64 expertos con enrutamiento top-6. La cuantización emplea W8A16 para visión y head del LM, W4A16 para seis partes del MoE (con dos juegos de pesos, para AR=64 y AR=1) y caché KV en UINT8, con una longitud de contexto de 1024 tokens.

Es relevante ahora porque demuestra que un VLM de OCR con arquitectura MoE puede ejecutarse íntegramente en la NPU de un SoC Qualcomm de gama media (QCS6490 DragonWing) con 2,5 GB de artefactos y unos 251 MB de RSS, manteniendo una calidad de transcripción cercana al modelo original. En las 32 páginas de prueba, con un máximo de 400 tokens por página, esta versión recupera 1.212 de 1.978 palabras frente a las 1.264 del original a igual tamaño de imagen.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM con torre de visión DeepEncoder (SAM-ViT-B + CLIP-L + proyector) y decodificador MoE de 12 capas y 64 expertos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (enrutamiento top-6 de 64 expertos) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | W8A16 en visión y LM head, W4A16 en seis partes del MoE (dos juegos de pesos para AR=64 y AR=1), caché KV en UINT8 |
| Idiomas soportados | inglés, chino y multilingüe |
| Licencia | MIT (heredada de baidu/Unlimited-OCR-2) |
| Formato de pesos | binarios de contexto QNN (onnx/onnxruntime-qnn), 698,5 MB para visión y 1.512,6 MB para el modelo de texto |

## Arquitectura y entrenamiento

El modelo base, baidu/Unlimited-OCR-2, es un VLM especializado en extracción de documentos con una torre de visión DeepEncoder de resolución 1024x1024 que compone SAM-ViT-B, CLIP-L y un proyector, generando 273 tokens visuales por página. El decodificador es un MoE de 12 capas con 64 expertos y enrutamiento top-6, y el contexto de trabajo en esta build está fijado en 1024 tokens. La model card del modelo base menciona el mecanismo SR-SWA como la innovación que permite el "parsing de horizonte ilimitado" en documentos largos.

La variante QC no reentrena el modelo, sino que lo cuantiza y compila para el Hexagon NPU (HTP v68) de Qualcomm mediante ONNX Runtime QNN. Se divide en dos procesos: la torre de visión (W8A16) y el decodificador (seis expertos cuantizados a W4A16 con dos juegos de pesos según el tamaño de lote autorregresivo AR=64 o AR=1, más head LM en W8A16 y caché KV en UINT8). No se dispone de detalles sobre los datos de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF o DPO, más allá de las referencias al paper de arXiv enlazado desde la model card.

## Capacidades

- Reconocimiento óptico de caracteres sobre imágenes de página completa, con salida estructurada.
- Procesamiento de documentos multipágina, con un flujo indicado por el prompt "Multi page parsing".
- Extracción de tablas, manteniendo las celdas separadas en la última revisión de los pesos.
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Soporte multilingüe con foco en inglés y chino.
- Razonamiento a través del decodificador MoE, si bien la ventana de contexto está limitada a 1024 tokens en esta build.
- Capacidades de tool calling y agentes: no hay evidencia en la información proporcionada de que estén soportadas en esta cuantización.

## Casos de uso

- Digitalización de documentos en dispositivos de borde: el modelo se ejecuta en la NPU de un QCS6490, lo que permite hacer OCR en local sin enviar imágenes a la nube y con una huella de memoria de 251 MB de RSS.
- Procesamiento de formularios y facturas en terminales industriales: con 273 tokens visuales por página y salida estructurada, se pueden extraer campos de documentos escaneados dentro de un flujo de automatización en el propio equipo.
- Extracción de tablas en informes: la revisión del 29 de diciembre de 2026 mantiene las celdas separadas y lee las páginas a 1.024 px, lo que mejora la fidelidad estructural frente a la versión anterior de 640 px.
- Digitalización de archivos en dispositivos de bajo consumo: con 7,35 tok/s de decodificación y 166,42 tok/s de prefill en HTP v68, es viable procesar lotes de páginas en modo batch sin GPU dedicada.
- Pipelines de accesibilidad: conversión de documentos impresos a texto para lectores de pantalla en hardware empotrado, gracias a los 1.212 de 1.978 palabras recuperadas en las páginas de prueba.
- Evaluación comparativa de cuantizaciones para NPU: sirve como referencia para medir la pérdida de calidad de W4A16 y W8A16 frente al modelo original en tareas de OCR.

## Benchmarks y rendimiento

La información disponible incluye métricas de ejecución en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1024x1024, `ctx_len=1024`) y una métrica de calidad sobre 32 páginas de prueba:

| Metrica | Valor |
|---|---|
| Palabras recuperadas (32 páginas, max. 400 tokens) | 1.212 de 1.978 |
| Original baidu/Unlimited-OCR-2, mismo tamaño de imagen | 1.264 de 1.978 |
| Tamaño binarios visión + texto | 698,5 MB + 1.512,6 MB |
| Precisión | W8A16 visión + W4A16 MoE |
| Latencia torre de visión | 3.469,9 ms |
| Prefill | 166,42 tok/s |
| Decode | 7,35 tok/s |
| RSS / Temperatura | 251 MB / 60,6 °C |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Ejecución objetivo: NPU Qualcomm Hexagon HTP v68, con QCS6490 DragonWing como plataforma de referencia; no está pensada para GPU convencional.
- Memoria: 2,5 GB de artefactos en disco y 251 MB de RSS en tiempo de ejecución; la torre de visión se ejecuta en un proceso independiente.
- No cabe su uso en GPU de consumo mediante llama.cpp, vLLM u Ollama, porque los pesos están en binarios de contexto QNN, no en GGUF ni safetensors.
- Software: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `pillow`, `tokenizers<1`, `huggingface-hub`, y en el dispositivo `fastrpc` 1.0.7 más `fastrpc-dev`.
- Latencia y throughput medidos: 3,47 s para la torre de visión, 166,42 tok/s de prefill y 7,35 tok/s de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-OCR-2-QC | MoE 12 capas, 64 expertos (total no disponible) | 1024 tokens | 1.212/1.978 palabras en 32 páginas | MIT | Hugging Face (Xylolabs) |
| baidu/Unlimited-OCR-2 | no disponible | no disponible | 1.264/1.978 palabras en las mismas páginas | MIT | Hugging Face (baidu) |
| Alternativas OCR VLM de igual tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación consultada.

## Limitaciones y advertencias

- La cuantización pierde calidad frente al original: 1.212 frente a 1.264 palabras recuperadas en el conjunto de prueba, una diferencia de 52 palabras.
- La ventana de contexto de 1024 tokens limita la longitud de salida por página; con un máximo de 400 tokens por página ya se observa esa pérdida.
- Los pesos solo se distribuyen como binarios QNN para Hexagon HTP v68; no son portables a GPUs ni a otros aceleradores sin volver a compilar.
- No hay evaluación publicada sobre sesgos, tasas de alucinación ni rendimiento fuera de inglés y chino.
- La licencia MIT se hereda del modelo base; no se han publicado restricciones adicionales en la model card de esta variante.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm Incorporated; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm.
- La revisión del 30 de diciembre de 2026 cambia los pesos y el runner (lectura a 1.024 px con relleno cuadrado en lugar de estirado); hay que descargar el paquete completo de nuevo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-OCR-2-QC
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/unlimited-ocr-2-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del modelo base: https://github.com/baidu/Unlimited-OCR
- Paper: https://arxiv.org/abs/2610.39308
- Segunda referencia arXiv: https://arxiv.org/abs/2606.23050
- Demo: https://huggingface.co/spaces/baidu/Unlimited-OCR-2
- ModelScope: https://modelscope.cn/models/PaddlePaddle/Unlimited-OCR-2
- Consola TextMind en Baidu AI Cloud: https://console.bce.baidu.com/textmind/application/textParser
- Documentación de Baidu Cloud OCR: https://cloud.baidu.com/doc/OCR/s/fmr1p39gb
- ms-swift (entrenamiento del modelo base): https://github.com/modelscope/ms-swift
