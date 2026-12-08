# THU-KEG/IdeaReward-Llama

## Resumen

IdeaReward-Llama es un modelo de recompensa (reward model) de 8 000 millones de parametros desarrollado por el grupo THU-KEG (Universidad de Tsinghua) para evaluar la calidad de ideas de investigacion generadas por modelos de lenguaje. Se construye mediante ajuste fino supervisado de `meta-llama/Llama-3.1-8B-Instruct` sobre el conjunto de datos de preferencias IdeaReward, y devuelve una puntuacion escalar por secuencia de entrada en lugar de texto generado.

El modelo acompana al articulo "IdeaReward: Benchmarking and Training Reward Models for Research Idea Generation" (arXiv:2611.36487) y esta pensado para integrarse en pipelines de RLHF o de seleccion de candidatos (best-of-N) dentro de sistemas que generan propuestas cientificas. No es un modelo generativo de proposito general: su funcion es ordenar o puntuar ideas segun preferencias humanas aprendidas.

Su relevancia actual radica en que cubre un nicho poco atendido, la evaluacion automatica de ideas de investigacion, y lo hace reutilizando la arquitectura de reward model de OpenRLHF sobre una base Llama 3.1 de licencia comunitaria. La libreria declarada es `openrlhf` y los pesos se distribuyen en formato `safetensors` con una cabeza `score`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de regresion escalar (`score`), segun la arquitectura de reward model de OpenRLHF |
| Parametros totales | 7 504 928 768 (7,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama-3.1-8B-Instruct, no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el modelo base Llama 3.1 es multilingue) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Tamano del repositorio | 15,0 GB |
| Libreria | openrlhf |
| Descargas / likes | 139 / 2 |

## Arquitectura y entrenamiento

IdeaReward-Llama parte de Llama-3.1-8B-Instruct, un transformer decoder-only denso de 7,5 B de parametros, y sustituye la cabeza de lenguaje por una cabeza de regresion escalar (`score`) siguiendo la implementacion de reward model de OpenRLHF. El modelo se carga mediante la API `get_llm_for_sequence_regression(..., model_type="reward")` y devuelve un unico valor de recompensa por secuencia. El repositorio incluye la plantilla de chat del tokenizer.

El entrenamiento se realizo sobre el conjunto de datos de preferencias IdeaReward, descrito en el articulo y publicado como `THU-KEG/IdeaRewardTrain`, con evaluacion en `THU-KEG/IdeaRewardBench`. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas adicionales como DPO o RLHF sobre el reward model; esos datos deben consultarse en el paper. No se documentan innovaciones arquitectonicas propias mas alla del uso de la cabeza de recompensa sobre la base Llama.

## Capacidades

- Puntuacion escalar de ideas de investigacion: asigna un reward unico por secuencia, util para ordenar candidatos.
- Modelo de decision (decision model): pensado para seleccionar entre multiples ideas generadas por otro LLM (best-of-N, filtrado).
- Integracion con RLHF: puede emplearse como reward model en pipelines de OpenRLHF para optimizar un generador de ideas.
- Soporte de plantilla de chat: incluye el chat template del tokenizer, por lo que acepta entradas en formato conversacional.
- Multilingue: no declarado explicitamente; hereda las capacidades del modelo base Llama 3.1, pero no se confirma en la informacion disponible.
- No genera texto: no es un modelo instructivo ni de chat; no soporta tool calling, function calling ni razonamiento multi-paso por si mismo.
- Sin capacidades de vision ni audio documentadas.

## Casos de uso

