# Xylolabs/LocateAnything-3B-QC

## Resumen

LocateAnything-3B-QC es una compilación cuantizada y empaquetada para el acelerador NPU Hexagon de Qualcomm del modelo de visión-lenguaje nvidia/LocateAnything-3B, publicada por Xylolabs. El modelo base es un VLM de 3.000 millones de parámetros especializado en grounding visual: localización precisa de objetos, detección densa y grounding basado en puntos a partir de instrucciones en lenguaje natural. Su innovación principal es el Parallel Box Decoding (PBD), que predice las coordenadas completas de una caja delimitadora en un único paso paralelo en lugar de decodificar token a token, lo que según el autor permite hasta 2,5 veces más throughput que enfoques autoregresivos previos.

Esta variante QC no es un modelo nuevo, sino una exportación a ONNX Runtime con el backend onnxruntime-qnn que incluye binarios de contexto QNN precompilados para Hexagon HTP v68 (soc_model=93, vtcm_mb=2), orientados a la placa QCS6490 DragonWing. El encoder visual MoonViT + MLP1 (336x336, 144 tokens visuales) se ejecuta en W8A16 y el decodificador de grounding de 36 capas se reparte en cuatro shards W4A16, con una cabeza LM W8A16 en dos partes sobre dos FastRPC PDs.

Es relevante porque demuestra que un modelo de grounding de 3B puede ejecutarse íntegramente en un NPU de borde con un consumo de memoria de 390,8 MB RSS y temperaturas máximas de 46,9 °C, lo que abre la puerta a percepción multimodal en dispositivos embebidos, robótica de bajo consumo y equipos industriales sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM transformer: encoder visual MoonViT + MLP1 y decodificador de grounding de 36 capas con Parallel Box Decoding |
| Parámetros totales | 3B (según el nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx=1024 en los shards del decodificador) |
| Tipos de cuantización | W8A16 (encoder visual y LM head), W4A16 con AR=64/AR=1 (decodificador, 4 shards) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA License (nvidia-license), uso no comercial de investigación y evaluación |
| Formato de pesos | ONNX con binarios de contexto QNN precompilados para Hexagon HTP v68 |
| Modelo base | nvidia/LocateAnything-3B |
| Librería | onnxruntime (backend onnxruntime-qnn) |
| Hardware objetivo | QCS6490 DragonWing (soc_model=93, vtcm_mb=2) |
| Tamaño del repo | 4,5 GB |

## Arquitectura y entrenamiento

El modelo base sigue un diseño de VLM generalista: un encoder visual MoonViT que procesa imágenes de 336x336 y produce 144 tokens visuales, seguido de un proyector MLP1 y un decodificador de 36 capas. La innovación central es el Parallel Box Decoding (PBD), que sustituye la decodificación autoregresiva de coordenadas por una predicción paralela de la caja completa en un solo paso, manteniendo consistencia geométrica y reduciendo la latencia. La salida se estructura con gramática `<ref>...<box>` y coordenadas `<x1><y1><x2><y2>` expresadas en milésimas del ancho y alto de la imagen.

El entrenamiento del modelo base se realizó sobre un dataset multi-dominio de gran escala con 12 millones de imágenes, más de 138 millones de consultas y 785 millones de cajas delimitadoras, abarcando escenas naturales, robótica, conducción, interacción con GUI y comprensión de documentos. No se dispone de información detallada sobre el uso de RLHF, DPO u otras técnicas de alineación en la documentación proporcionada. El modelo forma parte de la familia Eagle VLM de NVIDIA y ha contribuido a Nemotron y Cosmos en las funciones de Computer Use y Visual Grounding.

La variante QC añade una capa de compilación específica para NPU: el encoder visual se ejecuta en W8A16 con una similitud coseno de 0,9723 frente a FP32, y el decodificador se divide en cuatro shards W4A16 con rangos de activación de 64 y 1, más una cabeza LM W8A16 dividida en dos partes sobre dos FastRPC PDs.

## Capacidades

- Grounding visual de expresiones referenciales: localiza objetos descritos en lenguaje natural mediante cajas delimitadoras.
- Detección densa de múltiples objetos: permite buscar varios elementos a la vez separando las descripciones con el token `</c>`.
- Localización basada en puntos: el prompt `Point to: ...` devuelve un único punto para un objeto concreto.
- Grounding de elementos de GUI: identificación de controles y componentes de interfaz para agentes de computer use.
- Localización de texto en imágenes y comprensión de documentos.
- Respuesta `None` cuando el objeto solicitado no está presente, lo que reduce falsos positivos en producción.
- Salida estructurada con gramática `<ref>...<box>` y coordenadas normalizadas en milésimas.
- Procesamiento de imagen y texto en un único pipeline image-text-to-text.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Robótica de borde en QCS6490: el modelo se ejecuta íntegramente en el NPU Hexagon con 390,8 MB RSS, lo que permite integrar percepción visual en robots móviles o brazos manipuladores con presupuesto térmico y energético limitado (peak 46,9 °C).
- Inspección industrial en dispositivos embebidos: la detección densa con prompts multi-objeto (`person</c>dog`) permite localizar defectos o componentes en líneas de montaje sin depender de un servidor GPU.
- Automatización de GUI en quioscos y paneles: el grounding de elementos de interfaz facilita que un agente identifique botones y campos en pantallas de dispositivos con NPU, usando el prompt de punto o de caja según la tarea.
- Digitalización de documentos en escáneres inteligentes: la localización de texto y regiones en documentos permite extraer campos estructurados en equipos de captura con SoC Qualcomm.
- Asistentes de accesibilidad en wearables: la localización basada en puntos (`Point to: the red cup`) puede alimentar aplicaciones de descripción de escena para usuarios con discapacidad visual en dispositivos de bajo consumo.
- Verificación visual en logística: con 1024 tokens de contexto y salida `None` para objetos ausentes, el modelo sirve para comprobar la presencia o ausencia de paquetes y etiquetas en cámaras de almacén conectadas a un QCS6490.
- Prototipado de agentes de computer use en investigación: al ser una compilación fiel del modelo base con similitud coseno de 0,9723 frente a FP32 en el encoder, permite validar pipelines de grounding en hardware de borde antes de desplegar en servidores.

