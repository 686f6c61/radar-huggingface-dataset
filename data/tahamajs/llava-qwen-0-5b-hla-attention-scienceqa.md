# tahamajs/llava-qwen-0.5b-hla-attention-scienceqa

## Resumen

`llava-qwen-0.5b-hla-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el usuario tahamajs dentro del proyecto NeuralOps (Attention Surgery Zoo). El modelo combina el vision tower SigLIP congelado, un proyector MLP de dos capas y un decoder Qwen2 de 24 capas y 0,5B de parametros, al que se han sustituido quirurgicamente las capas de self-attention en 18 de las 24 capas por modulos de Hadamard Linear Attention (HLA), un operador de atencion lineal con estado asociativo por cabeza. Se conservan seis capas con atencion cuadratica clasica como anclas (indices 3, 7, 11, 15, 19 y 23).

El objetivo del experimento es evaluar la sustitucion de atencion cuadratica por atencion lineal en un VLM pequeno mediante destilacion de conocimiento offline, midiendo el impacto en razonamiento visual STEM sobre el subconjunto con imagenes de ScienceQA. El resultado declarado es de 30,63 % de accuracy y perplejidad 5,25, frente al 63,75 % del profesor original, lo que supone una degradacion de 13,12 puntos respecto al baseline pre-destilacion (43,75 %). El interes practico del repositorio es metodologico: documenta el proceso de cirugia de atencion, el manifiesto de capas modificadas y el ahorro de peso en disco (147,50 MB de delta frente a 1,66 GB del base en FP16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM hibrido: SigLIP vision tower (27 capas, congelado) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion lineal HLA en 18 capas y atencion cuadratica en 6 capas ancla |
| Parametros totales | No disponible de forma explicita; el modelo base es de 0,5B y el artefacto delta serializado ocupa 147,50 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el artefacto publicado esta en FP16 safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (enlace a la licencia del repositorio NeuralOps en GitHub) |
| Formato de pesos | safetensors (`attention_weights.safetensors`, delta quirurgico) + `config.json`, `surgical_manifest.json`, `training_metrics.json` |

## Arquitectura y entrenamiento

El modelo parte de `llava-interleave-qwen-0.5b-hf` y aplica una cirugia de atencion sobre 18 de las 24 capas del decoder, siguiendo el esquema `hybrid_3_1`: se reemplaza la self-attention cuadratica por `HLAAttention` (Hadamard Linear Attention), un modulo bidireccional/causal que mantiene una matriz de estado asociativo por cabeza S ∈ R^{B×H×d×d} y un vector normalizador Z ∈ R^{B×H×d×1}. La recurrencia causal actualiza S_t = γ · S_{t-1} + φ(k_t)ᵀ φ(v_t) y Z_t = γ · Z_{t-1} + φ(k_t)ᵀ, con decaimiento aprendible por cabeza γ y feature map φ(x) = ELU(x) + 1; la salida se calcula como (φ(q_t) · S_t) / (φ(q_t) · Z_t + ε). Las capas 3, 7, 11, 15, 19 y 23 conservan atencion cuadratica como anclas.

El vision tower SigLIP, el proyector multimodal, los MLP del decoder y los embeddings permanecen congelados; solo se entrenan las capas de self-attention modificadas y los layernorms del decoder. El ajuste se realizo mediante destilacion de conocimiento offline con la arquitectura de cache de representaciones de NeuralOps, sobre el dataset `derek-thomas/ScienceQA`. El entrenamiento se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB) durante 120,9 s, con 60 pasos de optimizacion (19 en stage 1 y 41 en stage 2) y un pico de VRAM de 21.379 MB. El artefacto delta serializado pesa 147,50 MB (154.667.116 bytes) frente a los 1,66 GB del base en FP16, lo que supone un ahorro del 91,3 % (11,53x mas pequeno). El repositorio completo ocupa 162,69 MB.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`), con plantilla conversacional (`chat_template.json`).
- Razonamiento visual sobre preguntas STEM con imagen, evaluado especificamente en ScienceQA.
- Respuesta a preguntas de opcion multiple en contextos visuales de ciencias (el dataset objetivo es ScienceQA).
- Formato conversacional multi-turno segun la plantilla del tokenizer.
- Capacidad multilingue limitada al ingles (`en`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documentan capacidades de audio ni de video.

## Casos de uso

- Investigacion sobre eficiencia de atencion en VLM: el checkpoint sirve como punto de comparacion reproducible para medir el coste de sustituir atencion cuadratica por atencion lineal en un modelo de 0,5B con vision tower congelado. El manifiesto `surgical_manifest.json` documenta exactamente que capas se modificaron, lo que facilita replicar el experimento.
- Validacion de pipelines de cirugia de atencion en NeuralOps: el repositorio permite cargar el modelo con `neuralops.hub.load_surgeried_model` y verificar el flujo completo de carga, inferencia y evaluacion sobre ScienceQA.
- Prototipado de asistentes educativos STEM de bajo coste: al ser un modelo de 0,5B con vision, puede desplegarse en entornos con recursos limitados para responder preguntas de ciencias con imagen, siempre que se acepte la precision reducida declarada (30,63 %).
- Estudio de destilacion offline con cache de representaciones: el checkpoint documenta el uso de la arquitectura de cache de NeuralOps (§21.1) con 0 MB de VRAM del profesor, lo que resulta util como referencia para experimentos de destilacion sin cargar el modelo docente en GPU.
- Benchmark interno de degradacion por sustitucion de atencion: la tabla del autor (63,75 % teacher, 43,75 % pre-KD, 30,63 % post-KD) ofrece una linea base para comparar otras variantes del zoo de atencion (por ejemplo, otros operadores de la familia gated) sobre el mismo dataset.
- Analisis de compresion de artefactos: el delta de 147,50 MB frente a 1,66 GB del base permite estudiar estrategias de serializacion diferencial de pesos quirurgicos para distribucion de checkpoints en repositorios pequenos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre ScienceQA, subconjunto STEM con imagenes, split de validacion:

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 43,75 | 30,63 | -13,12 |
| Perplexity (PPL) | 2,45 | 2.622,72 | 5,25 | -2.617,47 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es de 0,5B; el delta publicado ocupa 147,50 MB en FP16, pero la inferencia requiere cargar tambien el modelo base (`llava-hf/llava-interleave-qwen-0.5b-hf`, 1,66 GB en FP16) y el vision tower SigLIP.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 21.379 MB de VRAM. Para inferencia, al tratarse de un modelo de 0,5B, cabe previsiblemente en GPUs consumer de gama media, aunque no se han publicado mediciones especificas.
- Cabe en GPU consumer: si, previsiblemente; el propio entrenamiento cupo en una RTX 3090. No hay datos de consumo en GPUs de menor VRAM.
- Opciones de despliegue: carga mediante la libreria `neuralops` (`neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El unico dato de tiempo es el entrenamiento (120,9 s para 60 pasos en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-hla-attention-scienceqa` | 0,5B (base) | No disponible | 30,63 % accuracy (validacion, subconjunto con imagen) | MIT | Hugging Face, 39 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (modelo base) | 0,5B | No disponible | No disponible en la informacion proporcionada | No disponible | Hugging Face |
| Teacher baseline del autor | No disponible | No disponible | 63,75 % accuracy | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion significativa de rendimiento: el accuracy final (30,63 %) es 13,12 puntos inferior al estado pre-destilacion (43,75 %) y 33,12 puntos inferior al teacher (63,75 %). El modelo no es adecuado para uso en produccion sin una evaluacion adicional.
- Perplejidad elevada en el estado pre-KD (2.622,72), lo que indica que la sustitucion de atencion sin destilacion produce salidas muy degradadas; el ajuste posterior la reduce a 5,25, pero sigue por encima del teacher (2,45).
- Resultados no verificados: las metricas del `model-index` tienen `verified: false` y proceden unicamente del autor.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al tratarse de un VLM de 0,5B con accuracy bajo en ScienceQA, el riesgo de respuestas incorrectas en preguntas visuales es alto.
- Limitacion de idioma: solo ingles (`en`); no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto: no disponible; no se puede asumir una ventana concreta.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero la licencia enlazada apunta al repositorio NeuralOps en GitHub (`github.com/tahamajs/NeuralOps/blob/main/LICENSE`), no a un fichero LICENSE dentro del repo del modelo; conviene verificar los terminos exactos antes de uso comercial.
- Dependencia de la libreria `neuralops`: el modelo se carga con una API especifica (`load_surgeried_model`) y no se documenta compatibilidad con ecosistemas estandar como `transformers`, vLLM o llama.cpp.
- Artefacto delta: el repositorio contiene pesos quirurgicos diferenciales (147,50 MB), no un checkpoint completo; la inferencia requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`.
- Repositorio con muy poca traccion (39 descargas, 0 likes) y fecha de creacion futura respecto a la fecha actual de consulta; tratar con cautela la madurez del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-hla-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de HLA attention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/hla_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
