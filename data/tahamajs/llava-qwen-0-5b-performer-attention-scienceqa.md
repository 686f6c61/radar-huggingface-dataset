# tahamajs/llava-qwen-0.5b-performer-attention-scienceqa

## Resumen

`llava-qwen-0.5b-performer-attention-scienceqa` es un checkpoint derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` publicado por el usuario tahamajs dentro del proyecto NeuralOps. Se trata de un modelo de vision-lenguaje (VLM) de tipo imagen-texto a texto sobre el que se ha aplicado una cirugía de atención: 18 de las 24 capas del decodificador Qwen2 han sido sustituidas por operadores de atención lineal PerformerAttention (familia `linear`, FAVOR+), manteniendo seis capas cuadráticas como anclas.

El modelo está pensado como pieza de un «Attention Surgery Zoo» y se ha ajustado mediante destilación de conocimiento sobre el subconjunto con imagen del dataset ScienceQA (validación), con una medición declarada de 31,25 % de exactitud y una perplejidad de 4,08. Su relevancia práctica está en servir de referencia experimental: cuantifica el coste de sustituir mecanismos de atención cuadrática por aproximaciones lineales en un VLM pequeño de ~0,5B parámetros, y lo hace con un artefacto de solo 259,26 MB de pesos guardados frente a los 1,66 GB del modelo base completo.

Es, por tanto, un modelo para investigación en eficiencia y compresión de atención, no un sistema orientado a producción; sus números de evaluación quedan lejos del profesor (63,75 %) y el modelo base sin modificar (39,38 %).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (interleaved): torre de visión SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas, con 18 capas de self-attention reemplazadas por PerformerAttention lineal (esquema híbrido 3:1) |
| Parametros totales | no disponible (modelo base de ~0,5B; el artefacto guardado contiene 516 tensores de delta) |
| Parametros activos | no disponible (no es Mixture of Experts) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados están en FP16; no se documentan variantes cuantizadas) |
| Idiomas soportados | en |
| Licencia | MIT (licencia del repositorio NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE) |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, pesos delta de atención) |

Otros datos técnicos declarados: licencia del modelo base `mit`; librería `neuralops`; pipeline `image-text-to-text`; tamaño del repositorio 0,3 GB; semilla de vocabulario BPE incluida (`vocab.json`, `merges.txt`).

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`. La arquitectura conserva la torre de visión SigLIP (27 capas, congelada), el proyector multimodal de 2 capas MLP y el decodificador Qwen2 de 24 capas con dimensión de modelo D=1024, H=16 cabezas y `head_dim=64`. La cirugía afecta a las capas de self-attention de 18 de las 24 capas del decodificador, sustituyendo la atención cuadrática estándar por `PerformerAttention` (implementación basada en FAVOR+ de atención lineal con características ortogonales positivas aleatorias). Se mantienen seis capas cuadráticas como anclas en los índices `[3, 7, 11, 15, 19, 23]`, lo que produce un esquema híbrido 3:1. También se ajustan los layernorms correspondientes del decodificador. Quedan congelados y excluidos: la torre de visión (`vision_tower.*`), el proyector multimodal, los MLP del decodificador y los embeddings.

El ajuste se realizó mediante destilación de conocimiento (offline representation caching de NeuralOps, sección 21.1) sobre el subconjunto con imagen de ScienceQA, usando un único NVIDIA GeForce RTX 3090 (24 GB) y 0 MB de VRAM reservados al profesor. Se registraron 151 pasos de optimización (53 en la etapa 1 y 98 en la etapa 2), 120,5 s de entrenamiento y un pico de 13 612 MB de VRAM. No se documenta en la información disponible el número de tokens, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto e imagen-texto a texto: respuesta a preguntas visuales y razonamiento científico-multimodal sobre el formato ScienceQA.
- Soporte de conversación multi-turno básica mediante plantilla de chat (`chat_template.json` incluido).
- Procesamiento de imágenes con preprocesador específico (`preprocessor_config.json`, `processor_config.json`).
- Inferencia en inglés. No hay evidencia de capacidades multilingües más allá del inglés declarado.
- Razonamiento matemático y código: no disponible, no documentado.
- Tool calling / function calling: no disponible, no documentado.
- Agentes y razonamiento multi-paso: no disponible, no documentado.
- Capacidades especiales: decodificación lineal FAVOR+ en 18 de 24 capas del decodificador, con capas cuadráticas de anclaje; no se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Investigación en eficiencia de atención lineal: usar el checkpoint para estudiar cómo degrada la sustitución de atención cuadrática por PerformerAttention en un VLM pequeño; la comparativa profesor/base/destilado (63,75 % / 39,38 % / 31,25 %) da el punto de partida experimental.
- Benchmarking de operadores de atención: integrar `performer_attention` en el registro de NeuralOps y medir throughput, memoria y exactitud frente a las 6 capas cuadráticas de anclaje.
- Prototipado de modelos ligeros multimodal en entornos con VRAM limitada: el artefacto de posteriores ~274 MB permite cargar y ejecutar experimentos en GPUs de consumo con bastante margen, aunque con precisión reducida.
- Evaluación de técnicas de destilación con «offline representation caching»: reproducir el flujo de 151 pasos y 120,5 s sobre una RTX 3090 para validar la metodología de NeuralOps en otros modelos.
- Estudio de ablaciones sobre capas de anclaje: el esquema híbrido 3:1 con capas `[3, 7, 11, 15, 19, 23]` permite variar qué capas retienen atención cuadrática y medir el efecto en ScienceQA.
- Ensayo previo a despliegue de un VLM de ~0,5B: usar el modelo para validar pipelines de preprocesado de imagen, tokenización y evaluación sobre ScienceQA antes de invertir en un modelo mayor o en el base sin cirugía.

