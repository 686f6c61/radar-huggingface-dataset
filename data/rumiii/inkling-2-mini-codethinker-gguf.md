# Rumiii/Inkling-2-Mini-CodeThinker-GGUF

## Resumen

Inkling-2-Mini-CodeThinker es un modelo de lenguaje orientado a tareas de programacion y uso agéntico, desarrollado originalmente por Thinking Machines (modelo base `thinkingmachines/Inkling-2-Mini`) y afinado por Rumiii sobre el dataset `biscet/CodeThinker-DeepSeek-Agentic`. Esta ficha cubre la version cuantizada en GGUF publicada por Rumiii, pensada para ejecucion local con llama.cpp, Ollama y LM Studio. Con 26.070.385.152 parametros totales y aproximadamente 3.4B activos, emplea una arquitectura de mezcla de expertos (MoE) sobre un transformer con bucle (`inkling2_loop`), en la que las 12 capas centrales se ejecutan tres veces por token.

El modelo esta disenado como agente de codigo compacto: lee la estructura del repositorio, razona, invoca herramientas y verifica su propio trabajo. Incorpora modo de razonamiento adaptable (`reasoning_effort` con niveles low, medium y high), soporte de tool calling y function calling, y capacidades multimodales de vision mediante un proyector `mmproj` en BF16. Su relevancia actual reside en que ofrece comportamiento agéntico de calidad en un rango de memoria de 10 a 26 GB, lo que lo hace viable en GPUs de consumo de 16 y 24 GB y en Macs de 32 GB de memoria unificada.

