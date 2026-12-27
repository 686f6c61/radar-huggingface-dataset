# Xylolabs/kanana-2-3b-instruct-QC

## Resumen
kanana-2-3b-instruct-QC es una cuantizacion del modelo kanana-2-3b-instruct, desarrollado por Kakao (kakaocorp), preparada por Xylolabs para su ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN. El modelo base es un small language model de 3B parametros de segunda generacion de Kakao, entrenado desde cero en clusters TPU y ajustado con supervisado y aprendizaje por refuerzo para mejorar el seguimiento de instrucciones y el razonamiento.

Esta variante convierte los pesos del modelo a un contexto QNN con precision W4A16, cabeza LM en W8A16 y cache KV en UINT8, con una longitud de contexto limitada a 1024 tokens y distribuida en 4 shards sobre 2 protection domains. El repositorio ocupa 4.2 GB y esta pensado para inferencia en dispositivo (on-device) sobre hardware Qualcomm DragonWing/Hexagon HTP v68. Su relevancia radica en permitir desplegar un modelo instructivo coreano-ingles de 3B en NPUs de baja potencia, fuera de GPUs de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA; 32 capas (base Kanana-2-3B) |
| Parametros totales | 3B (según nombre y ficha base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en esta build QNN (el modelo base soporta hasta 32.768) |
| Tipos de cuantizacion | W4A16 en pesos, W8A16 en LM head, KV cache UINT8 |
| Idiomas soportados | Coreano, ingles |
| Licencia | Kanana Open License Agreement (kakaocorp) |
| Formato de pesos | ONNX / QNN context binaries (4 shards) |

## Arquitectura y entrenamiento
El modelo base kanana-2-3b-instruct es un decoder transformer de 32 capas con Grouped Query Attention (GQA), preentrenado desde cero por Kakao en clusters TPU sobre datos propios y publicos, sin datos de usuarios de Kakao segun la model card. Posteriormente se sometio a supervised fine-tuning y reinforcement learning para obtener la version instruct.

La version QC no modifica la arquitectura del modelo, sino que compila los pesos a binarios QNN para el Hexagon NPU de Qualcomm: cuantiza pesos a 4 bits con activaciones de 16 bits, la cabeza de lenguaje a 8 bits con activaciones de 16 bits y la cache KV a enteros sin signo de 8 bits. La build se reparte en 4 shards sobre 2 protection domains y fija ctx_len a 1024, muy por debajo de los 32.768 tokens nativos del modelo base y de las variantes 1.3B con Sliding Window Attention.

## Capacidades
- Generacion de texto autoregresiva en coreano e ingles.
- Seguimiento de instrucciones y conversacion multi-turno (limitada a 1024 tokens de contexto en esta build).
- Razonamiento y resolucion de tareas de lenguaje general derivadas del ajuste con RL y SFT del modelo base.
- Capacidad bilingue coreano-ingles; no se documentan otros idiomas.
- Tokenizador Kanana-2 con mejora declarada de mas del 30% en eficiencia de tokenizacion coreana frente a la generacion anterior (dato del modelo base).
- Inferencia en dispositivo via ONNX Runtime QNN sobre NPU Qualcomm Hexagon.
- No se documentan tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso
- Asistentes conversacionales embebidos en coreano: con 1024 tokens de contexto en esta build es adecuado para intercambios breves en pantallas, altavoces o dispositivos IoT con NPU Qualcomm, donde el coste energetico y la ausencia de GPU son criticos.
- Automatizacion de soporte en dispositivo: gestion de respuestas cortas predefinidas o FAQs en aplicaciones moviles que corren localmente sobre SoC DragonWing, evitando enviar datos a la nube.
- Clasificacion y etiquetado de texto en borde: generacion de etiquetas o categorias para contenidos coreanos en gateways o dispositivos industriales con NPU, usando el modelo cuantizado para reducir el consumo a 4 bits por peso.
- Prototipado de pipelines de IA on-device: como referencia para validar ONNX Runtime QNN y las herramientas de Xylolabs (npu-benchmarks, model zoo) antes de portar modelos mas grandes al mismo NPU.
- Pruebas de cuantizacion y benchmarking de compilador QNN: el repositorio incluye BENCHMARKS.md y scripts run_qnn_llm.py utiles para verificar rendimiento de prefill y decode en HTP v68.
- Asistente de escritura breve en coreano o ingles para interfaces de baja interaccion (autocompletado de frases, resumenes de una linea) en hardware sin GPU dedicada.

## Benchmarks y rendimiento
La model card incluye un benchmark propio medido en QCS6490 DragonWing con Hexagon HTP v68 en modo burst, ctx_len 1024 y AR=64 prefill / AR=1 decode, 2-PD Multi-PD.

| Hardware | Precision | Decode binaries | Prefill (pp128) | Decode (tg32) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + W8 head | 1.946,8 MB | 89,84 tok/s | 5,01 tok/s | 365 MB / 52,8 °C |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM/espacio: el repositorio pesa 4,2 GB; los binarios de decode ocupan aproximadamente 1.946,8 MB segun la tabla de la model card.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing), con onnxruntime-qnn como runtime.
- Consumo de memoria medido: RSS de 365 MB en la configuracion de benchmark (ctx_len 1024).
- Temperatura medida: 52,8 °C en el QCS6490 durante el benchmark.
- No esta orientado a GPU consumer (RTX 4090, etc.); la build es especifica para QNN, aunque el modelo base kanana-2-3b-instruct puede ejecutarse en GPU estandar (requisitos concretos del base no disponibles en esta informacion).
- Opciones de despliegue documentadas: ONNX Runtime QNN con el script run_qnn_llm.py, instalando onnxruntime, onnxruntime-qnn, numpy, tokenizers<1 y huggingface-hub.
- Latencia y throughput: prefill 89,84 tok/s (pp128) y decode 5,01 tok/s (tg32) en QCS6490 DragonWing segun la model card.
- No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI para esta build QNN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-3b-instruct-QC | 3B | 1024 (en QNN) | Hexagon NPU / ONNX Runtime QNN | Kanana Open License | HF repo |
| kakaocorp/kanana-2-3b-instruct | 3B | hasta 32.768 | GPU/CPU estandar, frameworks HF | Kanana Open License | HF repo |
| kakaocorp/kanana-2-1.3b-instruct | 1,3B | hasta 32.768 (SWA) | On-device, frameworks HF | Kanana Open License | HF repo |

