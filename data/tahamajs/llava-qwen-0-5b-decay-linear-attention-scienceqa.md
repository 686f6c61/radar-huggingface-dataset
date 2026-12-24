# tahamajs/llava-qwen-0.5b-decay-linear-attention-scienceqa

## Resumen

`llava-qwen-0.5b-decay-linear-attention-scienceqa` es un checkpoint multimodal de vision-lenguaje publicado por el usuario tahamajs dentro de su proyecto NeuralOps, un "zoo" de experimentos de cirugia de atencion sobre modelos LLaVA. Parte de `llava-hf/llava-interleave-qwen-0.5b-hf` (torre visual SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 0,5B parametros) y sustituye la atencion cuadratica en 18 de las 24 capas del decodificador por un operador de atencion lineal con decaimiento exponencial dependiente de los datos (`DecayLinearAttention`, familia `gated`), manteniendo seis capas ancla cuadraticas.

El modelo se ha evaluado sobre el subconjunto con imagenes de ScienceQA (validacion), obteniendo un 31,25 % de exactitud y una perplejidad de 4,65, frente al 63,75 % y 2,45 del modelo profesor de referencia. El autor documenta que la destilacion por representaciones no produjo mejora adicional respecto al estado previo a la destilacion. Su interes practico es experimental: sirve para estudiar el compromiso entre compresion de atencion y rendimiento en un VLM pequeno, no como modelo listo para produccion.

El artefacto pesa 148,18 MB en safetensors (frente a 1,66 GB del modelo base en FP16, una reduccion del 91,3 %), se distribuye con licencia MIT y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM tipo LLaVA: torre visual SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas con atencion lineal con decaimiento en 18/24 capas (hibrido 3:1) |
| Parametros totales | 0,5B (modelo base Qwen2-0.5B; el checkpoint contiene solo los deltas quirurgicos del decodificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos serializados en FP16 safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 148,18 MB) + manifiesto quirurgico JSON y tokenizer BPE |

## Arquitectura y entrenamiento

La arquitectura hereda la de LLaVA-Interleave con Qwen2-0.5B: un codificador visual SigLIP de 27 capas congelado, un proyector multimodal de dos capas MLP y un decodificador Qwen2 de 24 capas con dimension oculta D=1024, 16 cabezas y `head_dim`=64. La intervencion reemplaza el modulo `self_attn` en 18 de las 24 capas por `DecayLinearAttention`, un operador de atencion lineal con compuerta de decaimiento exponencial dependiente de los datos. Las capas `[3, 7, 11, 15, 19, 23]` mantienen atencion cuadratica como anclas, lo que da un patron hibrido 3:1. Los MLP del decodificador, los embeddings, el proyector y la torre visual permanecen congelados y no se incluyen en el artefacto serializado.

El entrenamiento consistio en destilacion por representaciones con la arquitectura de cache offline de NeuralOps, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB, con 68 pasos de optimizacion (22 en etapa 1 y 46 en etapa 2), 121,6 segundos de duracion y un pico de 15.430 MB de VRAM. Los resultados declarados muestran que la destilacion no cambio las metricas respecto al estado previo: exactitud del 31,25 % y perplejidad de 4,65 antes y despues, frente al 63,75 % y 2,45 del modelo profesor. No se documentan detalles del dataset de destilacion mas alla de ScienceQA (`derek-thomas/ScienceQA`), ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de tipo STEM sobre el formato de ScienceQA: enunciado con imagen y seleccion de opcion.
- Conversacion multimodal basica con plantilla de chat (`chat_template.json` incluido).
- Comprension de imagenes mediante la torre SigLIP y el proyector MLP del modelo base.
- Capacidad de razonamiento visual limitada: el modelo obtiene un 31,25 % en el subconjunto con imagenes de ScienceQA, muy por debajo del profesor.
- Idiomas: solo ingles.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explicito, audio ni otras modalidades.

## Casos de uso

