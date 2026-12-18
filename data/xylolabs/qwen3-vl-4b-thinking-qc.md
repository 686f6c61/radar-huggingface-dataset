# Xylolabs/Qwen3-VL-4B-Thinking-QC

## Resumen

Qwen3-VL-4B-Thinking-QC es una cuantizacion del modelo multimodal Qwen3-VL-4B-Thinking de Qwen (Alibaba) publicada por Xylolabs, empaquetada como binarios de contexto QNN para ejecutarse en la NPU Hexagon de Qualcomm. El modelo original es un modelo vision-lenguaje de 4.000 millones de parametros con capacidad de razonamiento explicito (modo thinking) que procesa imagenes y texto para generar respuestas de texto.

La relevancia de esta variante reside en que permite desplegar un VLM de 4B en hardware de borde (edge) con NPU Qualcomm, algo que no es posible con los pesos en safetensors originales. La cuantizacion emplea W8A16 para el codificador de vision (resolucion 384x384) y W4A16 para el decodificador de texto con longitud de contexto de 1024 tokens, lo que reduce el peso del decodificador a 2.272,3 MB y el del vision tower a 560,7 MB.

El repositorio ocupa 5,5 GB y se distribuye bajo licencia Apache-2.0 heredada del modelo base. Es un proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + decoder de texto); detalles de la arquitectura interna no disponibles en la informacion proporcionada |
| Parametros totales | 4B (segun el nombre del modelo base, Qwen3-VL-4B-Thinking) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en esta cuantizacion) |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn); no safetensors ni GGUF |
| Tamano del repo | 5,5 GB |
| Biblioteca | onnxruntime (onnxruntime-qnn) |
| Hardware objetivo | Qualcomm Hexagon NPU (probado en QCS6490 DragonWing, HTP v68) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Thinking es un modelo vision-lenguaje de la familia Qwen3-VL con modo de razonamiento (thinking). Esta variante QC no reentrena el modelo: toma los pesos del checkpoint `1de27d8c51f1` de Qwen/Qwen3-VL-4B-Thinking y los convierte a binarios de contexto QNN para la NPU Hexagon de Qualcomm. El codificador de vision se cuantiza a W8A16 y opera a resolucion 384x384; el decodificador de texto se cuantiza a W4A16 con cache KV en UINT8 y una ventana de contexto de 1024 tokens.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si el modelo base empleo RLHF o DPO. Tampoco se detallan innovaciones tecnicas internas del modelo base (atencion lineal, decodificacion especulativa, etc.). La innovacion tecnica de esta variante es exclusivamente el pipeline de cuantizacion y empaquetado para QNN/Hexagon, con binarios separados para vision tower (560,7 MB) y text decoder (2.272,3 MB, AR=1).

## Capacidades

- Generacion de texto a partir de imagenes y texto (pipeline image-text-to-text).
- Razonamiento multimodal con modo thinking del modelo base Qwen3-VL-4B-Thinking (etiquetas think).
- Descripcion e interpretacion de imagenes a resolucion 384x384.
- Conversacion multi-turno limitada a una ventana de 1024 tokens.
- Capacidades multilingues en ingles, chino y coreano.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada; el modo thinking del modelo base sugiere razonamiento por pasos, pero no se documenta en esta ficha.
- Capacidades de audio: no disponibles.
- Ejecucion en NPU Hexagon via onnxruntime-qnn, con script de inferencia incluido (`run_qwen3_vl_qc.py`).

## Casos de uso

