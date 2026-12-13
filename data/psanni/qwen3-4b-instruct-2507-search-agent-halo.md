# PSanni/Qwen3-4B-Instruct-2507-search-agent-halo

## Resumen

Qwen3-4B-Instruct-2507-search-agent-halo es un ajuste fino del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, especializado en busqueda agentica multi-hop sobre una coleccion documental. Lo desarrolla el usuario PSanni para la competicion White Circle Halo (pista `ft-hf`, con Modal como partner), y su proposito es distinto al de un modelo conversacional al uso: dado un enunciado de pregunta multi-salto, el agente ejecuta hasta 10 turnos de herramientas (`search`, `read`, `report`) y devuelve una lista ordenada de documentos que responden a la pregunta, no una respuesta en prosa.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507 (4.022.468.096 parametros) y se entrena exclusivamente con aprendizaje por refuerzo: GRPO asincrono de Halo con perdida CISPO y ajuste fino completo, durante 50 pasos de 32 preguntas x 8 rollouts sobre 2 GPU H100 en Modal. El reward combina NDCG, F2 o recall@k contra los parrafos de soporte de referencia, mas terminos menores de formato y longitud.

Su relevancia es doble: por un lado demuestra que el RL puro sobre un modelo de 4B puede mejorar de forma sustancial una tarea de recuperacion (NDCG 0,4033 a 0,6003 en validacion de MuSiQue), y por otro documenta un flujo completo de entrenamiento y evaluacion reproducible con corpus e indice publicados. La licencia Apache 2.0 facilita su reutilizacion comercial, aunque su utilidad practica esta ligada al harness y al corpus concretos con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507), ajustado con RL para uso como agente de recuperacion |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; la receta de servicio recomienda `--max-model-len 16384` y `max_tokens` de 2048 por respuesta |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos en safetensors sin variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 8,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, sin modificaciones estructurales: el cambio es de comportamiento, no de topologia. El entrenamiento es exclusivamente por refuerzo, sin fase supervisada adicional documentada. Se usa Halo async GRPO con perdida CISPO y ajuste fino completo de los pesos, en 50 pasos con lotes de 32 preguntas y 8 rollouts por pregunta, ejecutado sobre 2 GPU H100 en Modal. La funcion de recompensa puntua el ranking reportado contra los parrafos de soporte de referencia, con NDCG, F2 o recall@k seleccionados por pregunta, mas terminos pequenos de formato y longitud.

La innovacion tecnica esta en el bucle agente: el modelo aprende una politica de hasta 10 turnos que alterna busqueda y lectura antes de emitir un informe final con documentos ordenados. El dataset de entrenamiento es PSanni/halo-search-agent-musique, derivado de MuSiQue (preguntas de 2 a 4 saltos), y el retriever asociado es Qwen3-Embedding-0.6B. La evaluacion usa temperatura 0,7, top_p 1,0, max_tokens 2048 por respuesta y 10 turnos, con separacion estricta entre preguntas de entrenamiento y de evaluacion.

## Capacidades

- Recuperacion agentica multi-hop: resuelve preguntas que requieren encadenar varias busquedas sobre una coleccion documental.
- Uso de herramientas (`search`, `read`, `report`) dentro de un bucle de hasta 10 turnos.
- Emision de rankings de documentos ordenados por relevancia, en lugar de respuestas en prosa.
- Razonamiento multi-paso orientado a la planificacion de consultas y a la seleccion de evidencia.
- Integracion con vLLM mediante tool calling con parser `hermes` y `--enable-auto-tool-choice`.
- Como modelo de chat plano se comporta como el modelo base Qwen3-4B-Instruct-2507; las capacidades conversacionales heredadas (generacion de texto, codigo, matematicas) no se han evaluado de forma especifica tras el ajuste.
- Capacidades multilingues: no documentadas para este ajuste.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Busqueda documental multi-hop en bases de conocimiento internas: el agente descompone una pregunta compleja en consultas sucesivas, lee fragmentos y devuelve los documentos de soporte ordenados, lo que encaja en flujos de investigacion legal, auditoria o compliance donde la trazabilidad a la fuente es obligatoria.
- Construccion de pipelines RAG con etapa de recuperacion agentica: en lugar de un unico retrieval top-k, el modelo decide cuando buscar de nuevo y cuando leer, mejorando el recall en preguntas que cruzan varios documentos; se integraria como planificador de recuperacion delante de un generador.
- Asistentes de investigacion bibliografica: dado un enunciado de investigacion, el agente localiza los parrafos relevantes de una coleccion de articulos y devuelve la lista priorizada para revision humana.
- Evaluacion y benchmarking de retrievers: el harness publicado (`search_agent/eval_search.py`) permite medir NDCG de un retriever concreto sobre MuSiQue, util para comparar embeddings o indices antes de desplegarlos en produccion.
- Prototipado rapido de agentes de busqueda en hardware modesto: con 4B parametros y despliegue en vLLM cabe en una sola GPU de gama alta de consumo o profesional, lo que abarata la experimentacion frente a agentes basados en modelos de 70B o superiores.
- Educacion e investigacion sobre RL para agentes: el repositorio documenta la receta completa (GRPO asincrono, CISPO, recompensas de ranking) y sirve como caso de estudio reproducible para quienes investigan ajuste por refuerzo en tareas de recuperacion.
- Filtrado y triaje de expedientes: en corpus grandes donde una pregunta exige reunir evidencias dispersas, el agente puede priorizar documentos para revision manual reduciendo el coste de lectura.

