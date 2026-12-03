# prithivMLmods/Qwen3.8-27B-think-pi-adapted-GGUF

## Resumen

Qwen3.8-27B-think-pi-adapted-GGUF es una distribucion cuantizada en formato GGUF del checkpoint fusionado Qwen3.8-27B-think-pi-adapted, publicado por el usuario prithivMLmods. El modelo subyacente parte de Qwen/Qwen3.8-27B, al que se le ha integrado un adaptador LoRA entrenado con aprendizaje por refuerzo (AsyncGRPO) en entornos Harbor/OpenEnv para convertir el modelo en la columna vertebral del agente de programacion "pi" en tareas de ingenieria de software y terminal. Esta version GGUF anade ademas soporte de decodificacion especulativa mediante Multi-Token Prediction (MTP) integrado en los pesos.

El modelo cuenta con 27.320.697.856 parametros (aproximadamente 27,3 mil millones) en un checkpoint BF16 de origen, y esta disenado como modelo multimodal image-text-to-text con modo de razonamiento ("thinking") activado en nivel `xhigh` durante el entrenamiento. La relevancia actual reside en que empaqueta un especialista en tareas agénticas de software en un formato ejecutable localmente con llama.cpp, sin necesidad de soporte LoRA en el motor de inferencia, y con aceleracion por MTP.

La publicacion incluye varias cuantizaciones K-quant (Q4_K_M, Q4_K_S, Q5_K_M, Q5_K_S, Q8_0) y un fichero de proyeccion multimodal (mmproj) para capacidades de vision. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cabezas MTP para decodificacion especulativa; adaptador LoRA fusionado |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q4_K_S, Q5_K_M, Q5_K_S, Q8_0; mmproj en BF16; variantes NVFP4 y NVFP4-GGUF en repos separados |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 en Transformers en el repo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y se especializa mediante un adaptador LoRA con rango r = 32 y alpha = 64, aplicado sobre las proyecciones q, k, v, o, gate, up y down. El adaptador se entreno durante 90 pasos con AsyncGRPO (una variante asincrona de GRPO, aprendizaje por refuerzo con politicas de grupo) en entornos Harbor/OpenEnv, con el modo de razonamiento activado en nivel `xhigh`. La fusion se realiza aplicando la actualizacion estandar `W + (alpha/r)·B@A` por tensor en fp32 y convirtiendo de nuevo a BF16, preservando la disposicion de shards, los nombres de tensores y todos los tensores MTP del modelo base.

La innovacion tecnica destacable es la integracion de Multi-Token Prediction (MTP) directamente en los pesos GGUF: en lugar de requerir un modelo "draft" separado para decodificacion especulativa, el propio modelo incorpora cabezas adicionales que predicen multiples tokens futuros en una sola pasada, acelerando la inferencia local. Los datasets de entrenamiento declarados son harness-hub/scale800-harbor, harness-hub/harness-adapters, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments. No se especifica el numero de tokens de entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo "thinking" (nivel `xhigh` durante el entrenamiento).
- Capacidades multimodales image-text-to-text, con fichero mmproj separado para vision, imagen y video.
- Especializacion en tareas agénticas de ingenieria de software y operaciones de terminal (agente "pi").
- Soporte de tool calling y function calling, segun los tags `agents` y `harness-adapter`.
- Razonamiento multi-paso orientado a agentes, con reduccion de llamadas a herramientas (7-15% menos en tareas resueltas segun la model card del adaptador).
- Reduccion de tokens de salida (35-42% menos en tareas resueltas frente al adaptador especialista con thinking).
- Decodificacion especulativa nativa mediante MTP.
- Capacidades multilingues limitadas al ingles declarado.

## Casos de uso

- Agente de programacion autonomo: el modelo actua como backbone del agente "pi" para resolver issues de repositorios, navegar codigo y aplicar parches, apoyandose en su entrenamiento especifico en SWE-bench Pro y su modo thinking.
- Automatizacion de terminal y DevOps: ejecuta y encadena comandos de shell en entornos controlados (Harbor/OpenEnv) para tareas de diagnostico, despliegue o correccion de configuracion.
- Integracion en pipelines de CI/CD: con soporte de tool calling, puede invocarse desde herramientas de integracion para triaje de fallos de build, sugerencia de parches o generacion de tests.
- Asistente de codigo local en estaciones de trabajo: las cuantizaciones Q4_K_M (17 GB) y Q4_K_S (15,8 GB) permiten ejecucion en GPU de consumo con llama.cpp, sin depender de servicios en la nube.
- Revision de codigo asistida por vision: gracias al fichero mmproj, puede analizar capturas de pantalla de errores, diagramas o interfaces junto con el codigo para dar respuestas contextualizadas.
- Servicio de inferencia autohospedado: el checkpoint BF16 fusionado permite servir el modelo en motores sin soporte LoRA (vLLM, TGI), y la variante GGUF con MTP acelera despliegues locales.
- Experimentacion en investigacion de RL para agentes: los datasets y el esquema de entrenamiento (AsyncGRPO, Harbor/OpenEnv) sirven de referencia para reproducir o extender el ajuste.

