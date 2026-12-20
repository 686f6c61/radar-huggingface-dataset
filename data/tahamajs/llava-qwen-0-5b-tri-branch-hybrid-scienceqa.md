# tahamajs/llava-qwen-0.5b-tri-branch-hybrid-scienceqa

## Resumen

`llava-qwen-0.5b-tri-branch-hybrid-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una intervencion de "attention surgery" del proyecto NeuralOps. El autor, tahamajs, sustituye la atencion cuadratica estandar en 18 de las 24 capas del decodificador Qwen2 por un operador hibrido denominado `TriBranchHybridAttention` (clave de registro `tri_branch_hybrid`, familia `hybrid`), manteniendo seis capas ancla cuadraticas en los indices `[3, 7, 11, 15, 19, 23]`. El resultado es un artefacto de pesos de atencion de solo 97,40 MB frente a los 1,66 GB del modelo base en FP16, es decir, una reduccion del 94,3 %.

El modelo se ha afinado y destilado sobre el subconjunto con imagen del dataset ScienceQA (`derek-thomas/ScienceQA`, split de validacion) para responder preguntas visuales de tipo STEM. La evaluacion declarada por el autor reporta un 44,38 % de accuracy y una perplejidad de 3,19 tras la destilacion, frente al 30,63 % y 4,16 en el estado previo a la destilacion, si bien el propio profesor original alcanza un 63,75 % de accuracy. El checkpoint esta pensado como pieza de investigacion sobre eficiencia de atencion en VLMs pequenos (0,5B parametros en el decodificador de lenguaje), no como sustituto de un VLM de produccion de mayor escala.

Es relevante ahora porque documenta de forma reproducible una tecnica de compresion quirurgica de atencion con telemetria completa de entrenamiento (RTX 3090, 209 pasos, 120,2 s, 16.953 MB de VRAM pico) y un manifiesto de topologia verificable, lo que facilita reproducir o auditar el procedimiento en otros modelos de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion hibrida en 18/24 capas |
| Parametros totales | No disponible de forma explicita; el decodificador Qwen2 base es de 0,5B y el artefacto guardado contiene 534 tensores de atencion en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el artefacto publicado esta en FP16 (`weights_format=attention_only_fp16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 97,40 MB, 102.134.984 bytes), mas `surgical_manifest.json`, `config.json`, `training_metrics.json` y ficheros de tokenizer |
| Libreria de carga | `neuralops` (API `neuralops.hub.load_surgeried_model`) |
| Pipeline | `image-text-to-text` |
| Tamano del repositorio | 0,1 GB (112,60 MB totales) |

## Arquitectura y entrenamiento

La arquitectura parte de `llava-hf/llava-interleave-qwen-0.5b-hf`: una torre de vision SigLIP congelada de 27 capas, un proyector multimodal de dos capas MLP y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas de atencion y `head_dim` de 64. La intervencion quirurgica reemplaza las capas de autoatencion en 18 de las 24 capas mediante el operador `TriBranchHybridAttention` (implementado en `neuralops/layers/hybrid/tri_branch_hybrid_attention.py`), bajo un esquema `hybrid_3_1`. Se conservan seis capas ancla con atencion cuadratica completa en los indices `[3, 7, 11, 15, 19, 23]`. Permanecen congelados y excluidos del artefacto la torre de vision (`vision_tower.*`), el proyector (`multi_modal_projector.*`), los MLP del decodificador y los embeddings; solo se guardan las atenciones modificadas y los layernorms entrenados del decodificador.

El entrenamiento combina cirugia de atencion con destilacion de conocimiento en dos etapas: 86 pasos en la etapa 1 y 123 pasos en la etapa 2, 209 pasos en total, ejecutados en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 16.953 MB de VRAM y una duracion total de 120,2 s. El dataset de evaluacion y ajuste es `derek-thomas/ScienceQA`, en concreto el subconjunto con imagen del split de validacion. El manifiesto `surgical_manifest.json` (esquema `neuralops.surgery/v2`) registra 534 tensores guardados y la topologia de prefijos modificados, lo que permite auditar exactamente que componentes se sustituyeron.

## Capacidades

