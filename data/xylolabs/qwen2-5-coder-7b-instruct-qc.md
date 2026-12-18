# Xylolabs/Qwen2.5-Coder-7B-Instruct-QC

## Resumen

Qwen2.5-Coder-7B-Instruct-QC es una distribucion cuantizada del modelo Qwen2.5-Coder-7B-Instruct de Alibaba Qwen, empaquetada por Xylolabs como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. No es un modelo nuevo: es una conversion del checkpoint base a un formato ONNX Runtime con el proveedor de ejecucion QNN, pensada para inferencia en hardware Qualcomm (por ejemplo, la plataforma DragonWing QCS6490 con Hexagon HTP v68).

El modelo base es un decoder transformer de 28 capas con atencion GQA (Grouped Query Attention), 7B parametros y especializado en generacion de codigo e instrucciones. La conversion aplica cuantizacion de pesos W4A16 (pesos de 4 bits, activaciones de 16 bits) y KV cache en UINT8, con una longitud de contexto configurada de 1024 tokens.

Su relevancia radica en que permite ejecutar un modelo de codigo de 7B en NPUs de bajo consumo (edge, dispositivos embebidos, PCs ARM con Snapdragon) sin GPU dedicada, con un footprint de 3.4-3.9 GB y un consumo de memoria RSS de 418 MB en el benchmark publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 28 capas con GQA (base Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (configurada en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | Ingles, chino, coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP), libreria onnxruntime |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-Coder-7B-Instruct: un transformer decoder de 28 capas con atencion GQA, entrenado por Alibaba Qwen sobre un corpus orientado a codigo y datos generales, con ajuste por instrucciones. La model card de esta conversion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui.

La innovacion de esta publicacion no esta en el entrenamiento sino en el empaquetado: Xylolabs convierte el modelo a binarios de contexto QNN para la NPU Hexagon (HTP v68), aplicando cuantizacion W4A16 y KV cache UINT8. El resultado son dos variantes de binario segun el factor de autoregresion (`AR=1` con 3.93 GB y `AR=64` con 3.41 GB). El repositorio ocupa 8.4 GB e incluye el script `run_qnn_llm.py` para ejecutar la inferencia.

## Capacidades

- Generacion de texto y codigo en ingles, chino y coreano.
- Razonamiento y resolucion de problemas de programacion (el modelo base esta especializado en codigo).
- Generacion de funciones, scripts y explicaciones tecnicas a partir de instrucciones en lenguaje natural.
- Modo instructivo (chat) heredado del modelo base.
- Ejecucion en NPU Hexagon mediante ONNX Runtime con el proveedor QNN.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible para esta conversion.

## Casos de uso

- Asistencia de codigo en dispositivos edge: ejecutar un modelo de 7B en un portatil ARM con Snapdragon o en una placa QCS6490 para autocompletar y explicar codigo sin conexion a la nube, gracias al footprint de 3.4-3.9 GB y al consumo de 418 MB de RSS.
- Autocompletado en IDE para entornos aislados: integrar el binario QNN en un flujo local de generacion de codigo donde no se permite enviar codigo a servicios externos.
- Prototipado en hardware Qualcomm: validar pipelines de inferencia LLM sobre Hexagon HTP v68 antes de portar a produccion, usando el script `run_qnn_llm.py` como referencia.
- Generacion de codigo en dispositivos embebidos con restricciones termicas: el benchmark reporta 52.0 C en QCS6490, adecuado para entornos con presupuesto termico limitado.
- Educacion y demos offline: desplegar un asistente de programacion en aulas o talleres sin infraestructura de GPU, con prompts cortos (contexto de 1024 tokens).
- Evaluacion de cuantizacion W4A16: usar esta publicacion como referencia para medir el impacto de la cuantizacion de 4 bits en calidad de generacion de codigo frente al modelo base en FP16.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 3.93 GB / 3.41 GB | 73.21 | 2.92 | 418 MB / 52.0 C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos son de rendimiento y latencia en el hardware citado.

## Requisitos de hardware

- VRAM/RAM: los binarios ocupan 3.93 GB (AR=1) o 3.41 GB (AR=64); el RSS medido en ejecucion es de 418 MB.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing en el benchmark). No esta pensado para GPU NVIDIA ni para CPU generica.
- No cabe en GPU consumer en el sentido habitual: el formato QNN no es ejecutable en CUDA; requiere el proveedor QNN de ONNX Runtime.
- Despliegue: ONNX Runtime con `onnxruntime-qnn`, mas `numpy`, `tokenizers` y `huggingface-hub`. El repositorio incluye `run_qnn_llm.py` como script de inferencia.
- Throughput medido: 73.21 tokens/s en prefill (`pp128`) y 2.92 tokens/s en generacion (`tg32`) sobre QCS6490.
- Contexto limitado a 1024 tokens en la configuracion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-QC (este) | 7B | 1024 (config. QNN) | Binarios QNN para Hexagon NPU | Apache-2.0 | Hugging Face (Xylolabs) |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | 32768 (segun modelo base) | Safetensors, FP16/BF16 | Apache-2.0 | Hugging Face (Qwen) |
| Qwen2.5-Coder-7B-Instruct en GGUF (cuantizaciones comunitarias) | 7B | Hasta el del base | GGUF para llama.cpp, CPU/GPU consumer | Apache-2.0 | Hugging Face (varias) |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye otros modelos comparables en formato QNN. El dato de contexto de 32768 para el modelo base no aparece en la informacion proporcionada para esta conversion y debe verificarse en la model card de Qwen.

## Limitaciones y advertencias

- Contexto muy reducido: 1024 tokens, insuficiente para tareas que requieran ventanas largas (analisis de repositorios, conversaciones extensas).
- Solo tres idiomas declarados (en, zh, ko); el espanol no figura entre los soportados.
- La cuantizacion W4A16 puede degradar la calidad de generacion de codigo frente al modelo base en FP16; no hay benchmarks de calidad publicados para cuantificar la perdida.
- Dependencia de hardware Qualcomm Hexagon HTP v68: no es portable a GPU NVIDIA ni a CPU sin reconversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto comunitario sin validacion externa amplia.
- Proyecto independiente no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache-2.0 heredada del modelo base, permisiva para uso comercial, pero sujeta a las condiciones de la licencia original y al archivo NOTICE.
- No se documentan capacidades de tool calling, agentes ni modo thinking en esta conversion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio de assets referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE y NOTICE dentro del repositorio de Hugging Face