## Benchmarks y rendimiento

Evaluacion sobre 769 preguntas de validacion de MuSiQue no vistas (2 a 4 saltos), NDCG del ranking reportado, media de 3 semillas de evaluacion, temperatura 0,7, top_p 1,0, max_tokens 2048, 10 turnos:

| Modelo | NDCG |
|---|---|
| Qwen3-4B-Instruct-2507 (base) | 0,4033 |
| Qwen3-4B-Instruct-2507-search-agent-halo | 0,6003 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros). La mejora de NDCG es de aproximadamente 0,197 puntos absolutos sobre el modelo base en la misma tarea y harness.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16 los 4.022 millones de parametros ocupan aproximadamente 8 GB de pesos, mas cache KV; con `--max-model-len 16384` conviene reservar entre 16 y 24 GB. En cuantizacion de 8 bits se reduciria a unos 4-5 GB de pesos y en 4 bits a unos 2,5-3 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: para el ajuste fino completo el autor uso 2 GPU H100. Para inferencia con vLLM son adecuadas A100, H100, L40S o RTX 4090; una RTX 4090 de 24 GB deberia bastar para bf16 con contexto de 16K.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y previsiblemente en RTX 3090 (24 GB); en tarjetas de 16 GB requeriria cuantizacion o reducir la longitud de contexto.
- Opciones de despliegue: vLLM con `--enable-auto-tool-choice --tool-call-parser hermes --max-model-len 16384` es la via documentada; el tag `text-generation-inference` sugiere compatibilidad con TGI, y al ser safetensors es convertible a GGUF para llama.cpp u Ollama, aunque no se publican conversiones oficiales.
- Latencia y throughput: no disponibles en la informacion proporcionada. La latencia efectiva dependera del numero de turnos (hasta 10) y de la latencia del retriever externo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | NDCG en MuSiQue | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-search-agent-halo | 4,02B | no disponible (receta a 16K) | Agente de recuperacion por RL | 0,6003 | Apache 2.0 |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible en esta ficha | Chat general | 0,4033 | Apache 2.0 |
| Alternativas de agente de busqueda de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos publicados es contra su modelo base. No se dispone de resultados de otros agentes de recuperacion en la misma evaluacion, por lo que la comparativa externa queda como no disponible.

## Limitaciones y advertencias

- Entrenado y medido sobre un unico corpus (parrafos de MuSiQue) y un unico retriever (Qwen3-Embedding-0.6B); el rendimiento fuera de ese dominio no esta caracterizado.
- Reporta documentos, no respuestas: no debe usarse como generador de respuestas finales sin una etapa posterior.
- Depende del harness concreto (herramientas y prompts del entorno `search_agent`); como modelo de chat plano se comporta como el base, de modo que las ganancias desaparecen fuera de ese bucle.
- Entrenamiento con una sola semilla; la varianza entre ejecuciones no esta cuantificada.
- Riesgo de alucinacion en la seleccion de documentos: el ranking puede incluir referencias plausibles pero no presentes en el corpus si el agente no valida los identificadores devueltos por `search`.
- Sesgos conocidos: no documentados; al derivar de Qwen3-4B-Instruct-2507 hereda los sesgos del modelo base, no evaluados en esta ficha.
- Limitaciones de contexto e idioma: la model card no declara idiomas soportados ni longitud de contexto nativa; la receta de servicio fija 16K y la evaluacion usa 2048 tokens por respuesta, lo que puede truncar lecturas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la competicion White Circle Halo y del dataset MuSiQue antes de un despliegue productivo.
- Para produccion: anadir validacion de los identificadores de documento devueltos, limites de turnos y timeouts sobre el retriever; el bucle de 10 turnos multiplica la latencia y el coste por consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PSanni/Qwen3-4B-Instruct-2507-search-agent-halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/PSanni/halo-search-agent-musique
- Repositorio de codigo con el entorno `search_agent` y `search_agent/eval_search.py`: no disponible como enlace directo en la informacion proporcionada
- Paper o blog del entrenamiento: no disponible
- Demo: no disponible
