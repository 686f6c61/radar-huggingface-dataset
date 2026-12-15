# WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-v3

## Resumen

Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-v3 es un artefacto cuantizado del modelo Inkling 2 Mini de Thinking Machines, preparado por WaveCut para su motor de inferencia NInfer-all. Se trata de una cuantización IQ2_S (2,75 bits por peso) generada mediante las técnicas GSQ (asignación de rejillas y escalas aprendidas) y RCO (selección del tipo ggml por tensor bajo un presupuesto de tamaño) de ISTA-DASLab, que conserva el torre de visión en Q8_0 y los proyectores relativos en BF16.

El modelo subyacente es un transformer con bucles (looped transformer) de arquitectura mixta de expertos (MoE) con 26.400 millones de parámetros totales y 3.400 millones activos por token. Las 24 capas almacenadas se ejecutan como 48 visitas: un preludio de 6 capas, un núcleo de 12 capas repetido tres veces con los mismos pesos y una coda de 6 capas. Incluye soporte de visión, tool calling, razonamiento y decodificación especulativa mediante los borradores DSpark y DFlash2.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 26,4B parámetros en hardware con recursos limitados gracias a la cuantización agresiva (2,75 bits/peso) y a un motor especializado que multiplica los bloques ggml in situ sin recuantizar. Según ISTA-DASLab, esta cuantización conserva el 94,3 % del rendimiento medio del modelo original en AIME25, GPQA-Diamond y LiveCodeBench v6.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer con arquitectura MoE (24 capas almacenadas, 48 visitas) |
| Parámetros totales | 26,4B |
| Parámetros activos | 3,4B por token |
| Longitud de contexto | No disponible (atención completa en capas 5, 11, 17 y 23; ventana de 1.024 posiciones en el resto) |
| Tipos de cuantización | IQ2_S (2,75 bits/peso) en matrices; torre de visión Q8_0; proyectores relativos BF16; DFlash2 en Q8_G32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucles que ejecuta 24 capas almacenadas como 48 visitas: un preludio (capas 0-5), un núcleo (capas 6-17) repetido tres veces con los mismos pesos y una coda (capas 18-23), cada visita con sus propias claves, valores e historiales de convolución. La atención usa 24 cabezas de consulta sobre 8 cabezas KV de dimensión 128, sin rotación posicional, con una tabla aprendida de 1.024 distancias y sinks; las capas 5, 11, 17 y 23 atienden sobre todas las posiciones y el resto sobre una ventana de 1.024.

La capa MoE dispone de 128 expertos enrutados, 8 por token, con puntuaciones sigmoideas más sesgo de selección y activación SiTU sobre [gate; up] de anchura 1152, sin experto compartido. Los bancos [gate; up] están cuantizados en IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS e IQ2_S según la capa, y los bancos down en Q2_0 e IQ4_NL. La cuantización GSQ aprende rejillas y escalas por tensor y RCO elige el tipo ggml de cada tensor bajo un presupuesto de tamaño. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto con modo de razonamiento en bloques propios (etiquetas think).
- Comprensión de imágenes mediante la torre de visión del release (pipeline image-text-to-text).
- Tool calling y function calling con bloques JSON convertidos a llamadas OpenAI, salida estructurada y argumentos estrictos de herramienta.
- Razonamiento multi-paso y soporte de agentes.
- Decisiones tipadas y reranking.
- Decodificación especulativa con los borradores DSpark (por defecto con una petición) y DFlash2 (`--spec dflash2`), o por búsqueda en contexto.
- Capacidades multilingües: no disponible.
- Ejecución de hasta 8 peticiones concurrentes con reutilización de prefijo de prompt.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar imágenes junto con texto en conversaciones multi-turno, gestionando hasta 8 peticiones concurrentes con reutilización de prefijo para reducir latencia en diálogos repetitivos.
- Agentes autónomos con tool calling: los bloques JSON de llamada a herramientas se devuelven como llamadas OpenAI estándar, lo que facilita integrarlo en frameworks de agentes que necesitan argumentos estrictos y salida estructurada.
- Asistente de código con razonamiento: el modo de razonamiento en bloques propios y la evaluación en LiveCodeBench v6 lo hacen adecuado para tareas de generación y revisión de código donde se requiere traza de razonamiento.
- Análisis de documentos con imágenes: la torre de visión en Q8_0 permite extraer información de capturas, diagramas o formularios escaneados en pipelines de procesamiento documental.
- Reranking y clasificación tipada: las capacidades de decisiones tipadas y reranking permiten usarlo como componente de ordenación en sistemas de recuperación aumentada (RAG).
- Despliegue en hardware limitado: con 2,75 bits por peso y 3,4B parámetros activos, es viable ejecutar inferencia en GPU de consumo o en memoria host fijada, con los expertos enrutados en GPU, en RAM fijada o leídos desde el archivo.
- Servicio de inferencia de baja latencia: la decodificación especulativa con DSpark o DFlash2 acelera la generación en escenarios de una sola petición, útil para asistentes interactivos.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| AIME25, GPQA-Diamond y LiveCodeBench v6 (media) | 94,3 % del rendimiento medio del release original |

