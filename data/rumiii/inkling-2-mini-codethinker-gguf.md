# Rumiii/Inkling-2-Mini-CodeThinker-GGUF

## Resumen

Inkling-2-Mini-CodeThinker-GGUF es la version cuantizada en formato GGUF de Inkling-2-Mini-CodeThinker, un modelo afinado para tareas de programacion y uso agentico por el usuario Rumiii sobre el modelo base thinkingmachines/Inkling-2-Mini. El modelo original emplea una arquitectura de transformer con bucles (looped transformer) combinada con mezcla de expertos (MoE): los 12 estratos centrales se ejecutan tres veces por cada token, de modo que, aunque solo 3,4B parametros estan activos por token, el modelo dispone de unos 26.070 millones de parametros totales para razonar mas por token.

La relevancia de esta publicacion radica en que permite ejecutar localmente un agente de codigo con capacidades de razonamiento adaptativo, llamadas a herramientas (tool calling), vision y defensa frente a inyeccion de prompts, en maquinas de consumo con entre 14 y 31 GB de memoria. El repositorio ofrece seis niveles de cuantizacion (Q2_K a Q8_0) mas un proyector multimodal BF16, e incluye instrucciones para llama.cpp, Ollama y LM Studio.

El modelo esta publicado bajo licencia Apache 2.0 y esta orientado a un publico de desarrolladores que necesitan un asistente de codigo local que explore repositorios, planifique, ejecute herramientas y verifique su propio trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con mezcla de expertos (MoE); 12 capas centrales ejecutadas 3 veces por token |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | 3,4B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso con vision emplea `-c 32768`) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q8_0 (mas proyector mmproj en BF16) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con plantilla de chat embebida, requiere `--jinja`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de transformer con bucles: los 12 estratos intermedios se ejecutan tres veces por cada token, lo que incrementa el computo por token respecto a lo que sugeriria el numero de parametros activos (3,4B). Al combinarse con mezcla de expertos, el coste de memoria se acerca al de un modelo de ~26B, pero el coste computacional por token es mayor que el de un MoE convencional de 3,4B activos. Esta es una de las primeras implementaciones de transformer con bucles ejecutables localmente mediante llama.cpp, que requiere una version compatible con la arquitectura `inkling2_loop`.

El afinado se realizo sobre el dataset biscet/CodeThinker-DeepSeek-Agentic y esta orientado a comportamiento agentico: explorar un repositorio antes de editar, usar herramientas, aplicar razonamiento adaptativo (con niveles de esfuerzo configurables mediante `reasoning_effort`) y comprobar su propio trabajo. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo soporta entrada multimodal (imagen y texto) mediante un proyector mmproj separado en BF16.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento adaptativo configurable (parametro `reasoning_effort`).
- Generacion y edicion de codigo en Python, JavaScript, TypeScript y SQL.
- Llamadas a herramientas y function calling, con plantilla de chat embebida en el GGUF.
- Comportamiento agentico multi-paso: exploracion de repositorios, planificacion, ejecucion de herramientas y verificacion del trabajo.
- Capacidad multimodal de vision (entrada imagen-texto) mediante el proyector mmproj BF16.
- Defensa frente a inyeccion de prompts (etiqueta `prompt-injection-defense`).
- Soporte de conversaciones multi-turno con plantilla de chat compatible con `--jinja`.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Asistente de codigo local en el IDE: el modelo puede leer el repositorio, proponer cambios y ejecutar herramientas de edicion con un coste de memoria de 17,5 GB en Q4_K_M, adecuado para equipos con GPU de 24 GB o Mac de 32 GB.
- Agente autonomo de resolucion de incidencias: con tool calling y razonamiento multi-paso, puede recibir un bug report, inspeccionar el codigo relevante, aplicar un parche y ejecutar pruebas para verificar la correccion.
- Generacion de consultas SQL y migraciones: el soporte explicito de SQL permite integrar el modelo en herramientas de analisis de datos para traducir preguntas en lenguaje natural a consultas y validar su sintaxis.
- Revision de codigo en pipelines de CI/CD: el modelo puede analizar diffs y senalar problemas de seguridad o logica antes de la fusion, ejecutandose en un runner con GPU o incluso en CPU con cuantizaciones bajas.
- Asistencia en tareas de frontend con capturas de pantalla: gracias a la entrada multimodal, puede recibir una imagen de la interfaz y generar o corregir el codigo JavaScript/TypeScript correspondiente.
- Agente de automatizacion de tareas de desarrollo con proteccion frente a inyeccion de prompts: la etiqueta `prompt-injection-defense` lo hace adecuado para entornos donde el modelo procesa contenido no confiable de repositorios o tickets.
- Despliegue en estaciones de trabajo sin conexion: al ejecutarse con llama.cpp, Ollama o LM Studio, permite un asistente de codigo completamente local sin enviar codigo a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun la model card (anadir 3 a 6 GB al tamano del fichero para el contexto):
  - Q2_K: 10,9 GB en disco, ~14 GB de memoria, cabe en GPU de 16 GB.
  - Q3_K_M: 13,7 GB en disco, ~17 GB de memoria, cabe en GPU de 16 a 24 GB.
  - IQ4_XS: 14,8 GB en disco, ~18 GB de memoria, cabe en GPU de 24 GB.
  - Q4_K_M: 17,5 GB en disco, ~21 GB de memoria, cabe en GPU de 24 GB o Mac de 32 GB.
  - Q5_K_M: 19,9 GB en disco, ~23 GB de memoria, cabe en GPU de 24 GB o Mac de 32 GB.
  - Q8_0: 27,8 GB en disco, ~31 GB de memoria, cabe en GPU de 32 GB o Mac de 48 GB.
- El proyector de vision mmproj en BF16 ocupa 0,64 GB adicionales y solo es necesario para entrada de imagen.
- Opciones de despliegue: llama.cpp (con soporte para `inkling2_loop`), Ollama, LM Studio.
- Los K-quants (Q4_K_M, Q5_K_M) funcionan en CPU, Apple Metal, CUDA, ROCm y Vulkan; los I-quants (IQ4_XS) ofrecen mejor calidad por byte pero son mas lentos en CPU y Apple Metal.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card advierte que el computo por token es mayor que el sugerido por los 3,4B de parametros activos, debido a las tres pasadas de las 12 capas centrales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base thinkingmachines/Inkling-2-Mini comparte arquitectura y parametros, pero no se han facilitado datos comparativos de rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Las cuantizaciones agresivas (Q2_K, Q3_K_M) pueden degradar el formato de las llamadas a herramientas; para trabajo agentico se recomienda Q5_K_M o Q8_0.
- Requiere una version de llama.cpp que soporte la arquitectura `inkling2_loop`; versiones antiguas fallaran con un error de arquitectura desconocida.
- El modelo fue entrenado con un system prompt concreto (`default_system_prompt.txt` del repositorio fuente); no usarlo puede reducir la calidad de las respuestas.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar sesiones largas.
- El computo por token es superior al esperado para un MoE de 3,4B activos, lo que afecta a la latencia en hardware modesto.
- Riesgo de alucinacion en generacion de codigo y en llamadas a herramientas: no se han publicado tasas de error ni evaluaciones de fiabilidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de afinado pueden tener condiciones adicionales no detalladas en la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Rumiii/Inkling-2-Mini-CodeThinker-GGUF
- Pesos completos del modelo afinado: https://huggingface.co/Rumiii/Inkling-2-Mini-CodeThinker
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/biscet/CodeThinker-DeepSeek-Agentic
