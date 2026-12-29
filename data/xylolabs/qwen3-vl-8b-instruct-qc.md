# Xylolabs/Qwen3-VL-8B-Instruct-QC

## Resumen

Xylolabs/Qwen3-VL-8B-Instruct-QC es una cuantizacion en binarios de contexto QNN del modelo Qwen/Qwen3-VL-8B-Instruct, preparada por Xylolabs para ejecutarse en la NPU Qualcomm Hexagon mediante ONNX Runtime QNN. El paquete incluye un codificador de vision a 384x384 en precision W8A16 y un decodificador de texto en W4A16 con cache KV en UINT8 y una longitud de contexto fijada en 1024 tokens.

El modelo base, Qwen3-VL-8B-Instruct, es un modelo vision-lenguaje de 8.000 millones de parametros de la familia Qwen3-VL de Alibaba, orientado a tareas de image-text-to-text como descripcion de imagenes, respuesta a preguntas visuales y razonamiento multimodal. Esta variante QC no aporta un modelo nuevo, sino un artefacto de despliegue especifico para hardware Qualcomm, con pesos ya compilados para el backend QNN.

Su relevancia actual es practica: permite llevar un VLM de 8B a placas con Hexagon HTP (por ejemplo, QCS6490 DragonWing) con un consumo de memoria medido de en torno a 609-650 MB de RSS por componente y latencias del orden de 920,8 ms para el codificador de vision y 2,55 tokens/s en generacion autonoma. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo vision-lenguaje transformer (Qwen3-VL, codificador de vision + decodificador de texto) exportado a ONNX/QNN |
| Parametros totales | 8.000 millones (modelo base Qwen/Qwen3-VL-8B-Instruct) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | Codificador de vision W8A16; decodificador de texto W4A16 con cache KV UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (libreria onnxruntime) |
| Pipeline | image-text-to-text |
| Tamano del repo | 10,0 GB |
| Revision del modelo base | 0c351dd01ed8 |

## Arquitectura y entrenamiento

El artefacto se construye sobre Qwen/Qwen3-VL-8B-Instruct, un modelo transformer multimodal con un tower de vision acoplado a un decodificador de lenguaje de 8B parametros. Para esta distribucion QC, Xylolabs no entrena un modelo nuevo: cuantiza y compila los pesos del modelo base en binarios de contexto QNN dirigidos al Hexagon NPU. El tower de vision procesa imagenes a 384x384 con precision W8A16 y un binario de 760,7 MB; el decodificador de texto opera en W4A16 con cache KV en UINT8, con un binario de 4.293,6 MB en configuracion AR=1.

No se han publicado en la informacion disponible detalles del dataset de entrenamiento, el numero de tokens vistos, ni del proceso de alineacion (RLHF/DPO) del modelo base. Las innovaciones tecnicas documentadas por el autor son propias de la cuantizacion y el despliegue: exportacion a ONNX Runtime QNN, compilacion de contexto para HTP v68, cuantizacion W8A16/W4A16 y un runner multiplataforma (`run_qwen3_vl_qc.py` y `qnn_multipd.py`) que, en la version del 2026-12-29, termina con error si la NPU rechaza un fichero de pesos en lugar de bloquear la placa.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) y descripcion de imagenes.
- Respuesta a preguntas visuales y razonamiento multimodal basico en el modelo base.
- Entrada de imagen a 384x384 en el tower de vision cuantizado.
- Decodificacion autoregresiva de texto con contexto limitado a 1024 tokens.
- Multilingue limitado a ingles, chino y coreano segun los metadatos declarados.
- Ejecucion en NPU Qualcomm Hexagon via ONNX Runtime QNN.
- Soporte de tool calling / function calling y modo thinking: no disponible en la informacion proporcionada para esta variante cuantizada.

## Casos de uso

