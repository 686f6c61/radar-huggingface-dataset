# Xylolabs/Qwen3.5-4B-QC

## Resumen

Qwen3.5-4B-QC es una version cuantizada del modelo Qwen3.5-4B de Qwen (Alibaba), empaquetada por Xylolabs como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse en las NPU Hexagon de los SoC Qualcomm. La cuantizacion usa GPTQ W4A16 con proteccion W8 por canal en las proyecciones sensibles, y el paquete incluye cuatro binarios de contexto con pesos compartidos (AR=8 y AR=1), una cabeza LM W8A16 en dos partes y estado recurrente en UINT16 con cache KV en UINT8, con una longitud de contexto de 1024 tokens.

El modelo base emplea una arquitectura hibrida de 32 capas que combina 24 capas del decodificador Gated DeltaNet (un modelo de estado recurrente sin atencion cuadratica) con 8 capas de atencion GQA con RoPE parcial. El paquete esta pensado para despliegue edge en hardware Qualcomm DragonWing, no para servidores GPU convencionales, y en el QCS6490 DragonWing alcanza 20,32 tok/s de prefill con prefill AR=8 y 4,15 tok/s de decodificacion, con una huella de 2,64 GB de binarios y 713 MB de RSS.

Es relevante ahora porque demuestra que un modelo de 4B con arquitectura hibrida puede ejecutarse en NPU consumer con cuantizacion agresiva manteniendo la precision: en la evaluacion propia del autor acierta 88 de 92 preguntas cortas, frente a 87 de 92 del Qwen3.5-4B en BF16. La licencia es Apache 2.0 y el repo fue creado el 20 de diciembre de 2026, con cero descargas al momento de esta ficha, lo que indica un proyecto muy reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 32 capas, 24 de Gated DeltaNet y 8 de GQA con RoPE parcial |
| Parametros totales | 4B (modelo base Qwen3.5-4B; recuento exacto de parametros del paquete no disponible) |
| Parametros activos | No disponible (el modelo base no se describe como MoE en esta ficha) |
| Longitud de contexto | 1024 tokens (ctx_len) |
| Tipos de cuantizacion | GPTQ W4A16 con proteccion W8 por canal; cabeza LM W8A16 |
| Idiomas soportados | Ingles, chino, coreano y multilingue (el modelo base declara 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El paquete cuantizado replica la arquitectura del Qwen3.5-4B: un decodificador causal de 32 capas donde 24 son Gated DeltaNet (una variante de SSM/linear attention con compuertas) y 8 usan GQA con RoPE parcial. Esta combinacion busca reducir el coste de atencion en secuencias largas manteniendo la calidad de un transformer clasico. La cuantizacion GPTQ aplica W4A16 con proteccion W8 por canal en las proyecciones mas sensibles, y el estado recurrente se almacena en UINT16 mientras que la cache KV se guarda en UINT8. El despliegue usa cuatro binarios de contexto con pesos compartidos (AR=8 y AR=1) y una cabeza LM W8A16 en dos partes, distribuidos en cinco dominios de proteccion FastRPC.

No se dispone de datos propios del proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO), mas alla de que la model card de Qwen indica preentrenamiento y postentrenamiento con aprendizaje por refuerzo escalado a entornos multimillonarios de agentes, y un enfoque de fusion temprana para vision-lenguaje. El autor de la cuantizacion no documenta el dataset de calibracion salvo que 4 de 96 preguntas de evaluacion fueron excluidas porque sus contenidos aparecian en los prompts de calibracion.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino, coreano y multilingue.
- Razonamiento y conocimiento general: el modelo base declara mejoras en razonamiento, codigo y agentes respecto a Qwen3.
- Capa oculta de vista recurrente (Gated DeltaNet) que reduce el coste de atencion en secuencias largas, aunque el contexto efectivo de este paquete es de 1024 tokens.
- Soporte multilingue amplio en el modelo base (201 idiomas y dialectos declarados), aunque la evaluacion publicada del paquete solo cubre ingles y coreano.
- Capacidades de vision no disponibles en este paquete: los binarios QNN son de generacion de texto; no se documenta codificador de vision.
- No se documenta soporte de tool calling ni function calling en este paquete cuantizado.
- No se documenta modo de razonamiento explicito ni etiquetas think en el paquete.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN y FastRPC.

## Casos de uso

- Asistentes de voz o texto en dispositivos edge: el modelo cabe en la NPU Hexagon de un QCS6490 con 713 MB de RSS y 2,64 GB de binarios, lo que permite asistencia offline en tabletas, paneles industriales o dispositivos IoT sin depender de la nube.
- Chat multilingue en ingles, chino y coreano en hardware embebido: idiomas declarados del modelo base y evaluados parcialmente en ingles y coreano; adecuado para interfaces de usuario en dispositivos con audiencia asiatica.
- Generacion de respuestas cortas en contexto de 1024 tokens: respuestas breves de preguntas frecuentes, resumenes de una linea o completado de plantillas en pantallas interactivas.
- Prototipado de inferencia en NPU para investigadores de edge AI: el repo incluye script de arranque (`run_qwen3_5_qcs6490.py`) con benchmark, util para medir latencia y throughput en un SoC objetivo antes de portar a produccion.
- Validacion de cuantizacion GPTQ W4A16 en modelos hibridos SSM/atencion: util para quienes investigan como afecta la cuantizacion a capas DeltaNet frente a capas GQA, con evaluacion de 92 preguntas y comparacion con BF16.
- Benchmarks de NPU Hexagon: el autor proporciona resultados `pp128` y `tg32` y mantiene un repositorio `npu-benchmarks` que permite reproducir y comparar frente a otros paquetes.
- Despliegue en entornos industriales o automocion con Qualcomm DragonWing: uso de FastRPC y dominios de proteccion para aislar la ejecucion del modelo en hardware certificado.
- Integracion en agentes locales simples de un solo paso: aunque no se documenta tool calling, el contexto de 1024 tokens y la licencia Apache 2.0 permiten reempaquetados en aplicaciones propias.

