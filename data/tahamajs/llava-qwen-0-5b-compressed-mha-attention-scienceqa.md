# tahamajs/llava-qwen-0.5b-compressed-mha-attention-scienceqa

## Resumen

`llava-qwen-0.5b-compressed-mha-attention-scienceqa` es un checkpoint multimodal de tipo visión-lenguaje publicado por el usuario tahamajs dentro del proyecto NeuralOps. Se deriva de `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de visión SigLIP congelada, proyector MLP de 2 capas y decodificador Qwen2 de 24 capas con dimensión 1024 y 16 cabezas) y aplica una cirugía de atención denominada `compressed_mha_attention`, basada en SVD truncada conjunta, sobre 18 de las 24 capas del decodificador.

El modelo resuelve una pregunta de ingeniería concreta: cuánto se puede comprimir la atención multi-cabeza de un VLM pequeño manteniendo un comportamiento mínimamente funcional en razonamiento visual STEM. El artefacto publicado no es un modelo completo, sino un delta quirúrgico de pesos (`attention_weights.safetensors`, 93,66 MB) que ahorra 1,57 GB respecto al base en FP16 (reducción del 94,5 %), pensado para cargarse mediante la API `load_surgeried_model` de la librería `neuralops`.

Es relevante ahora porque documenta de forma reproducible el coste de comprimir la atención en un VLM de 0,5B: la precisión en ScienceQA cae de 63,75 % (profesor) a 31,87 % (alumno destilado), con una perplejidad de 3,10. Es un caso de estudio de destilación y compresión más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atención MHA comprimida por SVD truncada conjunta en 18/24 capas |
| Parametros totales | No disponible de forma explícita; el modelo base es de la familia 0.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos delta se serializan en FP16 (safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (delta quirúrgico `attention_weights.safetensors`, 98.214.336 bytes) + JSON de manifiesto, config y tokenizer |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `llava-interleave-qwen-0.5b-hf`: un codificador visual SigLIP congelado de 27 capas, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y dimensión por cabeza 64. La cirugía `compressed_mha_attention` (familia `svd`, implementada en `neuralops/layers/svd/compressed_mha_attention.py`) actúa sobre 18 de las 24 capas siguiendo un patrón `hybrid_3_1`, dejando seis capas ancla cuadráticas en los índices `[3, 7, 11, 15, 19, 23]`. Los módulos congelados y excluidos de la modificación son la torre de visión, el proyector multimodal, los MLP del decodificador y los embeddings; sí se entrenan los layernorms del decodificador.

El entrenamiento se realizó mediante destilación de conocimiento con la arquitectura de caché offline de representaciones de NeuralOps (sección 21.1 de la documentación del proyecto), sin mantener el profesor en VRAM de GPU (0 MB de VRAM de profesor). Se ejecutaron 168 pasos de optimización (58 en la etapa 1 y 110 en la etapa 2) durante 120,5 segundos en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 17.038 MB. El conjunto de evaluación y entrenamiento declarado es `derek-thomas/ScienceQA`, en el subconjunto de validación con imágenes STEM.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de tipo STEM, orientada al formato de ScienceQA (preguntas de opción múltiple con contexto visual).
- Conversación multimodal básica: el repositorio incluye `chat_template.json`, por lo que el checkpoint expone una plantilla de chat.
- Razonamiento visual de un solo turno; no hay evidencia en la información disponible de soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (`en`).
- No se declaran capacidades de audio, vídeo ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigación en compresión de atención: el checkpoint sirve como referencia reproducible para medir el impacto de la SVD truncada conjunta sobre la atención de un VLM de 0,5B, comparando contra el profesor (63,75 % de precisión) y el estado pre-destilación (32,50 %).
- Destilación de conocimiento con presupuesto de VRAM reducido: el flujo de caché offline de representaciones permite reproducir el entrenamiento en una única RTX 3090 sin cargar el profesor en GPU, útil para laboratorios con hardware limitado.
- Auditoría de artefactos y reproducibilidad: el repositorio incluye `surgical_manifest.json`, `training_metrics.json` y `config.json` con la topología de capas modificadas, lo que facilita verificar qué componentes se tocaron y cuáles quedaron congelados.
- Evaluación de pipelines de VLM en entornos académicos: el modelo puede usarse como línea base de bajo coste en experimentos de问答 visual STEM, siempre que se acepte la precisión de ~32 % en ScienceQA.
- Integración en flujos de trabajo de NeuralOps: mediante `load_surgeried_model("tahamajs/llava-qwen-0.5b-compressed-mha-attention-scienceqa")` se carga el delta quirúrgico junto con el procesador, lo que permite montar demostraciones de inferencia multimodal con un footprint en disco de 108,86 MB.
- Estudio de la relación precisión-compresión: el checkpoint documenta un delta de -0,63 % de precisión y -0,80 de perplejidad tras la destilación respecto al estado zero-shot, dato útil para calibrar expectativas en proyectos de pruning o cuantización de VLMs.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en ScienceQA, subconjunto de validación con imágenes STEM:

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 32,50 | 31,87 | -0,63 |
| Perplexity (PPL) | 2,45 | 3,90 | 3,10 | -0,80 |

Telemetría de entrenamiento declarada: 168 pasos de optimización (etapa 1: 58; etapa 2: 110), 120,5 s de duración, pico de VRAM de 17.038 MB en una RTX 3090 de 24 GB.

## Requisitos de hardware

- El artefacto delta ocupa 93,66 MB en disco (paquete total de 108,86 MB), pero la inferencia requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16) junto con el delta quirúrgico.
- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió 17.038 MB de pico en una RTX 3090 de 24 GB, por lo que la inferencia en FP16 debería caber en GPUs consumer de 8-16 GB.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (usada en el entrenamiento documentado); no se especifican otras.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3090 y GPUs de gama similar o superior; no hay datos para GPUs de 8 GB o menos.
- Opciones de despliegue: la carga se realiza mediante la API `neuralops.hub.load_surgeried_model`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-compressed-mha-attention-scienceqa` | ~0,5B (delta sobre base) | No disponible | 31,87 % accuracy / 3,10 PPL (validación, subconjunto con imágenes) | MIT | Hugging Face (63 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B | No disponible | 63,75 % accuracy / 2,45 PPL (según el autor) | No disponible en la información | Hugging Face |
| Otros VLM de ~0,5B (p. ej. familias LLaVA-Qwen o SmolVLM) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y al checkpoint comprimido, ya que la información proporcionada no incluye resultados de terceros.

## Limitaciones y advertencias

- La precisión en ScienceQA (31,87 %) es aproximadamente la mitad que la del profesor (63,75 %), por lo que el modelo no es adecuado para tareas de razonamiento visual que requieran fiabilidad alta.
- El artefacto publicado es un delta quirúrgico, no un modelo completo: requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y la librería `neuralops` para cargarse.
- Solo se declara inglés como idioma soportado; no hay evidencia de capacidades multilingües.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni límites de contexto; al ser un modelo de 0,5B, es previsible una tendencia elevada a la alucinación, pero no está cuantificada en la información disponible.
- La licencia MIT se enlaza a `https://github.com/tahamajs/NeuralOps/blob/main/LICENSE`; conviene verificar que el modelo base (`llava-hf/llava-interleave-qwen-0.5b-hf`) tenga una licencia compatible antes de uso comercial.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- La documentación de la model card está truncada en la sección de inicio rápido, por lo que no se dispone de ejemplo completo de inferencia.
- El modelo no declara soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines de producción complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-compressed-mha-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/compressed_mha_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
