# WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-v3

## Resumen

Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-v3 es un artefacto de inferencia en formato NInfer v3 (no GGUF estándar) publicado por WaveCut a partir del modelo base Inkling 2 Mini de Thinking Machines, un transformer con arquitectura de bucle (looped transformer) y mezcla de expertos (MoE) de 26.400 millones de parámetros totales con 3.400 millones activos por token. El artefacto parte de la cuantización GSQ-RCO IQ2_S de ISTA-DASLab (2,75 bits por peso) y la empaqueta para NInfer-all, un fork del motor NInfer.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización de bajo bit (GSQ con asignaciones de rejilla aprendidas y RCO que selecciona el tipo ggml de cada tensor bajo un presupuesto de tamaño); por otro, deja claro que el artefacto **solo se ejecuta en NInfer-all**, no en el NInfer upstream ni en llama.cpp, vLLM u Ollama. El repositorio ocupa 10,5 GB e incluye la torre de visión en Q8_0, el drafter DSpark de la release y el drafter DFlash2 de incoai.

La cuantización IQ2_S es la más pequeña de las cuatro variantes GSQ-RCO y, según ISTA-DASLab, conserva el 94,3 % del rendimiento medio de la release en AIME25, GPQA-Diamond y LiveCodeBench v6. El modelo soporta razonamiento, tool calling, visión, decodificación especulativa y hasta ocho peticiones concurrentes con reutilización de prefijo de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE con atención por ventana y sinks; 24 capas almacenadas que se ejecutan como 48 visitas (preludio 0-5, núcleo 6-17 tres veces con los mismos pesos, coda 18-23) |
| Parametros totales | 26,4 B |
| Parametros activos | 3,4 B por token |
| Longitud de contexto | no disponible de forma explícita; la atención usa ventana de 1.024 posiciones en la mayoría de capas y atención completa en las capas 5, 11, 17 y 23, con una tabla aprendida de 1.024 distancias |
| Tipos de cuantizacion | IQ2_S (2,75 bits por peso) para las matrices GSQ-RCO; torre de visión en Q8_0; proyecciones de atención en IQ4_XS, Q4_K, Q5_K, Q6_K y Q8_0 según el tensor; bancos [gate; up] de expertos en IQ1_S (7 capas), IQ1_M (3), IQ2_XXS (5), IQ2_XS (6) e IQ2_S (3); bancos down en Q2_0; drafter DFlash2 en Q8_G32; tabla de tokens y proyecciones relativas en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefacto NInfer v3 (bloques ggml del GGUF original conservados byte a byte); no es un GGUF cargable por llama.cpp |

## Arquitectura y entrenamiento

El modelo es un transformer con pesos compartidos por bucle: 24 capas almacenadas se ejecutan como 48 visitas, de modo que el núcleo (capas 6-17) se recorre tres veces con los mismos pesos, cada visita con sus propias claves, valores e historiales de convolución. La atención usa 24 cabezas de consulta sobre 8 cabezas KV de dimensión 128, sin rotación posicional, con una tabla aprendida de 1.024 distancias y sinks de atención; las capas 5, 11, 17 y 23 atienden sobre todas las posiciones y el resto sobre una ventana de 1.024.

La capa MoE tiene 128 expertos enrutados, 8 por token, con puntuaciones sigmoideas más un sesgo de selección, activación SiTU sobre la concatenación [gate; up] de anchura 1.152 y sin experto compartido. La cuantización GSQ asigna a cada tensor rejillas y escalas aprendidas, y RCO elige el tipo ggml de cada tensor bajo un presupuesto de tamaño; el artefacto no recuantiza nada del GGUF de origen salvo el drafter DFlash2. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con el razonamiento del modelo en bloques propios (etiquetas think).
- Generación de código y matemáticas, evaluado en LiveCodeBench v6, AIME25 y GPQA-Diamond.
- Visión: pipeline image-text-to-text con la torre de visión de la release en Q8_0.
- Tool calling y function calling: los bloques JSON de llamada a herramienta se devuelven como tool calls en formato OpenAI, con argumentos estrictos.
- Salida estructurada y decisiones tipadas, además de reranking.
- Decodificación especulativa con el drafter DSpark de la release (activo por defecto con una sola petición), con el drafter DFlash2 de incoai mediante `--spec dflash2`, o por búsqueda en contexto.
- Concurrencia de una a ocho peticiones con reutilización de prefijo de prompt.
- Enrutado de expertos configurable: en GPU, en memoria de host fijada o leídos directamente del archivo.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de razonamiento con tool calling en producción: el motor devuelve los bloques JSON como tool calls OpenAI y aplica argumentos estrictos, lo que permite integrar el modelo en agentes que encadenan llamadas a APIs sin postprocesado propio.
- Atención al cliente multi-turno: la reutilización de prefijo de prompt y la concurrencia de hasta ocho peticiones reducen el coste de conversaciones largas con un system prompt compartido.
- Análisis de documentos e imágenes: el pipeline image-text-to-text con torre de visión en Q8_0 permite extraer información de capturas, diagramas o documentos escaneados dentro del mismo flujo de chat.
- Generación de código asistida: con 3,4 B de parámetros activos por token y decodificación especulativa, es adecuado para autocompletado y revisión de código en entornos con VRAM limitada.
- Reranking y clasificación en pipelines de recuperación: las decisiones tipadas y el reranking permiten usarlo como etapa de ordenación en un sistema RAG.
- Evaluación de cuantizaciones de bajo bit: el artefacto sirve como referencia reproducible para medir la pérdida de calidad de IQ2_S frente a IQ3_S y las variantes Unsloth (UD-IQ1_M a UD-Q8_K_XL) sobre el mismo modelo base.
- Despliegue en un único equipo con memoria de host: la opción de mantener los expertos enrutados en memoria de host fijada o leerlos del archivo permite ejecutar el modelo cuando la VRAM no cubre los 26,4 B de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la información disponible. El único dato aportado por el autor es que ISTA-DASLab midió, para la cuantización GSQ-RCO IQ2_S, el 94,3 % del rendimiento medio de la release sobre AIME25, GPQA-Diamond y LiveCodeBench v6.

