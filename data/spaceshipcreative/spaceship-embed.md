# SpaceshipCreative/Spaceship-Embed

## Resumen

Spaceship-Embed es un modelo de embeddings de 596 millones de parámetros desarrollado por SpaceshipCreative, especializado en recuperación de memoria para agentes conversacionales. Se trata de un fine-tune del modelo base `microsoft/harrier-oss-v1-0.6b` (derivado de Qwen3-0.6B, 28 capas, 1024 dimensiones y 32K de contexto) que resuelve un problema concreto: el modelo base depende en exceso de prefijos de instrucción en las consultas, de modo que cuando se le interroga sin prompt su rendimiento en recuperación general cae drásticamente (NanoBEIR de 66,3 a 54,7 y SCIDOCS de 23,19 a 7,93).

Spaceship-Embed destila la capacidad de recuperación sin prompt directamente en los pesos, de forma que funciona con consultas crudas y sin instrucciones, tal como las envía un servicio de inferencia de embeddings en producción. Está afinado específicamente para los sistemas de memoria de agentes Hindsight y Honcho, y se distribuye con licencia MIT, lo que lo hace atractivo para integraciones comerciales.

El modelo forma parte de una suite de tres componentes (motor de decisión, motor de embeddings y motor de reranking) orientada a construir pilas completas de memoria de agente. Su relevancia actual radica en que cubre un nicho poco atendido: embeddings optimizados para recuperación de memoria a largo plazo en agentes, con despliegue directo sobre Text Embeddings Inference (TEI) en aproximadamente 1,8 GiB de VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B, 28 capas), fine-tune de `microsoft/harrier-oss-v1-0.6b` |
| Parámetros totales | 596.049.920 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantización | float16 (recomendado en TEI); no se detallan otras cuantizaciones en la información disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con sentence-transformers y TEI) |
| Dimensión de embedding | 1024 |
| Librería | sentence-transformers |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura Qwen3-0.6B (28 capas, 1024 dimensiones de embedding, 32K de contexto) heredada de `microsoft/harrier-oss-v1-0.6b`. El fine-tune se realizó mediante aprendizaje contrastivo multitarea con GradCache, destilando la capacidad de recuperación sin prompt desde un profesor de mayor tamaño (`Qwen/Qwen3-Embedding-8B`) con minería de negativos duros y enmascaramiento de falsos negativos. Además, se aplicó alineación entre anclas sin prompt y anclas con prompt, y una fusión WiSE-FT con α = 0,75 (variante v2e).

La innovación principal es la eliminación de la dependencia de prefijos de instrucción: el modelo base requería consultas con formato `Instruct: ...\nQuery: `, mientras que Spaceship-Embed logra niveles de recuperación equivalentes a los de un modelo con prompt pero usando consultas crudas. La información reporta una paridad de fusión (merge parity) mínima de 0,999774 en similitud coseno frente al adaptador PEFT, lo que indica que la fusión de pesos preserva fielmente el comportamiento del adaptador.

## Capacidades

- Generación de embeddings de texto para recuperación (retrieval) en inglés, sin necesidad de prefijos ni instrucciones en la consulta.
- Recuperación de memoria de agente a largo plazo, optimizada para los sistemas Hindsight y Honcho.
- Soporte de contexto largo de hasta 32K tokens, adecuado para memorias extensas y documentos largos.
- Capacidad de recuperación general en inglés medida en NanoBEIR y SCIDOCS.
- Evaluación específica en BEAM 100K (recuperación de memoria a gran escala).
- Despliegue nativo en Hugging Face Text Embeddings Inference (TEI) y compatible con vLLM.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio; es un modelo exclusivamente de embeddings.

## Casos de uso

- Memoria de agentes conversacionales: el modelo indexa y recupera recuerdos de interacciones pasadas en sistemas como Hindsight y Honcho, con un R@10 del 90,4 % y 84,3 % respectivamente en sus evaluaciones nativas, lo que permite mantener coherencia en conversaciones de largo recorrido.
- Recuperación aumentada en asistentes de soporte: se usaría para indexar documentación y tickets históricos y recuperar fragmentos relevantes ante consultas de usuarios, aprovechando que no requiere reformular la consulta con instrucciones.
- Búsqueda semántica en bases de conocimiento internas: al funcionar con consultas crudas, se integra directamente en pipelines de búsqueda sin capa de preprocesado de prompts, reduciendo latencia y complejidad.
- Recuperación de memoria a gran escala (BEAM 100K): adecuado para escenarios con cientos de miles de recuerdos donde se necesita recuperar los positivos correctos dentro del top-50 (94,9 % R@50).
- Sistemas de recomendación basados en contenido: los embeddings de 1024 dimensiones permiten calcular similitud entre ítems y consultas para sugerir contenido relacionado.
- Deduplicación y agrupamiento de textos: los embeddings permiten detectar documentos o mensajes casi idénticos mediante similitud coseno, con una calibración de coseno que mantiene el 95,8 % de los positivos por encima de 0,30.
- Componente de una pila RAG completa: se integra como motor de embeddings (puerto 8002) junto al motor de decisión AMMiE-2B y el reranker Vetti-Rerank-1.5B para construir un pipeline de recuperación en tres etapas.

