# tahamajs/llava-qwen-0.5b-adaptive-sparse-attention-scienceqa

## Resumen

`llava-qwen-0.5b-adaptive-sparse-attention-scienceqa` es un modelo de vision-lenguaje (VLM) experimental publicado por el usuario `tahamajs` dentro del proyecto NeuralOps. Parte del checkpoint `llava-hf/llava-interleave-qwen-0.5b-hf` (codificador visual SigLIP congelado, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con D=1024 y H=16) y aplica una "cirugia de atencion": sustituye 18 de las 24 capas de atencion del decodificador por un operador de atencion dispersa adaptativa (`adaptive_sparse_attention`), manteniendo 6 capas cuadraticas como anclas en los indices [3, 7, 11, 15, 19, 23].

El modelo se destila sobre preguntas con imagen del conjunto ScienceQA (`derek-thomas/ScienceQA`) para evaluar si un mecanismo subcuadratico puede gestionar el enrutamiento multimodal denso vision-texto. Su interes es principalmente de investigacion: demuestra que la atencion dispersa adaptativa, tras destilacion, recupera parte de la precision perdida respecto al modelo docente (de 41,25 % a 53,75 % en exactitud visual), aunque sigue por debajo del 63,75 % del checkpoint base.

Es un modelo pequeno (0,5 B de parametros en el decodificador) orientado a experimentacion con arquitecturas de atencion eficientes, no a despliegues de produccion generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: SigLIP vision encoder + MLP projector + decodificador Qwen2 (24 capas, D=1024, H=16, d_h=64), con 18/24 capas de atencion sustituidas por `adaptive_sparse_attention` (patron `hybrid_3_1`) |
| Parametros totales | 0,5 B (decodificador Qwen 0.5B + torre visual SigLIP) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (570,67 MB, FP16) con los parametros de atencion y layernorm transplantados; requiere cargar sobre el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` |

## Arquitectura y entrenamiento

El modelo hereda la topologia LLaVA interleaved de Qwen 0.5B: los tokens de parche extraidos por el codificador SigLIP (congelado junto con el proyector multimodal) se intercalan con los tokens de texto dentro de las capas del decodificador. La innovacion es la sustitucion de 18 de las 24 capas de atencion por `AdaptiveSparseAttention`, un operador que combina top-k dinamico y umbrales adaptativos de dispersidad, con soporte de adaptadores LoRA, extraccion de pesos multiarquitectura, embeddings rotatorios RoPE y mascaras causales/bidireccionales. Se conservan 6 capas cuadraticas como anclas (`[3, 7, 11, 15, 19, 23]`).

El entrenamiento es una destilacion de conocimiento en dos etapas sobre preguntas con imagen de ScienceQA: 133 pasos de optimizacion en total (46 en la etapa 1 y 87 en la etapa 2), con una duracion de 120,3 s y un pico de VRAM de 19 440 MB en una NVIDIA RTX 3090 de 24 GB. La torre visual y el proyector permanecen congelados durante todo el proceso para aislar el efecto del mecanismo de atencion dispersa.

## Capacidades

- Generacion de texto condicionada por imagen (`image-text-to-text`) en modo conversacional.
- Razonamiento visual sobre preguntas de ciencias (subset con imagen de ScienceQA).
- Respuesta a preguntas de opcion multiple con contexto visual.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- No se documenta modo de razonamiento explicito (etiquetas think) ni otras modalidades (audio, video).
- Capacidad de codigo y matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre atencion eficiente: el modelo sirve como banco de pruebas para medir el impacto de sustituir capas cuadraticas por atencion dispersa adaptativa en un VLM pequeno, comparando directamente contra el checkpoint docente.
- Evaluacion academica de destilacion multimodal: permite reproducir el experimento de Knowledge Distillation en ScienceQA con 133 pasos y una sola GPU consumer de 24 GB, lo que facilita la replicabilidad en entornos universitarios.
- Prototipado de tutoria educativa en ciencias: con un 53,75 % de exactitud visual sobre ScienceQA, puede usarse como base para experimentos de respuesta a preguntas escolares con imagen, siempre que se acepte una precision moderada.
- Benchmark de operadores de atencion: el paquete `attention_weights.safetensors` se integra en el zoo de NeuralOps para comparar `adaptive_sparse_attention` frente a otras variantes del registro `ATTENTION_REGISTRY`.
- Estudio de contratos de congelacion: al mantener congelados `vision_tower` y `multi_modal_projector`, el modelo es util para analizar como afecta la cirugia de atencion al enrutamiento cross-modal sin interferencia del ajuste visual.
- Docencia y formacion en cirugia de pesos: el flujo de carga con `apply_qwen_attention_surgery` y `load_state_dict(..., strict=False)` sirve como ejemplo practico de modificacion de arquitecturas preentrenadas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados):

| Metrica | Teacher baseline (`llava-interleave-qwen-0.5b`) | Zero-shot pre-KD (`adaptive_sparse_attention`) | Post-KD destilado (`adaptive_sparse_attention`) | Delta |
|---|---:|---:|---:|---:|
| Exactitud visual ScienceQA (%) | 63,75 | 41,25 | 53,75 | +12,50 |
| Perplejidad de respuesta condicionada por imagen | 2,45 | 3,10 | 2,85 | -0,25 |

Conjunto: `derek-thomas/ScienceQA` (subset con imagen), split de validacion. Tarea: visual question answering. Telemetria de entrenamiento: 133 pasos, 120,3 s, pico de 19 440 MB en RTX 3090 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento consumio 19 440 MB en FP16; la inferencia en FP16 deberia situarse por debajo de esa cifra, aunque no se publica una medicion especifica.
- GPU recomendadas: cualquier GPU con al menos 16-24 GB para FP16 comodo; el autor uso una RTX 3090 de 24 GB para el ajuste.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o superiores en FP16; en cuantizaciones de 8 o 4 bits cabria en GPUs de 8-12 GB, aunque no se distribuyen pesos cuantizados.
- Opciones de despliegue: carga via `transformers` (`LlavaForConditionalGeneration`) aplicando la cirugia de atencion, o mediante la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el operador `adaptive_sparse_attention` es propio de NeuralOps.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScienceQA visual (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-adaptive-sparse-attention-scienceqa` | 0,5 B | No disponible | 53,75 | MIT | Hugging Face, requiere base LLaVA-Qwen 0.5B |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (teacher) | 0,5 B | No disponible | 63,75 | No disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al checkpoint docente, ya que la informacion proporcionada no incluye datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Precision visual moderada: 53,75 % en ScienceQA, 10 puntos por debajo del modelo docente; no es adecuado para tareas donde se exija alta exactitud.
- Entrenado exclusivamente en ingles; no hay soporte multilingue documentado.
- Dominio restringido: la destilacion se hizo solo sobre ScienceQA con imagen, por lo que la generalizacion a otras tareas visuales es incierta.
- Riesgo de alucinacion no cuantificado; al ser un modelo de 0,5 B, la fiabilidad factual es limitada.
- No es un checkpoint autonomo: requiere descargar `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar la cirugia de atencion con codigo de NeuralOps (`apply_qwen_attention_surgery`); sin ese paso los pesos no cargan correctamente.
- Dependencia de una libreria propia (`neuralops`) y de un script externo (`scripts.benchmarks.qwen_zoo_train_mix`), lo que complica la integracion en stacks estandar.
- Licencia MIT, permisiva para uso comercial, pero el modelo base y el dataset tienen sus propias condiciones que deben revisarse.
- Metricas no verificadas (`verified: false` en el model-index); conviene reproducirlas antes de citarlas.
- Longitud de contexto no documentada; no se debe asumir la del modelo base sin comprobarla.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-adaptive-sparse-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `AdaptiveSparseAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/adaptive_sparse_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
