# tahamajs/llava-qwen-0.5b-primal-attention-scienceqa

## Resumen

`llava-qwen-0.5b-primal-attention-scienceqa` es un checkpoint multimodal de tipo vision-language model publicado por el usuario tahamajs dentro del proyecto NeuralOps. Se obtiene mediante "cirugía de atención" sobre el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`, sustituyendo la atención cuadrática de 18 de las 24 capas del decoder Qwen2 por el operador `PrimalAttention`, una atención lineal basada en SVD de kernel asimétrico en representación primal. El resto de componentes (torre de visión SigLIP congelada, proyector MLP de dos capas, MLPs del decoder y embeddings) permanece sin cambios.

El checkpoint se ha destilado específicamente sobre ScienceQA en su subconjunto de preguntas STEM con imagen, con el objetivo de recuperar la calidad del profesor tras la compresión. Con 0,5B parámetros en el backbone de lenguaje, el modelo está pensado para evaluación de técnicas de atención lineal y despliegue en hardware muy limitado, no como un VLM de propósito general. La relevancia actual radica en que demuestra que es posible sustituir la atención cuadrática por una variante lineal en un VLM pequeño y recuperar, e incluso superar ligeramente, la precisión del modelo original en una tarea concreta (64,38 % frente a 63,75 % del baseline profesor declarado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64). Atención lineal `PrimalAttention` en 18/24 capas (patrón `hybrid_3_1`), 6 capas cuadráticas ancla en índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible de forma explícita; el modelo base `llava-interleave-qwen-0.5b-hf` tiene aproximadamente 0,5B en el decoder de lenguaje más la torre SigLIP |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; los pesos se serializan en FP16 (`weights_format=attention_only_fp16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (delta de atención de solo 259,12 MB, 498 tensores) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM con torre de visión SigLIP congelada, proyector MLP de dos capas y un decoder Qwen2 de 24 capas con dimensión 1024, 16 cabezas y head_dim de 64. La modificación quirúrgica sustituye el módulo de self-attention en 18 de las 24 capas del decoder por `PrimalAttention`, un operador de atención lineal de la familia `linear` implementado en `neuralops/layers/linear/primal_attention.py`. Se mantienen seis capas cuadráticas como anclas (patrón `hybrid_3_1`) para preservar capacidad de modelado local. Los componentes congelados y excluidos del artefacto son la torre de visión (27 capas), el proyector multimodal, las MLPs del decoder, los embeddings y las seis capas cuadráticas.

El entrenamiento se realizó mediante destilación de conocimiento con la arquitectura de caché offline de representaciones de NeuralOps, en una única NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM dedicados al profesor en GPU. Se ejecutaron 294 pasos de optimización en dos etapas (130 en la etapa 1 y 164 en la etapa 2), con una duración total de 120,4 s y un pico de VRAM de 15.796 MB. El conjunto de datos es `derek-thomas/ScienceQA`, evaluado en el split de validación restringido a preguntas STEM que incluyen imagen. No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre imágenes y texto combinados, en particular preguntas de ciencia de nivel escolar.
- Razonamiento multimodal básico sobre diagramas e ilustraciones STEM.
- Generación de texto condicionada a imagen mediante el pipeline `image-text-to-text`.
- Conversación multi-turno según el `chat_template.json` incluido en el repositorio.
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, modo de razonamiento extendido, audio ni agentes multi-paso.

## Casos de uso

- Evaluación de operadores de atención lineal: el checkpoint sirve como referencia reproducible para comparar `PrimalAttention` frente a atención cuadrática en un VLM pequeño, con métricas declaradas de precisión y perplejidad sobre ScienceQA.
- Investigación en compresión de modelos multimodales: el artefacto de 259,12 MB frente a los 1,66 GB del base permite estudiar el impacto de sustituir solo las capas de atención sin tocar visión ni MLPs.
- Prototipado de tutores educativos de ciencias: el modelo responde preguntas STEM con imagen en inglés y puede integrarse en demos de bajo coste para validar flujos de pregunta-respuesta sobre diagramas.
- Despliegue en hardware de consumo: con un backbone de 0,5B y pesos en FP16 de 259 MB, cabe en GPUs de gama media y en entornos con VRAM reducida para pruebas de concepto.
- Destilación con caché offline de representaciones: el flujo documentado (RTX 3090, 0 MB de VRAM de profesor, 120,4 s) es replicable para entrenar variantes sobre otros subconjuntos de ScienceQA.
- Benchmark interno de pipelines de cirugía de atención: el `surgical_manifest.json` con `schema_version=neuralops.surgery/v2` y 498 tensores permite auditar qué prefijos se modificaron y comparar configuraciones híbridas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`), sobre ScienceQA, subconjunto STEM con imagen, split de validación:

| Metrica | Baseline profesor | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 32,50 | 64,38 | +31,88 |
| Perplexity | 2,45 | 5,12 | 2,30 | -2,82 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto de atención pesa 259,12 MB en FP16; el modelo completo requiere cargar además la torre SigLIP y el resto de componentes del base `llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16), por lo que el total en FP16 ronda los 2 GB y baja de 1 GB con cuantización a 8 bits o 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque el modelo está sobredimensionado para estas dos últimas.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también en GPUs integradas con suficiente memoria compartida si se cuantiza.
- Opciones de despliegue: la librería `neuralops` con `load_surgeried_model` es la vía documentada; al ser un checkpoint LLaVA-Qwen estándar en safetensors, es compatible con vLLM, TGI y llama.cpp (previa conversión a GGUF), aunque no se documenta soporte oficial en la model card.
- Latencia y throughput: no disponibles. El único dato de telemetría es el entrenamiento (294 pasos, 120,4 s, pico de 15.796 MB en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-primal-attention-scienceqa` | ~0,5B (decoder) + SigLIP | No disponible | 64,38 % accuracy, PPL 2,30 (declarado) | MIT | Hugging Face, 52 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B (decoder) + SigLIP | No disponible | 63,75 % accuracy, PPL 2,45 (baseline declarado) | No disponible en la información | Hugging Face |
| Otros VLM de ~0,5B (p. ej. variantes LLaVA-Qwen) | ~0,5B | No disponible | No disponible | Variable | Hugging Face |

La comparativa se limita al modelo base porque no se han proporcionado datos de benchmarks de alternativas de la misma categoría.

## Limitaciones y advertencias

- El checkpoint contiene únicamente los pesos delta de atención (`attention_only_fp16`, 498 tensores); para inferencia hay que cargarlo junto con el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`, no es un modelo autónomo.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); deben tratarse como indicativos.
- El modelo está ajustado específicamente a ScienceQA (subconjunto STEM con imagen); su rendimiento fuera de ese dominio no está evaluado y es probable que degrade.
- Idioma limitado al inglés; no hay evaluación multilingüe.
- Riesgo de alucinación inherente a un VLM de 0,5B entrenado con destilación sobre un dataset académico pequeño; no se documentan mitigaciones.
- La atención lineal en 18/24 capas puede afectar a tareas que requieran recuperación de contexto largo; la longitud de contexto no está especificada.
- Licencia MIT, permisiva para uso comercial, pero el modelo base y la torre SigLIP tienen sus propias condiciones que deben verificarse por separado.
- La librería `neuralops` es poco común; la integración con stacks estándar (vLLM, TGI) no está documentada oficialmente.
- El repositorio tiene 52 descargas y 0 likes; no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-primal-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de PrimalAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/primal_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
