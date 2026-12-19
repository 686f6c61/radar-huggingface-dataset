# PrimeIntellect/INTELLECT-4-BF16

## Resumen

INTELLECT-4 es un modelo de lenguaje de arquitectura Mixture-of-Experts desarrollado por PrimeIntellect, con 284.000 millones de parametros totales y 13.000 millones activos por token. Se trata de un ajuste fino (post-entrenamiento) del modelo base DeepSeek-V4-Flash-Base, orientado de forma nativa a trabajo agentico de largo horizonte mediante un paradigma de modelo de lenguaje recursivo (RLM, Recursive Language Model).

El modelo ejecuta acciones escribiendo codigo Python en un kernel persistente: invoca herramientas desde codigo, compacta su propio contexto para operar mas alla de la ventana nominal y delega subtareas a sub-agentes. Esta disenado para funcionar dentro de Prime Agent, el arnes RLM del propio autor, y soporta tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`).

Su relevancia actual radica en que combina una ventana de contexto de 1 millon de tokens con un regimen de post-entrenamiento basado en aprendizaje por refuerzo (prime-rl, verifiers) especificamente disenado para tareas agenticas sostenidas, bajo licencia MIT y en precision BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (DeepSeek-V4-Flash) |
| Parametros totales | 284B (284.334.567.511 segun metadatos del Hub) |
| Parametros activos | 13B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | BF16 (version publicada); existe variante MXFP8 en el repositorio del autor |
| Idiomas soportados | Ingles (la model card marca `en` con un TODO de confirmacion) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |
| Modelo base | deepseek-ai/DeepSeek-V4-Flash-Base |
| Libreria / motor | vLLM |
| Modalidad | Solo texto |
| Esfuerzos de razonamiento | low, high, max |
| Arnes recomendado | Prime Agent (RLM nativo) |
| Renderer | Renderer propio del repo `renderers`; sin plantilla Jinja de chat |
| Tamano del repositorio | 568,8 GB |

## Arquitectura y entrenamiento

INTELLECT-4 es un transformer de tipo Mixture-of-Experts heredado de DeepSeek-V4-Flash-Base, con 284B parametros totales y 13B activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. El post-entrenamiento se realizo con las herramientas del propio autor: `prime-rl` para el entrenamiento por refuerzo y `verifiers` para el diseno y verificacion de entornos de recompensa. La model card etiqueta el modelo como `agentic` y `reinforcement-learning`, y lo describe como un RLM entrenado de forma nativa.

La innovacion principal es el paradigma RLM: el modelo actua escribiendo Python en un kernel persistente, llama a herramientas desde codigo, compacta su propio contexto para superar la ventana de 1M tokens y delega subtareas a sub-agentes. Incluye tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`) y se distribuye con un renderer propio en lugar de una plantilla Jinja de chat. No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el detalle de las fases de RLHF/DPO.

## Capacidades

- Generacion de texto en ingles con razonamiento de multiples niveles (`low`, `high`, `max`).
- Ejecucion de codigo Python en un kernel persistente como mecanismo primario de accion.
- Invocacion de herramientas desde codigo (tool calling programatico).
- Compactacion autonoma de contexto para operar mas alla de la ventana de 1M tokens.
- Delegacion de subtareas a sub-agentes (orquestacion multi-agente).
- Razonamiento agentico de largo horizonte, con enfasis en tareas de ingenieria de software y trabajo de conocimiento.
- Encaje nativo en el arnes Prime Agent (RLM).
- Capacidades multilingues: solo ingles declarado, con nota de confirmacion pendiente en la model card.
- No dispone de vision ni audio (modalidad solo texto).

## Casos de uso

- Ingenieria de software agentica: el modelo puede resolver tareas de reparacion y barrido de repositorios (evaluado en DeepSWE 1.1 y SWE-sweep) escribiendo y ejecutando codigo en un kernel persistente, lo que le permite iterar sobre el estado del repositorio sin perder el hilo entre pasos.
- Agentes de larga duracion con contexto masivo: gracias a la ventana de 1M tokens y a la compactacion autonoma de contexto, es adecuado para sesiones que acumulan historial extenso sin reiniciar el estado.
- Orquestacion de sub-agentes: el modelo puede descomponer una tarea en subtareas y delegarlas a sub-agentes, util en pipelines de automatizacion complejos donde cada subtarea requiere su propio contexto.
- Automatizacion de trabajo de conocimiento: la model card reporta un 62,0 % en la categoria de knowledge work, lo que lo hace candidato para flujos de analisis y documentacion asistida.
- Integracion en pipelines de CI/CD: al invocar herramientas desde codigo, puede conectarse a utilidades de compilacion, tests y despliegue dentro de un arnes agentico.
- Investigacion en aprendizaje por refuerzo agentico: al estar entrenado con `prime-rl` y `verifiers` y publicarse bajo MIT, sirve como punto de partida reproducible para experimentos de RL sobre agentes.
- Despliegue en servidores con vLLM: la libreria declarada es vLLM, lo que facilita su integracion en infraestructura de inferencia existente.

## Benchmarks y rendimiento

