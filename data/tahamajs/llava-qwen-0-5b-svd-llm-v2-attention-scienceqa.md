# tahamajs/llava-qwen-0.5b-svd-llm-v2-attention-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-svd-llm-v2-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de visión SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimensión 1024 y 16 cabezas). Lo publica el usuario `tahamajs` dentro de NeuralOps, una librería propia, y forma parte de la Attention Surgery Zoo de Hoosha AI, un banco de pruebas controlado que compara arquitecturas de atención sobre una misma base.

El checkpoint aplica `svd_llm_v2_attention`, una variante de atención factorizada por SVD con búferes explícitos U, Sigma y V^H y adaptadores LoRA de recuperación entrenables, sobre 18 de las 24 capas del decodificador en un patrón híbrido 3:1, dejando seis capas de atención cuadrática como anclas. Se ha ajustado con destilación capa a capa en un subconjunto de ScienceQA con imágenes.

Su relevancia no es de despliegue: el propio autor lo etiqueta como resultado negativo y artefacto de diagnóstico. Frente al 63,75 % de precisión del profesor con atención completa, este checkpoint obtiene un 38,12 %, una caída de 25,63 puntos porcentuales, aunque reduce la perplejidad de 11,61 a 3,04 tras la destilación. El artefacto pesa 94,82 MB en safetensors frente a los 1,66 GB de la base completa, lo que lo convierte en un caso de estudio útil sobre compresión agresiva de atención y sus modos de fallo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atencion sustituida por SVDLLMV2Attention en 18 de 24 capas (patron hybrid_3_1) |
| Parametros totales | 0.5B (modelo base; no se indica el recuento exacto tras la cirugia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no se distribuyen variantes cuantizadas; pesos guardados en FP16 (attention_only_fp16) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, 94,82 MB, 498 tensores; delta quirurgico, no checkpoint completo) |

## Arquitectura y entrenamiento

Sobre el LLaVA-Qwen-0.5B original se reemplazan las capas de autoatencion de 18 de las 24 capas del decodificador por `SVDLLMV2Attention`, que factoriza las matrices de proyeccion mediante SVD y mantiene búferes U, Sigma y V^H, acompandados de adaptadores LoRA entrenables para recuperar capacidad. Las capas `[3, 7, 11, 15, 19, 23]` se mantienen con atencion cuadratica completa como anclas, siguiendo un esquema híbrido 3:1. Quedan congelados la torre de vision SigLIP, el proyector multimodal, la mayoria de MLP del decodificador y los embeddings; solo se guardan las atenciones modificadas y los layernorm del decodificador.

El ajuste consistio en destilacion capa a capa en linea, en un regimen de corta duracion, con 274 pasos de optimizacion (120 en la etapa 1 y 154 en la etapa 2), 120,2 s de entrenamiento y un pico de 17 252 MB de VRAM en una RTX 3090 de 24 GB. Los datos de evaluacion proceden de `derek-thomas/ScienceQA`, en el subconjunto de validacion con imagenes de STEM, y las metricas crudas se publican en `Hooshaai/neuralops-results`.

## Capacidades

- Generacion de texto condicionada a imagen (pipeline `image-text-to-text`), orientada a preguntas de opcion multiple sobre contenido STEM con soporte visual.
- Razonamiento visual de un solo turno y conversacion simple, segun la etiqueta `conversational`.
- Formato de chat mediante `chat_template.json` incluido en el repositorio.
- Capacidad multilingue limitada al ingles (`en`).
- No se documentan tool calling, function calling, uso como agente, modo de razonamiento explicito ni soporte de audio.

## Casos de uso

- Diagnostico y analisis de fallos de compresion: usar el checkpoint como referencia negativa para estudiar como degrada la precision al sustituir atencion completa por atencion factorizada por SVD en un VLM de 0.5B, comparandolo con el profesor del 63,75 %.
- Investigacion en destilacion eficiente: servir de linea base para experimentos de distillation capa a capa con presupuestos de 45-180 s por configuracion y evaluar el equilibrio entre perplejidad (3,04) y exactitud (38,12 %).
- Benchmark comparativo de arquitecturas de atencion: integrarlo en la Attention Zoo para confrontar `svd_llm_v2_attention` con otras familias sobre la misma base y el mismo split de ScienceQA.
- Validacion de herramientas de cirugia de modelos: comprobar la consistencia de `surgical_manifest.json` (esquema `neuralops.surgery/v2`, 498 tensores) y de los pipelines de carga de pesos delta de 94,82 MB.
- Prototipado con restricciones fuertes de almacenamiento: en entornos de pruebas donde 95 MB de pesos de atencion son la unica restriccion relevante, aceptando la perdida de precision como coste asumido.
- Docencia y formacion: ilustrar en cursos de compresion de modelos por que la reduccion de perplejidad no implica mejora de exactitud en tareas de razonamiento visual.