- Investigacion sobre atencion lineal en VLMs: permite comparar el efecto de sustituir atencion cuadratica por atencion lineal con decaimiento en un modelo de 0,5B manteniendo capas ancla cuadraticas, con metricas reproducibles sobre ScienceQA.
- Experimentos de cirugia de atencion y destilacion: el manifiesto quirurgico (`surgical_manifest.json`) y los logs de telemetria (`training_metrics.json`) sirven como referencia para replicar el procedimiento en otros modelos.
- Evaluacion comparativa de operadores de atencion: el zoo NeuralOps facilita probar variantes (`gated`, `decay_linear_attention`, etc.) sobre la misma base LLaVA-Qwen y contrastar exactitud y perplejidad.
- Prototipado academico de preguntas visuales STEM: util como punto de partida en aulas o proyectos de investigacion para estudiar fallos de razonamiento visual, dado que el modelo es pequeno y cabe en una sola GPU de consumo.
- Demostracion de pipelines de inferencia con la libreria `neuralops`: el ejemplo de carga via `load_surgeried_model` sirve para ensayar el formato de pesos delta y la aplicacion de manifiestos quirurgicos.
- Analisis de compresion de artefactos: el checkpoint reduce el peso en disco de 1,66 GB a 148,18 MB (−91,3 %), lo que lo hace adecuado para estudiar tecnicas de serializacion y distribucion de deltas en modelos multimodales.

No se recomienda como componente de produccion para atencion al cliente, generacion de codigo ni tareas que requieran fiabilidad alta, dado su rendimiento bajo y su naturaleza experimental.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imagenes, split de validacion:

| Metric | Teacher Baseline | Pre-KD / Zero-Shot | Post-KD / Final | Delta |
|---|---:|---:|---:|---:|
| Exactitud (%) | 63,75 | 31,25 | 31,25 | +0,00 |
| Perplejidad | 2,45 | 4,65 | 4,65 | +0,00 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base de 0,5B con torre SigLIP cabe holgadamente en 8 GB; el checkpoint delta de 148,18 MB requiere recomponerse con el modelo base (`llava-hf/llava-interleave-qwen-0.5b-hf`) para inferencia, por lo que la VRAM real depende del modelo base reconstruido.
- GPU recomendadas: RTX 3090 (24 GB) fue la hardware usada en el entrenamiento, con pico de 15.430 MB. Cualquier GPU con 8 GB o mas deberia ser suficiente para inferencia del modelo base.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o mas (no confirmado en la model card).
- Opciones de despliegue: la model card solo documenta la API publica de NeuralOps (`neuralops.hub.load_surgeried_model`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato delta (manifiesto quirurgico + safetensors parcial) no es compatible directamente con esos motores sin reaplicar la cirugia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | No disponible | 63,75 % (exactitud declarada por el autor) | No disponible | Hugging Face |
| `tahamajs/llava-qwen-0.5b-decay-linear-attention-scienceqa` | 0,5B | No disponible | 31,25 % (exactitud declarada por el autor) | MIT | Hugging Face (33 descargas) |
| Otras variantes del NeuralOps Attention Zoo | 0,5B | No disponible | No disponible | MIT (repo NeuralOps) | Repositorio GitHub NeuralOps |

El modelo se evalua frente a su propio profesor, pero no se ha comparado con otros VLMs pequenos (por ejemplo, PaliGemma 3B o SmolVLM) en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento bajo: la exactitud del 31,25 % en ScienceQA con imagenes es la mitad que la del profesor (63,75 %) y la destilacion no aporto mejora.
- Solo ingles: no hay soporte multilingue declarado.
- Checkpoint delta: no es un modelo autonomo; hay que cargarlo con el flujo de NeuralOps sobre `llava-hf/llava-interleave-qwen-0.5b-hf`. La mayoria de motores de inferencia (vLLM, llama.cpp, TGI, Ollama) no lo soportaran sin adaptaciones.
- Riesgo de alucinacion: no documentado, pero elevado por el tamano (0,5B) y por la degradacion de la atencion en 18/24 capas.
- Licencia MIT permisiva: permite uso comercial, pero no hay garantias de calidad ni soporte del autor.
- Practicas reproducibles limitadas: los resultados no estan verificados (`verified: false` en el model-index) y la mayoria de metricas son unicas (una sola evaluacion).
- Sesgos conocidos: no disponibles; el autor no documenta analisis de sesgos.
- Longitud de contexto: no documentada; el `config.json` del modelo base podria definirla, pero no se incluye en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-decay-linear-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `DecayLinearAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/decay_linear_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
