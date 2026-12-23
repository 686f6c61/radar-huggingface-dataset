# SlayerLab/Wroblex-1.7B-v0.2

## Resumen

Wroblex-1.7B-v0.2 es un checkpoint experimental de 1,73 mil millones de parametros especializado en derecho polaco, desarrollado por SlayerLab (Fabryka AI, Arkadiusz Slota). Se construye mediante ajuste fino supervisado de parametros completos sobre SlayerLab/Wrobel-1.7B-Preview, que a su vez deriva de LiquidAI/LFM3-1.7B-Base, y su objetivo es incorporar conocimiento estatutario en los propios pesos sin recuperacion externa (zero retrieval).

La propuesta tecnica es inusual: en lugar de depender de RAG sobre textos legales, el modelo memoriza la ubicacion de articulos concretos de 59 estatutos polacos extraidos de ISAP. El resultado principal de esta version es una mejora significativa de +19,2 pp en localizacion del articulo correcto en preguntas abiertas sin opciones, mientras que en el examen de acceso polaco de 449 preguntas se mantiene al nivel de la version anterior (252/449, 56,1%). Es relevante ahora como caso de estudio sobre hasta que punto un modelo pequeno puede almacenar conocimiento legal estructurado en pesos y como medirlo con controles de diferencia en diferencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (liquid, misma que el modelo base) |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (principal), ingles |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors |
| Modelo base | SlayerLab/Wrobel-1.7B-Preview (a su vez derivado de LiquidAI/LFM3-1.7B-Base) |
| Plantilla de chat | plantilla oficial LFM3 (igual que el base) |
| Tamano del repositorio | 3,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3 del base de LiquidAI, una familia de modelos de tipo liquid con codigo personalizado (`custom_code` en los tags) y soporte en la libreria transformers. No se proporcionan detalles adicionales sobre el numero de capas, dimensiones o mecanismo de atencion en la informacion disponible.

El entrenamiento consiste en una unica etapa de SFT de parametros completos desde SlayerLab/Wrobel-1.7B-Preview, ejecutada en una NVIDIA H200 (141 GB) en bf16, con 420 pasos (2 epocas) y 0,14 horas de reloj. Los datos combinan la receta de la version v0.1 con preguntas abiertas sinteticas generadas a partir de 59 estatutos polacos de ISAP. No se emplea recuperacion en inferencia. No se mencionan etapas de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en polaco e ingles con la plantilla oficial LFM3.
- Conocimiento legal polaco embebido en pesos: identificacion del articulo estatutario correcto a partir de una pregunta abierta, sin acceso a texto legal externo.
- Resolucion de preguntas tipo test con opciones A/B/C mediante puntuacion por log-verosimilitud de la letra de respuesta.
- Razonamiento basico sobre normas de los 59 estatutos incluidos en el entrenamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Localizacion de base legal en asistentes juridicos internos: dada una pregunta abierta ("indica la base legal"), el modelo devuelve el articulo correspondiente desde sus pesos, lo que permite generar un primer borrador de citacion que luego se valida contra la fuente oficial. Es adecuado porque la mejora medida de +19,2 pp se obtuvo precisamente en esta tarea sin recuperacion.
- Clasificacion y enrutado de consultas legales en un pipeline de atencion al ciudadano: el modelo puede mapear una consulta en polaco a un codigo o estatuto concreto antes de derivarla a un sistema de RAG o a un especialista humano, aprovechando el conocimiento de los 59 estatutos entrenados.
- Generacion de preguntas de examen y material de estudio juridico: sirve para producir enunciados de opcion multiple y preguntas abiertas sobre los estatutos cubiertos, dado que fue ajustado con preguntas abiertas sinteticas de esos mismos codigos.
- Pre-anotacion en tareas de extraccion de referencias normativas: en un corpus de documentos en polaco, el modelo puede proponer el articulo citado implícitamente para que un revisor humano confirme, reduciendo el trabajo manual en la revision.
- Prototipado de asistentes conversacionales legales en entornos de investigacion: con 1,73B de parametros y pesos safetensors, se puede desplegar en una sola GPU consumer para experimentar con plantillas LFM3 y evaluar el comportamiento de memorizacion.
- Evaluacion academica de memorizacion frente a recuperacion: el modelo sirve como objeto de estudio controlado (con sus controles de diferencia en diferencias y preguntas far-control) para investigar cuando conviene destilar conocimiento en pesos y cuando conviene usar RAG.
- Traduccion y adaptacion de terminologia juridica polaco-ingles en contextos acotados a los estatutos cubiertos, usando el soporte bilingue declarado.

## Benchmarks y rendimiento

Evaluacion en el examen de acceso polaco del 26.09.2026 (449 preguntas), protocolo con las tres opciones mostradas, puntuacion por log-verosimilitud de la letra promediada sobre tres rotaciones ciclicas, fp32, mismo codigo y prompt para todos los modelos y sin recuperacion:

| Metrica | Wroblex-1.7B-v0.1 | Wroblex-1.7B-v0.2 | Diferencia |
|---|---|---|---|
| Examen de acceso (449 preguntas) | 258/449 (57,5%) | 252/449 (56,1%) | -1,34 pp, IC 95% [-5,79, +3,12], p = 0,62 (48:54 discordantes, McNemar exacto) |
| Localizacion de articulo (preguntas cubiertas por el nuevo entrenamiento) | 4/63 | 17/63 | +19,2 pp (IC 95% +7,9 a +31,6; p unilateral = 0,0002, diferencia en diferencias) |
| Control far-control (315 preguntas de 21 codigos no cubiertos) | no disponible | no disponible | -3,5 pp con IC que incluye 0 (sin evidencia de olvido) |

No hay fila de Wroblex-1.7B-v0.2 en la tabla Post-Training Arena: IFEval y CodeSOTA no se han medido con el arnes de la arena (541 prompts a rep_pen 1,05 mas panel de 12 tareas). Los benchmarks generales (IFEval, ARC, etc.) no se volvieron a medir para v0.2; los valores de v0.1 estan en la model card de esa version.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,5 GB solo para pesos (1,73B parametros x 2 bytes), mas cache KV; el repositorio ocupa 3,5 GB en safetensors.
- VRAM estimada en cuantizacion de 8 bits: del orden de 1,8-2 GB para pesos; en 4 bits, alrededor de 1 GB. No se publican cuantizaciones oficiales del modelo.
- Entrenamiento de referencia: una sola NVIDIA H200 (141 GB) en bf16, 420 pasos en 0,14 horas de reloj.
- GPU recomendadas: el modelo cabe con holgura en GPUs consumer como RTX 4090 (24 GB), RTX 3090 (24 GB) o incluso RTX 4070 (12 GB) en bf16; en GPUs de 8 GB seria necesario cuantizar.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere `custom_code` por la arquitectura LFM3). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wroblex-1.7B-v0.2 | 1,73B | no disponible | SFT legal polaco, conocimiento en pesos | LFM Open License v1.0 (uso comercial condicionado a < 10 M USD de ingresos anuales) | Hugging Face, safetensors |
| Wroblex-1.7B-v0.1 | 1,73B | no disponible | Version previa de la misma receta | LFM Open License v1.0 | Hugging Face |
| Wrobel-1.7B-Preview | 1,73B | no disponible | Modelo base de la linea Wrobel | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-Base | 1,7B | no disponible | Modelo base generalista de LiquidAI | LFM Open License v1.0 | Hugging Face |

No se dispone de datos comparativos con otros modelos legales polacos (por ejemplo, PolishLawLLM) mas alla de la advertencia de contaminacion mencionada en la model card.

## Limitaciones y advertencias

- Advertencia de contaminacion: los datos supervisados incluyen preguntas de examenes del Ministerio de Justicia de 2017-2025; los benchmarks construidos con esos anos (por ejemplo, la parte de examen de PolishLawLLM) pueden solaparse con el entrenamiento y no deben usarse para medir este modelo.
- En el examen de acceso no hay ganancia significativa frente a v0.1: la mejora significativa de v0.2 se limita a la localizacion de articulos en preguntas abiertas.
- Los benchmarks generales (IFEval, ARC, etc.) no se volvieron a medir para v0.2; los valores disponibles son los de v0.1.
- Checkpoint de investigacion experimental: no constituye asesoramiento legal. Los estatutos cambian, el modelo no tiene acceso a la legislacion vigente y puede citar disposiciones obsoletas o incorrectas. Localizar un articulo de memoria no garantiza que su texto sea correcto.
- Problema de identidad: al preguntarle quien es en polaco, el modelo puede afirmar incorrectamente ser otro sistema.
- Restriccion de licencia: los pesos son una version modificada de LiquidAI/LFM3-1.7B-Base (via SlayerLab/Wrobel-1.7B-Preview) bajo LFM Open License v1.0. Segun la Seccion 5, el uso comercial solo esta licenciado si el usuario o su entidad juridica no supera el umbral de 10 millones de USD de ingresos anuales; por encima de ese umbral no esta licenciado.
- Cobertura limitada a 59 estatutos polacos de ISAP y a los idiomas polaco e ingles; fuera de ese ambito el conocimiento legal no esta garantizado.
- Riesgo de alucinacion en citas legales: el modelo puede generar referencias plausibles pero incorrectas, por lo que cualquier salida debe validarse contra la fuente oficial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha medido en el arnes de la Post-Training Arena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Wroblex-1.7B-v0.2
- Version anterior: https://huggingface.co/SlayerLab/Wroblex-1.7B-v0.1
- Modelo base de la linea: https://huggingface.co/SlayerLab/Wrobel-1.7B-Preview
- Modelo base original: LiquidAI/LFM3-1.7B-Base (referenciado en la model card, sin URL explicita)
- Licencia: archivo LICENSE en el repositorio del modelo (LFM Open License v1.0)
- Aviso de modificacion: archivo MODIFIED.txt en el repositorio del modelo
