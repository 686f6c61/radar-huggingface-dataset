# rusty20080/zaya1.5-8b-openseeker-react

## Resumen
ZAYA1.5-8B OpenSeeker ReAct es un adaptador LoRA (y sus cuantizaciones GGUF) publicado por el usuario rusty20080 sobre el modelo base Zyphra/ZAYA1.5-8B-Diffusion. El objetivo concreto del ajuste fino es convertir un modelo que ya emitía una primera llamada de herramienta válida en un agente capaz de completar bucles ReAct multironda con las herramientas `search(query: string[])` y `visit(url, goal)`, consumiendo resultados y terminando con una respuesta final en el formato nativo de tool calling de ZAYA en modo sin razonamiento.

El adaptador se entrenó sobre el conjunto PolarSeeker/OpenSeeker-v1-Data durante 250 pasos con LoRA de rango 16 (alfa 32) dirigido a capas de atención y expertos. El artefacto de referencia, `full-r0`, se fusionó con el modelo base en bf16 y se exportó como GGUF Q8_0 con los tokens de marca de herramienta parcheados. Según la model card, el modelo base respondía 0/6 y 0/12 preguntas en pruebas ReAct en vivo, mientras que `full-r0` responde 5/6 y 12/12, y 66/72 (92%) en un conjunto de 72 preguntas, con 9/72 coincidencias exactas y 23/72 correctas según juez LLM.

Es relevante ahora para quien necesite agentes de búsqueda locales y privados sin depender de API externas, ejecutables con llama-server o mediante el adaptador PEFT directo sobre la arquitectura ZAYA1.5. El repositorio ocupa 29,3 GB e incluye cuatro cuantizaciones GGUF, pesos safetensors del adaptador, scripts de evaluación y parcheo, y checksums.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Zyphra/ZAYA1.5-8B-Diffusion) con adaptador LoRA PEFT |
| Parametros totales | No disponible de forma verificada; el recuento de parametros del repositorio no esta verificado |
| Parametros activos | No disponible (no se indica que el modelo sea MoE en la informacion disponible) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona cuantizaciones de contexto de 16k (`ctx16k` pool) en experimentos de entrenamiento |
| Tipos de cuantizacion | Q8_0 (8,87 GiB), Q6_K (6,89 GiB), Q5_K_M (6,03 GiB), Q4_K_M (5,23 GiB); adaptador PEFT en safetensors (216 MB) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA), GGUF (cuantizaciones) |

## Arquitectura y entrenamiento
El modelo parte de Zyphra/ZAYA1.5-8B-Diffusion y aplica un adaptador LoRA de rango 16, alfa 32, con objetivos en capas de atencion y expertos (segun los tags, la captura indica "attention + experts"). El entrenamiento uso el conjunto PolarSeeker/OpenSeeker-v1-Data con el pool `prepared-r0` de 1600 muestras de entrenamiento mas 400 de validacion, 250 pasos, 287 minutos de ejecucion en total y una perdida de entrenamiento de 0,941.

La innovacion clave documentada no es aprender la primera llamada de herramienta (el modelo base ya lo hace bien), sino el resto del bucle ReAct: consumir resultados de herramienta, decidir cuando detenerse y escribir una respuesta final en un formato aceptado, ademas de ajustarse al estilo de respuesta de OpenSeeker. Como resultado, sobre el conjunto retenido de 60 filas y 21.945 tokens supervisados, la entropia cruzada cae de 2,1721 a 0,8866 nats por token (-59%). Adicionalmente, el modelo ajustado emplea menos busquedas y menos tiempo para completar: 91 busquedas y 8 visitas en 333 s frente a las 216 busquedas y 3 visitas en 621 s del base en el mismo conjunto de 6 preguntas.

