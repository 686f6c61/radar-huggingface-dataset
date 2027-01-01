# prabanta-dev/GLM-4.7-Flash-JNS

## Resumen

GLM-4.7-Flash-JNS es una conversión al formato JNS del modelo GLM-4.7-Flash de Z.ai, realizada por prabanta-dev para el motor de inferencia Janas-LLM. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 64 expertos por capa y 4 expertos activados por token, tras una primera capa densa, con aproximadamente 30.000 millones de parámetros totales y unos 3.000 millones activos por token.

La relevancia de esta ficha reside en que el archivo JNS está diseñado para ejecutarse en CPU, GPU y NPU de equipos convencionales mediante Janas-LLM, un motor en C que mantiene los expertos en disco y lee solo los necesarios para cada texto. El autor reporta una coincidencia del 98,7 % (296 de 300 posiciones) con los logits de llama.cpp en la misma cuantización GGUF, lo que indica una conversión fiel de los pesos.

La versión JNS no es compatible con la release actual de Janas y Brebus (2026-12-28) ni anteriores: requiere una build de la rama `develop` hasta que la arquitectura `deepseek2` se soporte en la siguiente release. No se han publicado datos de velocidad para esta conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), tipo `deepseek2`, transformer con primera capa densa; 64 expertos por capa, 4 activos por token |
| Parámetros totales | ~30.000 millones |
| Parámetros activos | ~3.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (archivo JNS de 18,31 GB) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | JNS (formato propietario de Janas-LLM; solo legible por Janas-LLM) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash de Z.ai emplea una arquitectura MoE con 64 expertos por capa y enrutamiento top-4 por token, precedida de una capa densa. El tamaño total ronda los 30.000 millones de parámetros, con unos 3.000 millones activos por token, lo que reduce el coste computacional por token a costa de mantener un huella de pesos grande (18,31 GB en Q4_K_M).

La conversión a JNS no implicó reentrenamiento ni poda: el archivo `glm-4.7-flash-q4km.jns` se generó a partir de `GLM-4.7-Flash-Q4_K_M.gguf` de Unsloth mediante la herramienta `gguf2jns` de Janas-LLM, reordenando los datos en el orden que lee Janas y conservando la metadata. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, ni sobre si se aplicó RLHF o DPO en el modelo base. Sí se menciona que el modelo tiene un modo de razonamiento activable mediante la plantilla de chat (`enable_thinking`) y que su plantilla soporta llamadas a herramientas.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento explícito en modo "thinking", activable mediante la plantilla de chat (`enable_thinking`).
- Uso de herramientas (tool use / function calling): la plantilla del modelo interrumpe la respuesta con la llamada y continúa con la respuesta de la herramienta.
- Conversaciones multi-turno con estado razonado entre turnos (el autor verifica que una segunda pregunta se responde a partir de la primera, con y sin razonamiento activado).
- Inferencia local en CPU, GPU de iGPU (Arc) y NPU (Intel AI Boost), además de GPU dedicada.
- Ejecución con los expertos en disco, leyendo solo los necesarios por token (característica del motor Janas-LLM, no del modelo).
- No se reportan capacidades de visión, audio ni generación de código específica en la información disponible.

## Casos de uso

- Razonamiento local en equipos sin GPU dedicada: con Janas-LLM y el archivo JNS de 18,31 GB, el modelo puede ejecutarse en un portátil con Intel Core Ultra 9 185H aprovechando CPU, iGPU Arc y NPU. Es adecuado porque el motor lee solo los expertos necesarios y reparte capas entre dispositivos.
- Asistentes de desarrollo con tool calling: la plantilla del modelo gestiona llamadas a herramientas con temperatura recomendada de 0,7 y top-p 1,0, integrándose en agentes que consultan APIs o ejecutan funciones en local.
- Atención al cliente multilingüe inglés-chino: el modelo soporta ambos idiomas de forma nativa, lo que permite atender conversaciones multi-turno en entornos con usuarios de ambas lenguas.
- Análisis de documentos con razonamiento verificable: el modo `enable_thinking` hace que el modelo muestre su cadena de razonamiento antes de responder, útil para tareas donde se necesita auditar el proceso (por ejemplo, resolución de dudas técnicas o revisión de casos).
- Prototipado de inferencia en entornos domésticos o de oficina: al no requerir GPU de datacenter, sirve para validar flujos de agentes y prompts antes de desplegar en infraestructura mayor.
- Integración en pipelines de CI que necesiten modelo local sin conexión: los archivos JNS se leen solo por Janas-LLM y no tienen dependencias de red, lo que permite pruebas deterministas en entornos cerrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí publica una verificación numérica frente a llama.cpp sobre los logits del mismo GGUF en un texto generado por el propio modelo, con las siguientes cifras:

| Dispositivo (Intel Core Ultra 9 185H, Arc GPU, AI Boost NPU) | Coincidencia con llama.cpp (token más probable) |
|---|---:|
| CPU, token a token | 296 de 300 |
| CPU, bloques de 64 tokens | 252 de 256 |
| GPU (productos), bloques de 64 | 249 de 256 |
| GPU (paso completo), bloques de 64 | 250 de 256 |
| GPU (paso completo), token a token | 293 de 300 |
| GPU como tarjeta dedicada, token a token | 291 de 300 |
| NPU (47 de 47 capas completas, FP16), bloques de 64 | 248 de 256 |
| GPU y NPU combinadas, bloques de 64 | 250 de 256 |

La divergencia media entre las distribuciones sobre el siguiente token de ambos motores es de 0,005 nats (Kullback-Leibler). La tokenización coincide con llama.cpp en 9.148 de 9.148 tokens sobre cuatro textos de prueba y en 36 de 36 conversaciones con la plantilla Jinja2. No se midieron cifras de velocidad.

## Requisitos de hardware

- VRAM/RAM: el archivo JNS ocupa 18,31 GB. Janas-LLM puede mantener los expertos en disco y leer solo los activos, por lo que el requisito de memoria residente es inferior al tamaño completo del modelo.
- GPU recomendadas: no hay listado de GPU dedicadas; el autor valida específicamente Intel Core Ultra 9 185H (CPU), Arc iGPU y AI Boost NPU. El caso "GPU como tarjeta con memoria propia" indica que también funciona con GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con al menos ~20 GB (por ejemplo RTX 3090/4090) si se mantiene todo en VRAM, o en tarjetas menores si se deja parte de los expertos en disco, aunque no hay cifras medidas.
- Opciones de despliegue: Janas-LLM (build de la rama `develop`), que es el único motor que lee archivos JNS. No es compatible con llama.cpp, vLLM, Ollama ni TGI, ya que requiere el GGUF original de Unsloth.
- Latencia y throughput: no medidos.

## Comparativa con modelos similares

| Modelo | Formato | Params | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-4.7-Flash-JNS (esta versión) | JNS | ~30B, ~3B activos | no disponible | validado frente a llama.cpp en fidelidad; sin cifras de velocidad | MIT | Hugging Face (prabanta-dev) |
| zai-org/GLM-4.7-Flash (original) | no disponible | ~30B MoE | no disponible | referencia | MIT | Hugging Face (zai-org) |
| unsloth/GLM-4.7-Flash-GGUF (Q4_K_M) | GGUF | ~30B MoE | no disponible | base de la conversión | MIT | Hugging Face (Unsloth) |

No se dispone de comparativa con modelos de la misma categoría (por ejemplo, otros MoE de ~30B) en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad: no funciona con la release actual de Janas y Brebus (2026-12-28) ni con versiones anteriores; hasta la siguiente release es necesario compilar la rama `develop` de [prabanta-dev/janas](https://github.com/prabanta-dev/janas). La arquitectura `deepseek2` solo se reconocerá a partir de esa próxima versión.
- Formato propietario: los archivos JNS solo se pueden leer con Janas-LLM; no son intercambiables con llama.cpp, vLLM, Ollama ni TGI. Para esos motores hay que usar el GGUF de Unsloth.
- Licencia: el archivo se distribuye como MIT, pero los repositorios originales de Z.ai no tienen archivo de licencia propio según el autor. La licencia de Janas-LLM (GPL-3.0-or-later) no se aplica a estos pesos.
- Idiomas: solo inglés y chino; no se garantiza buen rendimiento en castellano ni en otras lenguas.
- Alucinación: es un modelo de lenguaje con decodificación autoregresiva, con riesgo de fabricar información. No se han publicado evaluaciones de alucinación.
- Sesgos: no se reportan análisis de sesgos en la información disponible.
- Contexto: la longitud máxima de contexto no está documentada en la model card de esta conversión.
- Razonamiento: el modo `enable_thinking` consume tokens adicionales antes de la respuesta; hay que desactivarlo cuando se priorice la latencia o el coste en tokens.
- Parámetros de muestreo: el autor recomienda temperatura 1,0 y top-p 0,95 para uso general, temperatura 0,7 y top-p 1,0 para tool calls, sin penalización de repetición.
- Rendimiento: no hay medidas de latencia ni throughput, por lo que no se puede estimar a priori el coste en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prabanta-dev/GLM-4.7-Flash-JNS
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- GGUF de Unsloth: https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF
- Repositorio de Janas-LLM: https://github.com/prabanta-dev/janas
- Rama de desarrollo: https://github.com/prabanta-dev/janas/tree/develop