## Benchmarks y rendimiento

Evaluaciones realizadas estrictamente sin prompt (modo `none`, equivalente a producción en TEI):

| Modelo (mismo harness) | Params / Prompt | NanoBEIR (nDCG@10) | SCIDOCS (nDCG@10) | BEAM 100K (R@1 / R@10 / R@50) | Hindsight nativo (nDCG@10 / R@10 / R@50) | Honcho nativo (nDCG@10 / R@10 / R@50) |
|---|---|---|---|---|---|---|
| hindsight-ai/hs-embed-1 (CPU) | 112M / none | 61,3 | 19,67 | 26,5 / 57,5 / 80,3 | — | — |
| Base harrier-oss-v1-0.6b | 596M / none | 54,7 | 7,93 | 31,8 / 71,0 / 91,5 | — | — |
| Base harrier-oss-v1-0.6b | 596M / web prompt | 66,3 | 23,19 | 38,9 / 78,9 / 95,8 | — | — |
| harrier-oss-v1-0.6b-hindsight-v1 | 596M / none | 63,1 | 8,13 | 27,9 / 70,1 / 92,4 | — | — |
| Spaceship-Embed (v2e α=0,75) | 596M / none | 66,4 | 25,71 | 36,6 / 80,6 / 94,9 | 72,73 / 90,43 / 98,40 | 70,14 / 84,32 / 99,17 |

Datos adicionales reportados: el 95,8 % de los positivos dorados en BEAM 100K mantienen similitud coseno ≥ 0,30 (frente al 7,32 % por debajo de 0,30 en la versión v1), y la paridad de fusión mínima frente al adaptador PEFT es de 0,999774.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GiB en float16 con TEI.
- GPU recomendadas: H100/H200 (tag `hopper-1.9.4`), GPUs Blackwell `sm_120` (tag `120-1.9.4`), Ada/L4 (tag `89-1.9.4`), Ampere RTX 3090 (tag `86-1.9.4`).
- Cabe holgadamente en GPUs de consumo como la RTX 3090 y en tarjetas Ada de gama media.
- Opciones de despliegue: Hugging Face Text Embeddings Inference (TEI 1.9.4, recomendado), vLLM, y sentence-transformers.
- Configuración TEI sugerida: `--dtype float16`, `--auto-truncate`, `--max-concurrent-requests 512`, `--max-batch-tokens 16384`, `--max-client-batch-size 64`.
- Latencia y throughput: no se proporcionan cifras concretas de latencia o throughput para este modelo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | NanoBEIR (nDCG@10, sin prompt) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spaceship-Embed | 596M | 32K | 66,4 | MIT | Hugging Face, TEI, vLLM |
| Base harrier-oss-v1-0.6b | 596M | 32K | 54,7 | MIT | Hugging Face |
| harrier-oss-v1-0.6b-hindsight-v1 | 596M | 32K | 63,1 | MIT (según modelo base) | Hugging Face |
| hindsight-ai/hs-embed-1 | 112M | no disponible | 61,3 | no disponible | Hugging Face |

Frente al modelo base, Spaceship-Embed mejora NanoBEIR de 54,7 a 66,4 y SCIDOCS de 7,93 a 25,71 sin usar prompt, superando incluso al modelo base con prompt en NanoBEIR (66,4 frente a 66,3). Frente a la versión v1 del propio autor, mejora NanoBEIR (63,1 → 66,4), SCIDOCS (8,13 → 25,71) y BEAM 100K R@10 (70,1 → 80,6).

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- Es un modelo de embeddings, no generativo: no produce texto, no razona ni ejecuta tool calling.
- El rendimiento está optimizado para memoria de agente; su uso en otras tareas de recuperación puede no igualar los resultados reportados.
- Riesgo de alucinación no aplica directamente al ser un modelo de recuperación, pero la calidad de los resultados depende de la calidad del corpus indexado.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base `microsoft/harrier-oss-v1-0.6b` del que deriva.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.
- Las cifras de benchmarks provienen del propio autor del modelo y no de una evaluación de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/SpaceshipCreative/Spaceship-Embed
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Repositorio de despliegue, entrenamiento y benchmarks: https://github.com/SpaceshipCreative/Spaceship-Embed
- Pila completa de tres motores Hindsight: https://github.com/SpaceshipCreative/hindsight-models
- Versión v1 archivada: https://huggingface.co/SpaceshipCreative/harrier-oss-v1-0.6b-hindsight-v1
- Motor de decisión AMMiE-2B: https://huggingface.co/SpaceshipCreative/AMMiE-2B
- Reranker Vetti-Rerank-1.5B: https://huggingface.co/SpaceshipCreative/Vetti-Rerank-1.5B
- Hindsight: https://hindsight.ai y https://github.com/hindsightai/hindsight
- Honcho: https://honcho.dev y https://github.com/plastic-labs/honcho