## Capacidades
- Generacion de texto conversacional y agentes de razonamiento ReAct multironda.
- Tool calling y function calling en el formato nativo de ZAYA, con herramientas `search(query: string[])` y `visit(url, goal)`.
- Cierre de bucles de agente: consumo de resultados, decision de parada y emision de respuesta final.
- Respuesta a preguntas multironda con salto multiple (multi-hop QA) en ingles y chino.
- Modo sin razonamiento (reasoning-off) mediante `chat_template_kwargs.enable_thinking=false`, compatible con el modelo base.
- Cuantizacion GGUF lista para llama.cpp y llama-server, con tokens de marca de herramienta parcheados a USER_DEFINED.
- Compatibilidad PEFT para carga del adaptador sobre el modelo base en bf16.

## Casos de uso
- Atencion al cliente automatizada: un agente que recibe preguntas, invoca `search` para recuperar documentos y `visit` para profundizar en la fuente y redacta una respuesta final en multironda, con el formato de tool calling nativo de ZAYA.
- Agentes de busqueda privados y locales: despliegue sobre llama-server sin salida a internet, util para organizaciones que no pueden enviar consultas a API externas.
- Investigacion documental multi-hop: respondiendo preguntas que exigen encadenar varias busquedas y visitas a URLs, gracias a la capacidad de terminar bucles ReAct que el base no tenia.
- Integracion en pipelines de automatizacion de tareas web acotadas: el modelo emite llamadas `search`/`visit` estructuradas que un orquestador puede interpretar y ejecutar de forma controlada.
- Evaluacion de agentes ReAct en investigacion: el repositorio incluye scripts y logs de evaluacion que permiten reproducir pruebas en vivo sobre conjuntos retenidos de 6, 12 y 72 preguntas.
- Asistentes de busqueda para entornos academicos en ingles y chino: cubre consultas bilingues en ambitos donde se dispone de indice local o API de busqueda propia.
- Prototipado de tools con cuantizacion Q4_K_M: ejecucion rapida en equipos de 8 a 16 GB de VRAM o en CPU con offload para validar el comportamiento del agente antes de pasar a Q8_0.

## Benchmarks y rendimiento

Comparativa de `full-r0` frente al modelo base en la informacion proporcionada:

| Prueba | Base ZAYA1.5-8B-Diffusion | full-r0 (adaptador) |
|---|---|---|
| Entropia cruzada en retenido (60 filas, 21.945 tokens) | 2,1721 nats/token | 0,8866 nats/token (-59%) |
| First-tool gate, 25 muestras, greedy, sin thinking, 1.024 tokens | 25/25 validas, 18/25 coincidencia, 0 truncadas | 25/25 validas, 18/25 coincidencia, 2 truncadas |
| ReAct en vivo, 6 preguntas retenidas, temp 0,6 / top_p 0,95 / 16 rondas | 0/6 respuestas finales, 0 correctas, 216 busquedas, 3 visitas, 621 s | 5/6 finales, 1/6 exacta, 91 busquedas, 8 visitas, 333 s |
| ReAct en vivo, 12 preguntas retenidas, mismas condiciones | 0/12 finales, 0 correctas, 313 busquedas, 4 visitas, 700 s | 12/12 finales, 2/12 exactas, juez 2/12 |
| ReAct en vivo, 72 preguntas retenidas (24q + 48q) | no ejecutado (el base nunca emite respuesta final) | 66/72 finales (92%), 9/72 exactas (12,5%), 23/72 correctas por juez LLM (32%) |

Candidatos adicionales del periodo de mejora de 96 horas (todos peores en calidad combinada que `full-r0`):

| Tag | Pool / cambio | Muestras / pasos | Runtime | Train loss | CE retenido | First-tool gate | ReAct en vivo |
|---|---|---|---|---|---|---|---|
| pilot-ans | ans pool | 1600+400 / 80 | 75 min | 0,996 | 0,9067 | 25/25 · 18/25 · 3 | 6q: juez 2/6, finales 5/6 |
| pilot-ctx16k | ctx16k pool | 1600+400 / 80 | 76 min | 1,010 | 0,9133 | 25/25 · 18/25 · 5 | 6q: juez 2/6, finales 3/6 |
| full-r0 | prepared-r0 | 1600+400 / 250 | 287 min | 0,941 | 0,8866 | 25/25 · 18/25 · 2 | 72q: juez 23/72, exactas 9/72, finales 66/72 |

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

