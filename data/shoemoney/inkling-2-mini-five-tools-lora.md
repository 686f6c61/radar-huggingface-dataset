# shoemoney/Inkling-2-Mini-five-tools-LoRA

## Resumen

Inkling-2-Mini-five-tools-LoRA es un adaptador LoRA publicado por el usuario shoemoney sobre el modelo base thinkingmachines/Inkling-2-Mini, orientado a tool calling y function calling en entornos de línea de comandos. El adaptador entrena en los pesos del modelo cinco herramientas de línea de comandos (entre ellas busqueda web, lectura de paginas, calculo de fechas y notas persistentes) que en el modelo original debian describirse mediante manuales extensos en el prompt. El resultado declarado por el autor es una reduccion del prompt inicial de 5.201 a 63 tokens y una mejora en la tasa de acierto en la seleccion de comandos.

La relevancia practica del adaptador reside en el ahorro de contexto y de latencia en llamadas en frio: segun el autor, el tiempo hasta el primer token en un Mac sin cache baja de 8,8 a 0,6 segundos, y el tiempo hasta tener un comando escrito baja de 12,3 a 2,8 segundos. El entrenamiento se realizo con la plataforma Tinker con un coste declarado de 2,29 dolares por ejecucion, lo que lo convierte en un ejemplo reproducible de especializacion de un modelo pequeno mediante LoRA.

El adaptador se distribuye en formato safetensors con licencia Apache 2.0, esta etiquetado unicamente en ingles y no registra descargas ni likes en el momento de la consulta. El repositorio ocupa 7,4 GB, un tamano que sugiere que incluye pesos del modelo base o artefactos adicionales mas alla del propio adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre thinkingmachines/Inkling-2-Mini) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini, con relacion de adaptador declarada en la model card (base_model_relation: adapter). No se proporcionan en la informacion disponible detalles sobre el rango del LoRA, los modulos objetivo, la arquitectura interna del modelo base ni el numero de parametros entrenables.

El entrenamiento se realizo sobre el dataset shoemoney/tools-in-the-weights y con la plataforma Tinker, con un coste declarado de 2,29 dolares por ejecucion. El autor reporta tres ejecuciones de entrenamiento con resultados de 108, 104 y 112 comandos correctos sobre 140 peticiones no vistas, frente a 102 y 103 del modelo base con los manuales en el prompt. La innovacion tecnica principal es el desplazamiento de la descripcion de herramientas desde el prompt hacia los pesos del modelo, lo que reduce el prompt inicial de 5.201 a 63 tokens (aproximadamente un 98,8% menos).

## Capacidades

- Generacion de texto en ingles con soporte de tool calling y function calling.
- Seleccion e invocacion de cinco herramientas de linea de comandos entrenadas en los pesos (busqueda web, lectura de paginas, calculo de fechas, notas persistentes y una quinta no detallada en la informacion disponible).
- Reduccion de llamadas innecesarias a herramientas: el autor reporta que el adaptador deja las herramientas sin usar en 60 y 57 de 60 peticiones que no las requieren, frente a 48 del modelo base.
- Ejecucion de comandos de terminal y generacion de comandos listos para ejecutar.
- Capacidad de responder sin invocar herramientas cuando la peticion no lo requiere.
- No se documentan capacidades de vision, audio, razonamiento multi-paso explicito ni modo de pensamiento.

## Casos de uso

