# tahamajs/llava-qwen-0.5b-soa-attn-scienceqa

## Resumen

`llava-qwen-0.5b-soa-attn-scienceqa` es un checkpoint multimodal de tipo vision-language model publicado por el usuario `tahamajs` dentro del proyecto NeuralOps. Se construye sobre `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de vision SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas y 0,5 B de parametros) y aplica una cirugia de atencion denominada SOAAttention (Shared Orthogonal Attention con cuellos de botella latentes por proyeccion, inicializados mediante SVD truncado) sobre 18 de las 24 capas del decodificador.

El modelo no es un lanzamiento generalista: es un artefacto de investigacion que empaqueta unicamente los pesos modificados de atencion (92,35 MB en safetensors FP16, frente a 1,66 GB del modelo base completo), junto con un manifiesto quirurgico que describe la topologia. El objetivo es evaluar el impacto de la factorizacion de bajo rango de las proyecciones Q, K y V en una tarea concreta de razonamiento visual STEM, ScienceQA, tras un proceso de destilacion de conocimiento.

Su relevancia actual es metodologica: demuestra que es posible comprimir drasticamente los pesos de atencion de un VLM pequeno y recuperar parte del rendimiento perdido mediante destilacion (de 31,87 % a 40,62 % de accuracy), aunque queda lejos del profesor original (63,75 %). Es un caso de estudio de cirugia de atencion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA interleaved: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion SOAAttention en 18/24 capas |
| Parametros totales | 0,5 B (modelo base `llava-interleave-qwen-0.5b-hf`); el artefacto guardado contiene 336 tensores de atencion modificados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP16 safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, 92,35 MB) + `surgical_manifest.json` (`neuralops.surgery/v2`) |
| Libreria | neuralops |
| Pipeline | image-text-to-text |
| Tamano del repo | 0,1 GB (107,55 MB totales) |
| Modelo base | `llava-hf/llava-interleave-qwen-0.5b-hf` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de LLaVA Interleave con Qwen2-0.5B: una torre de vision SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y `head_dim` 64. Sobre esa base, la cirugia `soa_attn` factoriza las proyecciones densas Q, K y V en pares de cuellos de botella de bajo rango inicializados con SVD truncado a partir de los pesos preentrenados. La cirugia afecta a 18 de las 24 capas del decodificador segun el patron `hybrid_3_1`, dejando 6 capas "ancla" con atencion cuadratica completa (indices 3, 7, 11, 15, 19 y 23). Se congelan la torre de vision, el proyector, los MLP del decodificador, los embeddings y las capas ancla; solo se entrenan las atenciones modificadas y los layernorm del decodificador.

El entrenamiento se realizo en una NVIDIA GeForce RTX 3090 (24 GB) en 313 pasos divididos en dos etapas (141 + 172), con una duracion total de 120,5 s y un pico de VRAM de 15.355 MB. El proceso combina cirugia de atencion con destilacion de conocimiento desde el modelo profesor (el base sin modificar) sobre el subconjunto de ScienceQA con imagenes. Los detalles del dataset de destilacion, la composicion exacta, el numero de tokens vistos y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en ingles.
- Razonamiento visual sobre preguntas de tipo STEM con opciones multiples (formato ScienceQA).
- Respuesta a preguntas visuales de un solo turno con plantilla conversacional (`chat_template.json` incluido).
- Soporte de plantilla de chat y tokenizador BPE rapido (Qwen2).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de audio.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Evaluacion de metodos de compresion de atencion: el checkpoint sirve como referencia reproducible para medir el impacto de SOAAttention frente al modelo base en ScienceQA, comparando accuracy (40,62 % frente a 63,75 % del profesor) y perplejidad (3,01 frente a 2,45).
- Investigacion en destilacion de conocimiento para VLMs pequenos: permite analizar la recuperacion de rendimiento tras la cirugia (de 31,87 % en zero-shot a 40,62 % tras destilacion) y disenar experimentos de KD sobre modelos de 0,5 B.
- Prototipado de asistentes educativos de ciencias en ingles: para preguntas de ScienceQA con imagen y opciones multiples, el modelo puede generar la letra de la opcion elegida dentro de un pipeline de bajo coste, aceptando la precision limitada.
- Banco de pruebas de infraestructura de inferencia multimodal: al ocupar 92,35 MB en disco, es util para validar pipelines de carga con `neuralops.hub.load_surgeried_model`, preprocesado de imagenes y plantillas de chat en entornos con recursos muy limitados.
- Estudio de topologias hibridas de atencion: el patron `hybrid_3_1` con 6 capas ancla permite investigar el equilibrio entre atencion cuadratica completa y atencion factorizada en modelos de vision-lenguaje.
- Docencia y divulgacion sobre cirugia de pesos: el manifiesto `surgical_manifest.json` y la auditoria de artefactos en disco lo convierten en un ejemplo didactico de como se serializa un delta quirurgico verificable (336 tensores, `schema_version=neuralops.surgery/v2`).

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Profesor (base) | Zero-shot pre-KD | Final post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto STEM con imagen, validation) | 63,75 | 31,87 | 40,62 | +8,75 |
| Perplejidad en ScienceQA (subconjunto STEM con imagen, validation) | 2,45 | 2093,95 | 3,01 | -2090,94 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base LLaVA-Qwen-0.5B en FP16 ocupa aproximadamente 1,66 GB de pesos, por lo que la inferencia completa con torre de vision requiere del orden de 2-3 GB de VRAM en FP16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia ser suficiente para el modelo completo en FP16; el entrenamiento documentado se realizo en una RTX 3090 (24 GB) con un pico de 15.355 MB.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; tambien en GPUs integradas con suficiente memoria compartida, aunque sin datos de latencia.
- Opciones de despliegue: la model card solo documenta la carga mediante la API publica de NeuralOps (`neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el artefacto es un delta quirurgico que requiere el modelo base para reconstruir el modelo completo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-soa-attn-scienceqa` | 0,5 B (delta de 92,35 MB) | no disponible | 40,62 % accuracy / 3,01 PPL (validation, subconjunto STEM con imagen) | MIT | Hugging Face, libreria neuralops |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5 B (1,66 GB FP16) | no disponible | 63,75 % accuracy / 2,45 PPL segun la model card del derivado | no disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5 B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La accuracy final (40,62 %) es 23,13 puntos inferior a la del modelo profesor (63,75 %); el checkpoint no es adecuado para tareas donde se espere el rendimiento del base.
- El artefacto contiene solo los pesos de atencion modificados (92,35 MB) y un manifiesto; no es un modelo autonomo y requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para la inferencia completa.
- El entrenamiento se limita a 313 pasos y 120,5 s en una unica RTX 3090, lo que sugiere un ajuste muy acotado y un riesgo alto de sobreajuste al subconjunto de ScienceQA.
- El modelo esta entrenado y evaluado exclusivamente en ingles y sobre ScienceQA; no hay evidencia de generalizacion a otras tareas visuales ni a otros idiomas.
- Los resultados de benchmarks estan declarados por el autor y marcados como `verified: false`; no han sido verificados de forma independiente.
- La perplejidad pre-KD de 2093,95 indica que la cirugia sin destilacion degrada gravemente la distribucion de salida; cualquier uso directo sin el checkpoint post-KD es inviable.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no es apto para pipelines agenticos.
- La licencia MIT permite uso comercial, pero la ausencia de datos sobre sesgos, alucinacion y robustez en produccion desaconseja su despliegue fuera de entornos de investigacion.
- La libreria `neuralops` es especifica del proyecto y no se documenta su integracion con ecosistemas estandar (transformers, vLLM, llama.cpp).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-soa-attn-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de SOAAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/soa_attn.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
