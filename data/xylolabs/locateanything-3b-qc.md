# Xylolabs/LocateAnything-3B-QC

## Resumen

LocateAnything-3B-QC es una compilación cuantizada y pre-empaquetada en binarios de contexto QNN Hexagon HTP v68 del modelo vision-language nvidia/LocateAnything-3B, orientada a su ejecución sobre el SoC Qualcomm QCS6490 DragonWing. El modelo original, desarrollado por NVIDIA dentro de la familia Eagle VLM, está especializado en grounding visual: localización precisa de objetos, detección densa, grounding de expresiones referenciales, elementos de interfaz gráfica y texto en imagen. Su innovación principal es Parallel Box Decoding (PBD), que predice las coordenadas completas de una caja delimitadora en un solo paso paralelo en lugar de decodificar token a token, lo que según el autor permite hasta 2,5× más throughput que enfoques previos.

La versión QC mantiene el encoder MoonViT + MLP1 a resolución 336×336 en W8A16 (144 tokens visuales) y reparte el decoder de grounding de 36 capas en cuatro shards W4A16 con ventana de contexto de 1024 tokens, más una LM head W8A16 en dos partes sobre dos FastRPC PDs. El paquete ocupa 4,5 GB en el repositorio y está pensado para despliegue en el borde (edge), no en GPU de datacenter. La licencia NVIDIA restringe el uso a investigación académica y sin ánimo de lucro, lo que condiciona cualquier evaluación en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer: encoder MoonViT + MLP1 y decoder de grounding de 36 capas con Parallel Box Decoding (PBD) |
| Parametros totales | 3B (según el nombre del modelo base nvidia/LocateAnything-3B) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | 1024 tokens en el decoder compilado (ctx=1024) |
| Tipos de cuantizacion | W8A16 (encoder y LM head), W4A16 con AR=64 y AR=1 (decoder en 4 shards) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-license (uso académico y no comercial únicamente) |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base combina un encoder visual MoonViT que procesa imágenes de 336×336 y produce 144 tokens visuales, seguido de un MLP1 de proyección y un decoder de grounding de 36 capas que genera salidas estructuradas con etiquetas de referencia y cajas delimitadoras (gramática del tipo `<ref>...<box>`). La innovación central es Parallel Box Decoding (PBD), que sustituye la decodificación autorregresiva de coordenadas por una predicción paralela de la caja completa en un único paso, preservando la consistencia geométrica y reduciendo la latencia. El entrenamiento del modelo original se realizó sobre un dataset multi-dominio a gran escala de 12M de imágenes, más de 138M de consultas y 785M de cajas delimitadoras, cubriendo escenas naturales, robótica, conducción, interacción con GUI y comprensión de documentos. No se detalla en la información disponible si hubo fases de RLHF o DPO.

La variante QC no reentrena el modelo: exporta y compila los grafos a binarios QNN para el Hexagon HTP v68 con `soc_model=93` y `vtcm_mb=2`, cuantizando el encoder a W8A16 y el decoder a W4A16 en cuatro shards con relación de aspecto AR=64/AR=1. La verificación de calidad reportada por el autor indica una similitud coseno de 0,9723 frente a FP32 en el encoder y una gramática válida de referencia y caja en la decodificación.

## Capacidades

- Grounding visual: localización de objetos mediante expresiones referenciales y cajas delimitadoras.
- Detección densa multi-objeto en escenas complejas y con clutter.
- Grounding de elementos de interfaz gráfica (GUI) y de texto en imagen.
- Localización basada en puntos, además de cajas delimitadoras.
- Generación de texto conversacional en pipeline image-text-to-text.
- Salida estructurada con gramática de referencia y caja (`<ref>...<box>`).
- Decodificación paralela de cajas (PBD) para mayor eficiencia.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Robótica de borde sobre QCS6490: el modelo cabe en el SoC DragonWing con 390,8 MB de RSS y pico de 46,9 °C, permitiendo grounding de objetos en tiempo real para brazos manipuladores o navegación sin depender de la nube.
- Automatización de GUI en dispositivos embebidos: la capacidad de grounding de elementos de interfaz permite localizar botones y campos en capturas de pantalla para agentes de computer use en hardware de bajo consumo.
- Inspección visual en conducción asistida: la detección densa multi-objeto y el grounding por expresión referencial sirven para identificar peatones, señales o vehículos en flujos de cámara a bordo.
- Digitalización de documentos con localización de campos: el modelo puede señalar la posición de texto y campos clave en documentos escaneados, útil en pipelines de extracción en dispositivos de campo.
- Evaluación académica de PBD: investigadores pueden medir el impacto de la decodificación paralela de cajas frente a decodificación autorregresiva en un entorno reproducible de bajo coste.
- Prototipado de agentes multimodales en el borde: con 1024 tokens de contexto y salida estructurada, encaja en flujos de percepción y acción de un solo turno en dispositivos con NPU Hexagon.
- Benchmarking de cuantización W4A16/W8A16: el paquete incluye scripts de verificación y transcripciones, útil para estudiar degradación de calidad en cuantización de VLMs.

