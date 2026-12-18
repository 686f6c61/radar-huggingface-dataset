# WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-v3

## Resumen

Inkling-2-Mini-UD-IQ1_M-NInfer-v3 es un artefacto de inferencia en formato NInfer v3 creado por el usuario WaveCut a partir de Inkling 2 Mini, un modelo de Thinking Machines con arquitectura de transformer con bucles (*looped transformer*) y mezcla de expertos (*MoE*) de 26,4 mil millones de parámetros totales y 3,4 mil millones activos por token. El artefacto parte de la cuantización UD-IQ1_M de Unsloth en GGUF y añade la torre de visión en Q8_0, el drafter DSpark de la release original y el drafter DFlash2 de incoai para decodificación especulativa.

La particularidad principal es que este archivo solo funciona con NInfer-all, el fork de NInfer mantenido por el propio autor (rama `master` de `iamwavecut/ninfer-all`), y no con el NInfer upstream, que rechaza el archivo. El motor ejecuta las matrices directamente sobre los bloques GGUF sin recuantizar nada; solo el drafter DFlash2 se cuantiza aquí de BF16 a filas de 8 bits en grupos de 32 (Q8_G32).

Es relevante porque permite ejecutar un modelo multimodal (image-text-to-text) con razonamiento, tool calling y decodificación especulativa en un tamaño de repositorio de 27,2 GB, lo que lo hace viable en GPUs de consumo con suficiente VRAM, aunque con la dependencia fuerte de un motor de inferencia no estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (*looped transformer*) y mezcla de expertos (MoE) |
| Parámetros totales | 26,4 B |
| Parámetros activos | 3,4 B por token |
| Longitud de contexto | No disponible (la atención usa ventana de 1.024 posiciones en la mayoría de capas y atención completa en las capas 5, 11, 17 y 23) |
| Tipos de cuantización | UD-IQ1_M (GGUF de Unsloth); torre de visión en Q8_0; drafter DFlash2 en Q8_G32; capas de atención en Q8_0, Q6_K, Q5_K y Q4_K según capa |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3) |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles: 24 capas almacenadas que se ejecutan como 48 visitas, con un preludio (capas 0-5), un núcleo (capas 6-17) que se repite tres veces con los mismos pesos y una coda (capas 18-23). Cada visita mantiene sus propias claves, valores e historiales de convolución. La atención usa 24 cabezas de consulta sobre 8 cabezas KV de dimensión 128, sin rotación posicional, con una tabla aprendida de 1.024 distancias y *attention sinks*. Las capas 5, 11, 17 y 23 atienden sobre todas las posiciones; el resto lo hace sobre una ventana de 1.024.

