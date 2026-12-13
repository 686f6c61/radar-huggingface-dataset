# Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated-GGUF

## Resumen

oathbreaker-qwen4-35b-a3b-abliterated-GGUF es una cuantizacion GGUF de 4 bits del modelo oathbreaker-qwen4-35b-a3b-abliterated, una version del Qwen4-35B-A3B de Alibaba a la que el desarrollador Oathbreaker-AI ha aplicado una tecnica de "abliteration" para eliminar los mecanismos de rechazo (refusals) del modelo original. El proceso se realizo con la herramienta Oathburn sobre la infraestructura de Oathbreaker Cloud y se distribuye bajo licencia Apache 2.0, la misma del modelo base.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 55.518.065.792 parametros totales (segun los safetensors publicados) y un nombre comercial que indica 35B de parametros con 3B activos por token, lo que lo situa en la categoria de modelos MoE eficientes en inferencia. La abliteration reduce los rechazos de 91 a 1 sobre 100 prompts reservados, con una divergencia KL de 0,34 sobre prompts inocuos, segun las metricas del autor.

La relevancia actual del modelo radica en que ofrece una alternativa sin filtros de rechazo para casos de uso donde el modelo original declina responder, manteniendo la arquitectura y capacidades del Qwen4-35B-A3B. El fichero publicado es exclusivamente de texto: el encoder de imagen no esta incluido en este GGUF, aunque hay cuantizaciones de la comunidad que anaden entrada de imagen mediante ficheros mmproj.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun nomenclatura del modelo base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (55,5B) segun safetensors; nombre comercial 35B |
| Parametros activos | 3B (indicado en el nombre del modelo, A3B) |
| Longitud de contexto | no disponible (el comando de ejemplo usa -c 32768, pero no se especifica el maximo del modelo) |
| Tipos de cuantizacion | Q4_K_M en el repo oficial; comunidad: Q2_K (25,2 GB) a Q8_0 (59,4 GB), IQ1_S (19,8 GB) a Q6_K (51,0 GB) con imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de un modelo derivado de Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts de 55,5B parametros totales y 3B activos por token. La innovacion principal respecto al modelo base es la abliteration: una tecnica de edicion de pesos que elimina la direccion de rechazo del espacio de activaciones, reduciendo la tasa de refusals de 91/100 a 1/100 en prompts reservados, con una divergencia KL de 0,34 sobre prompts inocuos medida sobre el modelo BF16 completo antes de la conversion a GGUF.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base. El proceso de abliteration se realizo con la herramienta Oathburn sobre Oathbreaker Cloud. La cuantizacion Q4_K_M fue generada con una build de llama.cpp b13019 o superior, que es el requisito minimo para soportar Qwen 4.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, incluidas instrucciones que el modelo base rechaza.
- Razonamiento multi-paso y sesiones de agente largas, segun la model card del autor.
- Tool calling y function calling, probado en sesiones de agente largas segun la model card.
- Compatibilidad con servidores OpenAI-compatible via llama-server, integrable en agentes de codigo como OpenCode o Hermes.
- Capacidades de codigo y agentes de programacion, mencionadas como caso de uso principal en la API hospedada del autor.
- Entrada de imagen no incluida en este fichero; disponible en cuantizaciones de la comunidad mediante ficheros mmproj.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de codigo autonomos: el modelo puede integrarse en herramientas como OpenCode o Hermes mediante el servidor OpenAI-compatible de llama-server, y su entrenamiento orientado a tool calling permite ejecutar tareas de edicion y refactorizacion multi-paso en sesiones largas.
- Generacion de codigo sin restricciones de rechazo: util en pipelines donde el modelo base declina generar ciertos patrones (por ejemplo, exploits de seguridad en entornos de pruebas controlados), gracias a la abliteration que reduce los refusals a 1/100.
- Asistencia conversacional multi-turno local: con 32.768 tokens de contexto en la configuracion de ejemplo y ejecucion en un Mac de 64 GB o una GPU de 48 GB, permite desplegar un asistente privado sin dependencia de APIs externas.
- Investigacion sobre alineacion y seguridad: la metrica de divergencia KL de 0,34 sobre prompts inocuos y la tasa de refusals permiten estudiar el efecto de la abliteration sobre el comportamiento del modelo en tareas de red-teaming.
- Procesamiento de texto por lotes en hardware de gama alta: el formato GGUF Q4_K_M de 35,5 GB cabe en GPUs de 48 GB o en Macs con 64 GB de memoria unificada, lo que facilita el despliegue en estaciones de trabajo sin cluster.
- Desarrollo de herramientas de analisis de contenido sensible: al no rechazar instrucciones, puede emplearse en clasificacion y analisis de textos que el modelo base declinaria procesar, siempre con las salvaguardas legales correspondientes.
- Prototipado rapido con cuantizaciones ligeras: las cuantizaciones IQ1_S (19,8 GB) de la comunidad permiten probar el modelo en hardware mas modesto antes de escalar a la version Q4_K_M.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B | Este modelo |
|---|---|---|
| Refusals (de 100 prompts reservados) | 91 | 1 |
| Divergencia KL en prompts inocuos | 0 (por definicion) | 0,34 |