- Asistencia visual en dispositivos de borde: el modelo se ejecuta en la NPU Hexagon de un QCS6490 con un consumo de memoria RSS de 430-461 MB, lo que permite describir imagenes en tiempo real en dispositivos empotrados sin conexion a la nube.
- Clasificacion y descripcion de imagenes en camaras industriales: con 706,6 ms de latencia en el vision tower a 384x384, es viable procesar imagenes capturadas por camaras conectadas a un SoC Qualcomm para etiquetado o control de calidad.
- Asistentes de accesibilidad en wearables o dispositivos portatiles: la ventana de 1024 tokens y el bajo consumo de memoria permiten generar descripciones de escenas para usuarios con discapacidad visual en hardware de bajo consumo.
- Automatizacion de inspeccion de documentos en campo: el modelo puede leer imagenes de formularios o etiquetas y generar resumenes en ingles, chino o coreano en dispositivos moviles con NPU Qualcomm.
- Prototipado de aplicaciones VLM en robotica de bajo coste: la inferencia local en NPU con 4,25 tokens/s en generacion (tg32) permite integrar el modelo en robots o drones con SoC Qualcomm para tareas de percepcion basica sin depender de servicios externos.
- Evaluacion de modelos cuantizados para investigacion: el repositorio incluye BENCHMARKS.md con desglose de precision y rendimiento, util para investigadores que comparan cuantizacion W4A16/W8A16 en NPU frente a GPU.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local sobre la NPU, las imagenes no salen del dispositivo, lo que encaja en escenarios sanitarios o industriales con datos sensibles.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 + texto ctx_len=1024):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 560,7 MB | 706,6 ms | 461 MB / 45,3 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 2.272,3 MB (AR=1) | pp128 84,82 tokens/s / tg32 4,25 tokens/s | 430 MB / 45,3 °C |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion.

## Requisitos de hardware

- VRAM/RAM: no aplica VRAM de GPU; el modelo esta disenado para la NPU Hexagon. Memoria RSS medida: 461 MB (vision tower) y 430 MB (text decoder) en QCS6490.
- GPU recomendadas: no aplica; el formato QNN es especifico de NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing).
- Compatibilidad con consumer GPU: no; los binarios QNN no se ejecutan en GPU NVIDIA/AMD. Para GPU habria que usar los pesos originales de Qwen/Qwen3-VL-4B-Thinking en safetensors.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn; script incluido `run_qwen3_vl_qc.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: vision tower 706,6 ms por imagen a 384x384; text decoder 84,82 tokens/s en prefill (pp128) y 4,25 tokens/s en generacion (tg32) con AR=1.
- Dependencias: onnxruntime, onnxruntime-qnn, numpy, tokenizers, pillow, huggingface-hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Thinking-QC | 4B | 1024 tokens | ONNX/QNN, NPU Hexagon | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-VL-4B-Thinking (base) | 4B | no disponible en esta ficha | safetensors, GPU/CPU | Apache-2.0 | Hugging Face (modelo oficial) |
| Otras cuantizaciones de Qwen3-VL-4B (GGUF, AWQ, etc.) | 4B | depende de la cuantizacion | GGUF/GPU/CPU | Apache-2.0 (heredada) | no disponible en la informacion proporcionada |

La comparativa con alternativas de la misma categoria (VLM de 4B para edge) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto limitada a 1024 tokens, insuficiente para conversaciones largas o documentos extensos.
- Resolucion de vision fijada en 384x384, lo que limita la lectura de texto pequeno o detalles finos en imagenes.
- Solo soporta ingles, chino y coreano; no hay soporte documentado de espanol.
- Riesgo de alucinacion inherente a los VLM de 4B, especialmente en descripcion de imagenes ambiguas o con texto.
- La cuantizacion W4A16 en el decodificador y W8A16 en el vision tower puede degradar la precision respecto al modelo base; no se publican metricas de calidad que cuantifiquen esta perdida.
- El formato QNN es exclusivo de NPU Qualcomm Hexagon; no es portable a GPU ni a CPU sin reconvertir.
- El modelo esta pensado para hardware concreto (QCS6490 DragonWing, HTP v68); el rendimiento en otras NPU Hexagon no esta documentado.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- No se documenta soporte de tool calling ni de agentes multi-paso en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Thinking-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Checkpoint base referenciado: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking/tree/1de27d8c51f12e819435303b9e84c4e25ba8401e
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
- Licencia: LICENSE (incluido en el repositorio de Hugging Face)
- Aviso legal: NOTICE (incluido en el repositorio de Hugging Face)
