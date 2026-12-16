# Xylolabs/Qwen2.5-Math-1.5B-Instruct-QC

## Resumen

Qwen2.5-Math-1.5B-Instruct-QC es una version cuantizada y empaquetada para el NPU Hexagon de Qualcomm del modelo Qwen/Qwen2.5-Math-1.5B-Instruct, publicada por Xylolabs. No es un modelo nuevo: se trata de un decodificador Qwen2.5-Math de 28 capas con atencion GQA, cuantizado en W8A16 con KV cache en UINT8 y una longitud de contexto configurada de 1024 tokens, distribuido como binarios de contexto QNN para ejecutarse sobre el Hexagon Neural Processing Unit via onnxruntime-qnn.

El modelo resuelve un problema muy concreto: llevar un modelo matematico de 1.5B parametros a hardware movil y de borde con NPU Qualcomm, donde no es viable ejecutar el modelo original en FP16. El repositorio ocupa 3.4 GB e incluye un script de inferencia (`run_qnn_llm.py`) que permite lanzar generacion de texto directamente sobre el dispositivo.

Su relevancia ahora es practica: permite desplegar razonamiento matematico y generacion de codigo en SoCs como el QCS6490 DragonWing sin GPU dedicada, con throughput medido de 250.46 tokens/s en prefill (pp128) y 9.98 tokens/s en generacion (tg32) en modo burst. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2.5-Math con GQA, 28 capas |
| Parametros totales | 1.5B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en el binario QNN) |
| Tipos de cuantizacion | W8A16 (pesos INT8, activaciones FP16), KV cache UINT8 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN (ONNX/QNN) para Hexagon NPU |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen2.5-Math-1.5B-Instruct: un transformer decoder de 28 capas con Grouped Query Attention (GQA), disenado especificamente para razonamiento matematico y problemas de tipo competicion. El modelo original fue entrenado por el equipo Qwen con datos matematicos y ajustado con instrucciones (Instruct), incluyendo tecnicas de razonamiento de tipo chain-of-thought. No se dispone de detalles sobre el numero exacto de tokens de entrenamiento ni de la composicion del dataset en la informacion proporcionada.

La innovacion de esta publicacion es el proceso de cuantizacion y empaquetado: Xylolabs convierte el modelo a binarios de contexto QNN ejecutables en el Hexagon HTP (v68 en el hardware de referencia), con cuantizacion W8A16 y KV cache en UINT8. El paquete incluye dos variantes de binario segun el factor de autoregresion (AR=1 y AR=64), optimizadas para distinto tipo de carga. El repositorio referencia una herramienta propia, tensix-bfp-gptq, para el pipeline de cuantizacion.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos (el modelo base esta especializado en matematicas).
- Razonamiento paso a paso de tipo chain-of-thought, con etiquetas think en el modelo base Instruct.
- Generacion de codigo asociado a problemas matematicos.
- Soporte basico de conversacion multi-turno via el formato Instruct de Qwen.
- Capacidades multilingues limitadas a ingles y chino.
- Ejecucion en NPU Hexagon mediante onnxruntime-qnn, con API de Python para inferencia.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Tutor de matematicas en dispositivo: ejecutar el modelo en un portatil o dispositivo con NPU Qualcomm para resolver ejercicios de algebra, calculo y aritmetica paso a paso sin conexion a la nube, aprovechando el contexto de 1024 tokens para problemas de varias lineas.
- Asistente de calculo en aplicaciones moviles: integrar el binario QNN en una app Android o Linux embebido para responder consultas matematicas en tiempo real con latencia de generacion de ~10 tokens/s.
- Verificacion de expresiones y derivaciones en pipelines de datos: usar el modelo para comprobar soluciones de problemas matematicos en procesos batch sobre hardware de borde, con prefill rapido (250 tokens/s) para procesar muchos prompts cortos.
- Generacion de codigo de calculo cientifico: el modelo puede producir fragmentos de Python o pseudocodigo para formulas y algoritmos numericos, integrable en entornos de desarrollo en dispositivos sin GPU.
- Prototipado de asistentes educativos offline: escuelas o entornos con conectividad limitada pueden desplegar el modelo en equipos con NPU Qualcomm para practicas de matematicas.
- Evaluacion de cuantizacion en borde: investigadores pueden usar este repositorio como referencia para medir el impacto de W8A16 y KV UINT8 en calidad de razonamiento matematico frente al modelo original.
- Inferencia de bajo consumo en kioscos o terminales industriales: el consumo medido (RSS 167 MB, temperatura 57.5 C en el hardware de referencia) permite despliegues continuos en dispositivos con restricciones termicas y de memoria.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV | 1.52 GB / 1.30 GB | 250.46 | 9.98 | 167 MB / 57.5 C |