Los casos orientados a producción real (atención al cliente, generación de código, agentes) no están justificados por las métricas declaradas y no se recomiendan con este checkpoint.

## Benchmarks y rendimiento

Resultados declarados por el autor para ScienceQA (subconjunto con imagen, split de validación):

| Modelo / variante | Exactitud (%) | Perplejidad |
|---|---:|---:|
| Profesor (teacher baseline) | 63,75 | 2,45 |
| Pre-KD / zero-shot | 39,38 | 242,44 |
| Post-KD / final (`tahamajs/llava-qwen-0.5b-performer-attention-scienceqa`) | 31,25 | 4,08 |

Delta del ajuste respecto a la línea pre-KD: −8,13 puntos porcentuales de exactitud y −238,36 puntos de perplejidad. La métrica de exactitud está marcada como no verificada (`verified: false`) en el model-index. No hay en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas.

Telemetría de entrenamiento declarada: 151 pasos (53 etapa 1, 98 etapa 2), 120,5 s, pico de 13 612 MB de VRAM en una RTX 3090 de 24 GB, marca temporal 2026-11-11T08:35:05Z.

## Requisitos de hardware

- VRAM estimada de inferencia: no disponible de forma explícita. Como referencia, el paquete de pesos publicados ocupa 259,26 MB en FP16 y el modelo base FP16 ocupa 1,66 GB; el decodificador completo con la torre SigLIP requiere previsiblemente entre 1,5 y 2 GB en FP16, más el coste de activaciones y las capas de atención lineal.
- GPU recomendadas: el autor documenta entrenamiento y evaluación en una NVIDIA GeForce RTX 3090 (24 GB) con pico de 13 612 MB; no se especifican GPUs deinferencia recomendadas (A100, H100 ni otras).
- GPU de consumo: cabe con holgura en RTX 3090, RTX 4080/4090 y, muy probablemente, en GPUs de 8 GB en FP16 dada la escala de 0,5B; no confirmado por el autor.
- Opciones de despliegue: la model card muestra carga mediante `neuralops.hub.load_surgeried_model`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni la existencia de pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ScienceQA val, subconjunto con imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-performer-attention-scienceqa` | ~0,5B (modelo base), 18/24 capas lineales | no disponible | 31,25 % acc, PPL 4,08 | MIT | Hugging Face (32 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B | no disponible en la info disponible | no publicado en la info disponible; el profesor usado para destilación marca 63,75 % | MIT | Hugging Face |
| Profesor de destilación utilizado por el autor | no disponible | no disponible | 63,75 % acc, PPL 2,45 | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La exactitud final (31,25 %) es inferior a la del modelo base sin ajuste (39,38 %) y muy inferior a la del profesor (63,75 %); el ajuste con atención lineal degrada la calidad en la tarea objetivo.
- El checkpoint contiene pesos delta quirúrgicos (atención y layernorms), no un modelo completo e independiente: requiere cargar el modelo base y aplicar el manifiesto `surgical_manifest.json` mediante la librería `neuralops`; un despliegue con vLLM, llama.cpp u Ollama no está documentado ni es directo.
- La longitud de contexto no está publicada, lo que impide planificar cargas con prompts largos.
- Solo se declara inglés; no hay evaluación multilingüe ni en tareas distintas de ScienceQA.
- Riesgo de alucinación: no evaluado en la información disponible. Con una exactitud del 31,25 % en una tarea de opción múltiple y razonamiento visual, el error de razonamiento y la confabulación son riesgos acentuados.
- Sesgos: no se documenta análisis de sesgos ni de composición del dataset más allá de ScienceQA (subconjunto con imagen). El hardware único (una sola RTX 3090) y el número reducido de pasos (151) limitan la robustez.
- Licencia MIT: permite uso comercial, pero hereda también las condiciones del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y de la licencia de NeuralOps; conviene revisar ambas antes de producción.
- No se han publicado métricas de latencia, throughput ni consumo fuera del entrenamiento, y las métricas de evaluación figuran como no verificadas por un tercero.
- Este checkpoint no debe emplearse como modelo de extremo a extremo en producción sin una comparativa previa contra el modelo base sin cirugía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-performer-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de la capa: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/performer_attention.py
