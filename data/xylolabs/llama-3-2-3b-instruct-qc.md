# Xylolabs/Llama-3.2-3B-Instruct-QC

## Resumen

Llama-3.2-3B-Instruct-QC es una version cuantizada del modelo meta-llama/Llama-3.2-3B-Instruct de Meta, publicada por Xylolabs como binarios de contexto QNN para la NPU Hexagon de Qualcomm. No es un modelo nuevo: es un artefacto de despliegue que empaqueta el modelo base en formato ONNX Runtime con el backend onnxruntime-qnn, con pesos cuantizados a W4A16 y cache KV en UINT8, pensado para ejecutarse en hardware Qualcomm (HTP v68, plataforma QCS6490 DragonWing).

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 3.000 millones de parametros en una NPU de bajo consumo con un binario de 1,83 GB (AR=1) o 1,44 GB (AR=64), con un pico de memoria residente de 263 MB y una temperatura de 52,0 C en las pruebas del autor. El contexto esta limitado a 1024 tokens, muy por debajo del contexto nativo del modelo original, lo que restringe su uso a tareas de generacion corta.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Qualcomm, y hereda la licencia Llama 3.2 Community License del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 28 capas con GQA (arquitectura del modelo base Llama 3.2 3B) |
| Parametros totales | 3B (modelo base); no disponible el recuento exacto del artefacto cuantizado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cache KV en UINT8 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | ONNX / binarios de contexto QNN (onnxruntime-qnn); tamano del repo 4,1 GB |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion del checkpoint `meta-llama/Llama-3.2-3B-Instruct` (revision `0cb88a4f764b`), un decoder de 28 capas con atencion por grupos de consultas (GQA). Xylolabs no ha entrenado el modelo: ha convertido y cuantizado los pesos para ejecutarlos sobre el Hexagon Tensor Processor (HTP v68) mediante binarios de contexto QNN y el backend `onnxruntime-qnn`.

La cuantizacion emplea pesos de 4 bits con activaciones de 16 bits (W4A16) y cache KV en UINT8, lo que reduce el peso del binario a 1,83 GB en modo autoregresivo simple (AR=1) y a 1,44 GB en modo AR=64. El contexto se fija en 1024 tokens. No se dispone de informacion sobre el proceso de calibracion, el dataset usado para la cuantizacion ni sobre tecnicas adicionales de optimizacion (decodificacion especulativa, atencion lineal, etc.). Los datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO) no se detallan en la informacion disponible de esta ficha.

## Capacidades

- Generacion de texto en modo instruct, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento y respuesta a instrucciones de complejidad media, limitado por el contexto de 1024 tokens.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Capacidad multilingue en ocho idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime y el execution provider QNN.
- No se documenta soporte de tool calling, function calling, agentes, vision ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes locales en dispositivos embebidos: el modelo cabe en 1,44-1,83 GB y consume 263 MB de RSS, por lo que puede ejecutarse en placas con NPU Qualcomm (QCS6490 y similares) para responder consultas cortas sin conexion a la nube.
- Clasificacion y etiquetado de texto en el borde: con contexto de 1024 tokens es adecuado para resumir, categorizar o extraer campos de documentos breves en un dispositivo IoT o industrial.
- Generacion de respuestas en interfaces de voz o chatbots de dispositivo: la latencia de 5,73 tokens/s en `tg32` permite respuestas de pocas decenas de tokens en tiempo aceptable para interacciones conversacionales simples.
- Traduccion y asistencia multilingue en local: los ocho idiomas soportados permiten tareas de traduccion o reescritura de frases cortas en entornos sin conectividad.
- Prototipado de pipelines ONNX/QNN: sirve como referencia para desarrolladores que quieran integrar LLMs en el stack de Qualcomm AI Engine Direct y validar el flujo `onnxruntime-qnn`.
- Preprocesado de prompts en sistemas de mayor tamano: el modelo puede generar instrucciones, resumenes o reformulaciones de entrada antes de enviar la peticion a un modelo mayor en la nube.
- Educacion e investigacion en eficiencia: util como caso de estudio de cuantizacion W4A16 con cache KV UINT8 sobre aceleradores heterogeneos.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,83 GB / 1,44 GB | 139,48 | 5,73 | 263 MB / 52,0 C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores son de rendimiento de inferencia, no de precision de la tarea.

## Requisitos de hardware

- VRAM/almacenamiento: binario de 1,83 GB (AR=1) o 1,44 GB (AR=64); el repositorio completo ocupa 4,1 GB.
- Memoria residente: 263 MB de RSS en las pruebas del autor sobre QCS6490 DragonWing.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing). No se documenta soporte para GPU NVIDIA, AMD ni Apple Silicon.
- No cabe en GPU consumer convencional mediante este artefacto: el formato es especifico de QNN y no es un GGUF ni un safetensors estandar.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn` (paquetes `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers`, `huggingface-hub`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 139,48 tokens/s en prefill (`pp128`) y 5,73 tokens/s en generacion (`tg32`) en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-QC (este) | 3B | 1024 | ONNX/QNN para NPU Hexagon | llama3.2 | Hugging Face (Xylolabs) |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K (nativo) | safetensors, GPU/CPU | llama3.2 | Hugging Face (Meta) |
| Llama-3.2-1B-Instruct | 1B | 128K (nativo) | safetensors, GPU/CPU | llama3.2 | Hugging Face (Meta) |

La comparativa se limita al mismo linaje: no se dispone de datos de rendimiento de calidad de este artefacto frente a otras cuantizaciones (GGUF Q4, AWQ, GPTQ) ni frente a modelos de otros fabricantes orientados a NPU.

## Limitaciones y advertencias

- Contexto reducido a 1024 tokens, muy inferior al nativo del modelo base; no apto para documentos largos ni conversaciones multi-turno extensas.
- Cuantizacion W4A16: puede degradar la precision respecto al modelo en FP16/BF16; no se publican evaluaciones de calidad que lo cuantifiquen.
- Dependencia total del hardware Qualcomm Hexagon HTP v68; el artefacto no es portable a GPU o CPU genericas.
- Licencia Llama 3.2 Community License: incluye restricciones de uso comercial y obligaciones de atribucion; revisar el texto completo antes de desplegar en produccion.
- Proyecto comunitario independiente: no cuenta con soporte de Qualcomm ni de Meta, y el mantenimiento depende de Xylolabs.
- Riesgo de alucinacion inherente a un modelo de 3B, agravado por la cuantizacion.
- No se documentan mitigaciones de sesgos ni evaluaciones de seguridad del artefacto cuantizado.
- El pipeline de ejecucion requiere scripts incluidos en el repositorio (`run_qnn_llm.py`); no hay integracion estandar con servidores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-QC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md dentro del repositorio del modelo
- Aviso de licencia (referenciado en la model card): NOTICE dentro del repositorio del modelo
