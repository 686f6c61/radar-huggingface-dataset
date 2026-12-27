# Xylolabs/PaddleOCR-VL-1.8-QC

## Resumen

PaddleOCR-VL-1.8-QC es una versión cuantizada del modelo de visión-lenguaje PaddleOCR-VL-1.8 de PaddlePaddle, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el execution provider QNN. El paquete incluye binarios de contexto QNN precompilados para el vision encoder NaViT a 392x392 y el projector (W8A16, 196 tokens visuales tras fusion espacial 2x2), junto con un decoder de 18 capas también en W8A16.

El modelo resuelve la tarea de OCR y parsing de documentos: extrae texto e interpreta estructura a partir de imágenes, con soporte para inglés, chino y multilingüe según los metadatos del repositorio. Su relevancia radica en que demuestra la inferencia de un VLM de OCR en hardware de borde con NPU dedicada (QCS6490 DragonWing), con un consumo de memoria RSS de 207 MB, lo que lo hace apto para escenarios sin GPU.

El repositorio pesa 1,3 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base. La cuantización y el empaquetado son específicos para Qualcomm Hexagon, por lo que no es un artefacto portable a otras plataformas sin conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: vision encoder NaViT (392x392) + projector + decoder transformer de 18 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024) |
| Tipos de cuantizacion | W8A16 (pesos INT8, activaciones FP16) en vision encoder, projector, decoder y LM head; KV cache en UINT8; binarios QNN con pesos compartidos AR=64/AR=1 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | binarios de contexto QNN para Qualcomm Hexagon, ejecutables con onnxruntime-qnn; 196 tokens visuales tras merge 2x2 |

## Arquitectura y entrenamiento

La arquitectura se compone de un encoder visual NaViT que procesa imágenes de 392x392 píxeles y produce 196 tokens visuales tras una fusión espacial 2x2, seguido de un projector que los alinea con el espacio del decoder. El decoder es un transformer de 18 capas con LM head, ambos cuantizados a W8A16 con pesos por canal. Los binarios QNN emplean un esquema de pesos compartidos con dos variantes de ratio de atención, AR=64 y AR=1, lo que permite reutilizar los mismos pesos en fases de prefill y decode. El KV cache se almacena en UINT8 y la ventana de contexto está fijada en 1024 tokens.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. La model card del modelo original menciona que el entrenamiento de PaddleOCR-VL-1.8 parte de PaddleOCR-VL-1.6, pero no se proporcionan más detalles del proceso. La cuantización a W8A16 y el empaquetado QNN son los únicos pasos de postprocesado documentados.

## Capacidades

- Generación de texto a partir de imágenes (pipeline image-text-to-text), orientada a OCR y parsing de documentos.
- Reconocimiento de texto en imágenes en inglés, chino y otros idiomas multilingües.
- Extracción de estructura documental a partir de capturas o escaneos (por el tipo de tarea image-text-to-text del VLM).
- Ejecución sobre NPU Qualcomm Hexagon mediante onnxruntime-qnn, con binarios precompilados.
- Soporte de prompts de tipo OCR (el quickstart usa el prompt "OCR:").
- Modo de pesos compartidos AR=64/AR=1 para optimizar prefill y decode en el mismo artefacto.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes, modo de razonamiento explícito ni entrada de audio.

## Casos de uso

- Digitalización de documentos en dispositivos de borde: el modelo procesa escaneos o fotos de documentos en hardware sin GPU, ejecutando el encoder y el decoder en la NPU Hexagon con un RSS de 207 MB, lo que permite integrarlo en terminales de mano.
- Extracción de texto en aplicaciones móviles o industriales con NPU Qualcomm: uso en puntos de venta, tablets o dispositivos con chip QCS6490 para leer etiquetas, formularios o tickets en local sin enviar imágenes a la nube.
- Procesamiento de formularios multilingües: con soporte para inglés, chino y multilingüe, el modelo puede emplearse en la lectura de documentación administrativa mixta en entornos con contexto de 1024 tokens.
- OCR en pipelines embebidos con restricción de memoria: el consumo de 207 MB de RSS y las temperaturas medidas (46,1 °C) lo hacen adecuado para sistemas que no toleran soluciones basadas en GPU o de mayor huella.
- Pruebas de concepto de VLM de OCR en NPU: útil para validar latencias de inferencia (1.557,7 ms de visión, 776,4 tok/s de prefill, 30,15 tok/s de decode) antes de escalar a otras plataformas.
- Clasificación y lectura rápida de contenido visual en aplicaciones de accesibilidad: lectura de texto en pantallas o carteles mediante capturas de 392x392 en un dispositivo de borde.
- Evaluación comparativa de cuantización W8A16: como referencia para medir el impacto de W8A16 frente a precisión completa o W4 en tareas de OCR.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 392x392, ctx_len=1024, pesos compartidos AR=64/AR=1):