## Requisitos de hardware
- GGUF Q8_0 (8,87 GiB): referencia casi sin perdida; requiere tipicamente GPU con al menos 12-16 GB de VRAM; apto para A100, H100, RTX 4090, RTX 4080 o superiores.
- GGUF Q6_K (6,89 GiB): alta calidad, viable en GPUs de 10-12 GB.
- GGUF Q5_K_M (6,03 GiB): equilibrado, viable en GPUs de 8-10 GB.
- GGUF Q4_K_M (5,23 GiB): opcion por defecto para GPUs pequenas de 8 GB o setups con offload parcial en CPU.
- Adaptador PEFT en safetensors (216 MB) exige cargar el modelo base ZAYA1.5-8B-Diffusion en bf16, con requisitos de memoria de ese modelo no detallados en la informacion disponible.
- Despliegue recomendado: llama-server / llama.cpp para GGUF; PEFT (transformers) para cargar el adaptador; no se documentan configuraciones especificas para vLLM, Ollama ni TGI.
- Rendimiento medido en la model card: 91 busquedas, 8 visitas y 333 s para resolver 6 preguntas retenidas; 216 busquedas y 621 s para el base sin completar. No se publica throughput de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ReAct | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZAYA1.5-8B OpenSeeker ReAct (`full-r0`) | no disponible verificado | no disponible explicitado | 66/72 finales (92%), 23/72 juez (32%) | Apache 2.0 | Hugging Face, GGUF y PEFT |
| Base Zyphra/ZAYA1.5-8B-Diffusion | no disponible | no disponible | 0/6, 0/12 finales (no termina) | no disponible en la informacion | Hugging Face (modelo base) |
| pilot-ans (adaptador interno) | no disponible | no disponible | 6q: finales 5/6, juez 2/6 | Apache 2.0 | Repositorio del mismo autor (no destacado como artefacto principal) |

Otros modelos comparables de la misma categoria (agentes de busqueda ReAct de ~8B) no estan documentados en la informacion proporcionada. No disponible.

## Limitaciones y advertencias
- Precision baja en preguntas multihop dificiles: 9/72 coincidencias exactas apenas (12,5%) y solo 23/72 correctas segun juez LLM (32%); el 92% de finales emitidos no garantiza respuestas correctas.
- El muestreo importa: la model card advierte que usar decoding greedy (temperatura 0) hace que el modelo ajustado entre en bucles repitiendo consultas de busqueda. Configuracion recomendada: temperatura 0,6, top_p 0,95 y `chat_template_kwargs.enable_thinking=false`.
- Los GGUF del repositorio llevan los cuatro tokens de marca de herramienta ZYPHRA parcheados a USER_DEFINED; usar pesos no parcheados puede romper el tool calling nativo.
- Los tokens 101-104 de herramienta deben coincidir con la convencion del modelo base; cambios de tokenizador pueden invalidar el formato.
- En los 72 conjuntos retenidos se puede repetir sin problema, pero en casos fuera de distribucion el comportamiento del bucle ReAct puede degradarse.
- El conjunto de entrenamiento se baso en datos de polar/openseeker en ingles y chino; no hay evidencia de generalizacion a otros idiomas.
- El modelo es un adaptador sobre Zyphra/ZAYA1.5-8B-Diffusion; las restricciones de licencia del modelo base deben verificarse antes de uso comercial, aunque el adaptador se publica con Apache 2.0.
- Los resultados de evaluacion se basan en conjuntos retenidos pequenos (6, 12 y 72 preguntas) y en un juez LLM, no en benchmarks publicos estandarizados.

## Enlaces
- Hugging Face: https://huggingface.co/rusty20080/zaya1.5-8b-openseeker-react
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Dataset de entrenamiento: https://huggingface.co/datasets/PolarSeeker/OpenSeeker-v1-Data
