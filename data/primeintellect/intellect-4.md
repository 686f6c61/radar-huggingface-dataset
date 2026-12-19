# PrimeIntellect/INTELLECT-4

## Resumen

INTELLECT-4 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por PrimeIntellect, con 284.000 millones de parametros totales y 13.000 millones activos por token. Se obtiene mediante post-entrenamiento (fine-tuning) del modelo base deepseek-ai/DeepSeek-V4-Flash-Base, por lo que hereda su arquitectura DeepSeek-V4-Flash y su ventana de contexto de 1 millon de tokens.

Su rasgo diferencial es que se ha entrenado de forma nativa como modelo de lenguaje recursivo (RLM): opera escribiendo codigo Python en un kernel persistente, invoca herramientas desde codigo, compacta su propio contexto para superar la ventana y delega subtareas a sub-agentes. Esto lo orienta especificamente al trabajo agentico de largo horizonte, y se recomienda usarlo con el arnes Prime Agent del propio autor.

Es relevante ahora porque combina un coste de inferencia bajo (13B parametros activos) con una ventana de 1M tokens y un entrenamiento orientado a agentes, publicado bajo licencia MIT y en precision MXFP8, lo que facilita su despliegue en entornos de produccion con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (DeepSeek-V4-Flash) |
| Parametros totales | 284B (284.334.567.511 segun metadatos del Hub) |
| Parametros activos | 13B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP8 (pesos publicados en MXFP8); variante BF16 disponible en repositorio separado |
| Idiomas soportados | Ingles (la model card lo indica con la etiqueta "en" y marca el dato como pendiente de confirmar) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | deepseek-ai/DeepSeek-V4-Flash-Base |
| Modalidad | Solo texto |
| Niveles de razonamiento | low, high, max |
| Libreria recomendada | vLLM |
| Tamano del repositorio | 296,3 GB |

## Arquitectura y entrenamiento

INTELLECT-4 es un transformer de tipo Mixture-of-Experts derivado de DeepSeek-V4-Flash. Mantiene el reparto de 284B parametros totales con 13B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso equivalente. La model card no detalla el numero de expertos, el numero de capas ni la composicion del dataset de pre-entrenamiento del modelo base.

El post-entrenamiento se ha realizado con las herramientas del propio autor: prime-rl (framework de reinforcement learning) y verifiers (entorno de verificacion de recompensas). El objetivo declarado es el trabajo agentico de largo horizonte, y el modelo se presenta como un RLM nativo: escribe Python en un kernel persistente, llama a herramientas desde codigo, compacta su contexto cuando se aproxima al limite de la ventana y delega subtareas a sub-agentes. Los pesos se publican en MXFP8, con una version BF16 en un repositorio aparte. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas como RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con soporte de niveles de esfuerzo de razonamiento configurables (low, high, max).
- Programacion en Python como mecanismo de accion: el modelo escribe codigo en un kernel persistente para ejecutar tareas.
- Invocacion de herramientas (tool calling) desde codigo, no solo mediante JSON estructurado.
- Compactacion autonoma de contexto para operar mas alla de la ventana de 1M tokens.
- Delegacion de subtareas a sub-agentes, con coordinacion multi-paso.
- Razonamiento de largo horizonte orientado a tareas agenticas complejas.
- Capacidad de trabajo en conocimiento general y tareas de codigo segun las evaluaciones publicadas.
- No soporta vision ni audio: la modalidad es solo texto.
- Requiere un renderizador personalizado del repositorio renderers; no incluye plantilla de chat Jinja.

## Casos de uso

- Automatizacion de tareas de desarrollo de software: el modelo puede ejecutar tareas de tipo SWE (resolucion de issues, edicion de repositorios) escribiendo y ejecutando codigo en un kernel persistente, lo que encaja con su puntuacion de 58,0 en DeepSWE 1.1 y 2,35 en SWE-sweep.
- Agentes de investigacion de largo horizonte: con 1M tokens de contexto y compactacion autonoma, puede mantener sesiones largas de recopilacion y sintesis de informacion sin perder el hilo.
- Orquestacion de sub-agentes: en pipelines donde una tarea principal se descompone en subtareas delegadas, el modelo puede actuar como coordinador que lanza y supervisa sub-agentes.
- Pipelines de CI/CD con tool calling: al invocar herramientas desde codigo Python, puede integrarse en flujos que consultan APIs, ejecutan tests o modifican ficheros de forma programatica.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar bases de codigo, informes o expedientes completos en una sola pasada, con la compactacion como respaldo.
- Asistentes tecnicos de conocimiento general: su puntuacion de 62,0% en conocimiento (segun el resumen de la model card) lo hace adecuado para tareas de consulta y redaccion tecnica en ingles.
- Evaluacion y generacion de codigo en produccion: los 13B parametros activos reducen el coste por token, lo que permite desplegarlo con vLLM en infraestructura moderada para tareas de codigo de alta frecuencia.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes, mayor es mejor; negrita = mejor de la fila, subrayado = segundo):