- Seleccion de ideas en generacion cientifica: dado un lote de N propuestas generadas por un LLM, puntuar cada una con IdeaReward-Llama y quedarse con las de mayor reward, mejorando la calidad media del output sin reentrenar el generador.
- Reward model en RLHF para generacion de ideas: integrar el modelo en OpenRLHF como funcion de recompensa para optimizar un modelo generador de propuestas de investigacion mediante PPO u otro algoritmo.
- Filtrado de datasets sinteticos: usar las puntuaciones para descartar ideas de baja calidad antes de incluirlas en un corpus de entrenamiento o en un banco de propuestas.
- Evaluacion automatica de sistemas generativos: comparar distintos LLM generadores de ideas midiendo el reward medio de sus outputs sobre un mismo conjunto de prompts.
- Apoyo a la revision cientifica interna: emplear la puntuacion como senal de triaje en comites o programas que reciben muchas propuestas y necesitan priorizar revision humana.
- Investigacion sobre reward models: servir como baseline reproducible para estudiar sesgos, calibracion y alineacion de reward models en dominios cientificos, dado que el paper y los datasets son publicos.
- Experimentos de best-of-N en produccion de contenido cientifico: combinar el generador con este reward model para mejorar la calidad de propuestas en herramientas de asistencia a la investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo (arXiv:2611.36487) y al dataset `THU-KEG/IdeaRewardBench` para los detalles de evaluacion, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15 GB solo para pesos, mas overhead de activaciones y contexto; en la practica se recomienda 24 GB o mas.
- Cuantizacion: no se publican variantes cuantizadas; habria que generarlas manualmente (por ejemplo, con herramientas de cuantizacion sobre safetensors), lo que reduciria los requisitos a unos 5-8 GB en 4-8 bits.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 con secuencias no muy largas; en GPUs de 16 GB requeriria cuantizacion.
- Opciones de despliegue: carga nativa via OpenRLHF (`get_llm_for_sequence_regression`); al ser un reward model con cabeza de regresion, no es directamente compatible con vLLM, TGI o llama.cpp sin adaptacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaReward-Llama (THU-KEG) | 7,5 B | no disponible | Reward model para ideas de investigacion | llama3.1 | Hugging Face, 139 descargas |
| Llama-3.1-8B-Instruct (Meta) | 8 B | 128 K (segun model card de Meta) | Modelo generativo instructivo | llama3.1 | Amplia, muy usado |
| Reward models genericos de OpenRLHF | variable | variable | Reward model general para RLHF | variable | Repositorios OpenRLHF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, proposito y licencia.

## Limitaciones y advertencias

- Las puntuaciones deben tratarse como senales de apoyo a la decision, no como juicios autoritativos sobre el valor de una idea de investigacion (asi lo advierte el propio autor).
- Riesgo de sesgo: al entrenarse sobre preferencias humanas del dataset IdeaReward, puede heredar sesgos de los anotadores y favorecer estilos o areas de investigacion sobrerrepresentadas.
- Riesgo de alucinacion y de sobreajuste al dominio: el modelo esta especializado en ideas de investigacion; su uso fuera de ese dominio no esta validado.
- No es un modelo generativo: no debe emplearse para producir texto, responder preguntas ni como asistente conversacional.
- Idiomas no declarados: se desconoce el rendimiento en castellano u otros idiomas distintos del ingles.
- Contexto maximo no documentado en la model card; conviene verificar en el paper antes de usarlo con secuencias largas.
- Licencia llama3.1: el uso comercial esta sujeto a los terminos de la Llama 3.1 Community License, que incluyen restricciones (por ejemplo, para entidades con mas de 700 millones de usuarios mensuales) y obligaciones de atribucion.
- Requiere la libreria OpenRLHF y su API especifica; no es plug-and-play con frameworks de inferencia estandar.
- Comunidad pequena (2 likes, 139 descargas): poca validacion externa y escaso soporte.

## Enlaces

- Hugging Face: https://huggingface.co/THU-KEG/IdeaReward-Llama
- Paper: https://arxiv.org/pdf/2611.36487
- Codigo: https://github.com/THU-KEG/IdeaReward
- Dataset de entrenamiento: https://huggingface.co/datasets/THU-KEG/IdeaRewardTrain
- Dataset de evaluacion: https://huggingface.co/datasets/THU-KEG/IdeaRewardBench
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- OpenRLHF: https://github.com/OpenRLHF/OpenRLHF
