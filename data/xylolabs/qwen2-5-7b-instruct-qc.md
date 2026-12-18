# Xylolabs/Qwen2.5-7B-Instruct-QC

## Resumen
Xylolabs/Qwen2.5-7B-Instruct-QC es una distribucion cuantizada de Qwen/Qwen2.5-7B-Instruct preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante binarios de contexto QNN y ONNX Runtime (onnxruntime-qnn). El modelo base es un decoder GQA de 28 capas y 7.600 millones de parametros orientado a instrucciones, multilingue (ingles, chino y coreano) y publicado bajo licencia Apache-2.0.

La relevancia de esta variante radica en el despliegue en el borde: compila el modelo en formato W4A16 con KV cache en UINT8 y una ventana de contexto fija de 1024 tokens, lo que permite inferencia local en hardware Snapdragon con NPU Hexagon sin GPU dedicada. El repositorio ocupa 8,6 GB y se distribuye como binarios QNN, no como pesos safetensors estandar, por lo que su uso esta restringido al runtime de Qualcomm.

No es un modelo nuevo ni un fine-tuning: es una conversion de formato y cuantizacion del checkpoint oficial de Qwen2.5-7B-Instruct, pensada para integradores que necesitan ejecutar un LLM de 7B en dispositivos moviles o embebidos con aceleracion NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA, 28 capas (heredada de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.600 millones (modelo base); cuantizado W4A16 en binarios QNN |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) y KV cache UINT8 |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU, cargados via onnxruntime-qnn; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder denso con 28 capas, atencion por cabezas agrupadas (GQA) y atencion con sesgo QKV, entrenado por Alibaba Qwen con un corpus multilingue que cubre principalmente ingles y chino, con soporte adicional de coreano. El modelo base incorpora entrenamiento supervisado de instrucciones y optimizacion por preferencias humanas (RLHF/DPO), segun la documentacion oficial de Qwen2.5.

La contribucion de Xylolabs es la cadena de cuantizacion y empaquetado: convierte los pesos a W4A16, fija la KV cache en UINT8 y genera binarios de contexto QNN optimizados para Hexagon HTP v68 con una ventana de 1024 tokens. El repositorio incluye un script `run_qnn_llm.py` que orquesta la carga con onnxruntime-qnn. No se documenta en la model card ningun reentrenamiento adicional, destilacion ni cambio en la receta de alineacion respecto al modelo base.

## Capacidades
- Generacion de texto en ingles, chino y coreano con seguimiento de instrucciones.
- Razonamiento de un solo turno y conversaciones multi-turno dentro de la ventana de 1024 tokens.
- Generacion de codigo y asistencia tecnica (heredada de Qwen2.5-7B-Instruct).
- Matematicas basicas y resolución de problemas aritmeticos de complejidad moderada.
- Soporte de tool calling y function calling segun las capacidades del modelo base, aunque su uso en produccion depende de la integracion en el runtime QNN.
- Ejecucion en NPU Hexagon con aceleracion por hardware, sin requerir GPU.
- No incluye vision, audio ni modo de razonamiento extendido (etiquetas think) en esta variante.

## Casos de uso
- Asistentes embebidos en dispositivos Snapdragon: el modelo se ejecuta en la NPU Hexagon con 4,00 GB de binario y 424 MB de RSS, lo que permite integrar un asistente conversacional local en moviles, tablets o dispositivos IoT sin conexion a la nube.
- Procesamiento de lenguaje natural en el borde para aplicaciones industriales: clasificacion de incidencias, resumen de partes de trabajo o generacion de respuestas a operarios en entornos con conectividad limitada, aprovechando la ventana de 1024 tokens.
- Automatizacion de atencion al cliente en dispositivos locales: conversaciones multi-turno con contexto de hasta 1024 tokens para consultas frecuentes, con la ventaja de no enviar datos sensibles a servidores externos.
- Generacion de codigo asistida en entornos de desarrollo embebido: autocompletado y explicacion de fragmentos de codigo en ingles o chino dentro de herramientas locales, con latencia controlada por la NPU.
- Traduccion y asistencia multilingue en tiempo real: soporte de ingles, chino y coreano para interfaces de usuario, mensajeria o documentos en dispositivos sin GPU.
- Prototipado de agentes locales con tool calling: integracion en pipelines de automatizacion donde el modelo invoca funciones del sistema (calendario, archivos, APIs locales) dentro de un runtime QNN.
- Evaluacion de despliegues en hardware Qualcomm: uso como referencia para medir throughput y latencia en QCS6490 u otras plataformas Hexagon antes de pasar a produccion.

## Benchmarks y rendimiento

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing (Hexagon HTP v68, burst) | W4A16 + UINT8 KV | 4,00 GB / 3,48 GB | 72,85 | 2,79 | 424 MB / 52,0 °C |

Datos medidos con `ctx_len=1024`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el rendimiento del modelo base Qwen2.5-7B-Instruct puede consultarse en la documentacion oficial de Qwen.

## Requisitos de hardware
- VRAM/RAM: los binarios QNN ocupan 4,00 GB (AR=1) o 3,48 GB (AR=64); el proceso consume 424 MB de RSS en QCS6490.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Hexagon (HTP v68) y no se distribuyen pesos para GPU.
- Compatibilidad consumer: no cabe en GPU consumer en este formato; requiere un SoC Qualcomm con Hexagon compatible.
- Opciones de despliegue: onnxruntime-qnn con el script `run_qnn_llm.py` incluido en el repositorio; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 72,85 tokens/s en prefill (pp128) y 2,79 tokens/s en generacion (tg32) sobre QCS6490 DragonWing en modo burst; temperatura de 52,0 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-QC | 7,6B (W4A16) | 1024 | Binarios QNN para Hexagon | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 (segun documentacion de Qwen) | safetensors | Apache-2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-7B-Instruct en GGUF (comunidad) | 7,6B | 32.768 | GGUF (Q4_K_M, Q5_K_M, etc.) | Apache-2.0 | Hugging Face, llama.cpp |
| Qwen2.5-7B-Instruct en ONNX (comunidad) | 7,6B | 32.768 | ONNX | Apache-2.0 | Hugging Face, onnxruntime |

La variante QC sacrifica contexto (1024 frente a 32.768) y portabilidad a cambio de ejecucion en NPU Hexagon con un binario de 4 GB. Frente a las versiones GGUF u ONNX, no es intercambiable: solo funciona en hardware Qualcomm con el runtime QNN.

## Limitaciones y advertencias
- Ventana de contexto reducida a 1024 tokens, muy inferior a los 32.768 del modelo base; no apta para tareas que requieran contexto largo.
- Formato propietario de facto: los binarios QNN solo se ejecutan con onnxruntime-qnn en NPU Hexagon compatible (HTP v68); no hay soporte para GPU, CPU generica ni otros aceleradores.
- Riesgo de alucinacion inherente a un modelo de 7B, agravado por la cuantizacion W4A16 y la KV cache en UINT8, que pueden degradar la precision en tareas de razonamiento.
- Cobertura linguistica limitada a ingles, chino y coreano; el espanol no esta declarado como idioma soportado.
- Licencia Apache-2.0 heredada del modelo base; se debe conservar el aviso NOTICE y las atribuciones correspondientes.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni soporte documentado mas alla de la model card.
- El throughput de generacion (2,79 tokens/s) es bajo para aplicaciones interactivas en tiempo real; debe tenerse en cuenta en el diseno de la experiencia de usuario.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de assets y herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- ONNX Runtime QNN: https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html
