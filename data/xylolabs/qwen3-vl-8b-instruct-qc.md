# Xylolabs/Qwen3-VL-8B-Instruct-QC

## Resumen

Qwen3-VL-8B-Instruct-QC es una redistribución cuantizada de Qwen/Qwen3-VL-8B-Instruct preparada por Xylolabs en forma de binarios de contexto QNN para la NPU Hexagon de Qualcomm. El paquete incluye el codificador de visión en precisión W8A16 y el decodificador de texto en W4A16 con caché KV en UINT8, empaquetados como artefactos ONNX ejecutables mediante onnxruntime-qnn. El objetivo es desplegar un modelo de visión-lenguaje de 8 000 millones de parámetros en hardware Qualcomm de bajo consumo, como el QCS6490 DragonWing, sin requerir GPU dedicada.

La relevancia de esta ficha radica en que documenta una vía de ejecución en NPU de un VLM moderno con licencia Apache-2.0, lo que permite integrar capacidades de comprensión de imagen y texto en dispositivos embebidos, cámaras inteligentes o equipos de borde con memoria restringida. El modelo hereda las capacidades del original (conversación multimodal, razonamiento y generación condicionada por imagen) pero con una ventana de contexto reducida a 1 024 tokens y resolución de visión fija de 384x384 en esta cuantización concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de visión + decodificador de texto), base Qwen3-VL-8B-Instruct; artefactos ONNX/QNN para NPU Hexagon |
| Parametros totales | ~8 000 millones (modelo base Qwen3-VL-8B-Instruct); no disponible el desglose exacto tras cuantización |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1 024 tokens (ctx_len de la cuantización) |
| Tipos de cuantizacion | W8A16 en el codificador de visión; W4A16 en el decodificador de texto; caché KV en UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN/ONNX para onnxruntime-qnn (tamaño de repo: 10,0 GB) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-VL-8B-Instruct, es un transformer multimodal de aproximadamente 8 000 millones de parámetros que combina un codificador de visión con un decodificador de lenguaje. Xylolabs no reentrena el modelo: toma la revisión `0c351dd01ed8` del checkpoint original y genera binarios de contexto QNN específicos para la NPU Hexagon, separando el codificador de visión (760,7 MB en W8A16) del decodificador de texto (4 293,6 MB en W4A16 con caché KV UINT8 y `AR=1`) y fijando la entrada de imagen a 384x384 y la ventana de contexto a 1 024 tokens.

No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. La innovación principal de esta distribución es la conversión a formatos ejecutables en NPU (onnxruntime-qnn) con precisión mixta, orientada a reducir el consumo de memoria y permitir latencias medibles en hardware Qualcomm.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text): descripción de imágenes, respuesta a preguntas sobre contenido visual y conversación multimodal.
- Conversación multiturno dentro de la ventana de 1 024 tokens.
- Razonamiento y generación de texto en inglés, chino y coreano.
- Integración con el pipeline `image-text-to-text` de Hugging Face mediante onnxruntime-qnn.
- Ejecución en NPU Hexagon sin GPU dedicada.
- Capacidades de tool calling, agentes o modo thinking: no disponibles de forma explícita en la información del paquete QNN.
- Capacidades de audio: no disponibles.

## Casos de uso

- Descripción automática de imágenes en dispositivos de borde: el paquete puede ejecutarse en una NPU Hexagon y generar descripciones a partir de una imagen de entrada de 384x384, adecuado para cámaras inteligentes o terminales sin GPU.
- Clasificación y etiquetado visual asistido: usar el modelo para enriquecer catálogos o inventarios con texto generado a partir de capturas, aprovechando una huella de memoria moderada (RSS aproximado de 609-650 MB medido en QCS6490).
- Asistentes de accesibilidad en hardware embebido: convertir imágenes en explicaciones en inglés, chino o coreano para usuarios con discapacidad visual en terminales de bajo consumo.
- Verificación de documentos o recibos en kioscos: extraer y resumir información textual visible en una imagen dentro de la ventana de 1 024 tokens.
- Prototipado de aplicaciones multimodales en placas Qualcomm: emplear los binarios y el script `run_qwen3_vl_qc.py` para validar pipelines de visión-lenguaje antes de portar a producción.
- Evaluación comparativa de cuantización en NPU: usar los benchmarks publicados (W8A16 en visión, W4A16 en texto) como referencia para estudiar el impacto de la cuantización en precisión y velocidad.
- Análisis de escenas en robótica o IoT de baja potencia: el modelo puede responder preguntas cortas sobre una imagen capturada por sensores en placas DragonWing/QCS6490.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, visión 384x384 y texto `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 760,7 MB | 920,8 ms | 650 MB / 52,4 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 4 293,6 MB (`AR=1`) | `pp128` 62,73 tokens/s / `tg32` 2,55 tokens/s | 609 MB / 52,4 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El repositorio remite a `BENCHMARKS.md` y a `XylolabsInc/npu-benchmarks` para más detalles.

## Requisitos de hardware

- VRAM/NPU: el decodificador de texto ocupa 4 293,6 MB en W4A16 y el codificador de visión 760,7 MB en W8A16; se requiere una NPU Qualcomm Hexagon compatible (probado en QCS6490 DragonWing con HTP v68).
- GPU recomendadas: no aplica; el paquete está orientado a NPU Hexagon. No se documenta ejecución en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el paquete no está pensado para GPU consumer.
- Despliegue: onnxruntime con backend onnxruntime-qnn (`pip install onnxruntime onnxruntime-qnn numpy "tokenizers<1" pillow huggingface-hub`), script `run_qwen3_vl_qc.py` incluido en el repositorio.
- Latencia y throughput medidos: 920,8 ms por imagen en el codificador de visión; 62,73 tokens/s en prefill (`pp128`) y 2,55 tokens/s en generación (`tg32`) en QCS6490 DragonWing; RSS de 609-650 MB y temperatura de 52,4 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-QC | ~8 000 M | 1 024 | Apache-2.0 | Binarios QNN para NPU Hexagon, visión W8A16 y texto W4A16 |
| Qwen/Qwen3-VL-8B-Instruct | ~8 000 M | no disponible en la información | Apache-2.0 | Modelo base original; ejecutable en GPU/CPU con formatos estándar |
| Otros VLM de 8B cuantizados para NPU Qualcomm | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La cuantización a W4A16 en texto y W8A16 en visión puede degradar la calidad respecto al modelo base; no se publican métricas de calidad que permitan cuantificar la pérdida.
- La ventana de contexto de 1 024 tokens limita conversaciones largas y documentos extensos.
- La resolución de entrada de visión está fijada en 384x384, lo que puede afectar a tareas que requieran detalle fino.
- Solo se declaran soporte de inglés, chino y coreano; el castellano no figura entre los idiomas soportados.
- Riesgo de alucinación inherente a los modelos de lenguaje; conviene validar salidas en aplicaciones críticas.
- Requiere hardware Qualcomm Hexagon compatible; no es directamente ejecutable en entornos GPU estándar con este paquete.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse el aviso de marcas: proyecto comunitario independiente, no afiliado a Qualcomm.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explícito en esta cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct/tree/0c351dd01ed87e9c1b53cbc748cba10e6187ff3b
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
