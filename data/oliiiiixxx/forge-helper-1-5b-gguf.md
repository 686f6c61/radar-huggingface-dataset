# oliiiiixxx/forge-helper-1.5b-gguf

## Resumen

Forge Helper es un modelo de lenguaje conversacional de pequeno tamano (1.500 millones de parametros) afinado a partir de Qwen2.5-1.5B-Instruct y publicado por el usuario oliiiiixxx en Hugging Face. Se trata de un asistente especializado y de proposito muy concreto: responder preguntas sobre el videojuego de Roblox "The Forge" dentro de la aplicacion Forge Recipes, ejecutandose en el propio dispositivo del usuario. No es un modelo de proposito general, sino un ajuste fino orientado a un dominio cerrado con un comportamiento muy controlado.

El modelo se distribuye exclusivamente en formato GGUF (cuantizacion Q4_K_M recomendada) para facilitar su inferencia local en hardware modesto. La version principal, `forge-helper-v6.gguf`, ha sido entrenada para responder unicamente a partir de los hechos que la aplicacion le proporciona, admitir "no lo se" cuando no dispone de informacion y utilizar los ultimos turnos de la conversacion como contexto.

Su relevancia radica en el caso de uso: demuestra como un modelo base pequeno y abierto (Qwen2.5-1.5B-Instruct, Apache-2.0) puede adaptarse mediante ajuste fino a una tarea acotada con metricas de evaluacion explicitas (94,0% de numeros exactos y 98,0% de respuestas correctas de "no lo se" en el conjunto de test reservado). La licencia del modelo derivado es CC BY-SA 3.0, heredada del contenido de la wiki utilizado en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (version recomendada); GGUF |
| Idiomas soportados | no disponible (la model card esta en ingles) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros desarrollado por Alibaba Qwen bajo licencia Apache-2.0. Sobre esa base se ha realizado un ajuste fino supervisado orientado a una tarea especifica: responder preguntas sobre el juego The Forge a partir de los hechos que la aplicacion recupera y le inyecta en el contexto. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no es arquitectonica sino de comportamiento: el modelo esta entrenado para ceñirse a los hechos proporcionados, rechazar responder cuando no dispone de informacion ("I don't know") y aprovechar los ultimos turnos de la conversacion. Existe una version anterior (`forge-helper.gguf`) entrenada con texto completo, mientras que la version v6 se entrena con el enfoque de "responder solo desde los hechos consultados". Los datos de entrenamiento incluyen texto adaptado de The Forge Roblox Wiki (forge-roblox.fandom.com), licenciada CC BY-SA 3.0, motivo por el cual el modelo se comparte bajo la misma licencia.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a preguntas y respuestas sobre el videojuego The Forge.
- Respuesta fundamentada en hechos: el modelo esta disenado para contestar solo a partir de la informacion que la aplicacion le proporciona en el contexto.
- Gestion de la incertidumbre: entrenado para responder "no lo se" en lugar de inventar cuando no dispone de datos.
- Uso del contexto conversacional: aprovecha los ultimos turnos del chat para mantener coherencia en la conversacion.
- Ejecucion en dispositivo (on-device) gracias a su tamano reducido y su formato GGUF cuantizado.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente dentro de la aplicacion Forge Recipes: el modelo responde en tiempo real a preguntas de los jugadores sobre recetas y mecanicas del juego, ejecutandose localmente en el dispositivo del usuario sin depender de un servidor.
- Consulta de datos del juego con contexto inyectado: la aplicacion recupera los hechos relevantes y los pasa al modelo, que responde ceñido a esa informacion y evita alucinaciones, gracias al entrenamiento especifico para responder solo desde los hechos consultados.
- Atencion de preguntas fuera de dominio: el modelo esta entrenado para decir "no lo se" cuando la consulta no se cubre con los datos disponibles, lo que reduce respuestas erroneas en produccion.
- Conversaciones multi-turno breves: utiliza los ultimos turnos del chat para resolver preguntas de seguimiento, adecuado para sesiones de ayuda dentro de la app.
- Despliegue en hardware de consumo: al ser un modelo de 1,5B en Q4_K_M, puede ejecutarse en equipos modestos o moviles mediante runtimes ligeros, lo que lo hace viable para una app distribuida a usuarios finales.
- Prototipo de referencia para ajuste fino de dominio: sirve como ejemplo de como adaptar Qwen2.5-1.5B-Instruct a un dominio cerrado con metricas de evaluacion explicitas (precision numerica y tasa de rechazo correcta).

## Benchmarks y rendimiento

La model card reporta resultados en el conjunto de test reservado (held-out) para la version `forge-helper-v6.gguf`:

| Metrica | Resultado |
|---|---|
| Numeros exactos | 94,0% |
| Respuestas correctas de "no lo se" | 98,0% |
| Rechazos incorrectos | 1,2% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 1,5B en Q4_K_M ocupa aproximadamente 1 GB de pesos; con overhead de contexto y runtime, se estima en torno a 1,5-2,5 GB de memoria, aunque esta cifra no esta confirmada en la informacion disponible.
- GPU recomendadas: no disponible. Por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, asi como en GPUs integradas o dispositivos moviles con runtime adecuado.
- Cabe en GPU de consumo: si, por el tamano del modelo y el formato GGUF.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Forge Helper 1.5B (este) | 1,5B | no disponible | GGUF | CC BY-SA 3.0 | Asistente especializado en The Forge |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | no disponible | safetensors, GGUF | Apache-2.0 | Modelo generalista conversacional |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible | safetensors, GGUF | Apache-2.0 | Modelo generalista mas ligero |
| Llama 3.2 1B Instruct | 1,2B | no disponible | safetensors, GGUF | Llama 3.2 Community License | Modelo generalista ligero |

Nota: los datos de contexto y rendimiento de los modelos comparados no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: esta afinado para The Forge y no debe usarse como asistente generalista.
- Riesgo de respuestas erroneas: la propia model card advierte que las respuestas pueden ser incorrectas y recomienda verificarlas en el juego.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados; el entrenamiento y la model card estan en ingles.
- Licencia CC BY-SA 3.0: es una licencia copyleft que obliga a compartir las obras derivadas bajo la misma licencia y exige atribucion; conviene revisar las implicaciones para uso comercial antes de integrarlo en productos propietarios.
- Procedencia del contenido: los datos de entrenamiento incluyen texto adaptado de una wiki de fans (CC BY-SA 3.0), lo que condiciona la licencia del modelo derivado.
- Sin datos de evaluacion estandar: no hay benchmarks publicos que permitan comparar su calidad general frente a otros modelos.
- Versionado ambiguo: coexisten dos versiones (`forge-helper.gguf` y `forge-helper-v6.gguf`) con enfoques de entrenamiento distintos; debe elegirse explicitamente la v6 para el comportamiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oliiiiixxx/forge-helper-1.5b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- The Forge Roblox Wiki (fuente de datos de entrenamiento): https://forge-roblox.fandom.com
