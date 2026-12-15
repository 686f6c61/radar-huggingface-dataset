# Xylolabs/Qwen2.5-0.5B-Instruct-QC

## Resumen

Qwen2.5-0.5B-Instruct-QC es una version cuantizada y empaquetada como context binaries de QNN (Qualcomm Neural Network) del modelo Qwen/Qwen2.5-0.5B-Instruct, publicada por Xylolabs. El objetivo es ejecutar el modelo sobre la NPU Hexagon de Qualcomm (HTP v68) mediante el backend onnxruntime-qnn, en lugar de sobre CPU o GPU convencional. Se trata, por tanto, de un artefacto de despliegue para edge computing y dispositivos con SoC Snapdragon o Dragonwing, no de un modelo entrenado desde cero.

El modelo base es un decoder transformer de 24 capas con atencion GQA y 0,5 mil millones de parametros, orientado a generacion de texto multilingue (ingles, coreano, chino, japones y otros idiomas). La publicacion aplica cuantizacion W8A16 (pesos en 8 bits, activaciones en 16 bits) y KV cache en UINT8, con una longitud de contexto fijada en 1024 tokens. El repositorio ocupa 1,2 GB e incluye el script `run_qnn_llm.py` para inferencia directa.

Su relevancia radica en que permite ejecutar un LLM de 0,5B en hardware movil o embebido de Qualcomm con un consumo de memoria muy bajo (169 MB de RSS medidos) y temperaturas contenidas, algo poco habitual en despliegues LLM sobre NPU. La licencia Apache-2.0 heredada del modelo base facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 24 capas con GQA (Grouped Query Attention) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) + KV cache UINT8 |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Context binaries QNN (.bin) para onnxruntime-qnn; ONNX |
| Tamano del repo | 1,2 GB |
| Libreria | onnxruntime (backend onnxruntime-qnn) |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68) |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct (commit 7ae557604adf) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder de 24 capas con atencion de tipo Grouped Query Attention, disenado para generacion de texto autoregresiva. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esos datos corresponden a la model card de Qwen y no se reproducen aqui.

La innovacion de esta publicacion es el pipeline de cuantizacion y empaquetado para NPU: los pesos se convierten a W8A16, la KV cache se almacena en UINT8 y el grafo se compila a context binaries QNN optimizados para el Hexagon Tensor Processor (HTP v68). El repositorio incluye dos variantes de binario segun el factor de autoregresion: `AR=1` (499 MB) y `AR=64` (368 MB), lo que permite intercambiar tamano en disco por paralelismo en la decodificacion.

## Capacidades

- Generacion de texto autoregresiva en ingles, coreano, chino, japones y otros idiomas multilingues.
- Razonamiento basico y respuesta a instrucciones (modelo variante Instruct del base).
- Generacion de codigo y matematicas sencillas, limitada por el tamano de 0,5B.
- Soporte multilingue declarado en la model card (en, ko, zh, ja, multilingual).
- Ejecucion sobre NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes de voz o texto en dispositivos moviles con SoC Snapdragon: el modelo cabe en 169 MB de RSS y se ejecuta en la NPU Hexagon, lo que permite respuestas locales sin conexion a la nube y con bajo consumo energetico.
- Clasificacion y enrutado de intenciones en edge: con contexto de 1024 tokens y 25,54 tokens/s en generacion, es adecuado para tareas cortas de extraccion de intencion o etiquetado en tiempo real.
- Generacion de respuestas en aplicaciones de IoT o automocion embebida: la temperatura medida de 48,0 °C en QCS6490 DragonWing indica un perfil termico compatible con dispositivos sin refrigeracion activa.
- Prototipado de pipelines LLM sobre NPU: el script `run_qnn_llm.py` y los binarios AR=1 / AR=64 permiten validar rapidamente el rendimiento de un LLM en hardware Qualcomm antes de escalar a modelos mayores.
- Traduccion y resumen de textos cortos multilingues en dispositivos: el soporte de en, ko, zh y ja lo hace util para interfaces localizadas en mercados asiaticos.
- Completado de texto y autocompletado en editores o formularios embebidos: la latencia de prefilling (455,18 tokens/s en pp128) permite procesar prompts cortos con rapidez.
- Educacion y demos offline: al ser un modelo de 0,5B con licencia Apache-2.0, se puede distribuir en kits de desarrollo y demos sin coste de licencia.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV | 499 MB / 368 MB | 455,18 | 25,54 | 169 MB / 48,0 °C |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para esta version cuantizada.

## Requisitos de hardware

- VRAM/RAM estimada: 169 MB de RSS en inferencia segun la medicion del autor; el binario en disco ocupa 499 MB (AR=1) o 368 MB (AR=64).
- GPU recomendadas: no aplica GPU convencional; el modelo esta compilado para NPU Qualcomm Hexagon (HTP v68).
- Hardware validado: QCS6490 DragonWing con Hexagon HTP v68.
- No cabe ni esta pensado para GPUs consumer (RTX 4090, etc.) en su formato QNN; para esas plataformas habria que usar el modelo base en formato safetensors o GGUF.
- Opciones de despliegue: onnxruntime con backend onnxruntime-qnn; script `run_qnn_llm.py` incluido en el repo. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: 455,18 tokens/s en prefilling (pp128) y 25,54 tokens/s en generacion (tg32) sobre QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-0.5B-Instruct-QC | 0,5B | 1024 | QNN context binaries / Hexagon NPU | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32 768 (modelo base) | safetensors / GPU, CPU | Apache-2.0 | Hugging Face, ampliamente utilizado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32 768 | safetensors / GPU, CPU | Apache-2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128 000 | safetensors / GPU, CPU | Llama 3.2 Community License | Hugging Face |

La comparativa directa en formato QNN para NPU Hexagon no esta disponible en la informacion proporcionada; las alternativas listadas son modelos de tamano similar en formato convencional, no equivalentes en despliegue.

## Limitaciones y advertencias

- El contexto esta limitado a 1024 tokens, muy por debajo de los 32 768 del modelo base Qwen2.5-0.5B-Instruct; no es adecuado para tareas que requieran ventanas largas.
- La cuantizacion W8A16 y la KV cache UINT8 pueden degradar la calidad respecto al modelo base en tareas de razonamiento o codigo; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- Al ser un modelo de 0,5B, el riesgo de alucinacion es alto en tareas factuales y de razonamiento complejo.
- El modelo esta compilado especificamente para Hexagon HTP v68; no es portable a otras NPU o GPU sin reconversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso NOTICE y las atribuciones del modelo base.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- No se declara soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran function calling.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-0.5B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio del pipeline de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks: BENCHMARKS.md (referenciado en la model card, sin URL directa en la informacion proporcionada)
