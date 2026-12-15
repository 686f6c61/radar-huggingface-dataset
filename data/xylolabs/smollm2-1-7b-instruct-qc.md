# Xylolabs/SmolLM2-1.7B-Instruct-QC

## Resumen

SmolLM2-1.7B-Instruct-QC es una cuantizacion del modelo HuggingFaceTB/SmolLM2-1.7B-Instruct publicada por Xylolabs, empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor de ejecucion QNN. El modelo conserva la arquitectura original de 24 capas con atencion GQA, cuantizada en formato W4A16 (pesos de 4 bits, activaciones de 16 bits) con KV cache en UINT8 y una longitud de contexto fija de 1024 tokens.

El objetivo de esta publicacion no es mejorar la calidad del modelo base, sino ofrecer una ruta de despliegue lista para hardware Qualcomm (por ejemplo, la plataforma DragonWing QCS6490 con Hexagon HTP v68), donde el modelo ocupa menos de 1 GB en disco (935 MB en modo autoregresivo AR=1, 838 MB en AR=64) y consume unos 203 MB de RSS. Es relevante para desarrolladores que necesitan ejecutar un modelo instructivo de 1.700 millones de parametros en dispositivos edge con NPU, sin depender de GPU ni de servidores en la nube.

La licencia Apache-2.0 del modelo base se mantiene, lo que facilita el uso comercial, si bien el proyecto es una iniciativa comunitaria independiente y no esta afiliado a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 24 capas con atencion GQA (Grouped Query Attention) |
| Parametros totales | 1.700 millones (modelo base SmolLM2-1.7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len fijado en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn); tamano de repo 2.0 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-1.7B-Instruct: un transformer decoder de 24 capas con atencion GQA, disenado por Hugging Face para tareas de generacion de texto e instrucciones en dispositivos con recursos limitados. La version QC no reentrena el modelo; aplica cuantizacion de pesos a 4 bits (W4A16) y compila los grafos a binarios de contexto QNN especificos para la NPU Hexagon de Qualcomm, con la KV cache almacenada en UINT8 y una ventana de contexto fijada en 1024 tokens.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La model card tampoco documenta innovaciones tecnicas adicionales mas alla de la propia cuantizacion y el empaquetado para QNN. El proyecto se apoya en el repositorio tensix-bfp-gptq de Xylolabs para las herramientas de cuantizacion.

## Capacidades

- Generacion de texto e instrucciones en ingles (pipeline text-generation).
- Razonamiento basico y respuesta a preguntas, heredados del modelo base Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas en esta publicacion).
- Ejecucion en NPU Hexagon mediante ONNX Runtime con el proveedor QNN.
- Modo autoregresivo con dos variantes de binario: AR=1 (token a token) y AR=64 (procesamiento por bloques de 64 tokens).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes en dispositivos edge: el modelo cabe en menos de 1 GB y consume unos 203 MB de RSS, por lo que puede ejecutarse en placas QCS6490 DragonWing para asistentes de voz o texto sin conexion a la nube.
- Clasificacion y resumen de texto en el dispositivo: con 1024 tokens de contexto es adecuado para resumir correos, notificaciones o mensajes cortos localmente, evitando enviar datos sensibles a servidores externos.
- Generacion de respuestas en aplicaciones de campo: en entornos industriales o de movilidad sin conectividad estable, el modelo puede atender consultas sobre documentacion tecnica breve.
- Prototipado de pipelines ONNX Runtime QNN: sirve como referencia para validar la integracion de modelos LLM en la NPU Hexagon antes de escalar a modelos mayores.
- Automatizacion de tareas de texto en kioscos o terminales: generacion de respuestas plantilla, reescritura de textos cortos o extraccion de informacion de formularios con prompts de menos de 1024 tokens.
- Evaluacion comparativa de cuantizacion W4A16: util para medir el impacto de la cuantizacion de 4 bits en la calidad de salida frente al modelo base en FP16/BF16.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card corresponden a rendimiento de inferencia en hardware Qualcomm, no a benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.), que no estan disponibles.

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024) | W4A16 + UINT8 KV | 935 MB / 838 MB | 312,17 | 7,56 | 203 MB / 50,8 °C |

El throughput de generacion (tg32) de 7,56 tokens/s es bajo en terminos absolutos, aunque suficiente para aplicaciones interactivas de texto corto en edge. El prefill (pp128) alcanza 312,17 tokens/s.

## Requisitos de hardware

- VRAM/RAM: no aplica VRAM de GPU; el modelo ocupa 935 MB (AR=1) o 838 MB (AR=64) en almacenamiento y unos 203 MB de RSS en ejecucion.
- Hardware objetivo: NPU Hexagon de Qualcomm, validado en QCS6490 DragonWing con Hexagon HTP v68.
- No cabe en GPU consumer en este formato: los binarios QNN estan compilados para la NPU Hexagon y no son ejecutables en CUDA ni en CPU generica.
- Despliegue: ONNX Runtime con el paquete onnxruntime-qnn, junto con numpy, tokenizers y huggingface-hub. El repositorio incluye el script run_qnn_llm.py para inferencia.
- Latencia y throughput: 312,17 tokens/s en prefill (pp128) y 7,56 tokens/s en generacion (tg32) sobre QCS6490 en modo burst.
- Temperatura medida en ejecucion: 50,8 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-1.7B-Instruct-QC (este) | 1.700 M | 1024 tokens | Binarios QNN para NPU Hexagon | Apache-2.0 | Hugging Face (Xylolabs) |
| SmolLM2-1.7B-Instruct (base) | 1.700 M | 8192 tokens (segun model card del base, no verificado aqui) | Safetensors, FP16/BF16, ejecutable en GPU/CPU | Apache-2.0 | Hugging Face (HuggingFaceTB) |
| SmolLM2-360M-Instruct | 360 M | no disponible en esta busqueda | Safetensors, multiples formatos | Apache-2.0 | Hugging Face (HuggingFaceTB) |

La comparativa se limita a variantes de la familia SmolLM2 porque no se dispone de datos de otros modelos cuantizados para NPU Hexagon en la informacion proporcionada. Frente al modelo base, la version QC sacrifica longitud de contexto (1024 frente al contexto completo del original) y flexibilidad de hardware a cambio de ejecucion en NPU con huella de memoria reducida.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La longitud de contexto esta fijada en 1024 tokens, muy inferior a la del modelo base, lo que limita tareas que requieran contexto largo.
- El formato QNN es especifico de la NPU Hexagon de Qualcomm; no es portable a GPU NVIDIA, AMD ni CPU sin reconversion.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) para esta cuantizacion, por lo que se desconoce la degradacion introducida por W4A16.
- Riesgo de alucinacion inherente a un modelo de 1.700 millones de parametros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar el archivo NOTICE del repositorio por si incluye atribuciones adicionales.
- El rendimiento de generacion (7,56 tokens/s) puede resultar insuficiente para aplicaciones conversacionales con respuestas largas.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/SmolLM2-1.7B-Instruct-QC
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, dentro del repositorio del modelo)
- Aviso de licencia y atribuciones: NOTICE (referenciado en la model card, dentro del repositorio del modelo)
