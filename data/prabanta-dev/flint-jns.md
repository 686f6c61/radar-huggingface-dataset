# prabanta-dev/flint-JNS

## Resumen

`prabanta-dev/flint-JNS` es una conversión de los pesos del modelo `RecursiveSI/flint` al formato JNS, el formato de pesos propio del motor de inferencia Janas-LLM escrito en C. El modelo original es un modelo de lenguaje de arquitectura Mixture-of-Experts con 256 expertos por capa (6 activos por token) y unos 39,8 mil millones de parámetros totales, de los que unos 2,5 mil millones se activan por token. La conversión no reintrena ni poda nada: parte del GGUF cuantizado dinámicamente a 3 bits (`flint-UD-Q3_K_XL.gguf`) publicado por Unsloth y lo reescribe en el orden que lee Janas-LLM, con los metadatos heredados.

La relevancia de esta ficha es acotada: los ficheros JNS solo los lee Janas-LLM, motor de inferencia en C pensado para ordenadores convencionales con o sin GPU. La model card documenta una validación numérica frente a llama.cpp sobre un mismo fichero GGUF, con coincidencia del token más probable en 289 de 300 posiciones en CPU token a token y en 247 de 256 posiciones en bloques de 64 en CPU, pero no se han medido cifras de velocidad. La compatibilidad es limitada: el modelo no funciona con la versión actual de Janas y Brebus (2026-12-28) ni anteriores, y requiere una compilación de la rama `develop` hasta la siguiente release.

El modelo está pensado para generación de texto con razonamiento previo entre etiquetas think (activado siempre, sin interruptor en su plantilla), uso de herramientas y despliegue local en CPU, GPU o NPU. No hay datos publicados sobre idiomas soportados ni sobre benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts; 256 expertos por capa, 6 activos por token, precedidos de dos capas densas |
| Parametros totales | 39,8 mil millones (aprox.) |
| Parametros activos | 2,5 mil millones (aprox.) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_XL dinámica de 3 bits (Unsloth), empaquetada en formato JNS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (legible solo por Janas-LLM); origen GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts: cada capa contiene 256 expertos, de los cuales cada token activa 6, tras dos capas densas iniciales. En total suma unos 39,8 mil millones de pesos, con unos 2,5 mil millones activos por token. Janas-LLM mantiene los expertos en disco y lee únicamente los que necesita cada texto, lo que explica que el fichero ocupe 18,50 GB pese al tamaño total del modelo.

No hay información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni si se aplicó RLHF o DPO. El fichero JNS es una reescritura binaria del GGUF cuantizado por Unsloth, sin reintreno ni poda; la conversión la realiza la herramienta `gguf2jns` de Janas-LLM. La model card menciona una plantilla de chat propia del modelo que el intérprete de Janas-LLM renderiza igual que Jinja2 de Python (36 de 36 conversaciones comprobadas) y que intercala el bloque de razonamiento entre etiquetas think antes de la respuesta.

## Capacidades

- Generación de texto con razonamiento explícito previo a la respuesta, delimitado por etiquetas think y sin interruptor para desactivarlo.
- Uso de herramientas: la plantilla sitúa la llamada a herramienta al final del turno y la respuesta de la herramienta en el turno siguiente.
- Razonamiento multi-paso implícito en el bloque de razonamiento previo.
- Conversaciones multi-turno mediante la plantilla de chat del modelo.
- Inferencia local en CPU, GPU y NPU mediante Janas-LLM.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo de visión o audio: no disponible.

## Casos de uso

