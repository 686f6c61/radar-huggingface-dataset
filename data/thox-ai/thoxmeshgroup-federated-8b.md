# Thox-ai/ThoxMeshGroup-Federated-8B

## Resumen

ThoxMeshGroup-Federated-8B es un paquete de distribucion publicado por Thox-ai sobre los pesos del modelo base Qwen/Qwen3-8B de Alibaba. El autor declara explicitamente que no ha entrenado los pesos: el repositorio contiene unicamente el empaquetado (Modelfile, manifiesto y un "THOX Knowledge Pack", version v0.1) junto con un perfil de sistema del denominado "THOX Work MeshGroup Model Kit". El modelo se distribuye en formato GGUF cuantizado Q4_K_M de 5,23 GB y esta pensado para ejecucion local en dispositivos THOX (ThoxMini y ThoxClip, con placa Allwinner A733 y 12 GB de RAM) mediante Ollama.

El problema que aborda es el despliegue local-first en entornos empresariales con hardware modesto: el paquete incluye configuracion de contexto a 32.768 tokens y ajustes orientados a uso de herramientas (function calling) y a respuestas "grounded" contra un paquete de conocimiento versionado. La relevancia actual radica en que ofrece una via de ejecucion en CPU y en dispositivos ARM de bajo consumo con un modelo de 8.000 millones de parametros, aunque la contribucion tecnica propia de Thox-ai se limita a la configuracion y al empaquetado, no al entrenamiento.

La arquitectura subyacente es la del Qwen3-8B (transformer denso), con soporte de modo "thinking" (etiquetas think) heredado del modelo base. La licencia declarada es Apache 2.0 y el unico idioma indicado en la ficha de Hugging Face es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-8B) |
| Parametros totales | 8B (según nomenclatura y modelo base; cifra exacta no disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configuracion THOX); 8.192 tokens en la medicion CPU de 2026-11-01 |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, 5,23 GB) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Ollama); pesos base en safetensors no incluidos en este repositorio |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado por Thox-ai. Segun la propia model card, se trata de un empaquetado ("PACKAGING ONLY") de los pesos upstream de Qwen/Qwen3-8B, un transformer denso de unos 8.000 millones de parametros. La aportacion del autor consiste en un Modelfile, un manifiesto, un perfil de sistema del "THOX Work MeshGroup Model Kit" y un "THOX Knowledge Pack v0.1" versionado. La model card no proporciona datos sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos se consideran no disponibles en la informacion suministrada.

El termino "federated" en el nombre se refiere, segun la propia documentacion, exclusivamente al enrutamiento de peticiones a nivel de sitio. La tarjeta aclara explicitamente que no existe inferencia federada ni distribuida que reparta un modelo entre nodos en los sistemas THOX. La innovacion tecnica destacable es, por tanto, de configuracion y despliegue (paquete de conocimiento, perfil de sistema, ajustes de contexto y modo thinking), no arquitectonica. El paquete se evalua con el modo thinking activado y con un prompt de sistema generico que sustituye a la persona incluida en la pagina.

## Capacidades

- Generacion de texto en ingles con modo razonamiento ("thinking") activable mediante etiquetas think.
- Razonamiento matematico: la evaluacion THOX reporta 89,3 % en GSM8K y 73,3 % en MATH niveles 1-4.
- Razonamiento cientifico y de sentido comun: 92,7 % en ARC-Challenge.
- Function calling / tool calling: 100 % de llamadas nativas emitidas en 146 prompts reservados, con 52,7 % de coincidencia exacta en los argumentos.
- Rechazo de llamadas cuando ninguna herramienta aplica: 100 % en 100 preguntas sin herramienta adecuada.
- "Grounding" contra el THOX Knowledge Pack: 8/8 en la prueba declarada de 2026-11-01.
- Capacidad de declinar trampas de topologia inventada (rechazo de premisas falsas sobre la topologia de red).
- Ejecucion local-first en CPU y en dispositivos ARM (Allwinner A733) mediante Ollama.

## Casos de uso

- Atencion al cliente automatizada en ingles: el perfil THOX con 32.768 tokens de contexto permite conversaciones multi-turno largas con historial extenso, y el modo thinking ayuda en consultas que requieren razonamiento previo.
- Enrutamiento de peticiones entre sedes ("site-level request routing"): es el caso de uso que el propio autor atribuye al termino "federated"; el modelo decidiria a que dominio o sitio derivar una solicitud con politica de aislamiento entre dominios corporativos.
- Asistente con invocacion de herramientas en flujos empresariales: el 100 % de llamadas nativas y el 100 % de rechazo cuando no procede herramienta lo hacen adecuado para agentes que deben elegir entre invocar una API o responder directamente.
- Ejecucion en dispositivos de borde (ThoxMini, ThoxClip): con 10.028 MB de pico de RAM medido a 32.768 de contexto, cabe en equipos de 12 GB de RAM con placa Allwinner A733, lo que habilita asistencia local sin nube.
- Preguntas y respuestas sobre documentacion interna: el THOX Knowledge Pack v0.1 y la puntuacion de grounding 8/8 apuntan a un uso de recuperacion y anclaje sobre corpus propio versionado.
- Procesamiento por lotes en CPU: con 8,75 tok/s en texto largo en un host solo-CPU, es viable para tareas asincronas de clasificacion, resumen o extraccion donde la latencia no es critica.
- Automatizacion de soporte tecnico en entornos aislados: el rechazo a premisas de topologia falsas reduce respuestas inventadas sobre la infraestructura de red, un riesgo frecuente en asistencia interna.

## Benchmarks y rendimiento

