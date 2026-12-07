# WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3

## Resumen

Inkling 2 Mini UD-IQ4_XS NInfer v3 es un artefacto de inferencia del modelo Inkling 2 Mini de Thinking Machines, empaquetado por WaveCut para el motor NInfer. Se trata de un transformer con arquitectura de bucle (looped transformer) y mezcla de expertos (MoE) de 26.400 millones de parámetros totales, de los cuales solo 3.400 millones se activan por token. El modelo base combina razonamiento, visión y tool calling, y este artefacto lo hace ejecutable en un único fichero de 16 GiB.

La relevancia de esta ficha está en el formato: no es un GGUF al uso, sino un contenedor `.ninfer` propietario del motor NInfer que preserva los bloques ggml del GGUF original byte a byte, sin recuantizar las matrices. Incorpora además dos drafters de decodificación especulativa (DSpark del release original y DFlash2 de incoai) y la torre de visión en Q8_0, todo en un solo fichero de 17.230.821.888 bytes.

El modelo resuelve el problema de desplegar un MoE multimodal de 26B con contexto largo en hardware moderado, gracias a la cuantización mixta (NVFP4 en 20 de 24 capas MoE, Q8_0 en atención) y a la decodificación especulativa integrada. Su licencia Apache 2.0 facilita el uso comercial, aunque el motor NInfer es necesario para ejecutarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer + MoE (24 capas almacenadas ejecutadas como 48 visitas) |
| Parametros totales | 26,4 mil millones |
| Parametros activos | 3,4 mil millones por token |
| Longitud de contexto | 1.024 posiciones en atención local; capas 5, 11, 17 y 23 sobre todas las posiciones (contexto global no especificado) |
| Tipos de cuantizacion | NVFP4 (20 capas MoE), Q5_K/Q4_K/IQ4_XS (4 capas MoE), Q8_0/Q6_K/Q5_K (atención), Q8_0 (visión), Q8_G32 (DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario de NInfer; bloques ggml del GGUF subyacente) |

## Arquitectura y entrenamiento

El modelo es un transformer con bucle: 24 capas almacenadas que se ejecutan como 48 visitas, con un preludio (capas 0-5), un núcleo (capas 6-17) repetido tres veces con los mismos pesos y una coda (capas 18-23). Cada visita mantiene sus propias claves, valores e historiales de convolución. La atención usa 24 cabezas de consulta sobre 8 cabezas KV de 128 dimensiones, sin rotación posicional, con una tabla aprendida de 1.024 distancias y sinks; las capas 5, 11, 17 y 23 atienden sobre todas las posiciones y el resto sobre ventanas de 1.024.

La capa MoE tiene 128 expertos enrutados, 8 por token, con puntuaciones sigmoideas más un sesgo de selección y activación SiTU sobre [gate; up] de anchura 1152, sin experto compartido. El tokenizer tiene 201.024 filas con cabeza no atada y soft cap de 30. La torre de visión es un ViT con fila de clase, filas de posición redimensionadas, cabezas con rotación 2D, fusión 2x2 y proyector de dos capas, con hasta 4.096 posiciones por imagen. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con bloques de razonamiento propios del modelo.
- Comprensión de imágenes mediante la torre de visión del release (pipeline image-text-to-text).
- Tool calling: los bloques JSON de llamada a herramientas se devuelven como tool calls compatibles con OpenAI, con argumentos estrictos.
- Salida estructurada y decisiones tipadas, además de reranking.
- Decodificación especulativa integrada: drafter DSpark por defecto con una petición en curso, o DFlash2 con `--spec dflash2`, o por búsqueda en contexto.
- Concurrencia de una a ocho peticiones con reutilización de prefijo de prompt.
- Ejecución de expertos en GPU, en memoria de host fijada o leídos del propio fichero.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas de ticketing o CRM, devolviendo llamadas estructuradas que el backend puede ejecutar directamente.
- Análisis de documentos con imágenes: la torre de visión permite extraer información de capturas, formularios o diagramas y combinarla con razonamiento textual en un mismo pipeline.
- Generación de código en producción: la salida estructurada y los argumentos estrictos de herramientas permiten integrarlo en pipelines de CI/CD para generar parches, ejecutar tests y proponer correcciones.
- Agentes autónomos de múltiples pasos: el modo de razonamiento propio y la concurrencia de hasta ocho peticiones con reutilización de prefijo encajan con flujos de agente que comparten contexto largo.
- Reranking y clasificación de candidatos: la capacidad de decisiones tipadas y reranking permite ordenar resultados de búsqueda o filtrar respuestas en un sistema RAG.
- Despliegue en hardware moderado: el fichero de 16 GiB con expertos NVFP4 y decodificación especulativa permite servir el modelo en una sola GPU de 24 GB o repartiendo expertos en memoria de host.
- Asistente multimodal en local: al caber en una GPU de consumo con cuantización mixta, sirve para prototipos de asistente con imagen y texto sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 16,0 GiB; con overhead del motor y caché KV para ocho peticiones conviene prever 20-24 GB de VRAM si todos los expertos residen en GPU.
- GPU recomendadas: RTX 4090 (24 GB) para el modelo completo en GPU; A100 40/80 GB y H100 para mayor concurrencia y contexto.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 (24 GB); en GPUs de 16 GB requiere mantener expertos en memoria de host fijada o leerlos del fichero.
- Opciones de despliegue: exclusivamente el motor NInfer (rama `master` de iamwavecut/ninfer-all), en release `2026-11-24.7` o posterior para DFlash2; las builds estándar de NInfer rechazan este fichero. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificación especulativa con DSpark o DFlash2 está pensada para reducir la latencia de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling 2 Mini (este artefacto) | 26,4B | 3,4B | 1.024 local / global en 4 capas | Apache 2.0 | `.ninfer` |
| Inkling 2 Mini original (thinkingmachines) | 26,4B | 3,4B | no disponible | Apache 2.0 | safetensors/BF16 |
| Inkling 2 Mini GGUF (unsloth) | 26,4B | 3,4B | no disponible | Apache 2.0 | GGUF |

No se dispone de datos de benchmarks para comparar el rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Dependencia total del motor NInfer: las builds estándar rechazan el fichero y se requiere la rama `master` de iamwavecut/ninfer-all, con release mínima `2026-11-24.7` para DFlash2 y commit `603a99ca` para el drafter DSpark en layout mainline.
- El formato `.ninfer` es propietario y no es portable a llama.cpp, vLLM, Ollama ni TGI, lo que limita la integración en stacks existentes.
- La atención local se limita a 1.024 posiciones en la mayoría de capas; solo cuatro capas atienden globalmente, por lo que el contexto efectivo para tareas de recuperación larga puede ser menor de lo esperado.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- Riesgo de alucinación inherente a los modelos generativos; no hay datos publicados de evaluación que permitan acotarlo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE incluido en el repositorio por posibles atribuciones adicionales.
- El autor solicita patrocinio para costear las GPU del proyecto; no afecta a la licencia, pero indica que el mantenimiento del motor puede depender de financiación externa.
- El repositorio ocupa 67,1 GB por las revisiones históricas; descargar solo la revisión actual evita transferir ficheros obsoletos.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Drafter DFlash2 de incoai: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