El artefacto no reentrena ni recuantiza el modelo: conserva los bloques ggml del GGUF de Unsloth byte a byte y el motor multiplica los bloques en su sitio. Incluye la torre de visión de la release en Q8_0 y dos drafters para decodificación especulativa (DSpark de la release y DFlash2 de incoai). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto con modo de razonamiento en bloques propios (etiquetas think).
- Procesamiento de imágenes mediante la torre de visión de la release (pipeline image-text-to-text).
- Tool calling y *function calling*: los bloques JSON de llamada a herramienta se devuelven como llamadas OpenAI.
- Salida estructurada y argumentos de herramienta estrictos.
- Decisiones tipadas y *reranking*.
- Razonamiento multi-paso y soporte de agentes.
- Decodificación especulativa con los drafters DSpark (por defecto con una petición) y DFlash2 (`--spec dflash2`), o por búsqueda en contexto.
- Concurrencia de una a ocho peticiones con reutilización de prefijo de prompt.
- Enrutamiento de expertos en GPU, en memoria de host fijada o leídos desde el archivo.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling nativo y devuelve llamadas a herramientas en formato OpenAI, lo que simplifica la integración con backends existentes.
- Asistentes con visión: al incluir torre de visión en Q8_0, puede responder preguntas sobre capturas de pantalla, documentos escaneados o imágenes en un flujo image-text-to-text.
- Agentes de automatización: el soporte de razonamiento en bloques separados, salida estructurada y argumentos estrictos permite encadenar pasos con validación de esquema en pipelines de agentes.
- Generación de código asistida: con tool calling y decodificación especulativa, es adecuado para autocompletado y edición de código en entornos con GPU de consumo.
- Reranking y clasificación: las decisiones tipadas y el reranking integrados permiten usarlo como componente de recuperación en sistemas RAG.
- Despliegue local con privacidad: el tamaño de 27,2 GB y la cuantización IQ1_M permiten ejecutarlo en estaciones de trabajo con GPU de gama alta sin depender de la nube.
- Evaluación de arquitecturas con bucles: para investigadores interesados en transformers con pesos compartidos entre visitas y MoE de bajo número de parámetros activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de calidad es la divergencia KL media de la cuantización UD-IQ1_M respecto a UD-Q8_K_XL medida por Unsloth: 0,0867, con el mismo token top en el 90,2 % de las posiciones. Para comparar, UD-IQ1_S es 0,26 GB más pequeño y tiene KLD 0,0911.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 27,2 GB, por lo que la inferencia completa requiere al menos esa cantidad de memoria entre VRAM y memoria de host fijada (los expertos enrutados pueden residir en memoria de host o leerse desde el archivo).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar GPU de gama alta con 24 GB o más si se descargan expertos a host, o 32-48 GB para residente completo.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) solo con expertos en host; no confirmado.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), builds compatibles desde la release `2026-12-17.4`, o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream no soporta este archivo. El drafter DSpark requiere release `2026-11-24.1` o posterior; DFlash2 requiere `2026-11-24.7` o posterior.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-UD-IQ1_M-NInfer-v3 | 26,4 B totales / 3,4 B activos | No disponible (ventana 1.024 en la mayoría de capas) | Apache-2.0 | Solo NInfer-all |
| Inkling-2-Mini (base, Thinking Machines) | 26,4 B totales / 3,4 B activos | No disponible | Apache-2.0 | Hugging Face |
| Inkling-2-Mini-GGUF (Unsloth) | 26,4 B totales / 3,4 B activos | No disponible | Apache-2.0 | GGUF estándar, compatible con llama.cpp |
| Otros artefactos NInfer-all de WaveCut (UD-Q2_K_XL, UD-Q3_K_XL, UD-IQ4_XS, APEX-I MiniPlus V2.1) | 26,4 B totales / 3,4 B activos | No disponible | Apache-2.0 | Solo NInfer-all |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las cifras de KLD de cuantización mencionadas.

## Limitaciones y advertencias

- Dependencia de motor: el archivo solo funciona con NInfer-all; el NInfer upstream lo rechaza. Esto limita la portabilidad y obliga a usar builds concretos.
- Cuantización agresiva: IQ1_M tiene una KLD media de 0,0867 frente a Q8_K_XL y solo coincide en el token top en el 90,2 % de las posiciones, lo que implica degradación notable en tareas sensibles.
- Ventana de atención reducida: la mayoría de capas atienden solo sobre 1.024 posiciones, lo que limita el contexto efectivo aunque el modelo pueda declarar más.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe.
- Sesgos y alucinación: no hay documentación disponible sobre sesgos conocidos ni tasas de alucinación.
- Licencia Apache-2.0: permite uso comercial, pero el artefacto concreto depende de un fork mantenido por un particular que solicita patrocinio para costear las GPU; no hay garantía de mantenimiento a largo plazo.
- El drafter DFlash2 está cuantizado aquí a Q8_G32 desde BF16, lo que introduce una fuente adicional de error en la decodificación especulativa.
- No se han publicado benchmarks del modelo base en la información disponible, por lo que la evaluación de calidad queda pendiente.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- NInfer-all (fork del motor): https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- NInfer upstream: https://github.com/Neroued/ninfer
- Otros artefactos del autor:
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