## Benchmarks y rendimiento

Rendimiento publicado por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo burst, un nucleo Cortex-A78 con `taskset -c 4`, `pp128`/`tg32`, `ctx_len=1024`, 5-PD):

| Hardware | Precision | Binarios (shards+cabeza) | Prefill (`pp128`, AR=1) | Decode (`tg32`) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + W8 head | 2.641,4 MB | 5,03 / 20,32 tok/s | 4,15 tok/s | 713 MB / 58,3 °C |

Nota: el prefill con `--use-ar-prefill` (8 tokens a la vez) sube de 5,03 a 20,32 tok/s.

Evaluacion de precision: 92 preguntas cortas en ingles y coreano (sumas, conocimiento general, copiar una linea), decodificacion greedy, exclusion de 4 de 96 por solapamiento con calibracion:

| Modelo | Correctas | Texto identico al original |
|---|---|---|
| Qwen/Qwen3.5-4B, BF16 | 87 de 92 | No disponible |
| Este paquete, QCS6490 DragonWing | 88 de 92 | 75 |
| Este paquete con `--use-ar-prefill` | 88 de 92 | 76 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing) con soporte FastRPC 1.0.7 y `fastrpc-dev`; no esta pensado para GPU NVIDIA ni consumer PC.
- VRAM: no aplica; el paquete ocupa 2,64 GB en binarios QNN y 713 MB de RSS en ejecucion.
- CPU acompanante: probado con un unico nucleo Cortex-A78 (`taskset -c 4`).
- No cabe en GPU consumer estándar en su formato actual: los binarios QNN son especificos de Hexagon y no se documenta conversion a GGUF ni a formato transformers.
- Opciones de despliegue: ONNX Runtime QNN con el script `run_qwen3_5_qcs6490.py` y el modulo `qnn_multipd.py`; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: decode 4,15 tok/s; prefill 5,03 tok/s con AR=1 y 20,32 tok/s con `--use-ar-prefill`; temperatura 58,3 °C.
- Requisitos de software: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Precision evaluada |
|---|---|---|---|---|---|
| Qwen3.5-4B-QC (este) | 4B | 1024 | QNN (Hexagon) | Apache 2.0 | 88/92 en evaluacion corta EN/KR |
| Qwen/Qwen3.5-4B (BF16) | 4B | No disponible | Transformers | Apache 2.0 | 87/92 en la misma evaluacion |
| Otros paquetes cuantizados de 4B para NPU | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables de la misma categoria (paquetes QNN de 4B para NPU Hexagon) en la informacion proporcionada. La comparacion mas directa es contra el modelo base en BF16, donde el paquete cuantizado iguala o supera ligeramente el numero de respuestas correctas (88 frente a 87 de 92), aunque con menor coincidencia textual exacta (75-76 de 92).

## Limitaciones y advertencias

- Contexto muy limitado: 1024 tokens, insuficiente para tareas que requieran documentos largos, conversaciones extensas o razonamiento multi-paso con mucho historial.
- Hardware especifico: los binarios QNN solo funcionan en NPU Qualcomm Hexagon (probado en QCS6490); no son portables a GPU o CPU de proposito general sin reconversion.
- Precision medida solo en 92 preguntas cortas en ingles y coreano; no hay evaluacion en MMLU, HumanEval ni otros benchmarks estandar, por lo que la calidad en tareas complejas es desconocida.
- Calibracion con solapamiento: 4 de 96 preguntas de evaluacion fueron excluidas porque aparecian en los prompts de calibracion, lo que introduce un sesgo en la medicion de precision.
- No se documenta soporte de tool calling, agentes multi-paso ni modo de razonamiento; el paquete esta orientado a generacion de texto basica.
- Riesgo de alucinacion inherente a modelos de 4B cuantizados a 4 bits, agravado por la cuantizacion W4A16 y la cabeza W8A16.
- Idiomas: aunque el modelo base declara 201 idiomas, la evaluacion del paquete solo cubre ingles y coreano, y el contexto de 1024 tokens limita el multilingue en produccion.
- Licencia Apache 2.0 permite uso comercial, pero la model card advierte de que es un proyecto comunitario independiente no afiliado a Qualcomm, y que Qualcomm, Dragonwing y Hexagon son marcas registradas.
- Archivos reemplazados el 2026-12-29: los scripts `run_qwen3_5_qcs6490.py` y `qnn_multipd.py` se sustituyeron; los pesos descargados antes del 2026-12-28 deben volver a descargarse segun el changelog.
- Repo con 0 descargas y 0 likes en la fecha de esta ficha: madurez y mantenimiento no verificados.
- Requiere `fastrpc` 1.0.7 y `fastrpc-dev` en la placa, lo que anade dependencia de sistema operativo y versiones concretas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-4b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