- Clasificacion y descripcion de imagenes en el borde: el modelo procesa imagenes de 384x384 y genera una descripcion textual en local sobre Hexagon, adecuado para dispositivos sin acceso estable a la nube.
- Asistencia visual en placas integradas: aplicaciones de robotica o IoT que necesitan interpretar una imagen capturada y devolver una instruccion en texto, con un consumo de memoria medido de aproximadamente 650 MB en el tower de vision.
- Verificacion de calidad en linea de produccion: inspeccion de piezas fotografiadas a 384x384 con generacion de informe textual, aprovechando la ejecucion offline en NPU.
- Accesibilidad en dispositivos: lectura y descripcion de escenas para usuarios con discapacidad visual, con interfaz en ingles, chino o coreano.
- Prototipado de pipelines multimodales en hardware Qualcomm: banco de pruebas para evaluar latencias reales de un VLM de 8B antes de portar a modelos mayores o contexto mas largo.
- Extraccion de informacion de imagenes de documentos o etiquetas con prompts acotados, dado que el contexto de 1024 tokens limita la longitud de entrada y salida.

## Benchmarks y rendimiento

Los benchmarks publicados en la model card se midieron en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y texto con ctx_len=1024):

| Componente | Hardware | Precision | Binario | Velocidad / latencia | RSS / temperatura |
|---|---|---|---|---|---|
| Tower de vision | QCS6490 DragonWing | W8A16 | 760,7 MB | 920,8 ms | 650 MB / 52,4 °C |
| Decodificador de texto | QCS6490 DragonWing | W4A16 + KV UINT8 | 4.293,6 MB (AR=1) | pp128 62,73 tokens/s; tg32 2,55 tokens/s | 609 MB / 52,4 °C |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: placa con Qualcomm Hexagon HTP v68 (referencia medida: QCS6490 DragonWing).
- Memoria: los binarios ocupan 760,7 MB (vision) y 4.293,6 MB (texto); el RSS medido es de 650 MB y 609 MB respectivamente.
- GPU recomendadas: no aplica; la ejecucion es en NPU via ONNX Runtime QNN, no en GPU.
- Cabe en GPU de consumo: no disponible; los binarios QNN estan dirigidos a Hexagon y no se documenta ejecucion en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: ONNX Runtime con el proveedor `onnxruntime-qnn` y el script `run_qwen3_vl_qc.py`. vLLM, llama.cpp, Ollama o TGI no estan soportados para estos binarios.
- Latencia y throughput medidos: vision 920,8 ms por imagen; decodificador 62,73 tokens/s en prefill de 128 tokens y 2,55 tokens/s en generacion de 32 tokens.
- Dependencias del quickstart: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `pillow`, `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-QC | 8B | 1024 tokens | QNN para Hexagon NPU | Apache-2.0 | Hugging Face, autor Xylolabs |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible en esta ficha | safetensors para GPU/CPU | Apache-2.0 | Hugging Face, Alibaba |
| Alternativas de 8B VLM en QNN | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otras variantes cuantizadas para NPU Qualcomm no esta disponible en la informacion proporcionada. Frente al modelo base, esta variante reduce el contexto a 1024 tokens y cambia el formato a binarios QNN, ganando despliegue en Hexagon a cambio de portabilidad.

## Limitaciones y advertencias

- Contexto muy limitado (1024 tokens): restringe prompts largos, conversaciones multiturno extensas y salidas verbosas.
- Resolucion de vision fija a 384x384: se pierde detalle en imagenes de alta resolucion o texto pequeno.
- Idiomas declarados solo en, zh y ko; el castellano no figura entre los idiomas soportados.
- Cuantizacion agresiva (W4A16 en texto, W8A16 en vision): puede degradar la precision respecto al modelo base, aunque no se publican comparativas de calidad.
- Riesgo de alucinacion propio de los VLM de 8B, agravado por la cuantizacion y el contexto reducido.
- Hardware muy especifico: los binarios QNN dependen de Hexagon HTP v68 y de la version de `onnxruntime-qnn`; no son portables a GPU ni CPU en la documentacion disponible.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated.
- Cambios recientes en los scripts (`run_qwen3_vl_qc.py`, `qnn_multipd.py`) del 2026-12-29: versiones antiguas podian bloquear la placa; conviene usar la version actual.
- Licencia Apache-2.0 heredada del modelo base; revisar el fichero NOTICE para atribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct/tree/0c351dd01ed87e9c1b53cbc748cba10e6187ff3b
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE y NOTICE (en el repositorio de Hugging Face)
