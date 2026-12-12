# sf0Jmn/pqcly-merged

## Resumen

Qwen3.6-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen de Alibaba. Se trata de la primera variante de pesos abiertos de la serie Qwen3.6, construida sobre la arquitectura de la generación Qwen3.5 y orientada explícitamente a flujos de trabajo de programación agéntica y razonamiento a nivel de repositorio. El modelo combina una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención completa (Gated Attention) con una capa de mezcla de expertos (MoE) de 256 expertos, de los cuales se activan 8 enrutados más 1 compartido por token.

Con 35.951.822.704 parámetros totales y aproximadamente 3.000 millones activos por token, el modelo ofrece un equilibrio entre capacidad y coste de inferencia: el cómputo por token se mantiene bajo mientras el conocimiento almacenado es el de un modelo denso de mayor tamaño. Su ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000, lo sitúa en la gama alta para tareas de ingeniería de software y análisis de documentos extensos.

La relevancia actual del modelo radica en dos innovaciones declaradas por el autor: un mejor manejo de flujos de trabajo de frontend y razonamiento a nivel de repositorio, y la denominada "preservación de pensamiento", una opción que retiene el contexto de razonamiento de mensajes históricos para reducir la sobrecarga en desarrollo iterativo. El repositorio es una fusión (merged) publicada por el usuario sf0Jmn bajo licencia Apache 2.0, con solo 8 descargas y sin likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con atención lineal Gated DeltaNet y Gated Attention, más capas MoE; incluye codificador de visión |
| Parámetros totales | 35.951.822.704 (~35,95 mil millones) |
| Parámetros activos | ~3 mil millones (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con Transformers, vLLM, SGLang, KTransformers) |

Otros datos técnicos declarados: dimensión oculta de 2048, embedding de tokens de 248.320 (con padding), 40 capas, layout oculto de 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE)), 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128, 16 cabezas de atención para Q y 2 para KV con dimensión de cabeza 256 y dimensión RoPE de 64, 256 expertos con dimensión intermedia de 512, y entrenamiento con MTP (multi-token prediction) multi-paso.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que intercala bloques de Gated DeltaNet (atención lineal) con bloques de Gated Attention (atención completa), cada uno seguido de una capa MoE. El patrón se repite diez veces: tres bloques con DeltaNet y uno con atención completa por grupo. Esta combinación busca reducir el coste computacional y de memoria de la atención en secuencias largas —gracias a la atención lineal— sin renunciar a la calidad de la atención completa en los puntos donde es necesaria. La capa MoE cuenta con 256 expertos de dimensión intermedia 512, activando 8 enrutados más 1 compartido, lo que mantiene el cómputo por token en el orden de 3.000 millones de parámetros activos.

El modelo se distribuye como un modelo post-entrenado (pre-training y post-training) en formato Transformers. La model card menciona el uso de MTP (multi-token prediction) entrenado con múltiples pasos, una técnica que puede acelerar la decodificación y mejorar la coherencia en generación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron RLHF o DPO. El codificador de visión forma parte del modelo, lo que habilita la modalidad image-text-to-text.

## Capacidades

- Generación de texto y razonamiento general en modalidad conversacional.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Programación agéntica: manejo de flujos de trabajo de frontend y razonamiento a nivel de repositorio, según las mejoras declaradas de la serie Qwen3.6.
- Preservación de pensamiento: opción para retener el contexto de razonamiento de mensajes históricos, orientada a desarrollo iterativo.
- Capacidad de contexto largo: 262.144 tokens nativos, extensible hasta 1.010.000.
- Compatibilidad con tool calling y function calling: no confirmada explícitamente en la información disponible, aunque la orientación agéntica del modelo lo sugiere.
- Capacidades multilingües: no detalladas en la información disponible.
- Modo de razonamiento extendido: la model card menciona preservación de pensamiento, pero no se detalla el mecanismo exacto (etiquetas think u otro).

## Casos de uso

