# tahamajs/llava-qwen-0.5b-svd-llm-v2-attention-scienceqa

## Resumen

`llava-qwen-0.5b-svd-llm-v2-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una tecnica de cirugia de atencion denominada `svd_llm_v2_attention`, desarrollada por el autor tahamajs dentro del proyecto NeuralOps. El modelo sustituye las capas de autoatencion de 18 de las 24 capas del decoder Qwen2 por capas factorizadas mediante descomposicion en valores singulares (SVD), con buffers explicitos U, Sigma y V^H y adaptadores LoRA entrenables para recuperar capacidad, y se evalua sobre ScienceQA en el subconjunto validation con imagenes.

La relevancia de esta ficha es fundamentalmente diagnostica: el propio autor lo etiqueta como resultado negativo (negative result). La precision final es del 38,12 % frente al 63,75 % del modelo profesor con atencion completa, una caida de 25,63 puntos porcentuales, tras una destilacion capa a capa muy corta (120,2 segundos en una RTX 3090 de 24 GB). El checkpoint se conserva como artefacto de analisis de modos de fallo, no como modelo para despliegue. El paquete pesa 110,03 MB, de los cuales 94,82 MB corresponden a pesos FP16 en `attention_weights.safetensors`, un 94,4 % menos que el modelo base completo en FP16 (1,66 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion SVD factorizada en 18 de 24 capas |
| Parametros totales | No disponible de forma explicita; el modelo base es Qwen 0.5B y el artefacto guardado contiene 498 tensores (94,82 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, solo delta de atencion y layernorms del decoder) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina una torre de vision SigLIP congelada de 27 capas, un proyector multimodal MLP de 2 capas y un decoder Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas de atencion y head_dim de 64. La cirugia `svd_llm_v2_attention` actua sobre 18 de las 24 capas del decoder siguiendo un patron `hybrid_3_1`, es decir, sustituye la autoatencion completa por atencion SVD factorizada en 18 capas y mantiene 6 capas de atencion cuadratica completa como anclas en los indices [3, 7, 11, 15, 19, 23]. Las capas modificadas y guardadas son los modulos `language_model.model.layers.{i}.self_attn` de esas 18 capas mas los layernorms del decoder. Quedan congelados y excluidos del artefacto la torre de vision (`vision_tower.*`), el proyector multimodal (`multi_modal_projector.*`), las 6 capas ancla, los MLP del decoder y los embeddings.

El entrenamiento consistio en una destilacion capa a capa offline de 274 pasos divididos en dos etapas (120 en la etapa 1 y 154 en la etapa 2), con una duracion total de 120,2 segundos y un pico de VRAM de 17.252 MB en una RTX 3090 de 24 GB. Se usaron adaptadores LoRA entrenables para recuperar capacidad tras la factorizacion SVD. No se especifica en la informacion disponible el volumen de tokens, la composicion del dataset de destilacion ni si hubo RLHF o DPO. El resultado es un modo de fallo claro: la precision pasa de 37,50 % en zero-shot previo a la destilacion a 38,12 % tras ella, mientras la perplejidad baja de 11,61 a 3,04, muy lejos aun del profesor (63,75 % de precision y 2,45 de perplejidad).

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en ingles.
- Razonamiento visual sobre preguntas de tipo STEM, especificamente evaluado en ScienceQA.
- Respuestas conversacionales con plantilla de chat (`chat_template.json`).
- Capacidad de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de modos de fallo en investigacion: el checkpoint sirve para estudiar como la factorizacion SVD de la atencion degrada el razonamiento visual, comparando la caida de 25,63 puntos porcentuales frente al profesor en ScienceQA y la evolucion de la perplejidad de 11,61 a 3,04 tras la destilacion.
- Banco de pruebas de tecnicas de recuperacion con LoRA: los adaptadores entrenados en 274 pasos permiten medir cuanto puede recuperarse una capa SVD con presupuesto de entrenamiento minimo (120,2 s en una RTX 3090), util para calibrar expectativas antes de invertir en destilaciones mas largas.
- Validacion de pipelines de cirugia de modelos en NeuralOps: el paquete incluye `surgical_manifest.json` (schema `neuralops.surgery/v2`, 498 tensores) y `training_metrics.json`, lo que permite verificar la integridad del proceso de sustitucion de capas y la trazabilidad de las metricas.
- Estudio de arquitecturas hibridas de atencion: la configuracion `hybrid_3_1` con 6 capas cuadraticas ancla en indices concretos [3, 7, 11, 15, 19, 23] es un caso reproducible para investigar el compromiso entre eficiencia y calidad en modelos vision-language pequenos.
- Prototipado educativo de VLM ligeros: con 110,03 MB de paquete y un decoder de 0,5B, el modelo cabe en GPUs de consumo y sirve para ensenar el flujo completo de un VLM (torre SigLIP, proyector, decoder Qwen2) sin necesidad de infraestructura grande.
- Referencia negativa en evaluaciones comparativas: puede incluirse como linea base de "atencion SVD sin destilacion suficiente" al comparar futuras variantes de `svd_llm_v2_attention` u otros operadores del zoo de NeuralOps.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre ScienceQA, subconjunto STEM con imagenes, split validation:

| Metrica | Profesor (full_attention) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 37,50 | 38,12 | +0,62 |
| Perplejidad | 2,45 | 11,61 | 3,04 | -8,57 |

Telemetria de entrenamiento declarada: 274 pasos de optimizacion (120 en etapa 1, 154 en etapa 2), 120,2 s de duracion, pico de VRAM de 17.252 MB en una RTX 3090 de 24 GB, marca temporal UTC 2026-11-11T10:38:15.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el artefacto guardado ocupa 94,82 MB en FP16 (solo delta de atencion), pero la inferencia completa requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16) junto con la torre de vision SigLIP congelada.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 17.252 MB; para inferencia, la huella del modelo base de 0,5B en FP16 sugiere que cabe en GPUs de consumo con 6-8 GB o mas, aunque no se proporcionan mediciones de inferencia.
- Cabe en GPU de consumo: si, segun el tamano del modelo base (0,5B) y el hecho de que el entrenamiento cupo en una RTX 3090; no hay datos de inferencia en GPUs concretas.
- Opciones de despliegue: la libreria declarada es `neuralops`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. El formato safetensors de solo atencion requiere cargar el modelo base y aplicar el delta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScienceQA (validation) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-svd-llm-v2-attention-scienceqa` | Base 0,5B (delta de 94,82 MB) | No disponible | 38,12 % (PPL 3,04) | MIT | Hugging Face, 263 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | No disponible | 63,75 % (PPL 2,45) | No disponible en esta ficha | Hugging Face |
| Otros operadores del zoo NeuralOps | No disponible | No disponible | No disponible | MIT (proyecto NeuralOps) | No disponible |

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: la precision cae 25,63 puntos porcentuales respecto al profesor (38,12 % frente a 63,75 %), por lo que no debe usarse como checkpoint de despliegue.
- La destilacion fue muy corta (120,2 s, 274 pasos), de modo que las cifras no reflejan el techo de la tecnica SVD sino un regimen de entrenamiento insuficiente.
- El artefacto contiene solo los pesos de atencion modificados y los layernorms del decoder; es necesario cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para la inferencia completa.
- Idioma limitado al ingles; no hay soporte multilingue declarado.
- Longitud de contexto no disponible; no se recomienda asumir ventanas largas sin verificacion.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad ni de tasas de alucinacion en la informacion disponible; dado el bajo rendimiento en ScienceQA, el riesgo en tareas STEM es alto.
- Sesgos conocidos: no disponible.
- Licencia MIT, permisiva para uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado.
- Las metricas declaradas no estan verificadas (`verified: false`).
- Libreria `neuralops` poco extendida; la integracion con ecosistemas estandar (transformers, vLLM) no esta documentada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-svd-llm-v2-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de la capa: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/svd_llm_v2_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
