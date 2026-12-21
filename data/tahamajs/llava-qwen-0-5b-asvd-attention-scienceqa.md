# tahamajs/llava-qwen-0.5b-asvd-attention-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-asvd-attention-scienceqa` es un modelo vision-language (VLM) experimental derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM compacto de aproximadamente 0,5 mil millones de parametros que combina un codificador visual SigLIP con un decodificador Qwen2 de 24 capas. El autor, tahamajs, aplica una cirugia de atencion sobre el decodificador: sustituye 18 de las 24 capas de atencion por el operador `asvd_attention` (ASVDAttention, una atencion ASVD con descomposicion de bajo rango, GQA, RoPE y LoRA), manteniendo 6 capas cuadraticas como anclas, y destila el resultado sobre preguntas con imagen del dataset ScienceQA.

El proposito del modelo no es competir en rendimiento, sino servir como banco de pruebas reproducible para estudiar como un mecanismo de atencion subcuadratico (descomposicion SVD de bajo rango) enruta informacion visual hacia texto cuando el codificador visual y el proyector multimodal permanecen congelados. La relevancia actual radica en que ofrece pesos de atencion empaquetados (361,30 MB en FP16) que se cargan sobre el modelo base sin necesidad de reentrenar el codificador visual, y publica metricas de antes y despues de la destilacion.

Es un modelo de investigacion con licencia MIT, orientado a experimentacion con operadores de atencion eficiente, no a despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM tipo LLaVA: codificador visual SigLIP congelado + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, d_h=64); 18/24 capas de atencion sustituidas por `asvd_attention` (patron `hybrid_3_1`) |
| Parametros totales | No disponible de forma explicita; el modelo base es de ~0,5B (el nombre indica 0.5b) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos de atencion empaquetados en FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 361,30 MB, FP16) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, que integra un codificador visual SigLIP, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension oculta D=1024 y 16 cabezas de atencion. Sobre esa base, el autor aplica una "cirugia de atencion": sustituye 18 de las 24 capas de atencion del decodificador por `asvd_attention`, un operador que factoriza las proyecciones mediante descomposicion de rango bajo (SVD) y conserva GQA, RoPE y LoRA. Las 6 capas restantes (indices [3, 7, 11, 15, 19, 23]) mantienen atencion cuadratica completa y actuan como anclas.

El codificador visual y el proyector multimodal se mantienen completamente congelados durante todo el proceso, de modo que el experimento aisla la capacidad del operador subcuadratico para enrutar tokens visuales hacia texto. El entrenamiento es una destilacion de conocimiento en dos etapas (88 + 144 = 232 pasos de optimizacion) sobre preguntas con imagen de `derek-thomas/ScienceQA` (subconjunto de imagen, split de validacion). El entrenamiento completo duro 120,1 segundos y alcanzo un pico de 17.071 MB de VRAM en una NVIDIA RTX 3090 de 24 GB. El repositorio solo incluye los pesos de atencion y normalizacion transplantados (361,30 MB), no el modelo completo.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en tareas de pregunta-respuesta visual.
- Razonamiento visual sobre preguntas de ciencias (ScienceQA): el modelo responde preguntas de opcion multiple a partir de una imagen y un enunciado.
- Conversacion multimodal basica (etiqueta `conversational`), heredada del modelo base LLaVA-Interleave.
- Capacidad multilingue: solo ingles.
- No se documenta soporte de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), vision adicional, audio ni otras modalidades.

## Casos de uso

- Investigacion sobre atencion eficiente: el modelo permite medir de forma controlada el impacto de sustituir capas de atencion cuadratica por un operador SVD de bajo rango con el codificador visual congelado, comparando directamente con el modelo base como referencia.
- Reproduccion de experimentos de cirugia de atencion: los pesos de atencion empaquetados (361,30 MB) se cargan sobre `llava-interleave-qwen-0.5b-hf` con `load_state_dict(..., strict=False)`, lo que facilita repetir la destilacion y variar el patron de sustitucion (`hybrid_3_1`).
- Evaluacion de destilacion de conocimiento multimodal: las metricas pre-KD (31,25 % de precision) y post-KD (42,50 %) permiten estudiar cuanto recupera la destilacion tras la cirugia de atencion.
- Docencia y prototipado de VLM compactos: al caber en una GPU de consumo (17 GB de pico durante el entrenamiento en una RTX 3090) y usar un modelo base de 0,5B, es adecuado para laboratorios con recursos limitados.
- Analisis de arquitecturas hibridas: las 6 capas cuadraticas ancla frente a las 18 capas ASVD permiten estudiar el equilibrio entre coste computacional y precision en tareas de razonamiento visual.
- Base para experimentos de reduccion de memoria: el operador ASVDAttention factoriza las proyecciones en O(B·N·r·(d + d_all)), lo que sirve de punto de partida para medir ahorros de memoria y latencia en secuencias largas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el subconjunto de imagen de `derek-thomas/ScienceQA`, split de validacion:

| Metrica | Teacher baseline (`llava-interleave-qwen-0.5b`) | Pre-KD zero-shot (`asvd_attention`) | Post-KD destilado (`asvd_attention`) | Delta |
|---|---:|---:|---:|---:|
| Precision visual ScienceQA (%) | 63,75 | 31,25 | 42,50 | +11,25 |
| Perplejidad de respuesta condicionada por imagen | 2,45 | 8,71 | 2,94 | -5,76 |

Telemetria del entrenamiento: 232 pasos de optimizacion (etapa 1: 88; etapa 2: 144), 120,1 segundos de duracion y 17.071 MB de VRAM pico en una NVIDIA RTX 3090 de 24 GB. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de ~0,5B, por lo que en FP16 deberia requerir del orden de 1-2 GB de VRAM mas el coste del codificador visual SigLIP y las activaciones de imagen.
- VRAM de entrenamiento documentada: 17.071 MB pico en una NVIDIA RTX 3090 de 24 GB (destilacion en dos etapas).
- GPU recomendadas: cualquier GPU con al menos 24 GB para reproducir el entrenamiento (RTX 3090, RTX 4090, A100, H100). Para inferencia, una GPU de consumo con 8 GB o mas deberia ser suficiente, aunque el dato no esta confirmado en la informacion disponible.
- Cabe en GPU de consumo: si, segun el pico de entrenamiento documentado en RTX 3090; para inferencia no hay medicion publicada.
- Opciones de despliegue: carga mediante la libreria `neuralops` (`load_surgeried_model`) o manualmente con `transformers` (`LlavaForConditionalGeneration`) aplicando `apply_qwen_attention_surgery` y cargando `attention_weights.safetensors`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-asvd-attention-scienceqa` | ~0,5B (base) | No disponible | 42,50 % precision visual; PPL 2,94 | MIT | Hugging Face (60 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (teacher) | ~0,5B | No disponible | 63,75 % precision visual; PPL 2,45 | No disponible en la informacion | Hugging Face |
| `asvd_attention` pre-KD (mismo modelo sin destilar) | ~0,5B (base) | No disponible | 31,25 % precision visual; PPL 8,71 | MIT | Incluido como referencia en la model card |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy inferior al modelo base: la precision visual cae de 63,75 % a 42,50 % tras la cirugia y la destilacion, una perdida de 21,25 puntos porcentuales. No es apto para tareas de produccion que requieran precision alta.
- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles.
- Evaluacion limitada: las metricas provienen de un unico benchmark (ScienceQA, subconjunto de imagen, split de validacion) y estan marcadas como no verificadas (`verified: false`).
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; en un VLM de 0,5B con atencion degradada el riesgo es relevante.
- Dependencia de la libreria `neuralops`: la carga requiere la clase `ASVDAttention` y la funcion `apply_qwen_attention_surgery`, por lo que no funciona con `transformers` estandar sin codigo adicional.
- Pesos parciales: el repositorio solo contiene los pesos de atencion y normalizacion (361,30 MB), no el modelo completo; es obligatorio descargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`.
- Licencia MIT: permite uso comercial, pero el modelo base puede tener condiciones adicionales no documentadas en la informacion disponible.
- Sin soporte documentado de tool calling, agentes ni cuantizacion GGUF, lo que limita su integracion en pipelines de produccion.
- Repositorio con muy poca traccion (60 descargas, 0 likes): no hay evidencia de mantenimiento ni de comunidad que reporte incidencias.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-asvd-attention-scienceqa
- Repositorio NeuralOps (licencia y codigo): https://github.com/tahamajs/NeuralOps
- Implementacion de `ASVDAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/asvd_attention.py
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
