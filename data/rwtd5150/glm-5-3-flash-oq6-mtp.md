# rwtd5150/GLM-5.3-Flash-oQ6-mtp

## Resumen

GLM-5.3-Flash-oQ6-mtp es una cuantizacion de 6 bits del modelo multimodal zai-org/GLM-5.3-Flash, publicada por el usuario rwtd5150. El modelo base lo desarrolla Z.ai (Zhipu AI) y esta orientado a tareas de image-text-to-text, es decir, conversacion multimodal con entrada de texto e imagen. Esta version concreta emplea el formato oQ de oMLX, una cuantizacion afin con tamano de grupo 64 y bits mixtos asignados por tensor, y conserva y cuantiza el bloque MTP (multi-token prediction) para habilitar decodificacion especulativa sin configuracion adicional.

El interes practico de esta ficha esta en que es una de las pocas distribuciones publicas de un GLM-5.3-Flash cuantizado para Apple Silicon con soporte nativo de MTP. Con 321.323 millones de parametros totales y un contexto declarado de 1.048.576 tokens, el modelo esta pensado para maquinas con memoria unificada muy grande: los pesos ocupan aproximadamente 246 GB, por lo que el minimo realista es un equipo de 256 GB y se recomienda 512 GB para contexto largo con cache KV.

La relevancia ahora mismo es doble: por un lado, permite ejecutar un modelo de clase frontera en hardware de escritorio de Apple (Mac Studio M3 Ultra) con throughput medido; por otro, sirve como referencia de como empaquetar decodificacion especulativa MTP en un checkpoint cuantizado sin romper la compatibilidad con clientes OpenAI. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal (image-text-to-text) con cabeza MTP para decodificacion especulativa; familia glm5_next |
| Parametros totales | 321.323.031.390 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | oQ6 (afin, group size 64, bits mixtos por tensor); bloque MTP cuantizado incluido |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint oQ para oMLX) |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base zai-org/GLM-5.3-Flash, un transformer multimodal de la familia glm5_next que acepta texto e imagen como entrada y genera texto. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no estan reproducidos aqui, por lo que se marcan como no disponibles.

La innovacion tecnica de este checkpoint es la conservacion y cuantizacion del bloque MTP (multi-token prediction). Al mantener esa cabeza dentro del checkpoint cuantizado, la decodificacion especulativa funciona directamente con el runtime, sin necesidad de un modelo borrador separado. La cuantizacion oQ aplica cuantizacion afin con tamano de grupo 64 y asigna precision mixta por tensor segun el perfil oQ6 de oMLX, de modo que las capas mas sensibles retienen mas bits. Los componentes de vision se conservan, por lo que la entrada multimodal sigue operativa tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text); los componentes de vision se mantienen en el checkpoint cuantizado.
- Decodificacion especulativa mediante la cabeza MTP integrada, activa por defecto en oMLX v0.7 o superior.
- Servido a traves de API compatible con OpenAI, lo que facilita integrarlo con clientes y SDK existentes.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base GLM-5.3-Flash; no se detallan en la model card de la cuantizacion.
- Soporte de tool calling y agentes: no documentado explicitamente en esta model card; debe verificarse contra el modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos con imagenes intercaladas: gracias al contexto de 1.048.576 tokens, se pueden procesar informes, contratos o expedientes completos junto con sus figuras y tablas en una sola pasada, sin trocear el material.
- Asistente local en Mac Studio para equipos de investigacion: el modelo cabe en 512 GB de memoria unificada y se sirve con oMLX mediante API compatible con OpenAI, lo que permite montar un endpoint privado sin depender de la nube.
- Prototipado de pipelines multimodales: al conservar la vision y el MTP, sirve para validar arquitecturas de decodificacion especulativa y de entrada imagen-texto en Apple Silicon antes de pasar a produccion.
- Evaluacion comparativa de cuantizaciones: con throughput medido entre 41,4 y 70,6 tok/s en decodificacion segun la longitud de prefill, es util para estudiar el compromiso entre precision, memoria y latencia en formatos oQ.
- Generacion asistida sobre capturas o diagramas: la entrada image-text-to-text permite describir, resumir o extraer informacion de imagenes tecnicas en flujos de documentacion.
- Investigacion sobre decodificacion especulativa: el bloque MTP cuantizado y funcional permite medir la ganancia real de la decodificacion especulativa en un modelo de 321.000 millones de parametros sin necesidad de entrenar un draft model.
- Servicio interno de chat con contexto largo: con TTFT de aproximadamente 259 s a 131.072 tokens de prefill, encaja en escenarios de procesamiento por lotes o sesiones donde la latencia inicial es tolerable a cambio de contexto masivo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Si incluye mediciones de throughput en Mac Studio M3 Ultra (512 GB de memoria unificada), oMLX v0.7.3, MTP activado, valores por defecto del servidor, 256 tokens generados y media de 3 ejecuciones:

| Prefill (tokens) | Prefill tok/s | Decode tok/s |
|---|---|---|
| 1024 | 486,0 | 41,4 |
| 4096 | 560,1 | 43,2 |
| 32768 | 521,6 | 50,7 |
| 131072 | 505,3 | 70,6 |

El prefill se mantiene practicamente plano entre 486 y 505 tok/s (pico de 560 a 4096 tokens), mientras que la decodificacion sube con la longitud de contexto, de 41,4 a 70,6 tok/s. El coste del contexto largo se concentra en el TTFT: unos 259 s con 131.072 tokens de prefill.

## Requisitos de hardware

- Memoria: pesos de aproximadamente 246 GB; se requiere un minimo de 256 GB de memoria unificada y se recomienda 512 GB para contexto largo mas cache KV.
- Hardware medido: Mac Studio M3 Ultra con 512 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles para este formato; el checkpoint oQ esta pensado para Apple Silicon y el runtime oMLX.
- GPU de consumo: no cabe en ninguna GPU consumer convencional por el tamano de los pesos.
- Despliegue: oMLX v0.7 o posterior, con soporte de checkpoints oQ y MTP; exposicion mediante API compatible con OpenAI. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no estan documentados para este formato.
- Latencia y throughput: 486-560 tok/s en prefill y 41,4-70,6 tok/s en decodificacion segun la tabla anterior; TTFT de aproximadamente 259 s a 131.072 tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa se marca como no disponible. Como referencia cualitativa, el unico punto de comparacion documentado es el propio modelo base zai-org/GLM-5.3-Flash, del que esta cuantizacion hereda arquitectura, contexto y licencia, pero del que no se detallan parametros, contexto ni rendimiento en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| GLM-5.3-Flash-oQ6-mtp | 321.323.031.390 | 1.048.576 | MIT | safetensors (oQ) |
| zai-org/GLM-5.3-Flash (base) | no disponible | no disponible | MIT | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 6 bits con bits mixtos puede degradar la calidad respecto al modelo base; no se publican evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion inherente a los modelos generativos; no hay datos especificos de este checkpoint.
- Sesgos conocidos: no documentados en la model card; deben evaluarse contra el modelo base.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue sin verificacion.
- Requisito de hardware muy restrictivo: 256 GB minimo de memoria unificada y 512 GB recomendados; no es desplegable en GPU consumer ni en la mayoria de servidores convencionales.
- Dependencia de runtime: requiere oMLX v0.7 o superior con soporte de oQ y MTP; otros motores de inferencia no estan soportados de forma documentada.
- TTFT elevado en contexto largo (unos 259 s a 131.072 tokens), lo que limita su uso interactivo en esos regimenes.
- La licencia MIT se hereda del modelo base; conviene revisar el repositorio upstream para los terminos completos y cualquier restriccion adicional de uso comercial.
- El modelo tiene 228 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria todavia escasa.

## Enlaces

- Checkpoint cuantizado: https://huggingface.co/rwtd5150/GLM-5.3-Flash-oQ6-mtp
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