- Despliegue local en portátiles y equipos de sobremesa sin GPU dedicada: Janas-LLM está escrito en C y lee los expertos desde disco, de modo que el modelo puede ejecutarse en CPU (el autor reporta validación sobre un Intel Core Ultra 9 185H). Es adecuado cuando la prioridad es ejecución local sin dependencias pesadas de Python.
- Ejecución aprovechando NPU o GPU integrada: la model card documenta la ejecución de las 49 capas completas en FP16 sobre la NPU Intel AI Boost y el uso de la GPU Arc, lo que permite repartir capas entre dispositivos en un mismo equipo.
- Asistentes con razonamiento previo paso a paso: el modelo siempre genera su bloque de razonamiento antes de contestar, útil para tareas de análisis que exigen justificación intermedia, como resolución de problemas o planificación.
- Integración de llamadas a herramientas en flujos locales: la plantilla soporta llamada a herramienta y respuesta posterior, lo que permite conectar el modelo a funciones locales (lectura de ficheros, consultas a bases de datos) sin salir del entorno del usuario.
- Prototipado de razonamiento en investigación sobre MoE: el acceso directo a los pesos en un formato abierto y con especificación de conversión permite estudiar el enrutado de expertos y la lectura bajo demanda de 6 expertos por token.
- Evaluación de motores de inferencia: la model card documenta comparaciones posición a posición de logits frente a llama.cpp, lo que resulta útil para validar nuevas implementaciones o ports del formato.
- Despliegue en entornos con almacenamiento lento y memoria limitada: al residir los expertos en disco, el modelo encaja en equipos con poca VRAM pero con espacio de disco suficiente (18,5 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo incluye una validación numérica de fidelidad de logits frente a llama.cpp sobre el mismo fichero GGUF (commit 4ce0974e7), evaluada el 1 de enero de 2027 con `llm_eval` sobre una respuesta escrita por el propio modelo:

| Dispositivo (Intel Core Ultra 9 185H, GPU Arc, NPU AI Boost) | Token más probable coincidente con llama.cpp |
|---|---:|
| CPU, token a token | 289 de 300 |
| CPU, token a token, respuesta más larga | 767 de 800 |
| CPU, bloques de 64 | 247 de 256 |
| GPU, bloques de 64 | 249 de 256 |
| GPU, pasada completa, bloques de 64 | 249 de 256 |
| GPU, pasada completa, token a token | 291 de 300 |
| GPU como tarjeta con memoria propia, token a token | 286 de 300 |
| NPU, 49 de 49 capas completas en FP16, bloques de 64 | 246 de 256 |
| GPU y NPU juntas, bloques de 64 | 249 de 256 |

El tokenizador coincide con el de llama.cpp en 11.439 de 11.439 tokens sobre cinco textos de prueba (dos conversaciones, un texto con nueve sistemas de escritura, emoji y rachas de espacios, uno con mayúsculas, contracciones, dígitos y marcas, y 6.000 caracteres aleatorios). La model card advierte de que los logits del modelo son grandes (se dispersan 8,7 en una posición) y las diferencias entre sumas de dos motores también (0,72 de media); donde difiere el token más probable, los dos más probables de llama.cpp están a una mediana de 0,26 logits frente a 4,33 en el conjunto de posiciones. No se midieron cifras de velocidad.

## Requisitos de hardware

- Tamaño del fichero: 18,50 GB en Q3_K_XL (JNS), suficiente para caber en tarjetas de gama alta consumer si se cargan todos los pesos, aunque el diseño de Janas-LLM permite mantener expertos en disco.
- GPU recomendadas: no disponible en la información proporcionada; el autor valida sobre una GPU Intel Arc integrada y una NPU Intel AI Boost, además de CPU.
- Cabe en GPU consumer: el fichero de 18,5 GB encaja en tarjetas con 24 GB (por ejemplo RTX 4090), aunque el soporte de ese hardware por Janas-LLM no se documenta en la información disponible.
- Opciones de despliegue: Janas-LLM (motor en C propio del formato JNS, rama `develop` de `prabanta-dev/janas`). llama.cpp solo se cita como referencia de validación de logits sobre el GGUF original; no se indica soporte de JNS en vLLM, Ollama, TGI ni llama.cpp.
- Latencia y throughput: no se han medido cifras de velocidad para este modelo, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Parámetros activos | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|---|
| prabanta-dev/flint-JNS | 39,8 mil millones (aprox.) | 2,5 mil millones (aprox.) | no disponible | JNS (Q3_K_XL) | Apache 2.0 | Janas-LLM (rama develop) |
| RecursiveSI/flint | 39,8 mil millones (aprox.) | 2,5 mil millones (aprox.) | no disponible | no disponible | Apache 2.0 | no disponible |
| unsloth/flint-GGUF (`flint-UD-Q3_K_XL.gguf`) | 39,8 mil millones (aprox.) | 2,5 mil millones (aprox.) | no disponible | GGUF (Q3_K_XL) | Apache 2.0 | llama.cpp y compatibles GGUF |

La diferencia principal entre las tres versiones es el formato y el motor: `flint-JNS` solo lo lee Janas-LLM, mientras que el GGUF de Unsloth es la fuente de la conversión y sirve de referencia frente a llama.cpp. No hay datos de benchmarks que permitan comparar calidad entre ellas más allá de la coincidencia de logits descrita.

## Limitaciones y advertencias

- Incompatibilidad de versión: el modelo no funciona con Janas y Brebus 2026-12-28 ni con versiones anteriores; la arquitectura `flint` se lee a partir de la siguiente release y, hasta entonces, exige compilar la rama `develop`.
- Formato propietario: los ficheros JNS solo los lee Janas-LLM. No hay indicación de soporte en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad del despliegue.
- Licencia del motor: Janas-LLM se distribuye bajo GPL-3.0-or-later, aunque la model card aclara que esa licencia no se aplica a los ficheros de pesos, que conservan Apache 2.0.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se documenta; el modelo razona antes de responder, pero no hay datos publicados sobre fiabilidad factual.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar tareas que dependan de ventanas largas.
- Rendimiento sin medir: no existen cifras publicadas de latencia ni throughput, por lo que las estimaciones de producción no son verificables.
- Tokens de razonamiento obligatorios: la plantilla no permite desactivar el razonamiento entre etiquetas think, lo que incrementa el consumo de tokens de salida; el autor recomienda presupuestar espacio suficiente para el razonamiento.
- Divergencia numérica frente a llama.cpp: aunque la coincidencia de logits es alta, los logits del modelo son grandes y las diferencias medias entre sumas (0,72) son apreciables; las comprobaciones se hicieron sobre una única respuesta del propio modelo.
- Ajustes de muestreo recomendados por el autor: temperatura 1,0, top-p 0,95 y top-k 20, interpretados por Janas-LLM como ajustes propios del modelo.
- Advertencia de la model card: el contenido citado en esta ficha proviene de la model card del autor y se usa solo como referencia.