No se han publicado resultados de benchmarks de calidad (MMLU, GSM8K, HumanEval, etc.) en la informacion disponible. El repositorio enlaza a un BENCHMARKS.md con desglose de precisiones, pero su contenido no esta incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM/RAM: los binarios QNN ocupan 1.52 GB (AR=1) y 1.30 GB (AR=64); el RSS medido en inferencia es de 167 MB.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (SoC QCS6490 DragonWing). No se documenta soporte para otras NPU ni para GPU.
- No cabe en GPU consumer en el sentido habitual: el formato QNN no es compatible con CUDA ni con llama.cpp; requiere el runtime onnxruntime-qnn y hardware Qualcomm.
- Opciones de despliegue: onnxruntime + onnxruntime-qnn + numpy + tokenizers + huggingface-hub, con el script `run_qnn_llm.py` incluido en el repositorio. No se documenta soporte para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: 250.46 tokens/s en prefill de 128 tokens y 9.98 tokens/s en generacion de 32 tokens en el hardware de referencia en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Math-1.5B-Instruct-QC | 1.5B | 1024 | QNN / onnxruntime-qnn (NPU Hexagon) | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Math-1.5B-Instruct | 1.5B | 32768 (modelo base) | safetensors / transformers | Apache-2.0 | Hugging Face |
| Qwen2.5-Math-7B-Instruct | 7B | 32768 (modelo base) | safetensors / transformers | Apache-2.0 | Hugging Face |

La comparativa relevante es con el modelo base sin cuantizar: este repositorio sacrifica contexto (1024 frente a 32768 del original) y precision (W8A16 frente a BF16/FP16) a cambio de ejecucion en NPU Hexagon con bajo consumo de memoria. Frente a modelos de mayor tamano como Qwen2.5-Math-7B, la ventaja es la huella de memoria y la capacidad de correr en hardware de borde; la desventaja es la calidad de razonamiento en problemas complejos. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy reducido: 1024 tokens, lo que limita problemas matematicos largos y conversaciones multi-turno extensas.
- Cuantizacion W8A16 y KV UINT8: puede degradar la precision en razonamiento matematico respecto al modelo original; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- Solo ingles y chino: no hay soporte documentado de espanol.
- Hardware muy especifico: requiere NPU Qualcomm Hexagon y onnxruntime-qnn; no es portable a GPU NVIDIA, AMD ni CPU generica sin reconversion.
- Riesgo de alucinacion inherente a modelos de 1.5B, especialmente en problemas matematicos con muchos pasos.
- El modelo base esta especializado en matematicas; su rendimiento en tareas generales de lenguaje sera inferior a modelos de proposito general del mismo tamano.
- Licencia Apache-2.0 permite uso comercial, pero se debe respetar el NOTICE y las condiciones del modelo base Qwen.
- Proyecto comunitario no afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Math-1.5B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
- Revision del modelo base referenciada: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct/tree/aafeb0fc6f22cbf0eaeed126eff8be45b0360a35
- Herramienta de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md dentro del repositorio
