# qu4cklabs/ollama-3slot-modelfiles

## Resumen

`qu4cklabs/ollama-3slot-modelfiles` es un repositorio de Modelfiles para Ollama, no un modelo de pesos entrenado. Lo publica QuackLabs y su objetivo es configurar un entorno local con tres ranuras (slots) de modelos cargados simultáneamente y sin desalojo (zero-eviction), fijando `OLLAMA_MAX_LOADED_MODELS=3` y una ventana de contexto de 8192 tokens por ranura. Cada ranura apunta a un modelo base distinto: `qwen3-coder:30b` (MoE de 30B con 3,3B parámetros activos) en CPU, `qwen2.5-coder:7b-instruct-q4_K_M` en CPU y `qwen2.5-coder:3b-instruct-q4_K_M` en GPU con 4 GB de VRAM.

El problema que resuelve es el thrashing de carga y descarga de modelos en Ollama cuando se alterna entre tareas de un agente de programación local: por defecto Ollama expulsa un modelo para cargar otro, lo que supone decenas de segundos de recarga desde disco en cada cambio de tarea. Los Modelfiles fijan la colocación (`num_gpu 0` para CPU, `num_gpu 99` para GPU), el número de hilos y el contexto para que las tres ranuras permanezcan calientes en memoria.

Es relevante para desarrolladores que ejecutan agentes de código en local con recursos mixtos (RAM y una GPU modesta) y quieren un reparto explícito de tareas por tamaño de modelo. El autor advierte explícitamente de que las cifras de velocidad, memoria y ahorro de tokens son estimaciones ilustrativas, no benchmarks garantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al repositorio (coleccion de Modelfiles). Modelo base pesado: Qwen3-Coder-30B-A3B-Instruct, transformer MoE |
| Parametros totales | 30B en el modelo base pesado (`qwen3-coder:30b`); 7B y 3B en las ranuras media y pequena |
| Parametros activos | 3,3B por token en el modelo base pesado (MoE) |
| Longitud de contexto | 8192 tokens fijados via `PARAMETER num_ctx 8192` en las tres ranuras |
| Tipos de cuantizacion | `q4_K_M` en las ranuras de 7B y 3B; no especificada para `qwen3-coder:30b` en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Modelfiles de Ollama (texto de configuracion); los pesos se obtienen con `ollama pull` de los modelos base |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica pesos: contiene tres archivos `Modelfile` que Ollama usa con `ollama create` para instanciar variantes con parámetros fijos. La ranura pesada se apoya en `Qwen/Qwen3-Coder-30B-A3B-Instruct`, un transformer de mezcla de expertos con 30B parámetros totales y 3,3B activos por token, pensado para edición de código con diffs mínimos en formato `FILE/SEARCH/REPLACE`. Las ranuras media y pequeña usan `qwen2.5-coder:7b-instruct-q4_K_M` y `qwen2.5-coder:3b-instruct-q4_K_M`, ambos en cuantización `q4_K_M`.

La innovación técnica del paquete es de despliegue, no de modelado: fijar `num_gpu 0` y `num_thread 10` en las ranuras de CPU, `num_gpu 99` y `num_thread 4` en la ranura de GPU, y `num_ctx 8192` en todas para que el consumo de KV-cache sea predecible. Combinado con `OLLAMA_MAX_LOADED_MODELS=3` y `OLLAMA_KEEP_ALIVE=24h`, se evita la expulsión de modelos entre tareas. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si los modelos base usaron RLHF o DPO.

## Capacidades

- Generación de código y edición mediante diffs mínimos en formato `FILE/SEARCH/REPLACE` (ranura pesada, `qwen3-coder:30b`).
- Generación rápida de diffs, shaders y comprobaciones de QA en local (ranura media, 7B).
- Compresión de logs, tracebacks y código repetitivo (boilerplate) en la ranura pequeña de 3B sobre GPU.
- Embeddings mediante `nomic-embed-text` para búsqueda y recuperación en el flujo de trabajo del kit de ahorro de tokens.
- Ejecución en CPU para las ranuras pesada y media, sin requerir GPU.
- Fijación de contexto a 8192 tokens por ranura para mantener predecible el uso de memoria.
- Soporte de tool calling y function calling: no documentado en la información disponible para este repositorio.
- Modo thinking, visión y audio: no documentado en la información disponible.

## Casos de uso

