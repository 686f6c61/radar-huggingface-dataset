# Xylolabs/Qwen3-VL-8B-Instruct-QC

## Resumen

Qwen3-VL-8B-Instruct-QC es una cuantizacion de Qwen/Qwen3-VL-8B-Instruct preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el ejecutor QNN. Se distribuye en forma de context binaries de QNN, con el codificador visual cuantizado a W8A16 (entrada de 384x384) y el decodificador de texto a W4A16 con KV en UINT8, lo que permite ejecutar un modelo vision-lenguaje de 8.000 millones de parametros en hardware de borde como la placa QCS6490 DragonWing.

El modelo resuelve el problema de llevar inferencia multimodal a dispositivos con memoria y potencia limitadas: el binario del decodificador ocupa 4.293,6 MB (AR=1) y el del torre de vision 760,7 MB, con un consumo de RSS de en torno a 661 MB y 47,7 grados durante la generacion de texto. La ventana de contexto esta fijada en 1024 tokens, y los idiomas declarados son ingles, chino y coreano.

Es relevante para desarrolladores que quieren prototipar asistentes multimodales en dispositivos con NPU Hexagon sin depender de la nube, usando la libreria onnxruntime y el runtime onnxruntime-qnn. La licencia Apache-2.0 heredada del modelo base facilita el uso comercial. El repositorio tiene 10,0 GB y, en la fecha de consulta, registra 113 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje: torre de vision + decodificador de texto (modelo base Qwen3-VL-8B-Instruct) |
| Parametros totales | 8B (segun el modelo base Qwen3-VL-8B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios) |
| Tipos de cuantizacion | W8A16 en el torre de vision; W4A16 en el decodificador de texto con KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | context binaries de QNN para ONNX Runtime (onnxruntime-qnn); tamano de repo 10,0 GB |
| Resolucion de vision | 384x384 (fijada en los binarios) |
| Biblioteca | onnxruntime / onnxruntime-qnn |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La ficha no documenta un entrenamiento propio: se trata de una cuantizacion del modelo Qwen/Qwen3-VL-8B-Instruct (revision `0c351dd01ed8`). El pipeline es image-text-to-text y consta de dos componentes separados en binarios independientes: un vision encoder a W8A16 con entrada de 384x384 y un decoder de texto a W4A16 que opera con KV cache en UINT8 y una ventana de contexto de 1024 tokens. La inferencia se ejecuta en modo `burst` sobre Hexagon HTP v68.

El detalle de datos de entrenamiento, composicion del dataset, uso de RLHF/DPO y tecnicas como decodificacion especulativa no esta disponible en la informacion proporcionada; debe consultarse la model card del modelo base. La cuantizacion se orienta a QNN de Qualcomm y se distribuye via onnxruntime-qnn, con un runner en Python (`run_qwen3_vl_qc.py`) y un soporte de multiproceso (`qnn_multipd.py`).

## Capacidades

- Comprension de imagen y generacion de texto a partir de ella (pipeline image-text-to-text), con entrada de 384x384.
- Generacion de texto autoregresiva en ventana de 1024 tokens.
- Multilingue en ingles, chino y coreano.
- Ejecucion local en NPU Hexagon de Qualcomm en lugar de CPU/GPU.
- Integracion con ONNX Runtime mediante la libreria onnxruntime-qnn.
- Soporte de tool calling, agentes, modo thinking o razonamiento multi-paso: no disponible en la informacion proporcionada para esta ficha.

## Casos de uso