## Benchmarks y rendimiento

Los datos disponibles corresponden al adaptador sobre el modelo base BF16, no reevaluados sobre este checkpoint fusionado ni sobre las cuantizaciones GGUF.

| Benchmark | Resultado (adaptador sobre BF16) | Notas |
|---|---|---|
| SWE-bench Pro | 76,5% | Con thinking activado, agente pi, hard 51 |
| Terminal-Bench 2.1 | 57,5% | Con thinking activado, agente pi |
| Reduccion de tokens de salida | 35-42% | En tareas resueltas frente al adaptador especialista con thinking |
| Reduccion de llamadas a herramientas | 7-15% | En tareas resueltas frente al adaptador especialista con thinking |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17 GB en Q4_K_M, 15,8 GB en Q4_K_S, 19,6 GB en Q5_K_M, 19 GB en Q5_K_S y 29 GB en Q8_0, mas 931 MB del fichero mmproj si se usa vision.
- GPU recomendadas: para Q4/Q5 cabe en GPUs de consumo de gama alta con 24 GB (RTX 3090, RTX 4090); Q8_0 requiere 32 GB o mas (A100 40 GB, H100, RTX 5090 si dispone de VRAM suficiente).
- Cabe en GPU de consumo: si, en Q4_K_S y Q4_K_M con 24 GB de VRAM; en Q5 con margen ajustado.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (a partir de GGUF), text-generation-inference y transformers para el checkpoint BF16; motores compatibles con endpoints.
- Latencia y throughput: no disponibles de forma numerica; la model card indica que MTP acelera la inferencia local mediante decodificacion especulativa integrada, pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-adapted-GGUF (este) | 27,3 mil millones | no disponible | Agente de codigo/terminal con thinking y MTP | Apache 2.0 | GGUF, BF16, NVFP4 |
| Qwen/Qwen3.8-27B (base) | 27,3 mil millones | no disponible | Modelo general multimodal | no disponible en la informacion | Transformers |
| Qwen3.8-27B-think-pi-adapted-bf16 (fusion sin cuantizar) | 27,3 mil millones | no disponible | Mismo especialista, sin cuantizar | Apache 2.0 | BF16 Transformers |
| Qwen3.8-27B-think-pi-adapted-NVFP4 | 27,3 mil millones | no disponible | Mismo especialista en formato NVFP4 | Apache 2.0 | NVFP4 / NVFP4-GGUF |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada para establecer una comparacion de rendimiento.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Los resultados de SWE-bench Pro y Terminal-Bench 2.1 se midieron sobre el adaptador con el modelo base BF16 y no se han reevaluado sobre este checkpoint fusionado ni sobre las cuantizaciones GGUF, por lo que pueden degradarse.
- La cuantizacion (especialmente Q4_K_S) introduce perdida de calidad respecto a BF16; no se han publicado evaluaciones comparativas entre niveles.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas de codigo donde una sugerencia incorrecta puede introducir bugs.
- La longitud de contexto no esta documentada, lo que dificulta planificar el uso en repositorios grandes o conversaciones largas.
- El modelo esta especializado en tareas agénticas de software; su rendimiento en dominios generales puede ser inferior al del modelo base sin adaptar.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen y de los datasets de entrenamiento antes de un uso comercial en produccion.
- El modo thinking incrementa el consumo de tokens y la latencia; la reduccion de tokens reportada (35-42%) es relativa a otro adaptador, no al modelo sin thinking.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/prithivMLmods/Qwen3.8-27B-think-pi-adapted-GGUF
- Checkpoint BF16 fusionado: https://huggingface.co/prithivMLmods/Qwen3.8-27B-think-pi-adapted-bf16
- Variante NVFP4: https://huggingface.co/prithivMLmods/Qwen3.8-27B-think-pi-adapted-NVFP4
- Variante NVFP4-GGUF: https://huggingface.co/prithivMLmods/Qwen3.8-27B-think-pi-adapted-NVFP4-GGUF
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- llama.cpp: https://github.com/ggml-org/llama.cpp