- Agentes locales de escritorio: el adaptador permite que un agente que consulta noticias, busca en la web, lee paginas y gestiona notas arranque con 63 tokens de prompt en lugar de 5.201, lo que reduce la latencia en llamadas en frio de 8,8 a 0,6 segundos en un Mac sin cache.
- Automatizacion de tareas programadas: para ejecuciones periodicas (varias veces al dia) donde el prompt no permanece en cache entre llamadas, el ahorro de contexto y de tiempo de arranque es directamente proporcional al numero de invocaciones.
- Generacion de comandos de shell: el modelo produce comandos de terminal listos para ejecutar; el autor reporta 108 aciertos sobre 140 peticiones no vistas frente a 102 del modelo base con manuales.
- Asistentes de consulta de fecha y hora: una de las cinco herramientas entrenadas calcula fechas, lo que evita que el modelo tenga que razonar sobre la fecha actual a partir del prompt.
- Sistemas de memoria ligera: la herramienta de notas persistentes permite mantener contexto entre sesiones sin reinyectar el historial completo en cada llamada.
- Evaluacion de tecnicas de especializacion: el adaptador sirve como caso reproducible de entrenamiento LoRA de bajo coste (2,29 dolares por ejecucion) para comparar rendimiento entre herramientas en prompt frente a herramientas en pesos.
- Despliegue en entornos con presupuesto de contexto ajustado: al eliminar los manuales del prompt, el espacio disponible para el historial de conversacion aumenta en mas de 5.000 tokens por llamada.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion propia del autor, no de benchmarks estandar.

| Metrica | Modelo base con manuales en prompt | Adaptador LoRA |
|---|---|---|
| Tokens de prompt inicial | 5.201 | 63 |
| Tiempo hasta primer token (Mac, sin cache) | 8,8 s | 0,6 s |
| Tiempo hasta comando escrito (Mac) | 12,3 s | 2,8 s |
| Comandos correctos sobre 140 peticiones no vistas | 102 y 103 | 108, 104 y 112 (tres ejecuciones) |
| Peticiones sin herramienta resuelta sin invocarla (sobre 60) | 48 | 60 y 57 |
| Coste de entrenamiento | no aplica | 2,29 dolares por ejecucion |

El propio autor advierte que las diferencias de acierto (108 frente a 102) son pequenas y podrian explicarse por azar, y que la mayor parte de la ventaja proviene de una sola herramienta. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 7,4 GB, lo que sugiere que puede cargarse en GPU consumer de 8 GB o mas si el modelo base se cuantiza, pero no se confirma en la informacion disponible.
- GPU recomendadas: no disponible. El autor reporta mediciones en un Mac, sin especificar modelo de chip ni memoria.
- Cabe en GPU consumer: no confirmado; el tamano del repositorio (7,4 GB) es compatible con GPUs de 8-12 GB en cuantizacion de 4 bits, pero es una estimacion no verificada.
- Opciones de despliegue: el autor distribuye un script de instalacion (setup.sh) en el repositorio de GitHub tools-in-the-weights; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,6 segundos hasta el primer token y 2,8 segundos hasta comando escrito en un Mac sin cache, segun el autor.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos alternativos de la misma categoria, ya que la informacion proporcionada no incluye especificaciones del modelo base ni de adaptadores equivalentes.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-five-tools-LoRA | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de tool calling | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor reconoce que el adaptador inventa opciones de comando ocasionalmente y que una de las cinco herramientas empeoro su rendimiento tras el entrenamiento.
- Las diferencias de acierto frente al modelo base (108 frente a 102 sobre 140 peticiones) son pequenas y el propio autor admite que podrian deberse al azar; la mayor parte de la ventaja proviene de una sola herramienta.
- El modelo solo esta etiquetado en ingles; no se documenta soporte multilingue.
- El adaptador esta especializado en cinco herramientas concretas; no se documenta su comportamiento con herramientas distintas de las entrenadas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en dominios ajenos a las herramientas entrenadas ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan las condiciones del modelo base thinkingmachines/Inkling-2-Mini, que podrian imponer restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion externa de la comunidad.
- El despliegue documentado se limita a un script de instalacion en macOS; no hay soporte documentado para servidores Linux, contenedores ni APIs compatibles con OpenAI.

## Enlaces

- Hugging Face: https://huggingface.co/shoemoney/Inkling-2-Mini-five-tools-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/shoemoney/tools-in-the-weights
- Repositorio GitHub: https://github.com/shoemoney/tools-in-the-weights
- Video comparativo: https://github.com/shoemoney/tools-in-the-weights/blob/main/docs/media/side-by-side.mp4
- Libro del autor (AI Memory): https://shoemoneybooks.com
