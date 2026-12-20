# tahamajs/llava-qwen-0.5b-triton-svd-linear-attention-scienceqa

## Resumen

`llava-qwen-0.5b-triton-svd-linear-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor `tahamajs` dentro del proyecto NeuralOps. No es un modelo entrenado desde cero, sino el resultado de una intervencion quirurgica sobre la atencion de un LLaVA-Qwen-0.5B: se sustituye la atencion cuadratica estandar por un operador de atencion lineal acelerado con Triton y proyecciones de bajo rango obtenidas mediante SVD (`TritonSVDLinearAttention`).

El modelo combina un vision tower SigLIP congelado (27 capas), un proyector MLP de dos capas y un decoder Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y `head_dim` 64. La cirugia afecta a 18 de las 24 capas del decoder (esquema `hybrid_3_1`), dejando seis capas ancla cuadraticas en los indices `[3, 7, 11, 15, 19, 23]`. Tras la sustitucion se aplica destilacion de conocimiento en dos etapas (70 y 130 pasos) para recuperar parte del rendimiento perdido.

Su relevancia radica en que documenta de forma reproducible el compromiso entre eficiencia y calidad: el checkpoint final alcanza un 41,88 % de accuracy en el subconjunto con imagenes de ScienceQA (validacion), frente al 63,75 % del modelo profesor original, pero con un artefacto de pesos de solo 49,73 MB (un 97,1 % menos que el base en FP16). Es, por tanto, un ejemplo de investigacion sobre atencion lineal y compresion de modelos multimodales, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer: SigLIP congelado + proyector MLP de 2 capas + decoder Qwen2 de 24 capas con atencion lineal SVD en 18 capas |
| Parametros totales | No disponible (el modelo base LLaVA-Qwen-0.5B ronda los 0,5B en el decoder; el checkpoint publica solo deltas de atencion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP16; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (FP16, `attention_weights.safetensors`, 49,73 MB) + `surgical_manifest.json` |

## Arquitectura y entrenamiento

La arquitectura parte de LLaVA-Interleave con backbone Qwen2-0.5B. El vision encoder SigLIP (27 capas) y el proyector multimodal permanecen congelados. La modificacion se aplica sobre el modulo `self_attn` de 18 de las 24 capas del decoder, sustituyendo la atencion cuadratica por `TritonSVDLinearAttention`, un operador de atencion lineal que emplea proyecciones de bajo rango calculadas con SVD, RoPE, GQA y atencion enmascarada, implementado en Triton. Se conservan seis capas con atencion cuadratica como anclas (patron `hybrid_3_1`). Tambien se entrenan los layernorms del decoder; los MLP y los embeddings quedan excluidos de la cirugia.

El entrenamiento consiste en destilacion de conocimiento sobre `derek-thomas/ScienceQA` en dos etapas (70 + 130 pasos, 200 en total), ejecutadas en una RTX 3090 de 24 GB con un pico de VRAM de 11.749 MB y una duracion total de 120,1 segundos. El resultado es un delta de pesos de 228 tensores en FP16 que se aplica sobre el modelo base. El paquete completo ocupa 64,92 MB, frente a los 1,66 GB del base en FP16.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) y respuesta a preguntas visuales.
- Razonamiento visual de tipo STEM sobre preguntas de ScienceQA con opciones multiples.
- Formato conversacional con plantilla de chat (`chat_template.json` incluido).
- Entrada de imagen procesada mediante preprocesador SigLIP (configuracion de 384x384 en el ejemplo de uso).
- Soporte multilingue limitado al ingles.
- No se documenta soporte de tool calling, function calling, modo agente ni modo de razonamiento extendido.
- No se documenta soporte de audio ni de video.

## Casos de uso

- Investigacion sobre atencion lineal: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atencion cuadratica por atencion lineal SVD en un VLM pequeño, comparando accuracy y perplejidad antes y despues de la destilacion.
- Experimentos de cirugia de atencion (`attention surgery`): util para validar patrones hibridos como `hybrid_3_1` y decidir cuantas capas cuadraticas deben conservarse como anclas.
- Destilacion de conocimiento en entornos de recursos limitados: el autor demuestra que 200 pasos en una RTX 3090 (120 s) bastan para recuperar 10 puntos de accuracy tras la cirugia, lo que lo convierte en una receta practica para laboratorios con GPU de consumo.
- Evaluacion comparativa de operadores Triton: al exponer el operador `TritonSVDLinearAttention` con configuracion y manifiesto, permite integrarlo en benchmarks de kernels de atencion.
- Prototipado de asistentes educativos de ciencias: con un 41,88 % de accuracy en ScienceQA, es adecuado solo para demos internas y pruebas de concepto de tutoria STEM con imagenes, no para despliegue real.
- Auditoria de artefactos comprimidos: el manifiesto (`surgical_manifest.json`, `schema_version=neuralops.surgery/v2`) y el desglose de ficheros permiten estudiar tecnicas de empaquetado de deltas de pesos y verificacion de integridad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imagenes, split de validacion:

| Metrica | Profesor (base) | Pre-destilacion (zero-shot) | Post-destilacion (final) | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 31,87 | 41,88 | +10,01 |
| Perplejidad | 2,45 | 9,76 | 3,26 | -6,50 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El entrenamiento y la evaluacion se realizaron en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 11.749 MB de VRAM.
- El artefacto de pesos quirurgicos ocupa 49,73 MB, pero para inferencia es necesario cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16) y aplicar los deltas; el requisito real de VRAM es el del base mas el vision tower SigLIP.
- Cabe en GPUs de consumo como RTX 3060/4060 (12 GB) o superiores; no se documentan requisitos para GPUs de datacenter (A100, H100).
- Despliegue: el autor proporciona la API `neuralops.hub.load_surgeried_model`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se reporta el tiempo de entrenamiento (120,1 s para 200 pasos), no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-triton-svd-linear-attention-scienceqa` | ~0,5B (decoder) | No disponible | 41,88 % accuracy (validacion, con imagenes) | MIT | Hugging Face, libreria `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/profesor) | ~0,5B (decoder) | No disponible | 63,75 % accuracy (segun el autor) | No disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B (p. ej. variantes LLaVA-Qwen) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al par base-derivado porque la informacion proporcionada no incluye datos de otros modelos comparables.

## Limitaciones y advertencias

- Caida de rendimiento significativa: el modelo final pierde 21,87 puntos de accuracy respecto al profesor (63,75 % a 41,88 %), por lo que no es adecuado para uso en produccion.
- Sesgos conocidos: no documentados por el autor; al derivar de un modelo base en ingles, hereda los sesgos de este.
- Riesgo de alucinacion: alto en tareas fuera de ScienceQA, dado que la destilacion se limita a ese dataset y el modelo no ha sido evaluado en otros dominios.
- Limitacion de idioma: solo ingles; no hay soporte documentado de castellano.
- Limitacion de contexto: no se especifica la longitud de contexto del modelo, lo que impide garantizar conversaciones multi-turno largas.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base y el vision tower SigLIP pueden tener condiciones propias que deben verificarse antes de un uso comercial.
- Dependencia de la libreria `neuralops`: la carga requiere `load_surgeried_model` y el manifiesto quirurgico; no es un checkpoint autonomo en formato estandar de transformers.
- Resultados no verificados: las metricas del model-index tienen `verified: false` y provienen del propio autor.
- El checkpoint contiene solo deltas de atencion (228 tensores); no incluye el vision tower, el proyector ni los MLP, por lo que no puede ejecutarse de forma aislada.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-triton-svd-linear-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/triton_svd_linear_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