| Benchmark | INTELLECT-4 | GLM-5.3 Flash | DS-V4 Flash-0731 | Inkling 2 Small | Inkling 2 Mini | Beam 1.0 |
|---|---|---|---|---|---|---|
| Parametros activos/totales | 13B/284B | 18B/320B | 13B/284B | 17B/594B | 3,4B/26,4B | 23,4B/501B |
| DeepSWE 1.1 | 58,0 | 63,7 | 54,4 | 72,1 | 48,2 | 44,4 |
| SWE-sweep | 2,35 | 0,76 | 0,47 | no disponible | no disponible | no disponible |

Segun el resumen de la model card, INTELLECT-4 obtiene una puntuacion global media del 54,3%, 43,2% en codigo y 62,0% en conocimiento, evaluado en su arnes nativo RLM (Prime Agent) mientras los modelos comparados se ejecutan en sus arneses de produccion (Claude Code para GLM-5.3 Flash, DeepSeek Harness para DeepSeek-V4-Flash-0731, Pi para Inkling 2 y Beam 1.0). La tabla de benchmarks de la model card esta truncada en la informacion disponible, por lo que no se pueden recoger el resto de filas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 284B parametros totales en MXFP8 (aproximadamente 1 byte por parametro), los pesos ocupan del orden de 284 GB, mas la cache KV para el contexto. No cabe en GPU de consumo.
- GPU recomendadas: nodos multi-GPU de centro de datos (H100, H200, B200 o A100 de 80 GB en configuraciones multiples). No se dispone de cifras exactas de numero de GPU en la informacion proporcionada.
- GPU de consumo: no cabe en ninguna RTX de consumo con los pesos completos; no se ha publicado una version cuantizada a 4 bits en la informacion disponible.
- Opciones de despliegue: vLLM es la libreria indicada por el autor (etiqueta library_name: vllm). No se mencionan soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el modelo requiere el renderizador personalizado del repositorio renderers y no usa plantilla de chat Jinja, lo que condiciona la integracion en servidores de inferencia estandar.

## Comparativa con modelos similares

| Modelo | Parametros activos/totales | Contexto | DeepSWE 1.1 | SWE-sweep | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| INTELLECT-4 | 13B/284B | 1M | 58,0 | 2,35 | MIT | Hugging Face (MXFP8 y BF16) |
| DeepSeek-V4-Flash-0731 | 13B/284B | no disponible | 54,4 | 0,47 | no disponible | Hugging Face |
| GLM-5.3 Flash | 18B/320B | no disponible | 63,7 | 0,76 | no disponible | no disponible |
| Inkling 2 Small | 17B/594B | no disponible | 72,1 | no disponible | no disponible | no disponible |
| Beam 1.0 | 23,4B/501B | no disponible | 44,4 | no disponible | no disponible | no disponible |

DeepSeek-V4-Flash-0731 es la comparacion mas directa por compartir modelo base. INTELLECT-4 supera a DeepSeek-V4-Flash-0731 en DeepSWE 1.1 (58,0 frente a 54,4) y en SWE-sweep (2,35 frente a 0,47), aunque queda por detras de GLM-5.3 Flash e Inkling 2 Small en DeepSWE 1.1. La comparativa no es completamente homogenea: cada modelo se evalua en su arnes nativo, segun indica la model card.

## Limitaciones y advertencias

- Evaluacion no homogenea: INTELLECT-4 se evalua en Prime Agent y los rivales en sus arneses de produccion, por lo que las comparaciones deben interpretarse con cautela.
- Idioma: solo se declara ingles; la propia model card marca la lista de idiomas como pendiente de confirmar. No hay garantia de rendimiento en castellano.
- Renderizador propietario: no hay plantilla de chat Jinja; requiere el renderizador de renderers, lo que puede complicar el despliegue en servidores estandar.
- Dependencia del arnes: el comportamiento agentico (compactacion de contexto, sub-agentes) esta disenado para Prime Agent; fuera de ese arnes el rendimiento puede degradarse.
- Riesgo de alucinacion: no se publican tasas de alucinacion; como modelo generativo de texto, existe riesgo inherente, especialmente en tareas de conocimiento.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Coste de hardware: 284B parametros totales implican infraestructura multi-GPU de centro de datos; no es viable en GPU de consumo.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base DeepSeek-V4-Flash-Base, cuya licencia no se detalla en la informacion disponible.
- Datos incompletos: no se especifican datos de entrenamiento, numero de expertos, ni resultados completos de benchmarks (la tabla de la model card esta truncada).

## Enlaces

- Hugging Face: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Pesos BF16: https://huggingface.co/PrimeIntellect/INTELLECT-4-bf16
- Informe tecnico (PDF): https://www.primeintellect.ai/papers/intellect-4.pdf
- Blog: https://www.primeintellect.ai/blog/intellect-4
- Repositorio prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
- Repositorio verifiers: https://github.com/PrimeIntellect-ai/verifiers
- Arnes Prime Agent: https://github.com/PrimeIntellect-ai/prime-agent
- Renderizadores: https://github.com/PrimeIntellect-ai/renderers
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
