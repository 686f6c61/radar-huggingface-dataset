# netprojects/Qwen3.8-27B-hermes-adapted-GGUF

## Resumen

Qwen3.8-27B-hermes-adapted-GGUF es una coleccion de cuantizaciones en formato GGUF para llama.cpp del modelo harness-hub/Qwen3.8-27B-hermes-adapted, publicada por el autor netprojects el 19 de noviembre de 2026. El modelo subyacente es un Qwen3.8-27B (27.320.697.856 parametros segun los metadatos del Hub) al que se ha fusionado un adaptador LoRA entrenado por harness-hub con refuerzo (AsyncGRPO en TRL, rango 32 y alpha 64) para funcionar como cerebro de Hermes Agent en tareas de ingenieria de software y terminal.

Su relevancia practica es doble: por un lado, los adaptadores ya estan fusionados en los pesos, de modo que basta descargar el GGUF y ejecutarlo sin cargar `--lora`; por otro, todos los ficheros conservan la capa de prediccion multi-token (MTP) de Qwen, lo que permite a llama-server acelerar la decodificacion, y se acompanan de un fichero `mmproj` que habilita la entrada de imagenes.

El pipeline declarado es `image-text-to-text`, la licencia es Apache 2.0 y el repositorio ocupa 191,6 GB en total, con variantes desde Q2_K_XL (9,9 GB) hasta Q8_0 (29,0 GB), cubriendo desde equipos con 16 GB de memoria unificada hasta GPU de 64 GB o mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo denso (Qwen3.8-27B) con capa de prediccion multi-token (MTP) y adaptador de vision en modulo mmproj |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_XL, Q4_K_M, IQ4_XS, Q3_K_XL, Q3_K_M, IQ3_XXS, Q2_K_XL, IQ2_M (todas GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y, en repositorios hermanos del mismo autor, MLX en 2,5, 3, 4, 6, 8 bits y bf16 |

## Arquitectura y entrenamiento

La base es Qwen/Qwen3.8-27B (revision `3756181`) con la capa MTP intacta en todos los ficheros. Sobre ese modelo se fusiono el adaptador harness-hub/Qwen3.8-27B-hermes-adapted (revision `09fb741`), un LoRA de rango 32 y alpha 64 entrenado con aprendizaje por refuerzo mediante AsyncGRPO implementado en la libreria TRL. El checkpoint final publicado corresponde al paso 160 de los 1000 planificados, segun indica la model card. La conversion a GGUF se hizo mezclando el adaptador con los pesos base, de forma que no hace falta cargar ningun LoRA en tiempo de inferencia.

La cuantizacion se realizo con imatrix (metodo indicado en los tags del repositorio) y el autor publica metricas de fidelidad frente al bf16 original y frente a Q8_0: por ejemplo, Q6_K (recomendado) presenta una divergencia KL de 0,0031 y una tasa de coincidencia en el siguiente token del 98,9 % respecto a bf16 en prompts cortos, mientras que Q4_K_XL queda en 0,0080 (96,8 %) y Q2_K_XL en 0,1318 (85,4 %) sobre 16 ventanas de texto. El modulo de vision (`mmproj-Qwen3.8-27B-hermes-F16.gguf`, 0,9 GB) acompana a los pesos para habilitar la entrada de imagenes.

## Capacidades

- Generacion de texto y razonamiento conversacional de nivel general, con soporte explicito de `thinking mode` (modo de pensamiento activable y desactivable; la model card reporta resultados con thinking off).
- Codificacion y tareas de ingenieria de software: edicion de repositorios, resolucion de issues y ejecucion de tareas de terminal (entrenado especificamente para SWE-bench Pro y Terminal-Bench 2.1).
- Uso como agente multi-paso dentro de un harness: el adaptador esta disenado para Hermes Agent, con tasas de turnos muy reducidas frente al base.
- Vision de entrada texto-imagen via `mmproj` (pipeline `image-text-to-text`).
- Decodificacion acelerada mediante la capa MTP en llama-server.
- Compatibilidad con endpoints conversacionales (`endpoints_compatible` en los tags).
- Idiomas: no disponibles; no se documenta cobertura multilingue en la informacion proporcionada.
- Tool calling y function calling: no se detalla explicitamente en la informacion disponible, aunque el entrenamiento orientado a agentes presupone interaccion con herramientas del entorno.

## Casos de uso

- Agente de ingenieria de software: integrado en un bucle tipo Hermes Agent que lea issues, proponga parches y ejecute la suite de tests; el adaptador fue entrenado precisamente para esta tarea y reduce los turnos y tokens generados frente al modelo base.
- Automatizacion de terminal y operaciones: el salto documentado de 44,7 % a 58,8 % en Terminal-Bench 2.1 lo hace adecuado para agentes que encadenan comandos de shell y comprueban resultados intermedios.
- Asistente de programacion local en portatil: con la variante Q4_K_XL (17,7 GB) o Q3_K_XL (13,1 GB) se puede ejecutar en un portatil con 32 GB de memoria unificada usando llama.cpp o LM Studio.
- Revision de codigo y triaje de fallos en CI: el modelo puede analizar logs y diffs y generar diagnosticos, aprovechando la ventana de contexto (no publicada) para incluir varios ficheros en el prompt.
- Entrada multimodal en automatizacion de soporte: el fichero `mmproj` permite pasar capturas de pantalla o imagenes de errores junto al texto, util en agentes que revisan interfaces o mensajes de error visuales.
- Servidor propio de endpoint conversacional: por su compatibilidad con endpoints y llama-server, sirve para exponer una API interna de asistencia a desarrolladores sin depender de proveedores externos.
- Inferencia local en hardware modesto con calidad degradada intencionalmente: la variante Q2_K_XL (9,9 GB) permite probar el modelo en un equipo de 16 GB aceptando la perdida de fidelidad documentada (85,4 % de coincidencia en siguiente token).

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador, medidos dentro de Hermes Agent y con thinking desactivado:

| Benchmark | Base Qwen3.8-27B | Qwen3.8-27B-hermes-adapted |
|---|---|---|
| SWE-bench Pro (hard 51) | 29,4 % | 43,1 % |
| Terminal-Bench 2.1 | 44,7 % | 58,8 % |

Segun la model card, el modelo adaptado consume menos del 40 % de los turnos del base en las tareas que ambos resuelven y genera aproximadamente 2 veces menos tokens. Con thinking desactivado iguala al base con thinking en su maximo esfuerzo (xhigh) usando entre 3,5 y 4,4 veces menos tokens. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria recomendada segun la tabla del autor: 16 GB (Q2_K_XL, 9,9 GB), 24 GB (Q3_K_XL, 13,1 GB), 32 GB (Q4_K_XL, 17,7 GB), 48 GB (Q6_K, 22,4 GB, opcion recomendada) y 64 GB o mas (Q8_0, 29,0 GB).
- Vision: anadir 0,9 GB para `mmproj-Qwen3.8-27B-hermes-F16.gguf`.
- Cabe en GPU de consumo: si, con Q2_K_XL o Q3_K_XL en tarjetas de 16 a 24 GB (RTX 4090, RTX 5090, RTX 4080 y similares); Q4_K_XL encaja en 24 a 32 GB.
- Modelos de datacenter recomendados para la version Q8_0 o para mayor contexto: A100 80 GB, H100, L40S o cualquier GPU de 48-80 GB. Con memoria viva limitada, la tarjeta puede complementarse con hay un offload parcial a RAM mediante llama.cpp.
- Mac con memoria unificada: el autor indica ajustar el limite de memoria con `sudo sysctl iogpu.wired_limit_mb=12800` para la variante de 16 GB. Tambien publica builds MLX en 2,5, 3, 4, 6, 8 bits y bf16.
- Despliegue: llama.cpp (llama-server, con decodificacion especulativa via MTP), LM Studio, Ollama y variantes MLX en Mac. No se menciona vLLM ni TGI para GGUF.
- Latencia y throughput: no disponibles; la model card solo indica que la capa MTP se usa para "acelerar la decodificacion" sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Variante | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | BF16 original | Apache 2.0 (no confirmado) | Sin adaptador; peor en SWE-bench Pro (29,4 %) y Terminal-Bench 2.1 (44,7 %) |
| harness-hub/Qwen3.8-27B-hermes-adapted | 27,3 B | no disponible | LoRA sin fusionar (requiere `--lora`) | no disponible | Mismos beneficios de agente, pero no es un GGUF listo para llama.cpp |
| Qwen3.8-27B-hermes-adapted-GGUF (este) | 27,3 B | no disponible | GGUF con Q2-Q8 + mmproj | Apache 2.0 | Fusiona el LoRA, mantiene MTP y anade vision |

La comparativa con alternativas de progenie distinta (por ejemplo, Llama 3.3 70B o Mistral Large 2) no puede completarse porque no se proporciona informacion sobre esos modelos en el material disponible.

## Limitaciones y advertencias

- El adaptador LoRA se detuvo en el paso 160 de los 1000 planificados, por lo que no ha completado el ciclo de entrenamiento previsto; su comportamiento final puede diferir del que tendria una ejecucion completa.
- Las ganancias documentadas se refieren a tareas de agentes de ingenieria y terminal con thinking desactivado; no hay evidencia de mejores resultados en otras tareas (chat general, matematicas, etc.).
- No se especifica la longitud de contexto maxima soportada; conviene evitar prompts muy largos sin validar antes.
- El modelo hereda los sesgos y riesgos de alucinacion del Qwen3.8-27B base; no se publican evaluaciones especificas de seguridad ni alineacion del adaptador.
- Los ficheros Q2_QXL y Q3_K_XL presentan una tasa de coincidencia del 85,4 % y 91,5 % respecto a Q8_0, con degradacion apreciable en calidad: no son adecuados para tareas criticas en produccion.
- La cuantizacion Q3_K_M e IQ2_M se marcan como "ficheros antiguos": el autor recomienda Q3_K_XL e Q2_K_XL por ser mas pequenos y fieles al original.
- Las variantes de 16 GB requieren cerrar aplicaciones y limitar la longitud de prompt en Mac.
- El repositorio completo contempla 191,6 GB; conviene descargar solo los ficheros de la variante deseada.
- Licencia Apache 2.0 favorable a uso comercial, pero el origen del adaptador (harness-hub) y del modelo base deben verificarse independientemente antes de desplegar en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.8-27B
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Variantes MLX: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-2.5bit, https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-3bit, https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit, https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit, https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit, https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-bf16
