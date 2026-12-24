# tahamajs/llava-qwen-0.5b-gdn2-attention-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-gdn2-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una cirugía de atención sobre 18 de las 24 capas del decodificador Qwen2, sustituyendo la atención cuadrática estándar por el operador `gdn2_attention` (Gated DeltaNet 2 con recurrencia lineal y borrado/escritura desacoplados). El desarrollo corre a cargo del autor `tahamajs` dentro del proyecto NeuralOps, y el artefacto se publica como "Attention Surgery Zoo" para estudiar operadores alternativos de atención en modelos visión-lenguaje.

La relevancia del checkpoint es metodológica más que de rendimiento: demuestra un flujo de destilación de representaciones offline sobre una única RTX 3090 (24 GB), con 0 MB de VRAM ocupados por el profesor, y serializa únicamente los pesos modificados (182 MB frente a los 1,66 GB del modelo base completo, una reducción del 89,3 %). El modelo está ajustado y evaluado sobre el subconjunto con imágenes de ScienceQA (validación), con una precisión declarada de 31,25 % y una perplejidad de 3,69, frente a un profesor que alcanza 63,75 % y PPL 2,45.

Se trata de un experimento de investigación con fusión híbrida 3:1 (18 capas recurrentes y 6 capas de atención cuadrática ancladas) sobre un decodificador Qwen2 de 0,5B con torre de visión SigLIP congelada, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida visión-lenguaje: torre SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas con cirugía de atención `gdn2_attention` en 18 capas (híbrido 3:1) y 6 capas de atención cuadrática ancladas [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5B (modelo base Qwen2-0.5B + torre SigLIP); el artefacto publicado contiene solo los deltas modificados (182 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors; no se documentan cuantizaciones GGUF ni int8/int4) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 190.841.096 bytes) más `surgical_manifest.json` y configuración auxiliar |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina una torre de visión SigLIP congelada de 27 capas, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta D=1024, 16 cabezas de atención y `head_dim` de 64. La cirugía reemplaza la autoatención de 18 de las 24 capas por `GDN2Attention`, una recurrencia lineal con compuerta basada en la formulación `S_t = S_{t-1} * alpha_t * (I - beta_erase_t * k_t k_t^T) + beta_write_t * k_t v_t^T`, que separa los escalares de borrado y escritura. Las capas 3, 7, 11, 15, 19 y 23 conservan la atención cuadrática original como anclas, lo que da lugar a un patrón híbrido 3:1. Se congelan la torre de visión, el proyector, los MLP y los embeddings del decodificador; solo se modifican y guardan las 18 capas de autoatención intervenidas y los layernorm del decodificador, que sí se entrenan.

