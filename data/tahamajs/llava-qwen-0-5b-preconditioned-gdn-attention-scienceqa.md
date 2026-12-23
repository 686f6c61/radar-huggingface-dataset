# tahamajs/llava-qwen-0.5b-preconditioned-gdn-attention-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-preconditioned-gdn-attention-scienceqa` es un checkpoint quirúrgico multimodal publicado por el usuario tahamajs dentro de su proyecto NeuralOps, una "attention surgery zoo" que sustituye mecanismos de atencion en modelos preentrenados por operadores alternativos. En concreto, parte de `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de vision SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas con D=1024 y 16 cabezas) y reemplaza la atencion cuadratica en 18 de las 24 capas del decodificador por un operador `PreconditionedGDNAttention`, una variante de Gated DeltaNet con precondicionamiento de curvatura (covarianza diagonal). Las 6 capas restantes (indices 3, 7, 11, 15, 19 y 23) se mantienen como anclas cuadraticas.

El modelo se destila sobre el subconjunto con imagenes de ScienceQA (validacion) mediante destilacion de representaciones offline, entrenada en una unica RTX 3090 de 24 GB en 114 pasos y 120,9 segundos. El resultado es un artefacto de solo 145,39 MB en safetensors FP16 (frente a los 1,66 GB del base completo, un 91,5 % menos), con una precision declarada de 41,25 % y perplejidad de 2,70 en ScienceQA. Es relevante como demostracion reproducible de cirugia de atencion y compresion extrema de checkpoints VLM, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-Interleave: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion hibrida: 18 capas `PreconditionedGDNAttention` (familia gated) y 6 capas cuadraticas ancla en indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible de forma explicita; el modelo base es Qwen-0.5B (aproximadamente 0,5 mil millones en el decodificador) mas la torre SigLIP |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se serializan en FP16; no se documentan variantes GGUF, AWQ, GPTQ ni INT8) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors FP16 (`attention_weights.safetensors`, 145,39 MB, 264 tensores); incluye `surgical_manifest.json` con esquema `neuralops.surgery/v2` |

## Arquitectura y entrenamiento

La arquitectura hereda la del base `llava-hf/llava-interleave-qwen-0.5b-hf`: vision tower SigLIP congelada, proyector multimodal MLP de dos capas y decodificador Qwen2 de 24 capas. La intervencion quirurgica reemplaza la atencion estandar por `PreconditionedGDNAttention`, un operador de la familia gated basado en Gated DeltaNet con precondicionamiento de curvatura: aplica `P_t = (diag(s_t) + lambda * I)^{-1/2}` sobre la clave proyectada y actualiza el estado recurrente `S_t = alpha_t * S_{t-1}(I - beta_t * k_tilde_t k_tilde_t^T) + beta_t * k_tilde_t v_t^T`. El patron de sustitucion es `hybrid_3_1`, es decir, 18 de 24 capas modificadas y 6 capas cuadraticas conservadas como ancla. Los componentes congelados y excluidos del guardado son la torre SigLIP completa, el proyector multimodal, los MLP y los embeddings del decodificador; solo se guardan las atenciones modificadas y los layernorm del decodificador entrenados.

