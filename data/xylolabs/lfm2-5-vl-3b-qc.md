# Xylolabs/LFM2.5-VL-3B-QC

## Resumen

LFM2.5-VL-3B-QC es una cuantización del modelo multimodal LiquidAI/LFM2.5-VL-3B (3.000 millones de parámetros, vision-language) preparada por Xylolabs para ejecutarse en las NPU Hexagon de Qualcomm mediante los context binaries de QNN y el backend `onnxruntime-qnn`. No es un modelo nuevo: es un paquete de artefactos ONNX/QNN listos para desplegar en hardware Snapdragon/DragonWing, con el codificador de visión en W8A16 a resolución 384x384 y el decodificador de texto en W4A16 con KV cache en UINT8 y `ctx_len=1024`.

Su relevancia práctica es la inferencia multimodal en el borde (edge) sobre aceleradores NPU de bajo consumo: el paquete ocupa 3,9 GB en el repositorio y los binarios medidos son 601,7 MB (vision tower) y 1492,2 MB (text decoder), con un consumo de memoria RSS de 226 MB y temperaturas de 48 °C en una placa QCS6490 DragonWing. Es un proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm, y hereda la licencia LFM Open License v1.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo vision-language (image-text-to-text) del base LiquidAI/LFM2.5-VL-3B; empaquetado como context binaries QNN para Hexagon NPU |
| Parametros totales | 3B (según el nombre del modelo base; desglose por componente no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en el decodificador de texto) |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | en, ko, multilingual |
| Licencia | lfm1.0 (LFM Open License v1.0, heredada de LiquidAI/LFM2.5-VL-3B) |
| Formato de pesos | ONNX / context binaries QNN (`onnxruntime`, `onnxruntime-qnn`); repo de 3,9 GB |

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/LFM2.5-VL-3B, un modelo multimodal de 3B parámetros que combina un codificador de visión con un decodificador de texto. Esta ficha corresponde a la variante cuantizada y compilada por Xylolabs para la NPU Hexagon (HTP v68), con el vision tower a 384x384 en W8A16 (601,7 MB) y el text decoder en W4A16 con KV cache en UINT8 (1492,2 MB, `AR=1`). La compilación se realizó sobre el commit `35a118d938ce` del modelo base.

No se dispone de información sobre la arquitectura interna detallada del base (tipo de atención, número de capas, composición del dataset de entrenamiento, número de tokens vistos o si hubo RLHF/DPO) en la información proporcionada. Tampoco se documenta en esta ficha ninguna innovación técnica de entrenamiento; la innovación del paquete es exclusivamente de despliegue: cuantización W4A16/W8A16 y compilación a context binaries QNN ejecutables en Hexagon HTP.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline `image-text-to-text`): descripción de imágenes, respuesta a preguntas visuales.
- Comprensión multimodal a resolución 384x384 en el codificador de visión.
- Soporte multilingüe declarado: inglés, coreano y etiqueta genérica `multilingual`.
- Ejecución en NPU Hexagon mediante `onnxruntime-qnn` con el modo `burst`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode), audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Descripción y etiquetado de imágenes en el borde: el paquete permite ejecutar el pipeline `image-text-to-text` directamente sobre una NPU Hexagon con 226 MB de RSS, adecuado para dispositivos con presupuesto de memoria y consumo muy ajustado (por ejemplo, cámaras o terminales industriales).
- Asistencia visual en dispositivos Snapdragon: integración en aplicaciones móviles o embebidas que necesiten responder preguntas sobre una imagen capturada, usando `onnxruntime-qnn` y el script `run_lfm2_vl_qc.py` incluido en el repositorio.
- Clasificación y verificación visual en línea de producción: con 776,7 ms de latencia en el vision tower sobre QCS6490, el modelo puede procesar una imagen por segundo en inspección de piezas o lectura de etiquetas, siempre que la tarea no requiera contexto textual largo (límite de 1024 tokens).
- Transcripción y resumen de capturas de pantalla en coreano o inglés: el soporte declarado de `en` y `ko` permite resumir texto visible en imágenes para usuarios de esos idiomas.
- Prototipado de aplicaciones multimodales sin GPU: al ejecutarse en NPU, permite desarrollar y validar flujos de visión-lenguaje en placas DragonWing de bajo coste antes de portar a otros aceleradores.
- Benchmarking de cuantización en NPU: el repositorio `XylolabsInc/npu-benchmarks` y el `BENCHMARKS.md` permiten comparar precisiones W4A16/W8A16 y modos de ejecución en HTP v68, útil para equipos que evalúan el impacto de la cuantización en calidad y velocidad.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, visión 384x384 y texto con `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 601,7 MB | 776,7 ms | 226 MB / 48,0 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 1492,2 MB (`AR=1`) | `pp128` 61,14 tok/s / `tg32` 9,66 tok/s | 226 MB / 48,0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing); otras versiones de HTP no están documentadas en la información disponible.
- Memoria: los binarios suman aproximadamente 2,1 GB (601,7 MB + 1492,2 MB) y el consumo RSS medido es de 226 MB; el repositorio completo ocupa 3,9 GB.
- No está pensado para GPU consumer: el formato de pesos son context binaries QNN, no safetensors ni GGUF, por lo que no se ejecuta en RTX 4090 ni en tarjetas NVIDIA sin reconvertir al modelo base.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con dependencias `numpy`, `tokenizers<1`, `pillow` y `huggingface-hub`; script de ejecución `run_lfm2_vl_qc.py`.
- Throughput medido: 61,14 tokens/s en prefill de 128 tokens (`pp128`) y 9,66 tokens/s en generación de 32 tokens (`tg32`) con `AR=1`.
- Latencia del codificador de visión: 776,7 ms por imagen a 384x384.
- Temperatura medida en carga: 48,0 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-VL-3B-QC | 3B | 1024 tokens | ONNX/QNN para Hexagon NPU | lfm1.0 | Hugging Face (30 descargas, 0 likes) |
| LiquidAI/LFM2.5-VL-3B | 3B | no disponible | Pesos del modelo base (no QNN) | lfm1.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la información proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Contexto muy limitado: 1024 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Resolución de visión fija a 384x384, lo que penaliza tareas que requieran leer texto pequeño o detalles finos.
- Cuantización agresiva (W4A16 en el decodificador, W8A16 en visión): puede degradar la calidad respecto al modelo base; no se publican métricas de calidad en esta ficha.
- Dependencia de hardware: solo ejecutable en NPU Hexagon (HTP v68 probado); no hay soporte documentado para GPU, CPU ni otros aceleradores.
- Idiomas declarados limitados a inglés, coreano y una etiqueta genérica `multilingual`; el rendimiento en castellano no está documentado.
- Licencia LFM Open License v1.0: es una licencia "other" con condiciones propias; deben revisarse los términos comerciales en el fichero LICENSE y NOTICE antes de uso en producción.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Riesgo de alucinación inherente a modelos de 3B parámetros en tareas visuales; no hay evaluación publicada de fidelidad.
- Repositorio con muy baja adopción (30 descargas, 0 likes), lo que reduce la probabilidad de soporte comunitario y de corrección de errores.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-VL-3B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/lfm2.5-vl-3b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
