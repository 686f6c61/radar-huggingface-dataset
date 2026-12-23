# Xylolabs/Qwen3-VL-2B-Instruct-QC

## Resumen

Qwen3-VL-2B-Instruct-QC es una version cuantizada del modelo multimodal Qwen3-VL-2B-Instruct de Qwen (Alibaba), preparada por Xylolabs para su ejecucion en la NPU Hexagon de Qualcomm mediante ONNX Runtime y el backend QNN (onnxruntime-qnn). El paquete incluye binarios de contexto QNN listos para desplegar: un codificador de vision en precision W8A16 con resolucion 384x384 y un decodificador de texto en W4A16 con KV cache en UINT8 y una longitud de contexto de 1024 tokens.

El modelo resuelve el problema de ejecutar un modelo de vision-lenguaje de 2B parametros en hardware edge con NPU (concretamente el SoC QCS6490 DragonWing, Hexagon HTP v68), donde no es viable cargar los pesos en fp16 ni usar frameworks de servidor convencionales. Es relevante ahora porque demuestra la viabilidad de inferencia multimodal cuantizada en dispositivos de bajo consumo, aunque con limitaciones conocidas de repetibilidad en generacion de texto largo.

La ficha se centra en la version cuantizada publicada por Xylolabs; los detalles de arquitectura del modelo base Qwen3-VL-2B-Instruct no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (modelo base Qwen/Qwen3-VL-2B-Instruct); despliegue como binarios QNN para Hexagon NPU |
| Parametros totales | 2B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en el decodificador) |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN (onnxruntime-qnn); tamano del repo 3.0 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-2B-Instruct, un modelo de vision-lenguaje de 2B parametros. La informacion proporcionada no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, datos de entrenamiento, uso de RLHF/DPO, etc.), por lo que esos datos deben considerarse no disponibles en esta ficha.

La contribucion de Xylolabs es la cuantizacion y empaquetado para la NPU Hexagon de Qualcomm: un codificador de vision en W8A16 (binario de 551,7 MB) y un decodificador de texto en W4A16 con KV cache UINT8 (binario de 1076,4 MB con AR=1). El despliegue se realiza con onnxruntime-qnn, lo que permite ejecutar el modelo en el SoC QCS6490 DragonWing (Hexagon HTP v68) en modo burst. No se proporcionan datos sobre el proceso de cuantizacion (calibracion, dataset, metodo GPTQ/BFP, etc.) mas alla de las precisiones indicadas.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Descripcion de imagenes y respuesta a preguntas visuales (VQA) en contexto conversacional.
- Respuestas factuales cortas verificadas como correctas en las pruebas del autor.
- Soporte multilingue limitado a ingles, chino y coreano.
- Inferencia en NPU Hexagon mediante ONNX Runtime con backend QNN.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Descripcion de imagenes en dispositivos edge: el modelo puede generar descripciones de fotos en el propio dispositivo QCS6490 sin conexion a la nube, usando el codificador de vision W8A16 a 384x384. Adecuado para aplicaciones de accesibilidad o catalogacion offline, con la caveat de la repetibilidad conocida en descripciones largas.
- Respuesta a preguntas visuales factuales cortas: preguntas del tipo "que objeto es este" o "que color tiene" funcionan correctamente segun las pruebas del autor, lo que lo hace util para asistentes de inspeccion o clasificacion rapida en campo.
- Asistente conversacional multimodal en kioscos o terminales industriales: con 1024 tokens de contexto y soporte en, zh y ko, puede atender interacciones breves en entornos con conectividad limitada.
- Prototipado de pipelines de IA en NPU: el paquete incluye script de ejecucion (run_qwen3_vl_qc.py) y binarios QNN, lo que facilita validar flujos de vision-lenguaje en hardware Qualcomm antes de pasar a produccion.
- Evaluacion comparativa de cuantizacion en edge: los benchmarks publicados (latencia de vision 710,2 ms, throughput de texto 7,19 tok/s en tg32) sirven como referencia para medir el impacto de W8A16/W4A16 en tareas multimodales.
- Integracion en aplicaciones de escritorio o embebidas con Python: la instalacion via pip (onnxruntime, onnxruntime-qnn, tokenizers, pillow) permite incorporar el modelo en scripts de procesamiento de imagenes por lotes en dispositivos con NPU Hexagon.

## Benchmarks y rendimiento

Medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo burst, vision 384x384 + ctx_len=1024):

| Componente | Hardware | Precision | Binario | Latencia / Throughput | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 551,7 MB | 710,2 ms | 245 MB / 48,4 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 1076,4 MB (AR=1) | pp128: 186,58 tok/s; tg32: 7,19 tok/s | 265 MB / 48,4 °C |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los binarios QNN ocupan 551,7 MB (vision) y 1076,4 MB (texto); el consumo RSS medido es de 245 MB (vision) y 265 MB (texto) en el QCS6490.
- GPU/NPU recomendadas: NPU Hexagon HTP v68 del SoC Qualcomm QCS6490 DragonWing; el paquete esta orientado a hardware Qualcomm con backend onnxruntime-qnn.
- No cabe en GPU consumer convencional: los binarios son especificos de QNN/Hexagon, no de CUDA ni ROCm.
- Opciones de despliegue: ONNX Runtime con onnxruntime-qnn; script de ejecucion run_qwen3_vl_qc.py incluido; descarga via huggingface-hub.
- Latencia y throughput: vision 710,2 ms por imagen; texto 186,58 tok/s en prefill (pp128) y 7,19 tok/s en generacion (tg32) en QCS6490.
- Temperatura medida en pruebas: 48,4 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision/Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Instruct-QC | 2B | 1024 | W8A16 vision / W4A16 texto, QNN | Apache-2.0 | Hugging Face (118 descargas) |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | no disponible en esta ficha | pesos originales (safetensors, presumiblemente) | Apache-2.0 | Hugging Face |
| Otros modelos VLM 2B en NPU Qualcomm | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Problema conocido (2026-12-23): en el QCS6490, las descripciones de fotos pueden repetir las mismas frases hasta alcanzar el limite de tokens; las respuestas de texto largas tambien pueden repetirse o degradarse. Las respuestas factuales cortas fueron correctas en las pruebas del autor. Hay una build corregida en curso.
- Contexto limitado a 1024 tokens, insuficiente para conversaciones largas o documentos extensos.
- Solo soporta en, zh y ko; no hay soporte documentado de espanol.
- La cuantizacion W4A16/W8A16 puede degradar la calidad respecto al modelo base en fp16.
- Riesgo de alucinacion inherente a modelos de 2B, agravado por la cuantizacion.
- Dependencia de hardware Qualcomm Hexagon; no es portable a GPU NVIDIA/AMD sin reconversion.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm Incorporated.
- Licencia Apache-2.0 heredada del modelo base; revisar NOTICE para atribuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-2b-instruct-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y NOTICE: incluidos en el repositorio de Hugging Face del modelo.
