# Xylolabs/Qwen3-0.6B-QC

## Resumen

Qwen3-0.6B-QC es una distribucion cuantizada del modelo Qwen/Qwen3-0.6B preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor de ejecucion QNN. El artefacto principal consiste en binarios de contexto QNN, no en pesos en safetensors o GGUF, y esta pensado para despliegue en hardware Qualcomm Dragonwing (concretamente se han medido resultados en QCS6490 DragonWing con Hexagon HTP v68).

El modelo subyacente es un decoder Qwen3 de 28 capas con atencion GQA y RoPE, cuantizado en W8A16 con KV en UINT8 y una longitud de contexto de 1024 tokens. La cuantizacion aplica QK smoothing con emparejamiento RoPE. El objetivo es habilitar inferencia de texto en dispositivos edge con NPU Hexagon, donde las pilas habituales (llama.cpp, vLLM) no aprovechan el acelerador Qualcomm.

Es relevante para desarrolladores que despliegan LLM en dispositivos moviles, embebidos o industriales con SoC Qualcomm, porque ofrece un pipeline listo (binarios QNN + script `run_qnn_llm.py`) en lugar de requerir conversion manual del modelo base. El repositorio ocupa 1.4 GB e incluye dos variantes de binario segun el factor de autoregresion (`AR=1` y `AR=64`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen3, 28 capas, GQA con RoPE (QK smoothing con emparejamiento RoPE) |
| Parametros totales | 0.6B (modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W8A16 con KV en UINT8 (precision de los binarios QNN) |
| Idiomas soportados | en, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B es un transformer decoder de 28 capas con atencion de tipo grouped-query attention (GQA) y embeddings rotatorios (RoPE). Esta distribucion no reentrena el modelo: parte del checkpoint `c1899de289a0` de Qwen/Qwen3-0.6B y lo convierte a binarios de contexto QNN para el Hexagon Tensor Processor (HTP) de Qualcomm.

La innovacion tecnica de esta version es la cuantizacion para NPU: pesos en W8A16, cache KV en UINT8 y una tecnica de QK smoothing con emparejamiento RoPE que reduce el error de cuantizacion en los productos query-key. Se ofrecen dos binarios con distinto factor de autoregresion (`AR=1` y `AR=64`), lo que permite intercambiar tamano en memoria por velocidad de generacion. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en ingles, coreano y chino.
- Razonamiento y respuesta a preguntas de proposito general (heredado del modelo base Qwen3-0.6B).
- Generacion de codigo y matematicas basicas, limitada por el tamano de 0.6B parametros y el contexto de 1024 tokens.
- Ejecucion en NPU Hexagon via ONNX Runtime QNN EP, con soporte de modo `burst` en HTP.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz o texto en dispositivos moviles con SoC Qualcomm: el modelo cabe en 450-604 MB de binario y consume 220 MB de RSS en QCS6490, lo que permite integrarlo en aplicaciones Android o embebidas que ya aprovechan la NPU Hexagon sin depender de la nube.
- Clasificacion y enrutado de consultas en el edge: con 1024 tokens de contexto se pueden procesar prompts cortos de atencion al cliente o formularios para decidir si se responden localmente o se escalan a un modelo mayor.
- Generacion de resumenes breves en dispositivos industriales o IoT: el bajo consumo termico medido (47.7 C en QCS6490) facilita despliegues en equipos sin refrigeracion activa.
- Prototipado de aplicaciones LLM on-device: el script `run_qnn_llm.py` y la instalacion via `pip` permiten validar rapidamente la latencia real de un LLM en hardware Qualcomm antes de invertir en un modelo mayor.
- Traduccion o generacion multilingue limitada entre ingles, coreano y chino en entornos sin conectividad.
- Generacion de codigo asistida en herramientas de desarrollo para plataformas Qualcomm, aprovechando la familiaridad del modelo base con lenguajes de programacion y su ejecucion local.
- Evaluacion comparativa de cuantizacion W8A16 frente a otras precisiones en NPU: los binarios `AR=1` y `AR=64` permiten medir el compromiso entre memoria y throughput en un mismo dispositivo.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV | 604 MB / 450 MB | 245.76 | 10.29 | 220 MB / 47.7 C |

`pp128` corresponde al procesamiento de prompt de 128 tokens y `tg32` a la generacion de 32 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: 220 MB de RSS en QCS6490 con los binarios QNN; el binario ocupa 604 MB (`AR=1`) o 450 MB (`AR=64`) en almacenamiento.
- GPU recomendadas: no aplica; el modelo esta disenado para NPU Hexagon de Qualcomm (HTP v68 en QCS6490 DragonWing).
- Compatibilidad con GPU consumer: no disponible; no se distribuyen pesos en formatos ejecutables por CUDA (safetensors/GGUF).
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn`, script `run_qnn_llm.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 245.76 tokens/s en prefill de 128 tokens y 10.29 tokens/s en generacion de 32 tokens sobre QCS6490 en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-QC | 0.6B | 1024 | Binarios QNN / onnxruntime-qnn | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0.6B | no disponible en esta ficha | safetensors / transformers | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-0.6B (GGUF, ONNX CPU) | 0.6B | depende de la variante | GGUF / ONNX | Apache-2.0 | Hugging Face |

La diferencia clave frente al modelo base y a cuantizaciones GGUF es el runtime objetivo: Qwen3-0.6B-QC solo es utilizable en NPU Hexagon de Qualcomm, mientras que el modelo base y las variantes GGUF se ejecutan en CPU/GPU convencionales. No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El contexto maximo es de 1024 tokens, insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- El modelo solo esta disponible en formato de binarios QNN; no puede ejecutarse en GPU NVIDIA/AMD ni en CPU sin una conversion adicional no documentada.
- Idiomas soportados limitados a ingles, coreano y chino; el espanol no figura entre los idiomas declarados.
- Al tratarse de un modelo de 0.6B parametros, la tasa de alucinacion en tareas de conocimiento factual y razonamiento complejo es previsiblemente alta.
- La cuantizacion W8A16 con KV en UINT8 introduce error adicional respecto al modelo base en FP16/BF16; no se han publicado evaluaciones de degradacion de calidad.
- El proyecto es una iniciativa comunitaria independiente y no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio por si incluye atribuciones adicionales.
- No se dispone de informacion sobre soporte de tool calling ni modo thinking en esta variante cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de la herramienta de cuantizacion (referenciado en el README): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
- Aviso de licencia: NOTICE (incluido en el repositorio de Hugging Face)