## Benchmarks y rendimiento

Datos medidos por el autor en QCS6490 DragonWing (ONNX Runtime 1.32.0 con onnxruntime-qnn 2.9.0 / QNN 2.53.0):

| Etapa | Precision | Tamano binario | QCS6490 DragonWing | Quality Check |
|---|---|---:|---:|---|
| MoonViT + MLP1 (336x336, 144 tokens) | W8A16 | 617,8 MB | 994,0 ms mediana (carga 1.506,2 ms) | cos 0,9723 vs FP32 |
| Decoder 36L prefill (pp128) | W4A16 (4 shards) | 1.484,9 MB | 259,55 tok/s | VQA pp 215,18 tok/s |
| Decoder 36L decode (tg32) | W4A16 + W8 head | 1.783,4 MB | 8,23 tok/s | Gramática `<ref>...<box>` válida |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, RefCOCO, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 DragonWing con Hexagon HTP v68 (soc_model=93, vtcm_mb=2).
- Memoria: 390,8 MB de RSS en ejecución, con pico térmico de 46,9 °C medido.
- Almacenamiento: repositorio de 4,5 GB; binarios individuales de 617,8 MB (encoder), 1.484,9 MB (decoder prefill) y 1.783,4 MB (decoder decode + head).
- GPU de datacenter (A100, H100, RTX 4090): no aplica; los binarios QNN están compilados para Hexagon y no son ejecutables en CUDA.
- Despliegue: ONNX Runtime con onnxruntime-qnn 2.9.0 y QNN 2.53.0; el paquete incluye `run_locateanything_qcs6490.py`.
- Throughput: 259,55 tok/s en prefill y 8,23 tok/s en decode sobre QCS6490; latencia del encoder de 994,0 ms mediana.
- vLLM, llama.cpp, Ollama o TGI: no disponibles para este formato QNN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocateAnything-3B-QC | 3B | 1024 | ONNX/QNN para Hexagon | nvidia-license (no comercial) | Hugging Face, 20 descargas |
| nvidia/LocateAnything-3B | 3B | no disponible | Pesos originales (no detallado) | nvidia-license (no comercial) | Hugging Face |
| Alternativas de grounding visual de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparativos de rendimiento frente a otros modelos de grounding visual.

## Limitaciones y advertencias

- Licencia NVIDIA: uso permitido solo para investigación académica y sin ánimo de lucro; el uso comercial está prohibido salvo para NVIDIA y sus afiliados.
- Los binarios QNN están compilados específicamente para Hexagon HTP v68 con `soc_model=93` y `vtcm_mb=2`; no son portables a otras NPU ni a GPU.
- Ventana de contexto limitada a 1024 tokens en el decoder compilado, lo que restringe conversaciones multi-turno largas.
- Calidad degradada por cuantización: coseno de 0,9723 en el encoder frente a FP32; el impacto en precisión de cajas no se detalla.
- Throughput de decode bajo (8,23 tok/s), adecuado para grounding de una sola consulta pero no para generación extensa.
- Riesgo de alucinación y de cajas mal formadas fuera de la gramática esperada; el autor reporta gramática válida en la prueba, pero no se cuantifica la tasa de fallo.
- Sesgos del modelo base no documentados en la información disponible.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- El modelo base está marcado por NVIDIA como solo para investigación y desarrollo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LocateAnything-3B-QC
- Modelo base: https://huggingface.co/nvidia/LocateAnything-3B
- Demo online: https://huggingface.co/spaces/nvidia/LocateAnything
- Código GitHub (NVlabs/Eagle, carpeta Embodied): https://github.com/NVlabs/Eagle/tree/main/Embodied
- Paper: https://arxiv.org/abs/2605.27365
- Licencia NVIDIA: https://huggingface.co/nvidia/LocateAnything-3B/blob/main/LICENSE
- Repositorio de assets y scripts de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Familia Eagle VLM: https://github.com/NVlabs/EAGLE
- Nemotron: https://www.nvidia.com/en-us/ai-data-science/foundation-models/nemotron/
- Cosmos: https://www.nvidia.com/en-us/ai/cosmos/