- Asistente de descripcion de imagenes en dispositivo de borde: el modelo acepta una imagen de 384x384 y devuelve una descripcion en texto, util en terminales industriales o de campo con QCS6490 que no pueden enviar imagenes a la nube.
- Clasificacion y etiquetado visual en produccion: para catalogacion de fotos o inspeccion visual en linea, el vision tower de 760,7 MB y 920,8 ms de latencia permite procesar imagenes a un ritmo cercano a una por segundo.
- Reconocimiento de documentos escaneados en aplicaciones de campo: el pipeline image-text permite transcribir o resumir documentos en ingles, chino o coreano.
- Asistente multimodal embebido en aplicaciones de usuario final: con 1024 tokens de contexto sirve para consultas de una imagen y respuestas breves, como accesibilidad o asistencia en tienda.
- Prototipado offline de agentes visuales: para investigadores que quieren medir calidad de Qwen3-VL en hardware Qualcomm sin acceso a GPU, usando el runner Python incluido.
- Validacion de pipelines QNN en CI: los binarios permiten probar versiones de onnxruntime-qnn y del runtime de Hexagon en una placa con `fastrpc` 1.0.7, comprobando que los pesos cargan y ejecutan correctamente.
- Educacion y demo local: descarga con `hf download`, instalacion de dependencias y ejecucion sobre una imagen de muestra en minutos, sin servidor.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y ctx_len=1024):

| Componente | Hardware | Precision | Binario | Velocidad / latencia | RSS / temperatura |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 760,7 MB | 920,8 ms (por imagen) | 650 MB / 52,4 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 4.293,6 MB (AR=1) | pp128 71,11 tokens/s; tg32 2,88 tokens/s | 661 MB / 47,7 °C |

No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada; los datos disponibles son solo de rendimiento y consumo en la NPU indicada.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm, probada en placa QCS6490 DragonWing (HTP v68).
- Espacio de almacenamiento: repositorio de 10,0 GB; el decodificador AR=1 ocupa 4.293,6 MB y el vision tower 760,7 MB.
- Memoria: el modelo esta orientado a ejecucion en la NPU con RSS de 650-661 MB medidos; no se especifica VRAM de GPU, ya que no es el destino de esta cuantizacion.
- GPU consumer (RTX 4090 u otras): no disponible para estos binarios QNN; hacen falta pesos ONNX/GGUF estandar, no los context binaries de QNN.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn en la placa, runner `run_qwen3_vl_qc.py` y `qnn_multipd.py`; en la placa con `fastrpc` 1.0.7 hay que instalar tambien `fastrpc-dev`.
- Latencia y throughput: 920,8 ms para el vision tower por imagen; 71,11 tokens/s de prefill (pp128) y 2,88 tokens/s de generacion (tg32) en el QCS6490.
- Temp. medida: 52,4 °C en vision y 47,7 °C en decodificador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-QC | 8B | 1024 tokens | QNN context binaries / onnxruntime-qnn | Apache-2.0 | HF, 113 descargas (2027-01-01) |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible en esta ficha | safetensors / transformers (modelo base) | Apache-2.0 | HF |
| Otros modelos Qwen3-VL cuantizados para Hexagon | no disponible | no disponible | QNN | no disponible | no disponible |

La comparativa detallada con modelos de distinto tamano o tarea no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Resolucion de vision fija en 384x384: las imagenes se procesan a esa resolucion, lo que limita la lectura de texto pequeno o detalles finos.
- Contexto de solo 1024 tokens: no apto para conversaciones largas ni documentos extensos; requiere troceado y resumen.
- Idiomas declarados en, zh y ko; no se declara soporte de castellano, por lo que la calidad en espanol no esta garantizada.
- Cuantizacion agresiva (W4A16 en texto, W8A16 en vision): puede degradar precision respecto al modelo base Qwen3-VL-8B-Instruct.
- Generacion lenta en el QCS6490: 2,88 tokens/s en tg32, lo que limita respuestas largas en tiempo real.
- Los binarios dependen de la version de onnxruntime-qnn y de `fastrpc`; el changelog del 2026-12-29 indica que los runners `run_qwen3_vl_qc.py` y `qnn_multipd.py` se reemplazaron y ahora terminan con error si la NPU rechaza un fichero de pesos. Los pesos no cambiaron.
- Proyecto comunitario independiente de Qualcomm; marcas de Qualcomm se usan solo con fines descriptivos.
- Riesgo de alucinacion inherente al modelo base: no hay datos de evaluacion de fidelidad en esta ficha.
- Licencia Apache-2.0 heredada del modelo base; revisar NOTICE y la licencia original antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct (revision `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`)
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de utilidades tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero BENCHMARKS.md dentro del repositorio (desglose de precision y detalles)
- Fichero NOTICE dentro del repositorio