Los resultados publicados se obtuvieron ejecutando INTELLECT-4 en su arnes RLM nativo y el resto de modelos en sus arneses de produccion (Claude Code para GLM-5.3 Flash, DeepSeek Harness para DeepSeek-V4-Flash-0731, Pi para Inkling 2 y Beam 1.0), todos con su ajuste de razonamiento mas alto. Las puntuaciones son porcentajes salvo indicacion contraria.

| Benchmark | INTELLECT-4 | GLM-5.3 Flash | DS-V4 Flash-0731 | Inkling 2 Small | Inkling 2 Mini | Beam 1.0 |
|---|---|---|---|---|---|---|
| Parametros activos / totales | 13B/284B | 18B/320B | 13B/284B | 17B/594B | 3,4B/26,4B | 23,4B/501B |
| DeepSWE 1.1 | 58,0 | 63,7 | 54,4 | 72,1 | 48,2 | 44,4 |
| SWE-sweep | 2,35 | 0,76 | 0,47 | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

La model card resume el rendimiento global en 54,3 % de media, 43,2 % en codigo y 62,0 % en trabajo de conocimiento, y presenta una grafica de frontera de Pareto de puntuacion media frente a coste de inferencia para seis modelos. El extracto disponible de la tabla esta truncado tras la fila SWE-sweep, por lo que no constan el resto de benchmarks ni los valores completos de todos los competidores.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 568,8 GB de pesos, por lo que se necesitan del orden de 600 GB o mas de memoria agregada para cargar el modelo completo.
- GPU recomendadas: nodos multi-GPU de clase H100 o A100 de 80 GB (por ejemplo, 8x H100 80 GB cubren los pesos en BF16). No cabe en una GPU de consumo como la RTX 4090 (24 GB).
- Posibilidad en consumer GPU: no en BF16; solo seria viable con cuantizacion agresiva y descarga de expertos a CPU/SSD, algo no documentado en la informacion disponible.
- Opciones de despliegue: vLLM es la libreria declarada. Existe una variante MXFP8 publicada por el autor en el repositorio `PrimeIntellect/INTELLECT-4`, que reduce el requisito de memoria.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de integracion: el modelo no usa plantilla Jinja de chat; requiere el renderer propio del repo `renderers` y se recomienda el arnes Prime Agent.

## Comparativa con modelos similares

| Modelo | Parametros activos/totales | Contexto | DeepSWE 1.1 | SWE-sweep | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| INTELLECT-4 | 13B/284B | 1M tokens | 58,0 | 2,35 | MIT | Hugging Face (BF16 y MXFP8) |
| DeepSeek-V4-Flash-0731 | 13B/284B | no disponible | 54,4 | 0,47 | no disponible | no disponible en el extracto |
| GLM-5.3 Flash | 18B/320B | no disponible | 63,7 | 0,76 | no disponible | no disponible en el extracto |
| Inkling 2 Small | 17B/594B | no disponible | 72,1 | no disponible | no disponible | no disponible en el extracto |
| Beam 1.0 | 23,4B/501B | no disponible | 44,4 | no disponible | no disponible | no disponible en el extracto |

DeepSeek-V4-Flash-0731 es la comparacion mas directa porque comparte modelo base con INTELLECT-4. En el extracto disponible, INTELLECT-4 supera a DeepSeek-V4-Flash-0731 en DeepSWE 1.1 (58,0 frente a 54,4) y en SWE-sweep (2,35 frente a 0,47), y queda por detras de GLM-5.3 Flash e Inkling 2 Small en DeepSWE 1.1. No se dispone de datos de contexto ni de licencia de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un ajuste fino de DeepSeek-V4-Flash-Base, hereda los del modelo base, no detallados aqui.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; en tareas agenticas de largo horizonte el riesgo de acumulacion de errores es relevante y conviene verificar las acciones ejecutadas.
- Idioma: solo se declara ingles, y la propia model card incluye un TODO para confirmar los idiomas soportados; el rendimiento en castellano no esta garantizado.
- Contexto: la ventana nominal es de 1M tokens, pero el modelo depende de la compactacion de contexto para superarla; el comportamiento fuera de ese regimen no esta documentado.
- Licencia: MIT, permisiva para uso comercial, pero conviene revisar las condiciones del modelo base DeepSeek-V4-Flash-Base, no incluidas en la informacion proporcionada.
- Integracion: no hay plantilla Jinja de chat; usar un renderer distinto al propio puede degradar el comportamiento.
- Evaluacion: los resultados se obtuvieron en el arnes nativo del autor (Prime Agent) mientras los competidores se evaluaron en sus arneses de produccion, lo que introduce un sesgo de comparacion que la propia model card reconoce.
- Repositorio muy grande (568,8 GB) y con muy pocas descargas y likes en el momento de la consulta; el ecosistema de terceros alrededor del modelo es limitado.
- No se dispone de datos de latencia, throughput ni de requisitos de memoria para la variante MXFP8 en la informacion proporcionada.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- Hugging Face (MXFP8): https://huggingface.co/PrimeIntellect/INTELLECT-4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Informe tecnico (PDF): https://www.primeintellect.ai/papers/intellect-4.pdf
- Blog: https://www.primeintellect.ai/blog/intellect-4
- prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
- verifiers: https://github.com/PrimeIntellect-ai/verifiers
- Prime Agent: https://github.com/PrimeIntellect-ai/prime-agent
- renderers: https://github.com/PrimeIntellect-ai/renderers