- Generacion de texto condicionada por imagen (`image-text-to-text`) con plantilla de chat (`chat_template.json`).
- Respuesta a preguntas visuales de tipo STEM, orientada al formato de ScienceQA (pregunta con imagen y seleccion de opcion).
- Razonamiento multimodal de un solo turno o conversacional basico en ingles.
- Integracion mediante la libreria `neuralops`, con carga del checkpoint quirurgico y del procesador de imagen (`preprocessor_config.json`, `processor_config.json`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta soporte de audio ni de video.
- Capacidad multilingue limitada al ingles segun la etiqueta `language: en`.

## Casos de uso

- **Investigacion sobre eficiencia de atencion en VLMs**: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atencion cuadratica por un operador hibrido en 18 de 24 capas, comparando directamente contra el profesor `llava-hf/llava-interleave-qwen-0.5b-hf` con las mismas entradas.
- **Prototipado de asistentes educativos de ciencias en ingles**: con 44,38 % de accuracy en ScienceQA con imagen, es adecuado para demos de bajo coste en las que se evalua la viabilidad de un VLM de 0,5B antes de escalar a un modelo mayor.
- **Auditoria de artefactos quirurgicos**: el par `attention_weights.safetensors` + `surgical_manifest.json` permite verificar en pipelines de CI que un checkpoint contiene exactamente los 534 tensores declarados y que las capas ancla `[3, 7, 11, 15, 19, 23]` no se han modificado.
- **Despliegue en entornos con VRAM muy limitada**: al pesar 97,40 MB el delta de atencion y requerir solo 16.953 MB de VRAM pico durante el entrenamiento en una RTX 3090, el modelo es viable en GPUs de gama media para inferencia de demostracion.
- **Generacion de conjuntos de datos sinteticos de preguntas visuales**: el modelo puede usarse para preanotar respuestas candidatas sobre imagenes STEM y filtrar despues con un modelo profesor de mayor precision.
- **Linea base de ablacion en estudios de destilacion**: los datos pre-KD (30,63 % de accuracy, PPL 4,16) y post-KD (44,38 %, PPL 3,19) permiten usar el checkpoint como punto de comparacion en experimentos de destilacion de conocimiento sobre modelos multimodales pequenos.
- **Evaluacion de robustez de tokenizers y preprocesado de imagen**: el repositorio incluye `tokenizer.json`, `vocab.json`, `merges.txt` y `preprocessor_config.json`, utiles para probar pipelines de preprocesado en modelos LLaVA interleaved.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy ScienceQA (subconjunto con imagen, validacion), % | 63,75 | 30,63 | 44,38 | +13,75 |
| Perplejidad ScienceQA (subconjunto con imagen, validacion) | 2,45 | 4,16 | 3,19 | -0,97 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita. El pico registrado durante el entrenamiento y la destilacion en una RTX 3090 fue de 16.953 MB; el artefacto de pesos de atencion ocupa 97,40 MB en FP16 y el paquete completo 112,60 MB, pero la carga requiere ademas la torre de vision SigLIP, el proyector y el resto del decodificador del modelo base (`llava-hf/llava-interleave-qwen-0.5b-hf`, 1,66 GB en FP16).
- **GPU recomendadas**: NVIDIA GeForce RTX 3090 (24 GB) es la GPU usada por el autor. Por el tamano del modelo base (0,5B en el decodificador), deberia caber en GPUs consumer de 8-16 GB, aunque no hay mediciones publicadas que lo confirmen.
- **Cabe en GPU consumer**: si, previsiblemente en RTX 3090 y GPUs de gama similar; no hay datos verificados para GPUs de 8 GB.
- **Opciones de despliegue**: la via documentada es `neuralops.hub.load_surgeried_model("tahamajs/llava-qwen-0.5b-tri-branch-hybrid-scienceqa")`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato `attention_only_fp16` con manifiesto quirurgico sugiere que la carga directa con transformers no es trivial.
- **Latencia y throughput**: no disponibles. Solo se conoce el tiempo de entrenamiento (120,2 s para 209 pasos).

## Comparativa con modelos similares

| Modelo | Parametros (decodificador) | Contexto | Rendimiento ScienceQA con imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-tri-branch-hybrid-scienceqa` | 0,5B (hibrido, 18/24 capas) | No disponible | 44,38 % accuracy, PPL 3,19 (declarado, no verificado) | MIT | Hugging Face, 66 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B (atencion cuadratica completa) | No disponible | 63,75 % accuracy, PPL 2,45 (segun la model card del derivado) | No disponible en la informacion proporcionada | Hugging Face |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye datos de otras alternativas de la misma categoria.

## Limitaciones y advertencias

- **Degradacion respecto al profesor**: el modelo final pierde 19,37 puntos porcentuales de accuracy frente al profesor (44,38 % frente a 63,75 %) y empeora la perplejidad (3,19 frente a 2,45). No es una sustitucion equivalente del modelo base.
- **Resultados no verificados**: las metricas del `model-index` tienen `verified: false`; proceden unicamente del autor.
- **Idioma**: solo ingles (`language: en`); no hay evaluacion en castellano ni en otros idiomas.
- **Dominio**: el ajuste se ha hecho sobre ScienceQA con imagen; no hay evidencia de generalizacion a otras tareas visuales o de texto.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; en un VLM de 0,5B con accuracy del 44 % en su propio dominio, el riesgo de respuestas incorrectas es alto.
- **Formato de pesos no estandar**: el repositorio contiene solo los pesos de atencion modificados (`attention_only_fp16`, 534 tensores) y un manifiesto quirurgico; requiere la libreria `neuralops` y el modelo base para funcionar. No hay ficheros GGUF ni safetensors completos.
- **Licencia**: MIT segun la model card, con enlace a `https://github.com/tahamajs/NeuralOps/blob/main/LICENSE`; el uso comercial esta permitido por la licencia, pero la ausencia de evaluaciones de robustez y de sesgo desaconseja su uso en produccion sin validacion adicional.
- **Contexto**: la longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con ventanas largas.
- **Sesgos**: no se han publicado analisis de sesgo en la informacion disponible.
- **Soporte de herramientas**: no hay soporte documentado de tool calling ni de razonamiento multi-paso, lo que limita su uso en flujos de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-tri-branch-hybrid-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/tri_branch_hybrid_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
