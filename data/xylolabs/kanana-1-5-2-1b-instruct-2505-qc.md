# Xylolabs/kanana-1.5-2.1b-instruct-2505-QC

## Resumen

kanana-1.5-2.1b-instruct-2505-QC es una cuantizacion del modelo kakaocorp/kanana-1.5-2.1b-instruct-2505 publicada por Xylolabs, distribuida como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo original es un decoder de 32 capas con atencion GQA, orientado a generacion de texto en coreano e ingles, con 2.1 mil millones de parametros. Esta variante concreta se empaqueta en formato ONNX con el runtime onnxruntime-qnn, pensada para ejecucion en hardware Qualcomm.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una adaptacion de despliegue: cuantiza los pesos a W4A16 con KV en UINT8 y fija una longitud de contexto de 1024 tokens para encajar en las limitaciones de memoria y computo de la NPU Hexagon. El repositorio ocupa 2.6 GB y se publica bajo licencia Apache-2.0 heredada del modelo base.

El proyecto se presenta como una iniciativa comunitaria independiente, sin afiliacion ni respaldo de Qualcomm. Su interes practico es permitir inferencia local de un LLM de ~2B parametros en plataformas con NPU Hexagon, como el SoC QCS6490 DragonWing, donde se han medido 147.97 tokens/s en prefill (pp128) y 6.21 tokens/s en generacion (tg32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer de 32 capas con atencion GQA (grouped-query attention) |
| Parametros totales | 2.1 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len fijado en la cuantizacion QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache en UINT8 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN (onnxruntime-qnn); repo de 2.6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder de 32 capas con atencion GQA, disenado para generacion de texto en coreano e ingles. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original de Kakao.

La innovacion de esta variante es exclusivamente de despliegue: Xylolabs convierte el modelo a binarios de contexto QNN para la NPU Hexagon (HTP v68 en el caso medido), con cuantizacion W4A16 de pesos, cache KV en UINT8 y una ventana de contexto recortada a 1024 tokens. El paquete incluye un script `run_qnn_llm.py` para ejecutar la inferencia con onnxruntime-qnn, numpy, tokenizers y huggingface-hub. No se documentan innovaciones de arquitectura o entrenamiento propias de esta cuantizacion.

## Capacidades

- Generacion de texto autoregresiva en coreano e ingles.
- Modelo de instrucciones (instruct), orientado a seguir indicaciones en conversacion.
- Razonamiento y respuesta a preguntas dentro de la ventana de 1024 tokens.
- Ejecucion en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- Capacidad multilingue limitada a los dos idiomas declarados (ko, en).

## Casos de uso

- Asistente conversacional local en coreano: el modelo puede gestionar intercambios de uno o varios turnos dentro de los 1024 tokens de contexto, adecuado para dispositivos embebidos con NPU Hexagon donde no hay conectividad a la nube.
- Inferencia en el borde (edge) sobre SoC Qualcomm: integracion en dispositivos con QCS6490 u otros chips con Hexagon HTP para tareas de generacion de texto sin GPU dedicada.
- Prototipado de aplicaciones de voz a texto y texto a voz en coreano: combinado con modulos ASR/TTS, el modelo actua como capa de generacion de respuestas en un pipeline local.
- Clasificacion y resumen de textos cortos en coreano e ingles: con prompts de instruccion y contexto limitado a 1024 tokens, util en tareas de procesamiento de documentos breves.
- Evaluacion de despliegues QNN: el repositorio sirve como referencia para medir latencia y throughput de LLMs cuantizados en NPU Hexagon (pp128 y tg32 documentados).
- Educacion e investigacion en cuantizacion: ejemplo practico de cuantizacion W4A16 con KV UINT8 y empaquetado ONNX para hardware heterogeneo.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1.19 GB / 969.9 MB | 147.97 | 6.21 | 271 MB / 50.4 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el binario QNN ocupa 1.19 GB (AR=1) o 969.9 MB (AR=64); el RSS medido en ejecucion es de 271 MB.
- Hardware objetivo: NPU Hexagon de Qualcomm (HTP v68 en el caso medido, SoC QCS6490 DragonWing).
- No esta pensado para GPU consumer (RTX 4090, etc.); el formato QNN es especifico de la NPU Hexagon.
- Despliegue: onnxruntime-qnn con el script `run_qnn_llm.py` incluido en el repositorio; dependencias: onnxruntime, onnxruntime-qnn, numpy, tokenizers, huggingface-hub.
- Rendimiento medido: 147.97 tokens/s en prefill (pp128) y 6.21 tokens/s en generacion (tg32), con temperatura de 50.4 °C en el dispositivo de prueba.
- No se documentan opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) para este paquete QNN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-1.5-2.1b-instruct-2505-QC | 2.1B | 1024 | ONNX/QNN para NPU Hexagon | Apache-2.0 | Hugging Face (Xylolabs) |
| kakaocorp/kanana-1.5-2.1b-instruct-2505 (base) | 2.1B | no disponible en esta ficha | safetensors (modelo original) | Apache-2.0 | Hugging Face (Kakao) |
| Otros LLM ~2B (p. ej. Gemma 2 2B, Qwen2.5 1.5B) | ~1.5-2B | 8K-128K segun modelo | safetensors, GGUF, ONNX | licencias variables | Hugging Face |

La comparativa con modelos de la misma categoria se limita a los datos disponibles; no se han publicado metricas de calidad comparativas en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy reducido (1024 tokens): no apto para tareas que requieran ventanas largas, documentos extensos o conversaciones multi-turno prolongadas.
- Solo coreano e ingles: no hay soporte documentado para castellano ni otros idiomas.
- Alucinacion: como todo LLM de ~2B parametros, presenta riesgo de generar informacion incorrecta, especialmente en dominios especializados.
- Dependencia de hardware: el paquete QNN solo funciona en NPU Hexagon de Qualcomm; no es portable a GPU o CPU convencionales sin reconversion.
- Proyecto comunitario independiente: no cuenta con respaldo de Qualcomm ni de Kakao; el mantenimiento y soporte no estan garantizados.
- Licencia Apache-2.0: permite uso comercial, pero se deben respetar las condiciones de la licencia del modelo base y las marcas registradas de Qualcomm (ver NOTICE).
- No se documentan sesgos especificos del modelo en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-1.5-2.1b-instruct-2505-QC
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
- Benchmarks detallados: BENCHMARKS.md (referenciado en el repositorio)
- Repositorio del proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia del modelo base: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505 (Apache-2.0)