- Desarrollo de software asistido en repositorios: el modelo puede razonar sobre código a nivel de repositorio y ejecutar tareas de modificación multi-archivo, adecuado por su ventana de contexto de 262.144 tokens y su entrenamiento orientado a SWE-bench.
- Agentes de codificación autónomos: con soporte para flujos agénticos y preservación de pensamiento, puede mantener el hilo de razonamiento entre iteraciones de un pipeline de CI/CD, reduciendo la repetición de contexto.
- Análisis de documentación técnica extensa: la ventana de contexto nativa permite procesar manuales, especificaciones o bases de código completas en una sola pasada sin truncamiento.
- Asistentes de atención al cliente multi-turno: la combinación de contexto largo y modalidad imagen-texto permite gestionar conversaciones con historial extenso y capturas o documentos adjuntos.
- Generación y revisión de código en frontend: las mejoras declaradas en flujos de frontend lo hacen adecuado para tareas de maquetación, componentes y depuración de interfaces.
- Procesamiento de documentos con imágenes: al ser un modelo image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados junto con el texto.
- Despliegue en infraestructura moderada: con ~3.000 millones de parámetros activos, el coste de inferencia por token es menor que el de un modelo denso de 35B, lo que facilita su servicio en GPUs de gama alta pero no exclusivas de centro de datos.

## Benchmarks y rendimiento

La model card incluye resultados parciales de benchmarks de la serie Qwen3.6 frente a Qwen3.5-27B, Gemma4-31B, Qwen3.5-35BA3B y Gemma4-26BA4B. Los datos disponibles en la información proporcionada son:

| Benchmark | Qwen3.5-27B | Gemma4-31B | Qwen3.5-35BA3B | Gemma4-26BA4B | Qwen3.6-35BA3B |
|---|---|---|---|---|---|
| SWE-bench Verified | 75,0 | 52,0 | 70,0 | 17,4 | 73,4 |
| SWE-bench Multilingual | 69,3 | 51,7 | 60,3 | 17,3 | 67,2 |
| SWE-bench Pro | 51,2 | 35,7 | 44,6 | 13,8 | 49,5 |
| Terminal-Bench 2.0 | no disponible | no disponible | no disponible | no disponible | no disponible |

El resto de la tabla de benchmarks (incluida la fila Terminal-Bench 2.0 y posibles secciones adicionales) no está completa en la información proporcionada. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de ~36.000 millones de parámetros en precisión de 16 bits requiere del orden de 72 GB solo para pesos, cantidad que debe ajustarse según la cuantización empleada.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, un despliegue en FP16 requeriría GPUs de centro de datos como A100 80 GB o H100; con cuantización de 8 o 4 bits podría caber en configuraciones multi-GPU de consumo.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; dependerá de la cuantización y del soporte del runtime.
- Opciones de despliegue: la model card declara compatibilidad con Hugging Face Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B (este) | ~35,95B totales / ~3B activos | 262.144 nativos, hasta 1.010.000 | Apache 2.0 | Hugging Face (repo fusionado) |
| Qwen3.5-35BA3B | ~35B totales / ~3B activos | no disponible | no disponible | no disponible |
| Qwen3.5-27B | ~27B | no disponible | no disponible | no disponible |
| Gemma4-31B | ~31B | no disponible | no disponible | no disponible |
| Gemma4-26BA4B | ~26B totales / ~4B activos | no disponible | no disponible | no disponible |

En los benchmarks de codificación disponibles, Qwen3.6-35B-A3B supera a Qwen3.5-35BA3B en SWE-bench Verified (73,4 frente a 70,0), SWE-bench Multilingual (67,2 frente a 60,3) y SWE-bench Pro (49,5 frente a 44,6), y queda por debajo de Qwen3.5-27B en las tres métricas (75,0, 69,3 y 51,2 respectivamente). Frente a Gemma4-31B y Gemma4-26BA4B, las diferencias son amplias en las métricas de codificación mostradas. No se dispone de datos de contexto, licencia ni disponibilidad de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una fusión publicada por un tercero (sf0Jmn) y no el repositorio oficial de Qwen; conviene verificar la integridad de los pesos y la correspondencia con la model card original antes de usarlo en producción.
- El modelo tiene solo 8 descargas y 0 likes, lo que indica una adopción muy limitada y escasa validación por parte de la comunidad.
- No se detallan los idiomas soportados ni el comportamiento multilingüe, por lo que el rendimiento en castellano no está garantizado.
- No se especifican los datos de entrenamiento ni los procesos de alineación (RLHF/DPO), lo que limita la evaluación de sesgos y riesgos de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero la model card enlaza a la licencia del repositorio oficial Qwen3.6-35B-A3B; conviene revisar ambos documentos.
- Los benchmarks publicados se centran en codificación y no cubren razonamiento general, matemáticas ni otras capacidades.
- La información sobre cuantizaciones y requisitos de hardware es insuficiente para planificar un despliegue sin pruebas adicionales.
- El tamaño del repositorio (71,9 GB) implica requisitos de almacenamiento y transferencia considerables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sf0Jmn/pqcly-merged
- Repositorio oficial de referencia (licencia): https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