El entrenamiento consistio en destilacion de representaciones offline (arquitectura de cacheo de representaciones de NeuralOps) sobre el subconjunto con imagenes de ScienceQA en split de validacion, con 114 pasos de optimizacion (40 en etapa 1 y 74 en etapa 2) en una RTX 3090 de 24 GB, con un pico de VRAM de 14.849 MB y una duracion total de 120,9 segundos. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (`image-text-to-text`), orientada a preguntas y respuestas visuales de tipo STEM.
- Razonamiento visual de un solo turno sobre imagenes de ScienceQA (preguntas de ciencias con apoyo visual).
- Conversacion basica segun el pipeline declarado (`conversational`), con plantilla de chat incluida (`chat_template.json`).
- Capacidad multilingue limitada al ingles.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (thinking): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigacion en cirugia de atencion: el checkpoint sirve como referencia reproducible para comparar el operador `PreconditionedGDNAttention` frente a atencion cuadratica en un VLM pequeno, con metricas declaradas de precision y perplejidad sobre ScienceQA.
- Experimentos de compresion de checkpoints VLM: el artefacto de 145,39 MB (91,5 % menor que el base de 1,66 GB) permite estudiar tecnicas de guardado selectivo de pesos y su impacto en la calidad.
- Docencia y divulgacion tecnica: su tamano reducido y su entrenamiento de 120,9 segundos en una RTX 3090 lo hacen util para demostrar destilacion de representaciones y sustitucion de operadores en entornos academicos con recursos limitados.
- Banco de pruebas de pipelines de evaluacion multimodal: integrable en scripts que midan accuracy y perplexity sobre ScienceQA en split de validacion para validar metodologias de evaluacion.
- Prototipado de asistentes educativos de ciencias en ingles: como base experimental para preguntas visuales de primaria y secundaria, siempre que se acepte la precision declarada del 41,25 %.
- Estudio de atencion hibrida: permite analizar el efecto de mantener 6 capas cuadraticas ancla frente a 18 capas lineales/gated en tareas de razonamiento visual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagenes, validacion) | 63,75 | 32,50 | 41,25 | +8,75 |
| Perplejidad en ScienceQA (subconjunto con imagenes, validacion) | 2,45 | 3,56 | 2,70 | -0,86 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El entrenamiento se realizo con un pico de 14.849 MB en una RTX 3090 de 24 GB; el artefacto guardado ocupa 145,39 MB en FP16, pero para inferencia completa hay que cargar tambien la torre SigLIP y el resto del base (`llava-hf/llava-interleave-qwen-0.5b-hf`, 1,66 GB en FP16).
- GPU recomendadas: RTX 3090 (24 GB) es la referencia del autor para entrenamiento; para inferencia cabe previsiblemente en GPUs consumer de 8-12 GB, aunque no hay datos publicados de consumo.
- Cabe en GPU consumer: si, segun el tamano del modelo base (aproximadamente 0,5B en el decodificador mas torre SigLIP); no se documentan mediciones concretas.
- Opciones de despliegue: la libreria declarada es `neuralops`, con pesos en safetensors y manifiesto `surgical_manifest.json`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-preconditioned-gdn-attention-scienceqa` | Base Qwen-0.5B + SigLIP; 18/24 capas modificadas | No disponible | 41,25 % accuracy, PPL 2,70 (declarado) | MIT | Hugging Face, 44 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | Qwen-0.5B + SigLIP | No disponible | Teacher baseline: 63,75 % accuracy, PPL 2,45 (segun el autor) | No disponible en la informacion | Hugging Face |
| Modelos VLM de 0,5B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La precision declarada (41,25 %) es sustancialmente inferior a la del modelo teacher (63,75 %), con una brecha de 22,5 puntos porcentuales tras la destilacion.
- Los resultados del `model-index` estan marcados como no verificados (`verified: false`); proceden del propio autor.
- El modelo esta entrenado y evaluado unicamente sobre ScienceQA en ingles; no hay evidencia de generalizacion a otras tareas visuales ni a otros idiomas.
- El artefacto guardado contiene solo las atenciones modificadas y los layernorm del decodificador; para inferencia completa es necesario cargar el modelo base y aplicar el manifiesto quirurgico, lo que anade complejidad de despliegue.
- La dependencia de la libreria `neuralops` (no estandar en el ecosistema) limita la portabilidad frente a transformers, vLLM o llama.cpp.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en un modelo de 0,5B destilado sobre un unico dataset es esperable un riesgo elevado.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: MIT permite uso comercial, pero la licencia del modelo base y de la torre SigLIP no se detalla en la informacion proporcionada y debe verificarse antes de uso en produccion.
- No se documentan longitudes de contexto, cuantizaciones ni soporte de tool calling, por lo que no se recomienda su uso en produccion sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-preconditioned-gdn-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador (`flagship_fla.py`): https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/flagship_fla.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