Los datos proceden de una unica ejecucion de la evaluacion estandar THOX el 2026-12-03 sobre el modelo publicado en Ollama (ollama 0.40.17, modo thinking activado, 150 items por conjunto, semilla por item). La columna del modelo base figura como "not measured".

| Prueba | Base (Qwen3-8B) | ThoxMeshGroup-Federated-8B |
|---|---|---|
| GSM8K (exactitud) | No medido | 89,3 % |
| MATH niveles 1-4 (exactitud) | No medido | 73,3 % |
| ARC-Challenge (exactitud) | No medido | 92,7 % |
| Tool calls: llamada nativa emitida | No medido | 100,0 % |
| Tool calls: coincidencia exacta | No medido | 52,7 % |
| Sin llamada cuando no hay herramienta adecuada | No medido | 100,0 % |
| Tokens medianos de respuesta en GSM8K | No medido | 1.032 |
| Tokens medianos de respuesta en MATH | No medido | 1.826 |
| Tokens medianos de respuesta en ARC | No medido | 525 |

El autor advierte de que los conjuntos son pequenos: ±4 puntos con 150 items y ±7 puntos con 50 items, medidos en un unico PC, por lo que diferencias pequenas deben tratarse como empate. Ademas, el rendimiento de generacion medido el 2026-11-01 en un host solo-CPU fue de 8,75 tok/s en texto largo, con una huella de 6,68 GB a 8.192 tokens de contexto.

## Requisitos de hardware

- VRAM/RAM para inferencia: 5,23 GB de archivo Q4_K_M; pico de RAM medido de 10.028 MB en ThoxMini/ThoxClip a 32.768 tokens de contexto; huella de 6,68 GB a 8.192 tokens en el host CPU de referencia.
- GPU recomendadas: no se especifican en la informacion disponible. El empaquetado esta orientado a CPU y a dispositivos ARM con placa Allwinner A733.
- Cabe en GPU de consumo: no se documenta; con 5,23 GB de pesos Q4_K_M cabria tecnicamente en GPU de 8 GB o superiores, pero no hay datos de rendimiento en GPU proporcionados por el autor.
- Opciones de despliegue: Ollama (probado con la version 0.40.17), llama.cpp y GGUF como formato nativo.
- Latencia y throughput: 8,75 tok/s en texto largo en CPU (medicion de 2026-11-01); no hay datos de latencia en GPU ni de tiempo hasta el primer token.
- Demanda de RAM en ejecucion: ~10 GB con contexto completo de 32.768 tokens, segun la tabla de dispositivos del autor.

## Comparativa con modelos similares

La informacion proporcionada no incluye resultados medidos del modelo base Qwen3-8B, por lo que la comparacion cuantitativa con el propio base no es posible. Se compara a continuacion con el base y se indican cifras no disponibles para alternativas.

| Aspecto | ThoxMeshGroup-Federated-8B | Qwen/Qwen3-8B (base) | Alternativas de 8B (p. ej. Llama 3.1 8B) |
|---|---|---|---|
| Parametros | 8B | 8B | No disponible en la informacion suministrada |
| Contexto | 32.768 (config THOX); 8.192 en la medicion CPU | No disponible en la informacion suministrada | No disponible en la informacion suministrada |
| Entrenamiento propio por el autor | No (solo empaquetado) | Si (entrenado por Alibaba) | No aplica |
| Rendimiento evaluado | GSM8K 89,3 %; MATH 73,3 %; ARC-C 92,7 %; tool calls exactos 52,7 % | No medido en la evaluacion THOX | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | No disponible |
| Disponibilidad | GGUF Q4_K_M en Ollama; pesos base no incluidos en el repo | Pesos safetensors publicados por Alibaba | No disponible |

## Limitaciones y advertencias

- El modelo no ha sido entrenado por Thox-ai: los pesos son los de Qwen/Qwen3-8B y todo el valor anadido es configuracion y empaquetado. Cualquier limitacion del modelo base se hereda.
- Unico idioma declarado: ingles. No hay garantia de calidad en castellano ni en otros idiomas, a pesar de que Qwen3 suele tener cobertura multilingue.
- Evaluacion con muestras pequenas (150 items, ±4 puntos) y en un unico PC: las cifras deben interpretarse con margen de error; no hay columna base medida, por lo que no se puede atribuir la mejora al empaquetado THOX.
- Coincidencia exacta en tool calls del 52,7 %: la llamada se emite en el 100 % de los casos, pero los argumentos solo son correctos en aproximadamente la mitad, lo que exige validacion en produccion.
- El termino "federated" puede inducir a confusion: segun el autor, solo designa enrutamiento de peticiones a nivel de sitio; no existe inferencia distribuida entre nodos.
- Riesgo de alucinacion propio de un modelo de 8B cuantizado a 4 bits, especialmente en preguntas fuera del dominio del Knowledge Pack; el autor solo documenta un rechazo ante premisas de topologia falsas.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales; no se reportan metricas comparativas frente a BF16.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre los artefactos de configuracion ni sobre el Knowledge Pack.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de terceros limitado y sin validacion independiente.
- Mediciones de rendimiento solo en CPU (8,75 tok/s); no hay datos de GPU, latencia de primer token ni concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMeshGroup-Federated-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Despliegue en Ollama: `ollama run Thox-ai/thoxmeshgroup-federated-8b`
- Assets de la model card (badges, stack, accuracy, tools, tokens, devices): https://huggingface.co/Thox-ai/ThoxMeshGroup-Federated-8B/tree/main/assets
- Paper, blog o repositorio adicional: no disponible en la informacion suministrada
