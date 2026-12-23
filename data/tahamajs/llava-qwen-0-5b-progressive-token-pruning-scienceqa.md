# tahamajs/llava-qwen-0.5b-progressive-token-pruning-scienceqa

## Resumen

`llava-qwen-0.5b-progressive-token-pruning-scienceqa` es un checkpoint derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` publicado por el autor `tahamajs` dentro de su proyecto NeuralOps, una "attention surgery zoo" que sustituye operadores de atención estándar por variantes comprimidas y las evalúa en tareas concretas. En este caso el operador es `ProgressiveTokenPruning` (PTP v2), una atención adaptativa que puntúa tokens por capa y conserva solo los `k = ceil(L · keep_ratio)` más relevantes antes de calcular la atención.

El modelo es multimodal (imagen + texto) y está especializado en preguntas de razonamiento visual STEM sobre el subconjunto con imágenes de ScienceQA. La cirugía afecta a 18 de las 24 capas del decodificador Qwen2 (patrón `hybrid_3_1`), dejando intactas la torre de visión SigLIP, el proyector multimodal, los MLP, los embeddings y 6 capas ancla cuadráticas. El resultado es un artefacto de pesos de 372,89 MB frente a los 1,66 GB del base en FP16 (un 78,1 % menos).

Su relevancia es metodológica más que de rendimiento: documenta de forma reproducible cómo aplicar poda progresiva de tokens en atención, con destilación de conocimiento offline, y publica las métricas antes y después del ajuste. El modelo base tiene solo 0,5B parámetros, por lo que es un banco de pruebas asequible para investigar eficiencia en VLM, no un modelo de producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atención `ProgressiveTokenPruning` en 18/24 capas |
| Parametros totales | No disponible de forma explícita; el base es de ~0,5B y el artefacto guardado contiene 786 tensores (391.001.212 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos guardados en FP16 (`attention_only_fp16`); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`) + `surgical_manifest.json` (esquema `neuralops.surgery/v2`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `llava-interleave-qwen-0.5b-hf`: un codificador visual SigLIP congelado, un proyector MLP de dos capas que mapea embeddings visuales al espacio del lenguaje y un decodificador Qwen2 de 24 capas con dimensión oculta 1024 y 16 cabezas de atención. Sobre esa base, NeuralOps reemplaza la atención estándar en 18 de las 24 capas por `ProgressiveTokenPruning`, manteniendo 6 capas ancla con atención cuadrática completa en los índices `[3, 7, 11, 15, 19, 23]` (patrón `hybrid_3_1`).

El mecanismo PTP v2 funciona en cinco pasos: puntúa cada token con una red de puntuación por capa (con opción de scorer compartido), fuerza a conservar el primer token (CLS/BOS), elige `k = ceil(L · keep_ratio)` tokens (top-k en capas bidireccionales; primer token más los `k-1` últimos en capas causales para evitar fuga de futuro), calcula la atención sobre el conjunto reducido de claves y valores y devuelve la forma original `(B, L, D)`. Si no hay poda (`k == L`) y no hay caché, se usa el camino rápido de SDPA.

El ajuste se hizo mediante destilación de conocimiento con la arquitectura de caché offline de representaciones de NeuralOps, sobre una única NVIDIA GeForce RTX 3090 de 24 GB, con 135 pasos de optimización (16 en etapa 1 y 119 en etapa 2), 120,2 segundos de entrenamiento y un pico de VRAM de 15.329 MB. No se documenta el número de tokens de entrenamiento ni la composición completa del dataset más allá de ScienceQA.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre imágenes con contenido STEM: el pipeline declarado es `image-text-to-text`.
- Razonamiento multimodal de un solo turno o conversacional, según la etiqueta `conversational` del repositorio.
- Generación de texto condicionada a imagen mediante el decodificador Qwen2.
- Formato de chat mediante `chat_template.json`.
- Capacidad de procesamiento de imágenes con `preprocessor_config.json` (preprocesador visión-lenguaje).
- No se documenta soporte de tool calling, function calling, modo agente, modo thinking, audio ni otras modalidades.
- El soporte multilingüe se limita al inglés declarado en la model card.

## Casos de uso

- Evaluación de técnicas de poda de atención: el checkpoint sirve como referencia reproducible para comparar `ProgressiveTokenPruning` frente a atención cuadrática completa en un VLM pequeño, con métricas publicadas antes y después de la destilación (30,00 % → 41,25 % de accuracy).
- Investigación en eficiencia de VLM en hardware de consumo: el artefacto de 372,89 MB cabe en GPUs de gama media y permite iterar sobre variantes de atención sin necesitar clústeres.
- Prototipado de asistentes educativos STEM: para preguntas de ciencias con apoyo de diagramas o figuras, el modelo puede integrarse en un pipeline de VQA de bajo coste, siempre que se acepte su accuracy limitada (41,25 % en ScienceQA).
- Banco de pruebas de destilación offline: la configuración de NeuralOps (caché de representaciones, 0 MB de VRAM del profesor) es replicable para destilar otros VLM pequeños en una sola GPU.
- Estudio de compromisos precisión-compresión: la reducción del 78,1 % en tamaño de artefacto frente al base FP16 permite medir el coste en accuracy de cada configuración de poda.
- Docencia y formación en cirugía de atención: el manifiesto `surgical_manifest.json` y el código del operador en el repositorio NeuralOps permiten inspeccionar exactamente qué capas y tensores se modificaron.
- Integración en demos de chat multimodal: con `chat_template.json` y el preprocesador incluidos, puede desplegarse como demo conversacional de imagen-texto en entornos de investigación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imágenes STEM, split de validación:

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 30,00 | 41,25 | +11,25 |
| Perplexity | 2,45 | 4,63 | 1,82 | -2,81 |

El autor declara además: 135 pasos de optimización, 120,2 s de entrenamiento, pico de 15.329 MB de VRAM en RTX 3090, y una reducción de 1,30 GB (-78,1 %, 4,56x más pequeño) frente al base FP16 de 1,66 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento usó un pico de 15.329 MB en RTX 3090 (24 GB). Con pesos FP16 de 372,89 MB más la torre de visión SigLIP y el decodificador Qwen2, la inferencia debería caber holgadamente en GPUs de 8-12 GB, aunque no hay cifras publicadas.
- GPU recomendadas: RTX 3090 (usada por el autor para el ajuste); para inferencia, cualquier GPU con al menos 8 GB de VRAM es plausible, sin datos confirmados.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores, dado el tamaño del artefacto; no hay mediciones publicadas.
- Opciones de despliegue: la librería declarada es `neuralops`, no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-progressive-token-pruning-scienceqa` | ~0,5B (base) | No disponible | 41,25 % accuracy en ScienceQA (val, subconjunto con imágenes) | MIT | Hugging Face, 47 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B | No disponible | Teacher baseline declarado: 63,75 % accuracy en ScienceQA | No disponible en la información proporcionada | Hugging Face |
| Otros VLM de ~0,5B (p. ej. variantes LLaVA-Qwen o SmolVLM) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos es frente al propio modelo base, que obtiene 63,75 % de accuracy en el mismo benchmark declarado por el autor; la versión podada y destilada alcanza 41,25 %, con perplexity de 1,82 frente a 2,45 del teacher.

## Limitaciones y advertencias

- La accuracy final (41,25 %) es sustancialmente inferior a la del modelo base (63,75 %): la poda progresiva de tokens implica una pérdida de calidad notable en razonamiento visual.
- Las métricas están declaradas por el autor con `verified: false`; no han sido verificadas de forma independiente.
- El modelo está ajustado específicamente sobre ScienceQA (subconjunto con imágenes STEM) y su generalización a otras tareas visuales o dominios no está documentada.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No se documenta longitud de contexto máxima, lo que dificulta planificar despliegues con entradas largas.
- No se documenta soporte de tool calling, agentes ni modo thinking, por lo que no es adecuado para flujos agénticos.
- Riesgo de alucinación inherente a un VLM de 0,5B ajustado con destilación; sin datos de evaluación de fidelidad.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de ScienceQA tienen sus propias condiciones que conviene revisar antes de producción.
- El repositorio tiene 47 descargas y 0 likes: es un artefacto de investigación con poca validación comunitaria.
- El formato de pesos es específico de NeuralOps (`attention_only_fp16` + manifiesto quirúrgico), no un checkpoint estándar de transformers; requiere cargar el base y aplicar el delta.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-progressive-token-pruning-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/progressive_token_pruning.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
