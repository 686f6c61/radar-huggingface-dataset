# tahamajs/llava-qwen-0.5b-nystrom-attention-scienceqa

## Resumen

`llava-qwen-0.5b-nystrom-attention-scienceqa` es un checkpoint multimodal de tipo vision-language publicado por el usuario tahamajs dentro del proyecto NeuralOps. No se trata de un entrenamiento desde cero, sino de una cirugia de atencion sobre el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`: se sustituye la atencion cuadratica de 18 de las 24 capas del decodificador Qwen2 por un operador de atencion Nystrom (familia lineal) y se aplica destilacion de conocimiento para recuperar calidad tras la sustitucion.

El modelo resuelve tareas de respuesta visual a preguntas (image-text-to-text) sobre contenido STEM con imagenes, evaluado en el subconjunto con imagenes de ScienceQA. Su relevancia es metodologica: demuestra que es posible comprimir el artefacto de pesos de 1,66 GB a 147,61 MB (-91,3 %) manteniendo una precision de 56,25 % frente al 40,62 % previo a la destilacion, con un coste de entrenamiento de 120,6 segundos en una RTX 3090.

La arquitectura combina una torre de vision SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64). El checkpoint es de tipo delta quirurgico: solo almacena los pesos modificados de atencion y los layernorms entrenados, por lo que requiere el modelo base y la libreria `neuralops` para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA Interleave: SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas, con atencion Nystrom en 18/24 capas (esquema `hybrid_3_1`) |
| Parametros totales | no disponible (modelo base de 0,5B; el artefacto guardado contiene 282 tensores, 147,61 MB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (unico formato serializado declarado: `attention_only_fp16`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (delta quirurgico `attention_weights.safetensors`) + `surgical_manifest.json` |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, que integra una torre de vision SigLIP de 27 capas congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension 1024, 16 cabezas y head_dim de 64. La intervencion reemplaza la atencion de 18 de esas 24 capas por `NystromAttention`, un operador de la familia lineal que implementa atencion Nystromformer con Nystrom causal por bloques para decodificadores. Se conservan como anclas cuadraticas las capas `[3, 7, 11, 15, 19, 23]`, siguiendo el patron `hybrid_3_1`. La torre de vision, el proyector, los MLP del decodificador y los embeddings permanecen congelados y no se incluyen en el artefacto.

El entrenamiento consistio en destilacion de conocimiento offline mediante la arquitectura de cache de representaciones de NeuralOps, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con 175 pasos de optimizacion (66 en la etapa 1 y 109 en la etapa 2), 120,6 segundos de duracion total y un pico de VRAM de 14.366 MB. El dataset de evaluacion y ajuste es `derek-thomas/ScienceQA`, en su subconjunto de preguntas STEM con imagen. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni el uso de RLHF o DPO.

## Capacidades

- Respuesta visual a preguntas (visual question answering) sobre imagenes y texto combinados, orientada a contenido cientifico y educativo.
- Razonamiento multimodal de un solo turno y conversacional basico, con plantilla de chat incluida (`chat_template.json`).
- Procesamiento de imagen mediante el preprocesador del modelo base (SigLIP).
- Generacion de texto en ingles condicionada por imagen.
- No se declara soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se declara modo de razonamiento explicito ni capacidades de audio o video.
- Multilingue: no; el modelo declara unicamente ingles.

## Casos de uso

- Evaluacion comparativa de operadores de atencion lineal: el checkpoint permite medir el impacto de sustituir atencion cuadratica por Nystrom en un VLM de 0,5B sobre ScienceQA, con lineas base ya reportadas (63,75 % profesor, 40,62 % pre-destilacion, 56,25 % post-destilacion).
- Investigacion en destilacion de conocimiento multimodal: sirve como referencia reproducible de un pipeline de destilacion offline en una sola GPU consumer (RTX 3090) con 0 MB de VRAM de profesor, util para validar tecnicas de cache de representaciones.
- Prototipado de asistentes educativos STEM en ingles: el modelo responde preguntas sobre diagramas y figuras cientificas, adecuado para demos de bajo coste en entornos con recursos limitados.
- Pruebas de compresion de artefactos de despliegue: con 147,61 MB frente a 1,66 GB del base, es un caso de estudio para flujos de distribucion de pesos quirurgicos en entornos con ancho de banda restringido.
- Validacion de pipelines de carga de modelos quirurgicos: el par `surgical_manifest.json` mas `attention_weights.safetensors` permite probar integraciones de `neuralops.hub.load_surgeried_model` y verificacion de integridad de tensores (282 tensores guardados).
- Benchmarking interno de latencia y memoria en inferencia multimodal: al reducir el numero de operaciones de atencion cuadratica a 6 capas de 24, es util para medir el ahorro de computo en decodificacion autoregresiva en GPUs de gama media.
- Base para experimentos de ajuste fino posterior: al ser un delta sobre un modelo base publico con licencia MIT, puede reentrenarse con datos propios de un dominio STEM concreto.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre ScienceQA, subconjunto STEM con imagen, split de validacion:

| Metrica | Profesor (base) | Pre-destilacion | Post-destilacion (final) | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 40,62 | 56,25 | +15,63 |
| Perplejidad | 2,45 | 38,42 | 2,50 | -35,92 |

| Metrica declarada en model-index | Valor |
|---|---:|
| Accuracy (%) | 56,25 |
| Perplexity | 2,50 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Vram estimada para inferencia: no disponible de forma explicita; el artefacto de pesos ocupa 147,61 MB en FP16 y el modelo base completo ocupa 1,66 GB, por lo que el conjunto base mas delta cabe holgadamente en GPUs de 8 GB o menos.
- Entrenamiento reportado: NVIDIA GeForce RTX 3090 (24 GB) con pico de 14.366 MB de VRAM, 175 pasos y 120,6 segundos.
- GPUs recomendadas: no hay recomendacion oficial para inferencia; por tamano del modelo base (0,5B), cualquier GPU consumer con 6-8 GB de VRAM es suficiente.
- Caben en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y equivalentes; la ejecucion en CPU no esta documentada.
- Opciones de despliegue: la model card documenta unicamente la API `neuralops.hub.load_surgeried_model` de la libreria `neuralops`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (val, con imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-nystrom-attention-scienceqa` | base 0,5B; delta de 147,61 MB | no disponible | 56,25 % accuracy; PPL 2,50 | MIT | Hugging Face (37 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | 0,5B | no disponible | 63,75 % accuracy; PPL 2,45 (segun el autor) | no disponible en la informacion proporcionada | Hugging Face |
| Otros VLM de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La precision final (56,25 %) queda 7,5 puntos por debajo del modelo base (63,75 %), por lo que no es un sustituto equivalente del profesor.
- Los resultados de benchmarks son declarados por el autor con `verified: false`; no existe verificacion independiente.
- El artefacto no es autocontenido: requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y la libreria `neuralops`, disponible en un repositorio de GitHub del autor.
- Solo soporta ingles; no hay evaluacion multilingue.
- No se documenta la longitud de contexto, lo que impide planificar casos de uso con conversaciones largas.
- Riesgo de alucinacion: inherente a un modelo de 0,5B ajustado con un volumen reducido de datos; no se reportan mediciones de fidelidad factual fuera de ScienceQA.
- Sesgos conocidos: no disponibles; el modelo hereda los sesgos del base y del dataset ScienceQA, sin documentarse analisis al respecto.
- Licencia MIT para el artefacto delta, pero la licencia del modelo base debe verificarse antes de uso comercial.
- La atencion Nystrom en 18 de 24 capas reduce capacidad de modelado de dependencias largas; las capas ancla cuadraticas solo cubren `[3, 7, 11, 15, 19, 23]`.
- Uso previsto: experimentacion e investigacion en operadores de atencion y destilacion; no se recomienda en produccion sin evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-nystrom-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de NystromAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/nystrom_attention.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