| Metrica | Valor |
|---|---|
| AIME25 | no disponible (solo el porcentaje agregado del 94,3 % frente a la release) |
| GPQA-Diamond | no disponible (solo el porcentaje agregado del 94,3 % frente a la release) |
| LiveCodeBench v6 | no disponible (solo el porcentaje agregado del 94,3 % frente a la release) |
| MMLU / HumanEval / GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 10,5 GB, por lo que los pesos en disco caben en una GPU de 12 GB si se cargan completos; con expertos en memoria de host fijada o leídos del archivo, el requisito de VRAM puede bajar del tamaño total de los pesos.
- GPU recomendadas: no disponible; el autor no publica una lista de GPU probadas.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 12 GB o más con los pesos completos en VRAM, y en tarjetas menores si se descargan expertos a memoria de host; no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), instalable desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream no lo soporta; no hay soporte para llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles. El motor soporta decodificación especulativa con DSpark (por defecto con una petición) o DFlash2, y de una a ocho peticiones concurrentes con reutilización de prefijo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-v3 | 26,4 B totales, 3,4 B activos (MoE) | no disponible (ventana de 1.024 en la mayoría de capas) | 94,3 % del medio de la release en AIME25, GPQA-Diamond y LiveCodeBench v6 | Apache 2.0 | Solo NInfer-all |
| Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all | 26,4 B totales, 3,4 B activos | igual que el modelo base | no disponible | Apache 2.0 | Solo NInfer-all |
| Inkling-2-Mini-UD-IQ1_M-NInfer-all (Unsloth) | 26,4 B totales, 3,4 B activos | igual que el modelo base | no disponible | Apache 2.0 | Solo NInfer-all |
| Inkling-2-Mini-UD-Q8_K_XL-NInfer-all (Unsloth) | 26,4 B totales, 3,4 B activos | igual que el modelo base | no disponible | Apache 2.0 | Solo NInfer-all |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base Inkling 2 Mini y comparten su licencia y su dependencia del motor NInfer-all. La diferencia entre ellas es el tamaño en disco y la pérdida de calidad asociada al número de bits por peso; IQ2_S es la variante más pequeña de las cuatro GSQ-RCO, y las variantes Unsloth cubren desde UD-IQ1_M hasta UD-Q8_K_XL.

## Limitaciones y advertencias

- Dependencia de motor: el artefacto solo funciona en NInfer-all, un fork mantenido por un único autor; el NInfer upstream no lo soporta. Esto implica riesgo de mantenimiento y de compatibilidad con futuras versiones.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base (thinkingmachines/Inkling-2-Mini) y de la cuantización de ISTA-DASLab antes de desplegar en producción.
- Cuantización agresiva: IQ2_S corresponde a 2,75 bits por peso, con bancos de expertos en IQ1_S, IQ1_M, IQ2_XXS y IQ2_XS; aunque se conserva el 94,3 % del rendimiento medio en tres benchmarks, no hay datos publicados sobre otros dominios ni sobre degradación en tareas de visión o tool calling.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación para esta cuantización.
- Contexto: la atención por ventana de 1.024 posiciones en la mayoría de capas limita el alcance efectivo del contexto largo, aunque las capas 5, 11, 17 y 23 atienden sobre todas las posiciones; no se publica la longitud máxima soportada.
- Idiomas: no se dispone de la lista de idiomas soportados, por lo que no se puede garantizar el rendimiento en castellano.
- Sesgos: no se han publicado análisis de sesgos del modelo base ni de la cuantización.
- Producción: el autor pide patrocinadores para costear las GPU de desarrollo de NInfer-all, lo que sugiere un proyecto con recursos limitados y sin garantías de soporte continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización GGUF de origen: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Variante IQ3_S: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all
- Variantes Unsloth: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
- Variante APEX-I MiniPlus V2.1: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Motor NInfer upstream: https://github.com/Neroued/ninfer
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Paper referenciado en los tags: arxiv:2604.18556
- Contacto del autor: https://selit.ski/#contact