Estas metricas fueron medidas sobre el modelo BF16 completo antes de la conversion a GGUF, segun la model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 35,5 GB para la cuantizacion Q4_K_M; entre 19,8 GB (IQ1_S) y 59,4 GB (Q8_0) para las cuantizaciones de la comunidad.
- GPU recomendadas: tarjetas con 48 GB o mas de VRAM, como A100 80GB, H100 o RTX 6000 Ada. No cabe en RTX 4090 (24 GB) en la version Q4_K_M.
- Mac: funciona en equipos con 64 GB de memoria unificada o mas.
- Opciones de despliegue: llama.cpp b13019 o superior (requisito para Qwen 4), llama-server con API OpenAI-compatible, Ollama y LM Studio cuando sus builds incluyan soporte de Qwen 4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| oathbreaker-qwen4-35b-a3b-abliterated-GGUF | 55,5B totales / 3B activos | no disponible | Apache 2.0 | Abliterated, 1/100 refusals, GGUF Q4_K_M |
| Qwen4-35B-A3B (modelo base) | 55,5B totales / 3B activos | no disponible | Apache 2.0 | 91/100 refusals, sin abliteration |
| Oathbreaker API (checkpoint hospedado) | no disponible | no disponible | no disponible | Checkpoint abliterated distinto, servido como API de pago |

No se dispone de datos de benchmarks estandar para comparar el rendimiento con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El modelo sigue instrucciones que el modelo base rechaza; el autor declara que el usuario es responsable del uso y del cumplimiento legal en su jurisdiccion.
- La abliteration puede degradar capacidades generales; la divergencia KL de 0,34 sobre prompts inocuos indica un cambio medible respecto al modelo base, aunque el autor no publica benchmarks estandar.
- Este fichero es solo de texto: el encoder de imagen no esta incluido. Para entrada de imagen hay que usar las cuantizaciones de la comunidad con ficheros mmproj.
- Requiere llama.cpp b13019 o superior; Ollama y LM Studio solo funcionaran cuando sus builds incluyan soporte de Qwen 4.
- Los datos de idiomas soportados no estan disponibles, por lo que no se puede garantizar un rendimiento multilingue equilibrado.
- Las cuantizaciones de la comunidad (mradermacher) no han sido probadas por el autor y las metricas publicadas corresponden al modelo BF16.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la eliminacion de rechazos puede aumentar la generacion de contenido no verificado en dominios sensibles.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de rechazo traslada al desplegador la responsabilidad sobre el contenido generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Oathburn: https://github.com/Oathbreaker-AI/oathburn
- Oathbreaker Cloud: https://oathbreaker.ai/cloud
- API hospedada: https://oathbreaker.ai/models/qwen4-35b-a3b-abliterated
- Comparativa de APIs sin censura: https://oathbreaker.ai/compare/uncensored-llm-api-providers
- Cuantizaciones estaticas de la comunidad: https://huggingface.co/mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-GGUF
- Cuantizaciones imatrix de la comunidad: https://huggingface.co/mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-i1-GGUF