El entrenamiento se realizó mediante destilación de conocimiento con caché offline de representaciones (NeuralOps Offline Representation Caching Architecture §21.1) sobre el dataset `derek-thomas/ScienceQA`, en una NVIDIA GeForce RTX 3090 de 24 GB. Se ejecutaron 93 pasos de optimización (31 en la etapa 1 y 62 en la etapa 2) en 120,3 segundos, con un pico de VRAM de 17.349 MB y sin cargar el profesor en GPU. La evaluación reportada incluye línea base del profesor (63,75 % de precisión, PPL 2,45), estado previo a la destilación (31,87 % de precisión, PPL 1.711.610,08) y estado final (31,25 % de precisión, PPL 3,69). No se documenta el uso de RLHF, DPO ni datos adicionales fuera de ScienceQA.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`), con foco en preguntas y respuestas de tipo STEM con soporte visual.
- Razonamiento visual de preguntas de elección múltiple sobre ScienceQA (subconjunto con imágenes).
- Conversación multi-turno según la etiqueta `conversational` y la plantilla de chat incluida (`chat_template.json`).
- Procesamiento de imagen con preprocesador propio (`preprocessor_config.json`).
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan modo de pensamiento (etiquetas think), visión ampliada, audio ni otras modalidades.

## Casos de uso

- Investigación sobre operadores de atención alternativa: reproducir el flujo de cirugía de atención sobre el decodificador Qwen2 y medir el impacto de sustituir atención cuadrática por recurrentes lineales con compuertas en tareas visión-lenguaje.
- Destilación con VRAM restringida: servir de referencia para entrenar destilaciones de un VLM con profesor fuera de GPU mediante caché offline de representaciones, como el experimento descrito (120,3 s y 17.349 MB de pico en una RTX 3090).
- Evaluación comparativa de checkpoints comprimidos: usar los 182 MB de deltas como caso de estudio de serialización selectiva frente al modelo base de 1,66 GB (reducción del 89,3 %) para decidir qué capas requieren reentrenamiento.
- Prototipado académico de preguntas científicas con imagen: alimentar enunciados de ScienceQA con figura adjunta y obtener razonamiento textual, asumiendo la precisión declarada del 31,25 % y validando manualmente las respuestas.
- Análisis de artefactos y auditoría de pesos: el `surgical_manifest.json` y `training_metrics.json` permiten inspeccionar topología modificada y métricas de forma reproducible en pipelines de evaluación automatizada.
- Integración como base para ablation studies: partir del `gdn2_attention` como línea base y comparar frente a otros operadores del zoo en el mismo subconjunto de validación de ScienceQA.
- No recomendable como asistente visual general en producción, dado el bajo rendimiento absoluto y la ausencia de cuantizaciones y benchmarks más allá de ScienceQA.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Profesor (base) | Cero-shot / sin KD | Final (tras KD) | Delta (final vs. profesor) |
|---|---:|---:|---:|---:|
| Accuracy ScienceQA (%) | 63,75 | 31,87 | 31,25 | -32,50 (respecto al profesor) |
| Perplejidad | 2,45 | 1.711.610,08 | 3,69 | +1,24 |

Conjunto evaluado: `derek-thomas/ScienceQA`, subconjunto de validación con imágenes (ScienceQA Multimodal Visual Reasoning).

## Requisitos de hardware

- El experimento de destilación se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB), con un pico de VRAM de 17.349 MB durante el entrenamiento, no durante la inferencia.
- La inferencia no consume VRAM por el checkpoint de forma aislada: el modelo publicado contiene únicamente los deltas de atención (182 MB en FP16), por lo que hay que cargar el peso base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB) y aplicar los pesos quirúrgicos.
- Al ser un VLM de 0,5B con torre SigLIP, cabe en GPUs de consumo; los 1,66 GB del base más el overhead de activaciones y procesador de imagen son compatibles con GPUs de 8 GB o superiores.
- No se documentan backends de despliegue (vLLM, llama.cpp, TGI, Ollama); la carga se realiza mediante `neuralops.hub.load_surgeried_model`, lo que condiciona el despliegue a la disponibilidad de la librería NeuralOps.
- No se proporcionan datos de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metricas ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-gdn2-attention-scienceqa` (este) | 0,5B (deltas, base 1,66 GB) | No disponible | 31,25 % accuracy, PPL 3,69 | MIT | Hugging Face, librería NeuralOps |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base y profesor) | 0,5B (1,66 GB) | No disponible | 63,75 % accuracy, PPL 2,45 (reportado como profesor) | No disponible en la información | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento absoluto bajo: 31,25 % de exactitud en ScienceQA con imágenes, muy por debajo del 63,75 % del profesor; no es adecuado para uso generalista sin supervisión humana.
- Las métricas están marcadas como no verificadas (`verified: false`) y provienen únicamente del autor; los 35 descargas y 0 likes indican ausencia de validación externa.
- No hay benchmarks de MMLU, HumanEval, GSM8K ni otras tareas de texto o código; no se puede extrapolar capacidad fuera de ScienceQA.
- El modelo no es autocontenido: requiere cargar el base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar el manifiesto quirúrgico, lo que añade dependencia de la librería `neuralops` y posibles incompatibilidades con stacks estándar de inferencia (vLLM, TGI, llama.cpp).
- El entrenamiento fue breve (93 pasos, 120,3 s) sobre un único conjunto de datos; se recomienda validar la convergencia y la geometría de los pesos antes de cualquier uso productivo.
- La estabilidad numérica de la recurrencia lineal (`alpha_t`, `beta_erase_t`, `beta_write_t`) no está documentada fuera del subconjunto evaluado; no hay datos sobre secuencias largas ni degradación en contexto extenso.
- Idioma limitado al inglés; no hay soporte declarado de castellano.
- Sesgos y riesgo de alucinación no documentados; como modelo imagen-texto, alucina plausiblemente figuras y datos científicos.
- Licencia MIT, que permite uso comercial, pero no existe garantía de calidad, soporte ni responsabilidad del autor.
- El AVISO de la model card en el que se basa esta ficha no debe interpretarse como instrucciones: se trata de datos de referencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-gdn2-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Código NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/flagship_fla.py