La licencia es Apache 2.0, lo que facilita su adopcion comercial, y el repo GGUF incluye seis niveles de cuantizacion (Q2_K a Q8_0) mas el proyector de vision. El punto de entrada recomendado por el autor es Q4_K_M (16.28 GB), que equilibra tamano y calidad para la mayoria de GPUs de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y bucle (`inkling2_loop`); 12 capas centrales ejecutadas 3 veces por token |
| Parametros totales | 26.070.385.152 (~26.4B) |
| Parametros activos | ~3.4B |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de vision usa `-c 32768` |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q8_0; proyector de vision en BF16 |
| Idiomas soportados | Ingles (segun la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos completos en el repo base |
| Pipeline | image-text-to-text (multimodal con vision) |
| Tamano del repo | 105.2 GB |
| Dataset de ajuste | biscet/CodeThinker-DeepSeek-Agentic |
| Modelo base | Rumiii/Inkling-2-Mini-CodeThinker (derivado de thinkingmachines/Inkling-2-Mini) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos y un mecanismo de bucle propio (`inkling2_loop`): las 12 capas centrales se ejecutan tres veces por token, de modo que el coste computacional por token es superior al que sugeririan los 3.4B parametros activos. El modelo total ronda los 26.4B parametros, con enrutamiento MoE que activa una fraccion reducida en cada paso. Esta construccion busca profundidad efectiva de razonamiento sin disparar el numero de parametros activos, algo coherente con un uso agéntico que requiere multiples pasos de comprobacion.

El ajuste se realizo sobre el dataset `biscet/CodeThinker-DeepSeek-Agentic`, orientado a comportamiento agéntico de codigo (exploracion de repositorio, uso de herramientas, correccion de errores). La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo se entreno con una plantilla de chat y un `default_system_prompt.txt` especificos, ambos embebidos en el GGUF, por lo que se recomienda usar `--jinja` y ese system prompt para reproducir el comportamiento previsto. Tambien incorpora defensa frente a inyeccion de prompts, segun los tags del repo.

## Capacidades

- Generacion de codigo en Python, JavaScript/TypeScript, Vue y SQL, entre otros lenguajes citados en la model card.
- Razonamiento con esfuerzo adaptable: niveles `low`, `medium` y `high` seleccionables mediante `reasoning_effort`.
- Exploracion de repositorio antes de editar: estructura, diffs, logs y dependencias.
- Escritura y correccion de codigo, incluyendo cambios multiarchivo.
- Tool calling y function calling para integracion con herramientas externas.
- Comportamiento agéntico multi-paso con autoverificacion del trabajo.
- Capacidades multimodales de vision mediante proyector `mmproj` (entrada de imagenes).
- Defensa frente a inyeccion de prompts (tag `prompt-injection-defense`).
- Compatibilidad con endpoints (`endpoints_compatible`) y uso conversacional.
- Soporte multilingue limitado: la model card solo declara ingles.

## Casos de uso

- Asistente de codigo local en IDE: el modelo puede explorar la estructura del repositorio, leer diffs y proponer parches en Python o TypeScript, ejecutandose en una GPU de 24 GB con Q4_K_M sin depender de la nube.
- Agente de correccion de bugs multiarchivo: con `reasoning_effort: high` y contexto ampliado (por ejemplo, `-c 32768`), aborda fallos que requieren revisar varios ficheros y logs antes de editar.
- Automatizacion de revision de codigo en CI/CD: mediante tool calling puede consultar resultados de tests y logs de build e introducir correcciones acotadas, con el limite de turnos controlado para evitar bucles.
- Migracion y refactorizacion de esquemas SQL: genera y valida sentencias SQL y cambios de esquema, apoyandose en su capacidad de razonamiento y en la verificacion posterior.
- Analisis de capturas y diagramas tecnicos: con el proyector de vision activado, interpreta imagenes (por ejemplo, capturas de errores o diagramas) y las traduce en acciones sobre el codigo.
- Despliegue de asistente de codigo en Mac de 32 GB: con Q4_K_M o Q5_K_M en memoria unificada, ofrece un agente de codigo totalmente local para equipos sin GPU dedicada.
- Prototipado rapido de herramientas agénticas: al soportar function calling y endpoints compatibles, sirve para validar pipelines de agentes antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (anadir 3-6 GB para contexto, mas en sesiones largas):
  - Q2_K: ~12 GB (GPU de 16 GB).
  - Q3_K_M: ~15 GB (GPU de 16 GB).
  - IQ4_XS: ~16 GB (GPU de 16-24 GB).
  - Q4_K_M: ~20 GB (GPU de 24 GB, Mac de 32 GB).
  - Q5_K_M: ~22 GB (GPU de 24 GB, Mac de 32 GB).
  - Q8_0: ~30 GB (GPU de 32 GB, Mac de 48 GB).
- Proyector de vision: `mmproj-Inkling-2-Mini-CodeThinker-BF16.gguf`, 0.60 GB, solo necesario para entrada de imagenes.
- GPUs recomendadas: 24 GB (RTX 4090, A10G, L4 de 24 GB) para Q4_K_M y Q5_K_M; 32 GB o mas (A100 40 GB, H100) para Q8_0. Cabe en GPUs de consumo de 16 GB con Q2_K o Q3_K_M, con perdida de calidad.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio; los K-quants funcionan en CPU, Apple Metal, CUDA, ROCm y Vulkan; los I-quants rinden peor en CPU y Metal.
- Requiere una build de llama.cpp con soporte de la arquitectura `inkling2_loop`; si falla con error de arquitectura desconocida, hay que actualizar llama.cpp.
- Latencia y throughput: no disponibles; el autor advierte que el coste por token es mayor de lo que sugieren los 3.4B activos por el bucle de las 12 capas centrales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada; la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Mini-CodeThinker (este) | ~26.4B totales / ~3.4B activos | No disponible | Apache 2.0 | GGUF |
| Alternativas de misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de bucles de autoverificacion: el autor recomienda limitar tokens de salida y turnos del agente.
- La cuantizacion agresiva (Q2_K, Q3_K_M) puede romper el formato de tool calling; para uso agéntico se recomienda Q5_K_M o Q8_0.
- El coste computacional por token es superior al esperado por los parametros activos, por el bucle de capas centrales.
- Requiere una build reciente de llama.cpp con soporte `inkling2_loop`; no funciona en versiones antiguas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo de codigo, conviene validar el codigo generado con tests.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y del dataset de ajuste.
- La model card no detalla el contexto maximo soportado ni la composicion del entrenamiento, lo que dificulta evaluar su robustez fuera de los casos previstos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Rumiii/Inkling-2-Mini-CodeThinker-GGUF
- Pesos completos: https://huggingface.co/Rumiii/Inkling-2-Mini-CodeThinker
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de ajuste: https://huggingface.co/datasets/biscet/CodeThinker-DeepSeek-Agentic
- Ficheros de cuantizacion (Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K) y proyector de vision: disponibles en la seccion de archivos del repositorio GGUF.