No es adecuado como modelo de produccion para responder preguntas de ScienceQA ni, en general, para tareas de pregunta-respuesta visual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Linea base (profesor, atencion completa) | Pre-destilacion (zero-shot) | Final | Delta |
|---|---:|---:|---:|---:|
| Exactitud ScienceQA (%) | 63,75 | 37,50 | 38,12 | +0,62 |
| Perplejidad | 2,45 | 11,61 | 3,04 | -8,57 |

Conjunto: ScienceQA, subconjunto de validacion con imagenes de STEM, `derek-thomas/ScienceQA` (split `validation`). El autor marca el resultado como negativo: la caida respecto al profesor es de 25,63 puntos porcentuales.

| Telemetria de entrenamiento | Valor |
|---|---|
| GPU | NVIDIA GeForce RTX 3090 (24 GB) |
| Pasos de optimizacion | 274 (etapa 1: 120; etapa 2: 154) |
| Duracion del entrenamiento | 120,2 s |
| Pico de VRAM | 17 252 MB |
| Tamano de pesos en disco | 94,82 MB (99 426 072 bytes) |
| Ahorro frente a la base FP16 (1,66 GB) | 1,57 GB (-94,4 %) |

## Requisitos de hardware

- Inferencia: el checkpoint solo contiene los pesos delta de atencion (94,82 MB); para ejecutarlo hay que cargar tambien `llava-hf/llava-interleave-qwen-0.5b-hf`, por lo que la VRAM efectiva es la del modelo base de 0.5B mas la torre de vision SigLIP.
- Entrenamiento de referencia: RTX 3090 de 24 GB, con un pico medido de 17 252 MB.
- Cabe en GPU de consumo; no se han publicado medidas de latencia ni de throughput.
- Opciones de despliegue: la model card no documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; la libreria declarada es `neuralops`, de desarrollo propio del autor, por lo que la carga requiere esa implementacion o una reconstruccion manual a partir de `surgical_manifest.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Atencion | ScienceQA (val, con imagenes) | Licencia | Estado |
|---|---|---|---|---|---|
| Este checkpoint (`svd_llm_v2_attention`) | 0,5B base | SVD factorizada en 18/24 capas, 6 anclas | 38,12 % (PPL 3,04) | MIT | Artefacto de diagnostico |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | Atencion completa | 63,75 % (PPL 2,45) | no disponible | Modelo base desplegable |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (pre-KD) | 0,5B | Atencion completa sin ajuste | 37,50 % (PPL 11,61) | no disponible | Referencia zero-shot |

## Limitaciones y advertencias

- No es un checkpoint de despliegue: el propio autor lo marca como resultado negativo y artefacto de diagnostico de modos de fallo.
- Perdida de 25,63 puntos porcentuales de exactitud frente al profesor de atencion completa; la perplejidad baja a 3,04, lo que puede enmascarar la degradacion real en tareas de razonamiento.
- Solo contiene pesos de atencion y layernorm del decodificador; no es autocontenido y requiere el repositorio base `llava-hf/llava-interleave-qwen-0.5b-hf`.
- Unico idioma soportado: ingles; no hay evaluaciones multilingues.
- No hay datos publicados de longitud de contexto, sesgos ni tasas de alucinacion; el riesgo de alucinacion es alto dada la exactitud observada del 38,12 %.
- Licencia MIT, sin restricciones conocidas para uso comercial, aunque la utilidad en produccion es muy limitada.
- La dependencia de `neuralops` y de un manifiesto quirurgico propio complica la portabilidad a inferidores estandar.
- Resultados declarados por el autor y marcados como no verificados en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-svd-llm-v2-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Leaderboard de Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Metricas crudas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de evaluacion: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de la capa: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/svd_llm_v2_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
