# tahamajs/llava-qwen-0.5b-block-transformer-hiba-scienceqa

## Resumen

`llava-qwen-0.5b-block-transformer-hiba-scienceqa` es un modelo de vision-lenguaje (VLM) multimodal publicado por el autor `tahamajs` dentro del proyecto NeuralOps. Se obtiene a partir de `llava-hf/llava-interleave-qwen-0.5b-hf` (codificador visual SigLIP congelado, proyector MLP y decodificador Qwen2 de 24 capas, D=1024, H=16) sustituyendo 18 de las 24 capas de atencion del decodificador por el mecanismo subcuadratico `block_transformer_hiba` (BlockTransformerHIBA), un patron de "cirugia de atencion" hibrido 3:1 que conserva 6 capas cuadraticas como anclas.

El modelo se destila sobre preguntas con imagen del conjunto `derek-thomas/ScienceQA` y su proposito es experimental: evaluar como un mecanismo de atencion jerarquico por bloques (atencion densa intra-bloque combinada con atencion dispersa top-k inter-bloque, bajo un unico softmax) maneja el enrutamiento multimodal denso entre tokens visuales y de texto cuando la torre de vision permanece congelada.

Es relevante ahora porque forma parte de un "zoo" reproducible de variantes de atencion subcuadratica aplicadas a VLMs pequenos (0.5B), con pesos de atencion empaquetados por separado (459.16 MB en FP16) que se cargan sobre el modelo base congelado. Su rendimiento en ScienceQA (42.5% de exactitud visual) queda muy por debajo del profesor base (63.75%), lo que lo convierte en una referencia de investigacion mas que en un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: codificador visual SigLIP congelado + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas con atencion `block_transformer_hiba` en 18 capas (patron `hybrid_3_1`) y 6 capas cuadraticas ancla [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0.5B (heredados del modelo base `llava-interleave-qwen-0.5b-hf`; geometria del decodificador: 24 capas, D=1024, H=16, d_h=64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, 459.16 MB) con configs de processor y tokenizer; requiere cargar sobre el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` |

## Arquitectura y entrenamiento

El modelo sigue el esquema `LlavaForConditionalGeneration`: los parches visuales extraidos por la torre SigLIP se intercalan con los tokens de texto dentro de las capas del decodificador Qwen2. La innovacion principal es `BlockTransformerHIBA`, una atencion jerarquica por bloques que combina atencion densa intra-bloque con atencion dispersa top-k hacia bloques no locales, todo bajo un unico softmax sobre `[intra_scores | inter_scores]`. Se aplica un patron `hybrid_3_1` en el que 18 de las 24 capas del decodificador se sustituyen por este mecanismo, dejando 6 capas cuadraticas como anclas para preservar estabilidad. La torre de vision y el proyector multimodal permanecen completamente congelados para aislar el efecto del mecanismo subcuadratico en el enrutamiento cross-modal.

El entrenamiento consiste en destilacion de conocimiento (KD) en dos etapas sobre preguntas con imagen de `derek-thomas/ScienceQA`: 115 pasos de optimizacion en total (39 en la etapa 1 y 76 en la etapa 2), con una duracion de 120.9 s y un pico de VRAM de 17321 MB en una NVIDIA RTX 3090 de 24 GB. No se especifica el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Razonamiento visual sobre preguntas de ciencias con imagen (ScienceQA).
- Conversacion multimodal basica en ingles.
- Capacidad de investigacion: permite comparar el efecto de la atencion `block_transformer_hiba` frente a la atencion cuadratica original del modelo base.
- No se documenta soporte de tool calling, function calling, modo agente, modo thinking, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Investigacion en atencion subcuadratica para VLMs: usar el modelo como punto de comparacion frente al profesor `llava-interleave-qwen-0.5b-hf` para medir la perdida de calidad al sustituir atencion cuadratica por atencion jerarquica por bloques en un decodificador de 24 capas.
- Experimentos de destilacion de conocimiento multimodal: reproducir el pipeline de KD en dos etapas (115 pasos, ~121 s en RTX 3090) sobre subconjuntos de ScienceQA para estudiar la recuperacion de exactitud tras la cirugia de atencion.
- Evaluacion de mecanismos de atencion en entornos de recursos limitados: el modelo cabe en una GPU consumer de 24 GB (pico medido de 17321 MB) y permite iterar rapidamente sobre variantes de atencion sin acceso a hardware de datacenter.
- Analisis de enrutamiento cross-modal: al mantener congelados `vision_tower` y `multi_modal_projector`, se puede aislar como afecta la atencion dispersa inter-bloque a la mezcla de tokens visuales y de texto en tareas de VQA.
- Prototipado de asistentes educativos de ciencias en ingles: como base experimental para responder preguntas con imagen sobre contenidos de ScienceQA, siempre que se acepte la exactitud reducida (42.5%) frente al modelo base.
- Referencia para replicar "cirugia de atencion": el repositorio publica pesos de atencion y layernorm empaquetados que se cargan con `strict=False` sobre el modelo base, util para validar implementaciones propias del mecanismo `BlockTransformerHIBA`.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados), sobre el subconjunto con imagen de `derek-thomas/ScienceQA`, split de validacion:

| Metrica | Profesor base (`llava-interleave-qwen-0.5b`) | Cero-shot pre-KD (`block_transformer_hiba`) | Destilado post-KD (`block_transformer_hiba`) | Delta |
|---|---:|---:|---:|---:|
| Exactitud visual ScienceQA (%) | 63.75 | 41.25 | 42.50 | +1.25 |
| Perplejidad de respuesta condicionada por imagen | 2.45 | 2.90 | 2.87 | -0.03 |

Telemetria del entrenamiento: 115 pasos de optimizacion (etapa 1: 39, etapa 2: 76), 120.9 s de duracion, pico de 17321 MB de VRAM en una NVIDIA RTX 3090 de 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento reporto un pico de 17321 MB en una RTX 3090 de 24 GB con el modelo en FP16.
- GPU recomendadas: NVIDIA RTX 3090 (24 GB) validada por el autor; cualquier GPU con al menos ~17 GB de VRAM para FP16.
- Cabe en GPU consumer: si, en tarjetas de 24 GB como la RTX 3090; no se documenta su comportamiento en GPUs de 8-16 GB.
- Opciones de despliegue: carga mediante la API `neuralops.hub.load_surgeried_model` o mediante `transformers` (`AutoProcessor` + `LlavaForConditionalGeneration`) aplicando `apply_qwen_attention_surgery` con `attn_key="block_transformer_hiba"` y `pattern="hybrid_3_1"`, y cargando `attention_weights.safetensors` con `strict=False`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScienceQA visual acc. | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-block-transformer-hiba-scienceqa` | 0.5B | No disponible | 42.50% (destilado) | MIT | Hugging Face (63 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor base) | 0.5B | No disponible | 63.75% (referencia del autor) | No disponible en la informacion | Hugging Face |
| Otras variantes del zoo NeuralOps | No disponible | No disponible | No disponible | MIT (proyecto NeuralOps) | No disponible |

## Limitaciones y advertencias

- Exactitud visual de 42.50% en ScienceQA frente al 63.75% del profesor base: la cirugia de atencion degrada sustancialmente el rendimiento, incluso tras la destilacion.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se documenta soporte de tool calling, agentes, modo thinking ni otras capacidades avanzadas.
- Los pesos publicados son solo de atencion y layernorm (459.16 MB): es obligatorio cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar la cirugia de atencion; no es un checkpoint autonomo.
- Requiere la libreria `neuralops` y el codigo de cirugia del repositorio NeuralOps, lo que anade dependencias no estandar frente a un despliegue con `transformers` puro.
- Licencia MIT, pero el uso comercial del modelo base subyacente debe verificarse por separado.
- Riesgo de alucinacion no cuantificado; al tratarse de un modelo de 0.5B y experimental, no se recomienda su uso en produccion sin validacion adicional.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-block-transformer-hiba-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de la capa: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/block_transformer_hiba.py