| Hardware | Precisión | Binarios (V + T) | Vision | Prefill | Decode | RSS / Temp |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W8A16 V + W8A16 T | 681,0 + 366,9 MB | 1.557,7 ms | 776,4 tok/s | 30,15 tok/s | 207 MB / 46,1 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos son las cifras de rendimiento hardware anteriores.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing o similar) con binarios QNN compatibles; el artefacto está precompilado para esta plataforma.
- Memoria: RSS de 207 MB en ejecución según la medición publicada; el repositorio ocupa 1,3 GB en disco (binarios del vision encoder 681,0 MB y del texto 366,9 MB, más el resto de artefactos).
- No cabe en GPU consumer convencional sin reconvertir los binarios QNN; el paquete no está pensado para CUDA ni para llama.cpp.
- Despliegue mediante Python con `onnxruntime`, `onnxruntime-qnn`, `numpy`, `pillow`, `tokenizers<1` y `huggingface-hub`, usando el script `run_paddleocr_vl_qcs6490.py` incluido en el repositorio.
- Latencia y throughput medidos: 1.557,7 ms para la fase de visión, 776,4 tok/s en prefill y 30,15 tok/s en decode.
- No se han documentado requisitos para otras plataformas (GPU, CPU o NPU de otros fabricantes).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma | Rendimiento OCR |
|---|---|---|---|---|---|
| Xylolabs/PaddleOCR-VL-1.8-QC | no disponible | 1024 tokens | apache-2.0 | NPU Qualcomm Hexagon (QNN) | 30,15 tok/s decode, 1.557,7 ms visión en QCS6490 |
| PaddlePaddle/PaddleOCR-VL-1.8 | no disponible | no disponible | apache-2.0 | GPU/CPU (formato original) | no disponible en la información proporcionada |
| PaddlePaddle/PaddleOCR-VL-1.6 | no disponible | no disponible | apache-2.0 (según referencia de la card) | GPU/CPU | no disponible |

La información disponible no permite una comparación cuantitativa de calidad frente a otras alternativas de OCR basadas en VLM; los únicos datos comparables son los de plataforma y formato de despliegue.

## Limitaciones y advertencias

- Artefacto específico de plataforma: los binarios QNN solo funcionan sobre NPU Qualcomm Hexagon; no son portables a GPU NVIDIA, AMD ni CPU sin conversión adicional.
- Ventana de contexto reducida a 1024 tokens: documentos largos o páginas densas pueden requerir fragmentación.
- Límite de resolución de entrada de 392x392 con 196 tokens visuales tras merge 2x2: el detalle de documentos de alta densidad puede degradarse.
- Riesgo de alucinación inherente a modelos VLM en tareas de OCR, no cuantificado en la información disponible.
- Sesgos conocidos: no se documentan en la información proporcionada; la cobertura se limita a inglés, chino y multilingüe según etiquetas, sin detalle de idiomas concretos.
- Estado del proyecto: repositorio creado el 20-12-2026 y actualizado el 25-12-2026, con 0 descargas y 0 likes; es un proyecto comunitario independiente no afiliado a Qualcomm, según declara la propia model card.
- La model card contiene comentarios TODO internos sobre la cadena exacta de licencia y el modelo base, lo que indica que algún metadato podría estar pendiente de confirmación.
- Licencia Apache 2.0: uso comercial permitido con atribución y avisos; revisar los ficheros LICENSE y NOTICE.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-QC
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/paddleocr-vl-1.8-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio original de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Paper referenciado (arXiv): arxiv:2612.04209 (según etiqueta del repositorio)
