# Xylolabs/Nanbeige4.3-3B-QC

## Resumen

Nanbeige4.3-3B-QC es una distribucion cuantizada y empaquetada en formato QNN del modelo base Nanbeige/Nanbeige4.3-3B, publicada por Xylolabs. Su proposito no es ofrecer un checkpoint generico, sino un conjunto de binarios de contexto QNN (QNN context binaries) listos para ejecutarse sobre la NPU Hexagon de Qualcomm, mediante el backend onnxruntime-qnn. El modelo base es un transformer de 3.000 millones de parametros con soporte para ingles, chino y coreano.

La ficha tecnica destaca por su enfoque en despliegue en el borde (edge): reutiliza un unico conjunto de pesos de 22 capas a lo largo de dos bucles (44 capas efectivas) en precision W4A16, con cabeza LM de 8 bits y cache KV de 8 bits, y una longitud de contexto de 1024 tokens. El repositorio ocupa 4,9 GB y esta bajo licencia Apache-2.0 heredada del modelo base.

Es relevante ahora porque demuestra un flujo de cuantizacion y empaquetado especifico para aceleradores Hexagon HTP, con mediciones publicadas sobre hardware QCS6490 DragonWing, lo que permite evaluar el rendimiento real en dispositivos embebidos antes de integrarlo en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B); empaquetado como binarios de contexto QNN para Hexagon NPU |
| Parametros totales | 3B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cabeza LM de 8 bits, cache KV UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (libreria onnxruntime) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer de 3B parametros. La version QC no modifica la arquitectura logica, sino que la reempaqueta para ejecucion en la NPU Hexagon: reutiliza un unico conjunto de pesos de 22 capas en dos bucles, lo que da 44 capas efectivas, con cuantizacion W4A16, cabeza LM de 8 bits y cache KV de 8 bits. Esta comparticion de pesos entre bucles reduce el tamano del binario y la huella de memoria, a costa de una capacidad efectiva limitada por el numero de parametros unicos.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas del modelo base (decodificacion especulativa, atencion lineal, etc.). El repositorio incluye un script `run_qnn_llm.py` para inferencia y un archivo `BENCHMARKS.md` con el desglose de precision y mediciones.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Soporte multilingue en ingles, chino y coreano.
- Ejecucion sobre NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- Inferencia en dispositivo con cache KV de 8 bits y contexto de 1024 tokens.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- El modelo base puede tener capacidades adicionales no reflejadas en esta ficha; consulte la model card del modelo base para confirmarlo.

## Casos de uso

- Asistentes conversacionales en dispositivos moviles o embebidos: el modelo cabe en 2.097 MB (AR=1) o 1.598 MB (AR=64) en QCS6490, lo que permite ejecutar un chatbot local sin conexion a la nube con contexto de 1024 tokens.
- Generacion de texto en el borde para aplicaciones IoT: con 2,84 tokens/s en generacion y 58,38 tokens/s en prefill, es adecuado para respuestas cortas en dispositivos con NPU Hexagon y memoria limitada (RSS de 426 MB).
- Clasificacion y resumen de texto en chino, ingles o coreano en dispositivos con QCS6490: el soporte trilingue permite procesar entradas en esos idiomas sin enviar datos fuera del dispositivo.
- Prototipado de pipelines onnxruntime-qnn: el repositorio incluye `run_qnn_llm.py`, lo que facilita validar el flujo de cuantizacion y despliegue antes de integrarlo en un producto final.
- Evaluacion de cuantizacion W4A16 con cache KV UINT8: util para investigadores que quieran medir el impacto de precisiones bajas en calidad y latencia sobre hardware Hexagon.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en la NPU, los datos no salen del dispositivo, lo que encaja en escenarios regulados (salud, industria, automocion) donde no se permite inferencia en la nube.
- Pruebas de concepto de inferencia en modo `burst` sobre HTP v68: el benchmark publicado permite comparar configuraciones de AR (1 vs 64) y ajustar el compromiso entre memoria y throughput.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 2.097 MB / 1.598 MB | 58,38 | 2,84 | 426 MB / 58,3 °C |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para esta version cuantizada ni para el modelo base.

## Requisitos de hardware

- VRAM/RAM estimada: binario de 2.097 MB (AR=1) o 1.598 MB (AR=64); RSS medido de 426 MB en QCS6490.
- GPU/NPU recomendadas: NPU Hexagon HTP v68 (Qualcomm QCS6490 DragonWing); no se documenta soporte para GPU NVIDIA ni AMD.
- No cabe en GPU consumer estandar porque el formato es QNN context binary especifico de Hexagon; para GPU convencional habria que usar el modelo base en otro formato (no incluido en este repo).
- Opciones de despliegue: onnxruntime con backend onnxruntime-qnn; script `run_qnn_llm.py` incluido. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: pp128 = 58,38 tokens/s; tg32 = 2,84 tokens/s; temperatura de 58,3 °C en el benchmark publicado.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada para modelos de la misma categoria (3B cuantizados para NPU Hexagon). Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-QC | 3B (22 capas x 2 bucles) | 1024 | Apache-2.0 | QNN / ONNX | Hugging Face (Xylolabs) |
| Nanbeige4.3-3B (base) | 3B | no disponible | Apache-2.0 | safetensors (presumible) | Hugging Face (Nanbeige) |
| Alternativas 3B para NPU Hexagon | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para tareas que requieran ventanas largas (documentos extensos, conversaciones multi-turno largas).
- Throughput de generacion bajo (2,84 tokens/s en QCS6490), lo que restringe su uso a respuestas cortas o interactivas de baja latencia percibida.
- La reutilizacion de pesos entre dos bucles (22 capas unicas, 44 efectivas) reduce la capacidad efectiva frente al modelo base completo; puede degradar la calidad respecto a la version sin comprimir.
- Cuantizacion W4A16 con cache KV UINT8 puede introducir perdida de precision adicional; no se publican evaluaciones de calidad que lo cuantifiquen.
- Soporte limitado a tres idiomas (en, zh, ko); no se documenta espanol ni otros idiomas.
- Formato especifico para Hexagon HTP v68; no es portable a otras plataformas sin reconversion.
- Licencia Apache-2.0 permite uso comercial, pero es necesario revisar el archivo NOTICE y la licencia del modelo base.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso; no asuma estas capacidades sin validarlas.
- Riesgo de alucinacion inherente a modelos de 3B; no se han publicado evaluaciones especificas para esta version cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QC
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision del modelo base referenciada: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Repositorio de herramientas (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: archivo `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Script de inferencia: `run_qnn_llm.py` dentro del repositorio de Hugging Face