## Benchmarks y rendimiento

Resultados medidos en QCS6490 DragonWing (modo burst, ONNX Runtime 1.32.0 con onnxruntime-qnn 2.9.0 / QNN 2.53.0, 390,8 MB RSS, peak 46,9 °C):

| Etapa | Precisión | Tamaño binario | Rendimiento QCS6490 | Control de calidad |
|---|---|---:|---:|---|
| MoonViT + MLP1 (336x336, 144 tokens) | W8A16 | 617,8 MB | 994,0 ms mediana (carga 1.506,2 ms) | cos 0,9723 vs FP32 |
| Decodificador de grounding 36L, prefill (pp128) | W4A16 (4 shards) | 1.484,9 MB | 259,55 tok/s | VQA pp 215,18 tok/s |
| Decodificador de grounding 36L, decode (tg32) | W4A16 + cabeza W8 | 1.783,4 MB | 8,23 tok/s | Gramática `<ref>...<box>` válida |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor del modelo base cita hasta 2,5 veces más throughput con Parallel Box Decoding frente a enfoques previos, pero sin cifras detalladas en la documentación proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: el despliegue de referencia consume 390,8 MB RSS en QCS6490, con binarios que suman aproximadamente 3,9 GB en disco (617,8 MB encoder + 1.484,9 MB prefill + 1.783,4 MB decode).
- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm, concretamente QCS6490 DragonWing con soc_model=93 y vtcm_mb=2.
- GPU dedicadas: no aplica; esta compilación está orientada exclusivamente a onnxruntime-qnn y no se documenta soporte para CUDA, ROCm ni Metal.
- GPU de consumo: no procede; el modelo no está pensado para RTX 4090 u otras GPU consumer en este formato.
- Opciones de despliegue: ONNX Runtime con onnxruntime-qnn 2.9.0 y QNN 2.53.0, mediante el script `run_locateanything_qcs6490.py` incluido en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: encoder visual 994,0 ms mediana; prefill del decodificador 259,55 tok/s (pp128); decode 8,23 tok/s (tg32); carga inicial del encoder 1.506,2 ms.
- Dependencias: onnxruntime, onnxruntime-qnn, numpy, tokenizers<1, pillow y huggingface-hub.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LocateAnything-3B-QC | 3B | 1024 tokens | Grounding visual con PBD, compilado para NPU Hexagon | NVIDIA License (no comercial) | Hugging Face, ONNX/QNN |
| nvidia/LocateAnything-3B | 3B | no disponible | Grounding visual con PBD, pesos originales | NVIDIA License (no comercial) | Hugging Face |
| Modelos de grounding basados en VLM de 3B (p. ej. variantes Qwen2.5-VL) | ~3B | mayor, variable | Detección y grounding autoregresivo | variable según modelo | Hugging Face |

La comparativa con alternativas concretas no está disponible en la información proporcionada. La diferencia clave de esta variante frente al modelo base es el formato: pesos ONNX con binarios QNN precompilados para QCS6490, con cuantización W4A16/W8A16 y un runner específico, a cambio de perder portabilidad a GPU y de fijar el contexto en 1024 tokens.

## Limitaciones y advertencias

- Licencia NVIDIA License: uso restringido a investigación y evaluación no comercial. Cualquier despliegue comercial requiere licencia adicional de NVIDIA.
- El modelo está compilado exclusivamente para QCS6490 DragonWing (soc_model=93, vtcm_mb=2); no funcionará en otras NPU Hexagon sin recompilar los binarios de contexto.
- Contexto limitado a 1024 tokens, insuficiente para conversaciones largas o imágenes con muchas consultas simultáneas.
- La cuantización W4A16 del decodificador y W8A16 del encoder introduce degradación frente a FP32 (similitud coseno de 0,9723 en el encoder); no se documenta la degradación del decodificador.
- Throughput de decode de 8,23 tok/s en QCS6490, adecuado para grounding puntual pero limitado para generación de texto extensa.
- Riesgo de alucinación en coordenadas cuando el objeto no está presente; el modelo mitiga parcialmente este riesgo con la respuesta `None`, pero no se documentan tasas de error.
- Sesgos conocidos no documentados en la información disponible.
- Idiomas soportados no disponibles; no se garantiza el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Qualcomm. Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El script `run_locateanything_qcs6490.py` fue reemplazado el 2026-12-29 porque la versión anterior podía colgar la placa si el NPU rechazaba un archivo de pesos; asegúrese de usar la versión actualizada.
- El modelo base está marcado por NVIDIA como solo para investigación y desarrollo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LocateAnything-3B-QC
- Modelo base: https://huggingface.co/nvidia/LocateAnything-3B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/locateanything-3b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Demo online: https://huggingface.co/spaces/nvidia/LocateAnything
- Código GitHub (NVlabs/Eagle, carpeta Embodied): https://github.com/NVlabs/Eagle/tree/main/Embodied
- Paper: https://arxiv.org/abs/2605.27365
- Familia Eagle VLM: https://github.com/NVlabs/EAGLE
- Nemotron: https://www.nvidia.com/en-us/ai-data-science/foundation-models/nemotron/
- Cosmos: https://www.nvidia.com/en-us/ai/cosmos/
- Repositorio de assets y scripts de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
