# Xylolabs/Qwen3-VL-4B-Thinking-QC

## Resumen

Xylolabs/Qwen3-VL-4B-Thinking-QC es una cuantizacion en binarios de contexto QNN para NPU de Qualcomm Hexagon del modelo multimodal Qwen/Qwen3-VL-4B-Thinking. Es un proyecto comunitario de Xylolabs (no afiliado a Qualcomm) que empaqueta el modelo base en formato ONNX Runtime QNN para ejecutarlo en aceleradores HTP, con un encoder de vision en W8A16 a 384x384 y un decoder de texto en W4A16 con KV cache UINT8 y `ctx_len=1024`.

El modelo cubre la tarea image-text-to-text (entrada de imagen y texto, salida de texto) y esta pensado para despliegues en dispositivos con NPU Hexagon, como el Qualcomm QCS6490 DragonWing. La ventaja practica es ejecutar un modelo vision-language de 4B en hardware embebido sin GPU discreta, con latencias de prefill de ~85 tokens/s y generacion de ~4,25 tokens/s en el hardware medido.

Advertencia importante del propio autor: esta build responde con menos precision que el original (4 de 8 preguntas cortas correctas con 600 tokens frente a 6 del original) y sera reemplazada por una build corregida. El repo ocupa 5,5 GB y tiene 68 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + text decoder), cuantizado a binarios QNN |
| Parametros totales | 4B (heredados del modelo base Qwen3-VL-4B-Thinking; desglose vision/texto no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | Vision encoder W8A16 (384x384); text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (libreria `onnxruntime`); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Thinking es un modelo vision-language con modo de razonamiento (thinking) que procesa imagen y texto y genera respuesta textual. Esta build concreta no reentrena el modelo, sino que cuantiza los pesos a formatos enteros y los compila en binarios de contexto para el backend Hexagon de Qualcomm via ONNX Runtime QNN (`onnxruntime-qnn`). El vision tower usa precision W8A16 con resolucion de entrada 384x384 y el text decoder usa W4A16 con cache KV en UINT8.

No se proporcionan datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion disponible. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa. El changelog del 29-12-2026 indica que los scripts `run_qwen3_vl_qc.py` y `qnn_multipd.py` se reemplazaron para terminar con error en lugar de colgar la placa cuando la NPU rechaza un archivo de pesos, y que los prompts ahora terminan con la etiqueta think de apertura de la plantilla original; los pesos no cambiaron.

## Capacidades

- Generacion de texto a partir de imagen y texto (pipeline `image-text-to-text`).
- Capacidad multimodal de vision: descripcion de imagenes, respuesta a preguntas sobre imagenes.
- Modo de razonamiento de tipo thinking heredado del modelo base (se le anade la etiqueta think de apertura en el prompt).
- Multilingue limitado a ingles, chino y coreano (en, zh, ko).
- No se documentan capacidades de tool calling, function calling, agentes ni audio en la informacion disponible.
- Inferencia sobre NPU Hexagon via ONNX Runtime QNN con binarios de contexto compilados.

## Casos de uso

- Descripcion de imagenes en dispositivos embebidos: el runner `run_qwen3_vl_qc.py` acepta una imagen y un prompt (por ejemplo "Describe this image.") y genera descripcion textual usando la NPU Hexagon, adecuado para kioscos o camaras inteligentes sin GPU.
- Clasificacion y etiquetado visual sobre el borde: con vision a 384x384 y 706,6 ms de latencia por inferencia del vision tower, sirve para inspeccion visual de baja frecuencia en linea de produccion o control de calidad.
- Asistencia visual por voz o texto en ingles, chino o coreano en dispositivos portatiles con QCS6490, aprovechando el bajo consumo (461 MB RSS en vision, 45,3 C medidos).
- Preguntas y respuestas sobre imagenes en entornos con contexto corto: con `ctx_len=1024` es util para consultas unicas, no para conversaciones largas.
- Prototipado de aplicaciones vision-language en NPU: el repo incluye guia de ejecucion, `run_qwen3_vl_qc.py` y `qnn_multipd.py`, lo que facilita integrar el modelo en prototipos de agentes o pipelines de QA sobre imagenes.
- Evaluacion comparativa en hardware Hexagon: el repo `XylolabsInc/npu-benchmarks` permite reproducir y comparar throughput de prefill (84,82 tokens/s en pp128) y generacion (4,25 tokens/s en tg32) frente a otras builds QNN.

## Benchmarks y rendimiento

Datos medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---:|---:|
| Vision tower | QCS6490 DragonWing | W8A16 | 560,7 MB | 706,6 ms | 461 MB / 45,3 C |
| Text decoder | QCS6490 DragonWing | W4A16 + KV UINT8 | 2.272,3 MB (`AR=1`) | `pp128` 84,82 tokens/s / `tg32` 4,25 tokens/s | 430 MB / 45,3 C |

Calidad frente al original (dato del propio autor): 4 de 8 preguntas cortas correctas con 600 tokens, frente a 6 del original. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68, probado en QCS6490 DragonWing) con soporte `onnxruntime-qnn` y `fastrpc` 1.0.7 en la placa (con `sudo apt install fastrpc-dev`).
- Memoria: el repo pesa 5,5 GB; los binarios suman ~560,7 MB (vision) + 2.272,3 MB (texto); RSS medido de 461 MB y 430 MB por componente.
- No esta disenado para GPU discreta; no se documentan requisitos de VRAM ni compatibilidad con A100, H100, RTX 4090 u otras GPU.
- Despliegue: ONNX Runtime con backend QNN (`onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `pillow`, `huggingface-hub`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 84,82 tokens/s de prefill (pp128) y 4,25 tokens/s de generacion (tg32) en el dispositivo medido.
- No cabe en una GPU consumer porque no existe build para ese backend; su uso es exclusivamente en NPU Hexagon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3-VL-4B-Thinking-QC | 4B | 1024 | QNN / ONNX Runtime | Apache-2.0 | NPU Hexagon (QCS6490) |
| Qwen/Qwen3-VL-4B-Thinking | 4B | No disponible | safetensors (modelo base) | Apache-2.0 | GPU / CPU |
| Otras builds QNN de la comunidad | No disponible | No disponible | QNN | No disponible | NPU Hexagon |

El modelo base Qwen/Qwen3-VL-4B-Thinking es la referencia directa; esta build sacrifica calidad (4/8 frente a 6/8 en la prueba del autor) y contexto (1024 tokens) a cambio de ejecucion en NPU. No se dispone de comparativas con otros modelos quantizados en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad degradada respecto al original: el autor reconoce menor precision (4 de 8 preguntas cortas correctas con 600 tokens frente a 6 del original) y anuncia una build corregida.
- Riesgo de alucinacion: al ser una cuantizacion W4A16 del decoder y W8A16 del encoder, la precision numerica es menor; en tareas de razonamiento visual conviene validar salidas.
- Contexto limitado a 1024 tokens: no apto para conversaciones largas ni documentos extensos.
- Idiomas: solo ingles, chino y coreano; no hay soporte documentado de espanol.
- Restricciones de hardware: requiere NPU Hexagon y `onnxruntime-qnn`; no hay build para GPU ni CPU generica, lo que limita el despliegue fuera de ese hardware.
- Licencia Apache-2.0 del modelo base; se permite uso comercial con atribucion, pero el proyecto es comunitario y no afiliado a Qualcomm.
- Riesgo de cuelgue en placas: la version anterior de los scripts podia colgar la placa si la NPU rechazaba un archivo de pesos; el changelog indica que la version actual termina con error en ese caso.
- Proyecto con 0 likes y 68 descargas en el momento de la consulta, lo que indica baja validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Thinking-QC
- Modelo base Qwen3-VL-4B-Thinking: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking (revision `1de27d8c51f12e819435303b9e84c4e25ba8401e`)
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-thinking-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio Tensix BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo BENCHMARKS.md y NOTICE dentro del repositorio del modelo (enlaces relativos al propio repo)
