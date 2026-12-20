# tahamajs/llava-qwen-0.5b-fused-svd-kernel-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-fused-svd-kernel-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante tecnicas de cirugia de atencion y destilacion de conocimiento del proyecto NeuralOps. El modelo sustituye el modulo de atencion estandar en 18 de las 24 capas del decodificador Qwen2 por un operador lineal basado en SVD fusionado con kernel (`FusedSVDKernelAttention`), manteniendo congelados el tower de vision SigLIP, el proyector MLP de dos capas y seis capas ancla cuadraticas.

El objetivo del checkpoint es demostrar que es posible comprimir drasticamente un VLM de 0.5B parametros (de 1.66 GB en FP16 a 144.23 MB de pesos serializados, una reduccion del 91.5%) manteniendo un perplexity bajo (3.25) tras la destilacion, aunque con una caida de accuracy en ScienceQA respecto al profesor original (31.25% frente a 63.75%). Esta orientado a investigacion en eficiencia de atencion y no a despliegue en produccion generalista.

Su relevancia actual radica en que ejemplifica una linea de trabajo activa: la sustitucion de capas de atencion cuadraticas por aproximaciones lineales entrenables por destilacion, con artefactos de pesos delta pequenos y reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: tower de vision SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), con atencion `FusedSVDKernelAttention` en 18/24 capas |
| Parametros totales | No disponible de forma explicita; el modelo base es de aproximadamente 0.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en FP16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, artefacto delta `attention_weights.safetensors` de 144.23 MB) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM compuesto por un tower de vision SigLIP congelado de 27 capas, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas de atencion y head_dim de 64. La cirugia NeuralOps reemplaza la atencion cuadratica en 18 de las 24 capas (esquema `hybrid_3_1`) por `FusedSVDKernelAttention`, un modulo de atencion lineal basado en descomposicion SVD fusionada con kernel. Se conservan como anclas cuadraticas las capas 3, 7, 11, 15, 19 y 23, y se congelan el tower de vision, el proyector, los MLP del decodificador y los embeddings.

El entrenamiento se realizo mediante destilacion de conocimiento con la arquitectura de cache offline de representaciones de NeuralOps, sobre un subconjunto STEM con imagenes del dataset ScienceQA (`derek-thomas/ScienceQA`, split de validacion). Se ejecutaron 244 pasos de optimizacion (96 en etapa 1 y 148 en etapa 2) durante 120.3 segundos en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 17.472 MB y 0 MB de VRAM del profesor en GPU gracias al cache offline. El resultado es un artefacto delta de pesos de 144.23 MB frente a los 1.66 GB del base en FP16.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en ingles.
- Razonamiento visual sobre preguntas de ciencia y STEM con soporte de imagen.
- Respuesta a preguntas de opcion multiple y formato conversacional segun la plantilla de chat incluida.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles declarado en la model card.
- No se documenta modo de razonamiento extendido, audio ni otras modalidades adicionales a imagen y texto.

## Casos de uso

- Investigacion en eficiencia de atencion: servir como referencia reproducible para medir el impacto de sustituir atencion cuadratica por atencion lineal SVD-kernel en un VLM pequeno, comparando directamente contra el base `llava-interleave-qwen-0.5b-hf`.
- Experimentos de destilacion de conocimiento: el checkpoint incluye telemetria de entrenamiento (pasos, tiempo, VRAM pico) y un manifiesto quirurgico, lo que permite reproducir o extender el pipeline de cache offline de representaciones.
- Evaluacion academica en ScienceQA: usar el modelo como baseline comprimido en el subconjunto STEM con imagenes para estudiar la relacion entre perplexity y accuracy tras la cirugia.
- Prototipado de VLM en entornos con VRAM limitada: con 144.23 MB de pesos delta, el modelo cabe holgadamente en GPUs consumer de gama media para pruebas de concepto de preguntas visuales simples.
- Analisis de artefactos delta: el repositorio separa pesos, manifiesto quirurgico y configuracion, lo que facilita auditorias de que componentes se modificaron y cuales quedaron congelados.
- Docencia y formacion: ilustrar de forma practica conceptos de descomposicion SVD, atencion lineal y cirugia de modelos sobre un caso real con metricas publicadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto STEM con imagenes, validacion) | 63.75 | 33.75 | 31.25 | -2.50 |
| Perplexity en ScienceQA (subconjunto STEM con imagenes, validacion) | 2.45 | 12,161.91 | 3.25 | -12,158.66 |

Telemetria de entrenamiento declarada: 244 pasos de optimizacion, 120.3 segundos de duracion, pico de 17.472 MB de VRAM en RTX 3090, sin VRAM del profesor en GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto delta de pesos ocupa 144.23 MB en FP16, a lo que hay que sumar el tower de vision SigLIP y el resto de componentes congelados del modelo base (el base completo en FP16 pesa 1.66 GB).
- GPU recomendadas: no disponibles de forma especifica; el entrenamiento se realizo en una NVIDIA GeForce RTX 3090 (24 GB) con pico de 17.472 MB.
- Cabe en GPU consumer: si, dado el tamano del modelo base (0.5B) y el artefacto delta de 144.23 MB, es esperable que quepa en GPUs consumer de gama media, aunque no se publican requisitos minimos.
- Opciones de despliegue: la model card documenta carga mediante la API publica de NeuralOps (`neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-fused-svd-kernel-scienceqa` | ~0.5B (base) | No disponible | Accuracy 31.25%, PPL 3.25 en ScienceQA STEM con imagenes | MIT | Hugging Face, libreria neuralops |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0.5B | No disponible | Accuracy 63.75%, PPL 2.45 en el mismo subconjunto (segun el autor) | No disponible en la informacion proporcionada | Hugging Face |
| Otras alternativas VLM de ~0.5B | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Caida de accuracy del 32.5 puntos porcentuales respecto al profesor (63.75% a 31.25%) en ScienceQA; el modelo no es adecuado para tareas de razonamiento visual que requieran precision alta.
- El pre-KD mostraba un perplexity de 12,161.91, lo que indica que sin destilacion el modelo quirurgico es practicamente inutilizable; la calidad depende criticamente del proceso de KD.
- Solo soporta ingles y un dominio muy acotado (STEM con imagenes de ScienceQA); no hay evidencia de generalizacion fuera de ese dominio.
- Las metricas estan declaradas por el autor y marcadas como no verificadas (`verified: false`); no hay evaluacion independiente.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines agenticos.
- El despliegue depende de la libreria `neuralops`, no estandar; no se documenta exportacion a GGUF ni integracion con servidores de inferencia habituales.
- Riesgo de alucinacion no cuantificado; en un modelo de 0.5B con accuracy del 31% en su tarea objetivo, es esperable una tasa alta de respuestas incorrectas.
- Licencia MIT permite uso comercial, pero el modelo base y los datos de entrenamiento (ScienceQA) pueden tener sus propias condiciones que conviene revisar antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-fused-svd-kernel-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/fused_svd_kernel.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