Datos de rendimiento comparativos entre estos modelos: no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- La ventana de contexto de esta build QNN es de 1024 tokens, muy inferior a los 32.768 del modelo base; no sirve para documentos o conversaciones largas.
- El modelo solo cubre coreano e ingles; el rendimiento en castellano y otros idiomas no esta garantizado.
- Licencia Kanana Open License Agreement: es necesario revisar LICENSE y NOTICE y cumplir las guias de IA responsable de Kakao; hay que propagar estas condiciones a terceros que reciban los archivos.
- Al ser una cuantizacion W4A16 + W8A16 + KV UINT8, es esperable cierta degradacion de calidad frente al modelo base en tareas sensibles; no se documentan evaluaciones formales de esta degradacion.
- Limitado a hardware Qualcomm Hexagon; no es portable a GPU/CPU sin recompilar.
- Riesgo de alucinacion no evaluado en la informacion disponible; como modelo de 3B instructivo conviene verificar salidas facticas en produccion.
- Proyecto comunitario independiente; no afiliado ni patrocinado por Qualcomm. Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria publica.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-QC
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct (revision 6a5d7889964c)
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-3b-instruct-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Guias de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Coleccion Kanana-2 SLM en Hugging Face: https://huggingface.co/collections/kakaocorp/kanana-2-slm