- Edición de código en un agente local con tres niveles de modelo: el agente enruta tareas complejas a la ranura de 30B en CPU, tareas rápidas a la de 7B y compresión de salida a la de 3B en GPU, evitando recargas que costarían decenas de segundos por cambio de tarea.
- Compresión de logs y tracebacks antes de enviarlos a un LLM remoto: la ranura de 3B en GPU resume y recorta el texto para reducir el consumo de tokens del modelo en la nube.
- Flujos de trabajo con presupuesto de tokens limitado: el repositorio acompaña al kit `local-token-saver`, que usa las ranuras para filtrar y comprimir contexto antes de escalar a modelos mayores.
- Desarrollo en máquinas sin GPU dedicada: las ranuras pesada y media corren en RAM de sistema con `num_gpu 0`, lo que permite mantener un agente de código operativo en un portátil o servidor solo-CPU.
- Entornos con una GPU modesta de 4 GB: la ranura pequeña y `nomic-embed-text` caben en VRAM mientras los modelos grandes permanecen en RAM, aprovechando ambos recursos a la vez.
- Evaluación y experimentación con cuantizaciones: los Modelfiles sirven como plantilla para comparar `q4_K_M` frente a otras cuantizaciones con el mismo contexto fijado y condiciones de colocación reproducibles.
- Automatización de revisión de QA y shaders en pipelines locales: la ranura de 7B puede generar y revisar fragmentos cortos sin competir por memoria con la ranura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las cifras de velocidad, huella de memoria y ahorro de tokens son estimaciones ilustrativas de flujos típicos de agentes de código y no benchmarks garantizados; el rendimiento real depende de CPU, ancho de banda de RAM, cuantización, VRAM y tamaño del repositorio.

## Requisitos de hardware

- VRAM estimada: 4 GB para la ranura pequeña (`qwen2.5-coder:3b-instruct-q4_K_M`) más los embeddings de `nomic-embed-text`; 0 GB para las ranuras pesada y media, que se fijan a CPU con `num_gpu 0`.
- RAM de sistema: no especificada en la información disponible; debe cubrir el modelo de 30B (MoE, 3,3B activos) y el de 7B en cuantización `q4_K_M` simultáneamente, más el KV-cache de 8192 tokens por ranura.
- GPU recomendadas: no disponibles; el diseño asume una GPU con al menos 4 GB de VRAM para la ranura pequeña.
- Cabe en GPU de consumo: sí, la ranura pequeña está pensada para 4 GB de VRAM; las ranuras de 30B y 7B están configuradas para CPU.
- Opciones de despliegue: Ollama exclusivamente, con `OLLAMA_MAX_LOADED_MODELS=3` (o 4 si se mantiene `nomic-embed-text` cargado) y `OLLAMA_KEEP_ALIVE=24h`.
- Latencia y throughput: no disponibles; el autor no publica mediciones y remite a estimaciones ilustrativas.
- Ajuste de hilos: `num_thread 10` en las ranuras de CPU y `num_thread 4` en la de GPU, modificables según el número de núcleos físicos.

## Comparativa con modelos similares

| Aspecto | qu4cklabs/ollama-3slot-modelfiles | Qwen3-Coder-30B-A3B-Instruct (base) | Qwen2.5-Coder-7B-Instruct (base) |
|---|---|---|---|
| Tipo | Colección de Modelfiles de despliegue | Modelo MoE de código | Modelo denso de código |
| Parámetros | 30B + 7B + 3B según ranura | 30B totales, 3,3B activos | 7B |
| Contexto | 8192 tokens fijados por ranura | No disponible en la información proporcionada | No disponible en la información proporcionada |
| Licencia | MIT | No disponible en la información proporcionada | No disponible en la información proporcionada |
| Disponibilidad | Hugging Face (0 descargas, 0 likes) | Hugging Face y Ollama | Hugging Face y Ollama |
| Rendimiento | Sin benchmarks publicados | No disponible en la información proporcionada | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Las cifras de rendimiento y ahorro de tokens son estimaciones del autor, no mediciones reproducibles; no deben usarse como garantía en producción.
- El repositorio tiene 0 descargas y 0 likes y se creó el 31 de diciembre de 2026 según los metadatos, por lo que no hay evidencia de uso ni validación externa.
- Los Modelfiles dependen de modelos base que deben descargarse por separado con `ollama pull`; no se incluyen pesos.
- El contexto está fijado en 8192 tokens, insuficiente para repositorios grandes o conversaciones largas sin estrategias de recuperación.
- La colocación en CPU de los modelos de 30B y 7B implica latencia alta en comparación con inferencia en GPU; el diseño prioriza evitar recargas frente a la velocidad por token.
- No hay información sobre sesgos, idiomas soportados ni calidad de alucinación de los modelos base en la documentación proporcionada.
- La licencia MIT del repositorio cubre los Modelfiles, pero no necesariamente los modelos base subyacentes, cuyas licencias deben verificarse por separado antes de uso comercial.
- La configuración requiere ajustar `num_thread` al número de núcleos físicos de la máquina; valores por defecto inadecuados degradan el rendimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qu4cklabs/ollama-3slot-modelfiles
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- GitHub del kit: https://github.com/qu4cklabs/local-token-saver
- Space interactivo y estimador: https://huggingface.co/spaces/qu4cklabs/local-token-saver
- Web de QuackLabs: https://quacklabs.dev
- Contacto: contact@quacklabs.dev
