# Xylolabs/Qwen3-VL-4B-Thinking-QC

## Resumen

Xylolabs/Qwen3-VL-4B-Thinking-QC es una cuantizacion del modelo multimodal Qwen/Qwen3-VL-4B-Thinking preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm mediante QNN (Qualcomm Neural Network) y ONNX Runtime. Incluye un codificador de vision cuantizado en W8A16 a resolucion 384x384 y un decodificador de texto cuantizado en W4A16 con KV cache en UINT8 y longitud de contexto de 1024 tokens.

El modelo resuelve la necesidad de ejecutar un modelo de vision-lenguaje de 4B parametros en hardware de borde con NPU Qualcomm, algo relevante para dispositivos empotrados, moviles y plataformas como QCS6490 DragonWing. El repo ocupa 5.5 GB e incluye binarios de contexto QNN listos para su despliegue con onnxruntime-qnn.

La relevancia actual reside en que permite inferencia multimodal local en NPU de bajo consumo, con benchmarks medidos sobre QCS6490 (706.6 ms para la torre de vision, 84.82 tokens/s en prefill y 4.25 tokens/s en generacion). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + text decoder), modelo base Qwen3-VL-4B-Thinking |
| Parametros totales | ~4B (modelo base Qwen3-VL-4B-Thinking) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en esta cuantizacion) |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX/QNN), libreria onnxruntime |

## Arquitectura y entrenamiento

La cuantizacion parte de Qwen/Qwen3-VL-4B-Thinking (commit `1de27d8c51f1`), un modelo multimodal de tipo image-text-to-text con capacidad de razonamiento (thinking). El modelo base emplea una torre de vision seguida de un decodificador de texto transformer; en esta version QC la torre de vision se compila a precision W8A16 a 384x384 y el decodificador a W4A16 con KV cache en UINT8.

Los binarios se empaquetan como contextos QNN para la NPU Hexagon (HTP v68) y se ejecutan con onnxruntime-qnn. No se proporciona informacion sobre el dataset de entrenamiento, el proceso de cuantizacion (calibracion, metodo exacto) ni si hubo RLHF/DPO en el modelo base dentro de la informacion disponible. La cuantizacion emplea el pipeline de Xylolabs (referenciado como tensix-bfp-gptq en los assets del repo).

## Capacidades

- Generacion de texto e image-text-to-text: descripcion de imagenes, respuesta a preguntas visuales.
- Razonamiento multimodal con modo thinking (etiquetas think en el modelo base).
- Comprension de imagenes a resolucion 384x384 en la cuantizacion QC.
- Soporte multilingue limitado a ingles, chino y coreano.
- Capacidad de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Descripcion de imagenes en dispositivos de borde: el modelo procesa una imagen 384x384 y genera una descripcion textual en la NPU Hexagon, adecuado para camaras inteligentes o asistentes visuales en hardware Qualcomm de bajo consumo.
- Asistencia visual offline en moviles o IoT: al ejecutarse con onnxruntime-qnn sobre QCS6490, permite responder preguntas sobre imagenes sin conexion a la nube, con 706.6 ms de latencia en la torre de vision.
- Clasificacion y etiquetado visual en pipelines industriales: integrable en sistemas empotrados que capturan imagenes y necesitan anotaciones textuales o respuestas cortas con contexto de hasta 1024 tokens.
- Prototipado de aplicaciones VLM en NPU: util para desarrolladores que quieren validar un flujo image-text-to-text en Hexagon antes de escalar a modelos mayores.
- Extraccion de informacion de imagenes de documentos o paneles: con prompts cortos y contexto de 1024 tokens, el modelo puede transcribir o resumir contenido visual en ingles, chino o coreano.
- Evaluacion de rendimiento en NPU: el repo incluye benchmarks y scripts (`run_qwen3_vl_qc.py`) para medir latencia y throughput en QCS6490, util en labores de perfilado y seleccion de hardware.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 + texto ctx_len=1024):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Torre de vision | QCS6490 DragonWing | W8A16 | 560.7 MB | 706.6 ms | 461 MB / 45.3 °C |
| Decodificador de texto | QCS6490 DragonWing | W4A16 + UINT8 KV | 2,272.3 MB (AR=1) | pp128 84.82 / tg32 4.25 tokens/s | 430 MB / 45.3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68), probado en QCS6490 DragonWing.
- VRAM/RAM estimada: ~560.7 MB para la torre de vision y ~2,272.3 MB para el decodificador en disco; RSS medido de 461 MB (vision) y 430 MB (texto).
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Qualcomm, no para GPU NVIDIA/AMD.
- Compatibilidad con GPU consumer: no disponible; requiere NPU Hexagon compatible con QNN.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn; script `run_qwen3_vl_qc.py` incluido en el repo.
- Latencia y throughput: 706.6 ms por imagen (vision), 84.82 tokens/s en prefill (pp128) y 4.25 tokens/s en generacion (tg32) en QCS6490.
- Dependencias: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `pillow`, `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Thinking-QC | ~4B | 1024 | QNN context binaries | Apache-2.0 | Cuantizado para NPU Hexagon |
| Qwen/Qwen3-VL-4B-Thinking | ~4B | no disponible en la informacion | safetensors (modelo base) | Apache-2.0 | Modelo base sin cuantizar, para GPU/CPU |
| Otros VLM 4B para edge | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en esta cuantizacion, muy inferior al contexto nativo del modelo base; no apta para tareas que requieran ventanas largas.
- Resolucion de vision fijada en 384x384, lo que limita el detalle en imagenes de alta resolucion.
- Solo soporta ingles, chino y coreano; no hay soporte declarado de espanol.
- Requiere hardware Qualcomm Hexagon compatible con QNN; no es desplegable en GPU consumer ni en CPU estandar sin recompilar.
- Cuantizacion W4A16/W8A16 puede degradar la precision respecto al modelo base; no se han publicado evaluaciones de calidad.
- Riesgo de alucinacion inherente a modelos de lenguaje y vision-lenguaje, especialmente con contexto corto.
- Licencia Apache-2.0 permite uso comercial, pero se debe consultar el NOTICE del repo y respetar las marcas registradas de Qualcomm.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm Incorporated.
- Repo con 31 descargas y 0 likes: ecosistema reducido, menor soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Thinking-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-thinking-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
