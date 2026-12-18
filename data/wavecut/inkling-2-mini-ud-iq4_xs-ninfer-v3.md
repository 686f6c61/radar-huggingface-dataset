# WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3

## Resumen

Inkling 2 Mini UD-IQ4_XS NInfer v3 es un artefacto cuantizado en formato GGUF del modelo Inkling 2 Mini de Thinking Machines, preparado por WaveCut para su fork del motor de inferencia NInfer (NInfer-all). El modelo original es un transformer con arquitectura de bucle (*looped transformer*) y mezcla de expertos (MoE) de 26.400 millones de parámetros totales, con 3.400 millones activos por token. Esta versión concreta conserva los bloques ggml del GGUF de Unsloth sin recuantizar las matrices y añade la torre de visión en Q8_0, el borrador DSpark del release original y el borrador DFlash2 de incoai para decodificación especulativa.

La relevancia de este artefacto radica en que demuestra una integración completa de un modelo multimodal MoE con razonamiento, tool calling y decodificación especulativa en un único fichero de 16,5 GB, ejecutable con el motor NInfer-all. No obstante, está estrictamente ligado a ese fork: las builds estándar de NInfer rechazan el fichero, y se requiere una versión concreta del motor (release 2026-11-24.7 o posterior para DFlash2). El repositorio acumula 65.354 descargas y 16 likes, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (24 capas almacenadas ejecutadas como 48 visitas: prelude 0-5, core 6-17 repetido 3 veces, coda 18-23) |
| Parametros totales | 26,4 B |
| Parametros activos | 3,4 B por token |
| Longitud de contexto | No disponible (las capas 5, 11, 17 y 23 atienden todas las posiciones; el resto, 1.024 posiciones; tabla de distancias aprendida de 1.024) |
| Tipos de cuantizacion | UD-IQ4_XS (GGUF de Unsloth), NVFP4 en 20 de 24 capas MoE, Q5_K/Q4_K/IQ4_XS en bancos gate/up, Q5_0/IQ4_NL en down, Q8_0 en torre de visión, Q8_G32 en DFlash2 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (motor NInfer v3; fichero de 16.595.277.824 bytes sin DFlash2, 16.494.910.976 bytes en revisión ad9f2f11) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de bucle: 24 capas físicas se ejecutan como 48 visitas, donde el núcleo (capas 6-17) se repite tres veces compartiendo pesos pero manteniendo historiales propios de claves, valores y convoluciones en cada visita. La atención usa 24 cabezas de consulta sobre 8 cabezas KV de dimensión 128, sin rotación posicional, con una tabla aprendida de 1.024 distancias y *attention sinks*. La capa MoE tiene 128 expertos enrutados con 8 activos por token, puntuaciones sigmoideas con sesgo de selección, activación SiTU sobre `[gate; up]` de anchura 1.152 y sin experto compartido. El vocabulario tiene 201.024 filas con cabeza no atada y *soft cap* de 30.

La torre de visión es un ViT con fila de clase, filas de posición redimensionadas, cabezas rotadas 2D, fusión 2x2 y un proyector de dos capas, con hasta 4.096 posiciones por imagen. El artefacto incluye dos borradores de decodificación especulativa: DSpark (del release original) y DFlash2 (de incoai, cuantizado a Q8_G32). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto con razonamiento en bloques propios del modelo (etiquetas think).
- Tool calling con bloques JSON devueltos como llamadas OpenAI, salida estructurada y argumentos estrictos de herramienta.
- Decisión tipada y reranking.
- Procesamiento de imágenes a través de la torre de visión (pipeline image-text-to-text).
- Decodificación especulativa con borradores DSpark y DFlash2, o mediante búsqueda por contexto.
- Concurrencia de hasta 8 peticiones con reutilización de prefijos de prompt.
- Ejecución de expertos enrutados en GPU, en memoria de host fijada o leídos directamente del fichero.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta imágenes y texto, y con hasta 8 peticiones concurrentes con reutilización de prefijos de prompt puede gestionar conversaciones multi-turno con capturas o documentos adjuntos.
- Agentes con uso de herramientas: los bloques JSON de tool calling se devuelven como llamadas OpenAI, lo que permite integrarlo en orquestadores de agentes con argumentos estrictos y salida estructurada.
- Razonamiento con modo think: los bloques de razonamiento propios del modelo permiten separar el proceso interno de la respuesta final en tareas de análisis o matemáticas.
- Inferencia especulativa de baja latencia: con los borradores DSpark y DFlash2 integrados, es adecuado para escenarios de una sola petición donde la latencia por token es crítica.
- Reranking y decisión tipada: el soporte nativo de decisiones tipadas y reranking lo hace útil en pipelines de recuperación aumentada (RAG) para seleccionar y ordenar documentos.
- Despliegue en hardware limitado: al mantener 3,4 B parámetros activos por token y permitir leer expertos desde el fichero o memoria de host fijada, puede ejecutarse en equipos con VRAM moderada.
- Procesamiento de documentos con visión: la torre ViT con hasta 4.096 posiciones por imagen permite extraer información de capturas, diagramas o páginas escaneadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero pesa 16.595.277.824 bytes (unos 15,5 GiB) y los expertos enrutados pueden residir en GPU, en memoria de host fijada o leerse del fichero, lo que reduce la VRAM necesaria a costa de latencia.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; el tamaño del fichero sugiere que requiere al menos una GPU con más de 16 GB de VRAM si se carga completo, o memoria de host fijada en caso contrario.
- Opciones de despliegue: exclusivamente NInfer-all (rama master de iamwavecut/ninfer-all), release 2026-12-17.4 o compatible; imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan el fichero.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini UD-IQ4_XS NInfer v3 (este) | 26,4 B totales / 3,4 B activos | No disponible | Apache 2.0 | Solo NInfer-all |
| thinkingmachines/Inkling-2-Mini | 26,4 B totales / 3,4 B activos | No disponible | No disponible | Hugging Face (modelo base) |
| unsloth/Inkling-2-Mini-GGUF | 26,4 B totales / 3,4 B activos | No disponible | No disponible | Hugging Face (GGUF base) |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del motor: solo funciona con NInfer-all; las builds estándar de NInfer lo rechazan.
- Requiere versiones concretas del motor: DSpark necesita el commit `603a99ca` o posterior (release 2026-11-24.1); DFlash2 necesita release 2026-11-24.7 o posterior.
- Idiomas soportados no documentados.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el GGUF de origen tienen licencias no especificadas en la información disponible.
- El autor solicita patrocinio para mantener los alquileres de GPU de NInfer-all, lo que indica que el soporte del motor depende de financiación externa.
- No hay benchmarks publicados que permitan validar el rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de origen: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor NInfer: https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Contacto del autor: https://selit.ski/#contact
