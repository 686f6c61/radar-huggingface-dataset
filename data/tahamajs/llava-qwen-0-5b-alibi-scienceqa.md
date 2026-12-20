# tahamajs/llava-qwen-0.5b-alibi-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-alibi-scienceqa` es un modelo vision-lenguaje (VLM) experimental derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina un codificador visual SigLIP con un decodificador Qwen2 de 24 capas y 0,5B de parametros. El autor, tahamajs, ha aplicado una "cirugia de atencion" (attention surgery) sobre 18 de las 24 capas del decodificador, sustituyendo la atencion cuadratica original por atencion con sesgos lineales (ALiBi), y ha destilado el resultado sobre el subconjunto con imagenes de ScienceQA.

El modelo pertenece al proyecto NeuralOps / Attention Zoo, una linea de investigacion centrada en sustituir mecanismos de atencion en modelos preentrenados para estudiar su comportamiento enrutando informacion visual y textual. Su relevancia es fundamentalmente experimental: sirve como banco de pruebas para evaluar si ALiBi, un mecanismo con buena extrapolacion de longitud, puede manejar el enrutamiento multimodal denso cuando la torre visual permanece congelada.

Se distribuye bajo licencia MIT, con pesos en safetensors (solo los parametros de atencion y layernorm transplantados, 459,16 MB en FP16) que se cargan sobre el modelo base congelado. El repo completo ocupa 1,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM tipo LLaVA: SigLIP vision encoder + MLP projector + decodificador Qwen2 de 24 capas (D=1024, H=16, d_h=64); 18/24 capas con atencion ALiBi (patron hybrid_3_1) |
| Parametros totales | ~0,5B (heredados del base Qwen-0.5B; no se desglosa el total exacto en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP16) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, 459,16 MB, FP16) + configs de processor y tokenizer |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM con torre visual SigLIP congelada, proyector multimodal MLP de 2 capas y decodificador Qwen2 de 24 capas. La modificacion principal es la sustitucion de 18 de las 24 capas de atencion del decodificador por `ALiBiAttention` (atencion con sesgos lineales: bias[h, i, j] = -slope_h * (i - j) en causal y -slope_h * |i - j| en bidireccional, sin embeddings posicionales). Se conservan 6 capas cuadraticas "ancla" en las posiciones [3, 7, 11, 15, 19, 23], configurando el patron `hybrid_3_1`.

El entrenamiento consistio en destilacion (knowledge distillation) sobre preguntas con imagen de `derek-thomas/ScienceQA`, con la torre visual y el proyector completamente congelados para aislar el efecto de ALiBi. Se ejecutaron 388 pasos de optimizacion (130 en etapa 1 y 258 en etapa 2), con una duracion total de 120,3 s y un pico de VRAM de 20555 MB en una NVIDIA RTX 3090 de 24 GB. No se especifica en la informacion el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en ingles.
- Razonamiento visual sobre preguntas de ciencia (subconjunto con imagen de ScienceQA).
- Respuesta a preguntas de opcion multiple con contexto visual.
- Conversacion multimodal basica (tag `conversational`).
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning.
- No se documenta modo de razonamiento explicito ni capacidades de audio o video.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion sobre mecanismos de atencion: el modelo permite comparar directamente ALiBi frente a atencion cuadratica en un VLM pequeno, cargando los pesos transplantados sobre el base congelado y midiendo el impacto en tareas visuales.
- Experimentos de extrapolacion de longitud: al no usar embeddings posicionales y emplear sesgos lineales, es adecuado para estudiar el comportamiento en secuencias mas largas que las vistas en entrenamiento, siempre que se valide en el propio banco de pruebas.
- Prototipado academico de VLM de bajo coste: con ~0,5B de parametros y pesos FP16 de 459 MB, puede ejecutarse en una GPU consumer para validar pipelines de vision-lenguaje antes de escalar a modelos mayores.
- Evaluacion de destilacion multimodal: sirve como caso de estudio de hasta que punto la destilacion sobre ScienceQA recupera rendimiento tras una cirugia de atencion (de 39,38% a 51,25% de precision).
- Docencia y divulgacion: ejemplo reproducible de sustitucion de operadores de atencion en un transformer multimodal, con codigo de carga y metricas publicadas.
- Benchmark interno de infraestructura: util para medir latencia y throughput de inferencia de un VLM pequeno con atencion lineal en GPUs de gama media, aunque no se publican cifras de latencia.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el subconjunto con imagen de ScienceQA, split de validacion:

| Metrica | Teacher baseline (`llava-interleave-qwen-0.5b`) | Pre-KD zero-shot (ALiBi) | Post-KD destilado (ALiBi) | Delta |
|---|---:|---:|---:|---:|
| Precision visual ScienceQA (%) | 63,75 | 39,38 | 51,25 | +11,87 |
| Perplejidad de respuesta condicionada por imagen | 2,45 | 3,29 | 2,99 | -0,3 |

Telemetria de entrenamiento: 388 pasos de optimizacion (130 etapa 1, 258 etapa 2), 120,3 s de duracion, pico de 20555 MB de VRAM en RTX 3090 24 GB, marca temporal 2026-11-11T04:56:11Z.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso 20555 MB en RTX 3090 24 GB. Para inferencia en FP16 con un modelo de ~0,5B mas torre SigLIP, el consumo deberia ser notablemente inferior, pero no se documenta.
- GPU recomendadas: el autor reporta entrenamiento en NVIDIA RTX 3090 24 GB; no se indican GPU recomendadas para inferencia.
- Cabe en GPU consumer: si, previsiblemente en GPUs consumer de gama media-alta, aunque no hay cifras publicadas que lo confirmen.
- Opciones de despliegue: carga via `neuralops.hub.load_surgeried_model` o manualmente con `transformers` (`LlavaForConditionalGeneration`) mas `apply_qwen_attention_surgery` del repo NeuralOps. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (val, imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-alibi-scienceqa` | ~0,5B | no disponible | 51,25% (autor, no verificado) | MIT | Hugging Face (64 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (teacher) | ~0,5B | no disponible | 63,75% (referencia del autor) | no disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B (p. ej. variantes LLaVA-Qwen) | ~0,5B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de otros VLM comparables.

## Limitaciones y advertencias

- Rendimiento inferior al teacher en ScienceQA: 51,25% frente a 63,75% de precision visual, una brecha de 12,5 puntos porcentuales.
- Metricas declaradas por el autor y marcadas como no verificadas (`verified: false`).
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Entrenado exclusivamente sobre ScienceQA (subconjunto con imagen); el dominio de aplicacion es muy restringido y no se garantiza generalizacion a otras tareas visuales.
- La carga requiere aplicar la cirugia de atencion (`apply_qwen_attention_surgery`) antes de cargar los pesos; no es un checkpoint autonomo completo y depende del codigo del repo NeuralOps.
- El repo ocupa 1,0 GB pero los pesos de atencion son 459,16 MB; el resto corresponde a configs y artefactos auxiliares.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos no documentados.
- Licencia MIT permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener condiciones adicionales no detalladas aqui.
- No se documentan opciones de cuantizacion ni despliegue en servidores de inferencia estandar (vLLM, TGI, Ollama).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-alibi-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio GitHub NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion ALiBiAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/alibi.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
