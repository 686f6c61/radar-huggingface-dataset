# tahamajs/llava-qwen-0.5b-bam-umoe-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-bam-umoe-scienceqa` es un modelo de vision-lenguaje (VLM) derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, en el que se ha sustituido el mecanismo de atencion de 18 de las 24 capas del decodificador Qwen2 por el operador disperso `bam_umoe` (BAMUMoEBlock, "Unified Mixture of Experts Attention Block, Activation-Aware"). El modelo combina un codificador visual SigLIP congelado, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension oculta D=1024 y 16 cabezas de atencion.

Lo desarrolla Taha Majlesi dentro del proyecto NeuralOps, una "attention surgery zoo" orientada a estudiar la viabilidad de mecanismos de atencion subcuadraticos en tareas de razonamiento visual. El modelo se ha destilado sobre el subconjunto con imagen del dataset ScienceQA (`derek-thomas/ScienceQA`), con un resultado declarado de 31,25 % de accuracy visual y una perplejidad de 3,02, frente al 63,75 % y 2,45 del modelo profesor original.

Su interes no es tanto el rendimiento final como la metodologia: demuestra como se puede trasplantar un operador de atencion experimental sobre un VLM ya entrenado mediante un checkpoint parcial (`attention_weights.safetensors`, 378,19 MB) que se carga sobre el modelo base congelado, lo que permite evaluar el impacto de la cirugia de atencion de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: SigLIP vision encoder + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, d_h=64) con 18/24 capas de atencion sustituidas por `bam_umoe` |
| Parametros totales | no disponible (modelo base de 0,5B; el repo empaqueta solo los pesos de atencion de 378,19 MB) |
| Parametros activos | no disponible (el operador `bam_umoe` es de tipo MoE activado por activaciones, pero no se publica el numero de expertos ni de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos empaquetados estan en FP16) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, `attention_weights.safetensors`; requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`) |

## Arquitectura y entrenamiento

El modelo parte de `LlavaForConditionalGeneration` de la familia LLaVA-Interleave: los tokens de parche extraidos por el codificador visual SigLIP se intercalan con los tokens de texto dentro de `language_model.model.layers`. La intervencion mantiene completamente congelados el `vision_tower` y el `multi_modal_projector`, de modo que el experimento mide unicamente la capacidad del mecanismo disperso `bam_umoe` para enrutar informacion visual hacia el texto en un esquema hibrido conocido como `hybrid_3_1`: 18 capas trasplantadas y 6 capas de atencion cuadratica original que actuan como anclas (indices 3, 7, 11, 15, 19 y 23).

El entrenamiento es una destilacion de conocimiento sobre preguntas con imagen de ScienceQA en dos etapas: 92 pasos en la etapa 1 y 146 en la etapa 2, para un total de 238 pasos de optimizacion ejecutados en una NVIDIA RTX 3090 de 24 GB, con un pico de VRAM de 17.280 MB y una duracion de 120,3 segundos. La perplejidad condicionada por imagen baja de 5,62 (cero-shot) a 3,02 tras la destilacion, mientras que la accuracy visual se mantiene en 31,25 % tanto antes como despues de la destilacion. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de tipo ScienceQA (razonamiento multimodal sobre diagramas e ilustraciones cientificas).
- Conversacion multimodal multi-turno segun la etiqueta `conversational` del repositorio.
- Razonamiento de sentido comun y cientifico basico sobre imagenes, limitado por el tamano de 0,5B del decodificador.
- Capacidad multilingue: solo ingles.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explicito ni entrada de audio.

## Casos de uso

- Investigacion en cirugia de atencion: el checkpoint permite comparar el rendimiento de `bam_umoe` frente a la atencion cuadratica original sobre un VLM ya entrenado, cargando solo los pesos de atencion y midiendo el efecto aislado del operador.
- Docencia y prototipado de VLM: con 0,5B de parametros y un checkpoint de 378 MB, sirve para ilustrar el flujo completo de LLaVA-Interleave (SigLIP + proyector + Qwen2) en un entorno de laboratorio con una sola GPU.
- Evaluacion de mecanismos dispersos en tareas de razonamiento visual: ScienceQA con imagenes permite medir accuracy y perplejidad de respuesta condicionada por imagen, dos metricas ya reportadas por el autor que pueden reproducirse para validar nuevas variantes.
- Base para experimentos de destilacion: el esquema profesor (63,75 %) frente a estudiante (31,25 %) ofrece una linea base documentada para probar tecnicas de destilacion adicionales sobre el mismo dataset y la misma geometria de 24 capas.
- Pruebas de integracion con la libreria NeuralOps: el modelo se carga con `load_surgeried_model` en una linea, lo que facilita pipelines de evaluacion automatizada de checkpoints quirurgicos.
- Generacion de respuestas visuales en entornos con restricciones de memoria: al requerir el base de 0,5B en FP16, puede ejecutarse en GPUs de gama media o consumer con 8-12 GB de VRAM, aunque su precision es limitada para produccion real.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el subconjunto con imagen de `derek-thomas/ScienceQA`, split de validacion:

| Metrica | Profesor (`llava-interleave-qwen-0.5b`) | Cero-shot (`bam_umoe`) | Post-destilacion (`bam_umoe`) | Delta |
|---|---:|---:|---:|---:|
| ScienceQA Visual Accuracy (%) | 63,75 | 31,25 | 31,25 | +0,00 |
| Perplejidad de respuesta condicionada por imagen | 2,45 | 5,62 | 3,02 | -2,60 |

Telemetria de entrenamiento: 238 pasos de optimizacion (92 en etapa 1, 146 en etapa 2), 120,3 s de duracion total y 17.280 MB de VRAM pico en una NVIDIA RTX 3090 de 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento consumio 17.280 MB pico en una RTX 3090 de 24 GB con el modelo base de 0,5B en FP16.
- GPU recomendadas: el entrenamiento se realizo en una RTX 3090 de 24 GB; para inferencia en FP16 deberia ser suficiente una GPU consumer con 8-12 GB, aunque no se publican mediciones.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 8 GB o superiores, segun el tamano del modelo base de 0,5B y el checkpoint de atencion de 378,19 MB.
- Opciones de despliegue: carga via `transformers` (`LlavaForConditionalGeneration`) combinada con `neuralops.hub.load_surgeried_model` o con la funcion `apply_qwen_attention_surgery` del repositorio NeuralOps. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-bam-umoe-scienceqa` | 0,5B (base) | no disponible | 31,25 % accuracy visual, PPL 3,02 | MIT | Hugging Face, libreria NeuralOps |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | no disponible | 63,75 % accuracy visual, PPL 2,45 | no disponible en esta ficha | Hugging Face, transformers |
| Otros VLM de ~0,5B (p. ej. familia SmolVLM) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base del que deriva: el trasplante de atencion reduce la accuracy visual a la mitad (31,25 % frente a 63,75 %) y empeora la perplejidad (3,02 frente a 2,45), lo que sugiere que la cirugia de atencion dispersa no compensa en este tamano y con este presupuesto de destilacion.

## Limitaciones y advertencias

- La accuracy visual de 31,25 % es muy inferior a la del modelo profesor (63,75 %); el modelo no es adecuado para tareas de produccion que requieran precision en razonamiento visual.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- El modelo solo soporta ingles.
- Requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar la cirugia de atencion antes de cargar `attention_weights.safetensors` con `strict=False`; no es un checkpoint autonomo de transformers.
- Depende de la libreria NeuralOps y de scripts externos (`scripts.benchmarks.qwen_zoo_train_mix`) para el flujo de carga manual.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones fuera de ScienceQA.
- La licencia MIT se aplica al repositorio NeuralOps; conviene revisar la licencia del modelo base LLaVA-Interleave-Qwen-0.5B antes de uso comercial.
- El numero de descargas (79) y de likes (0) indica un modelo experimental con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-bam-umoe-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `bam_umoe`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/bam_umoe.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com (URL truncada en la model card)