No se han publicado resultados desglosados por benchmark en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 10,5 GB; con cuantización IQ2_S (2,75 bits/peso) y 26,4B parámetros, el peso en disco ronda los 9-10 GB, más overhead de contexto y torre de visión.
- GPU recomendadas: no disponible de forma explícita; el motor NInfer-all permite colocar los expertos enrutados en GPU, en memoria host fijada o leerlos desde el archivo, lo que habilita configuraciones con VRAM reducida.
- GPU de consumo: no disponible de forma explícita, pero el tamaño del artefacto (10,5 GB) sugiere que puede caber en GPU de 12-16 GB con los expertos en RAM fijada.
- Opciones de despliegue: NInfer-all (fork de NInfer, rama `master` de iamwavecut/ninfer-all), imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream no soporta este artefacto.
- Latencia y throughput: no disponible; se menciona decodificación especulativa con DSpark y DFlash2 y hasta 8 peticiones concurrentes con reutilización de prefijo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-v3 | 26,4B totales / 3,4B activos | No disponible | Apache-2.0 | Hugging Face (NInfer-all) |
| Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all | 26,4B totales / 3,4B activos | No disponible | Apache-2.0 | Hugging Face (NInfer-all) |
| Inkling-2-Mini-UD-Q2_K_XL-NInfer-all (Unsloth) | 26,4B totales / 3,4B activos | No disponible | Apache-2.0 | Hugging Face (NInfer-all) |
| Inkling-2-Mini-UD-Q8_K_XL-NInfer-all (Unsloth) | 26,4B totales / 3,4B activos | No disponible | Apache-2.0 | Hugging Face (NInfer-all) |

Todas las alternativas comparten el mismo modelo base (thinkingmachines/Inkling-2-Mini) y difieren en el esquema de cuantización y el tamaño resultante. No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El artefacto solo funciona en NInfer-all (fork de NInfer); el NInfer upstream no lo soporta.
- La cuantización IQ2_S (2,75 bits/peso) implica pérdida de precisión: se conserva el 94,3 % del rendimiento medio del release en los benchmarks citados, pero no hay datos por tarea.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos.
- La longitud de contexto no está documentada; la atención es completa solo en 4 capas y de 1.024 posiciones en el resto, lo que limita el contexto efectivo.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes de terceros (borradores DSpark y DFlash2).
- El autor solicita patrocinio para mantener las GPU de desarrollo, lo que puede afectar a la continuidad del mantenimiento del motor.
- No hay datos de latencia ni throughput publicados, por lo que el dimensionamiento en producción requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Variante IQ3_S: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all
- Cuantizaciones Unsloth: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
- APEX-I MiniPlus V2.1: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
- Artículo arXiv referenciado: arxiv:2604.18556
