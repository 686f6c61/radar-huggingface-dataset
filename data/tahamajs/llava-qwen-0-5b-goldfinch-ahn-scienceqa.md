# tahamajs/llava-qwen-0.5b-goldfinch-ahn-scienceqa

## Resumen

`llava-qwen-0.5b-goldfinch-ahn-scienceqa` es un checkpoint multimodal vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante tecnicas de "attention surgery" y destilacion de conocimiento implementadas en el framework NeuralOps. El modelo sustituye 18 de las 24 capas del decoder Qwen2 por bloques hibridos `GoldFinchAHNBlock` (ventana deslizante de atencion combinada con memoria recurrente con compuertas), manteniendo 6 capas de atencion cuadratica completa como anclas, y congela la torre de vision SigLIP y el proyector MLP de dos capas.

El resultado es un artefacto de pesos de 219,73 MB (frente a 1,66 GB del modelo base en FP16, una reduccion del 87,1 %) que conserva la interfaz LLaVA image-text-to-text y se evalua sobre el subconjunto STEM con imagenes de ScienceQA (split de validacion). El autor reporta una precision del 39,38 % y una perplejidad de 3,30 tras la destilacion, identicas a las obtenidas en modo zero-shot antes del proceso de knowledge distillation, lo que indica que la cirugia no degrada la linea base del checkpoint destilado pero tampoco la mejora.

Su relevancia practica radica en que demuestra un flujo de compresion estructural sobre un VLM de 0,5B ejecutable en una unica RTX 3090 (24 GB), con pico de VRAM de 19.336 MB durante el entrenamiento en 231 pasos y 120,1 segundos. Es un modelo de investigacion, con solo 31 descargas y sin validacion externa de los resultados declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (torre SigLIP congelada + proyector MLP de 2 capas + decoder Qwen2 de 24 capas con bloques hibridos GoldFinchAHNBlock: atencion de ventana deslizante + memoria recurrente con compuertas) |
| Parametros totales | no disponible (el modelo base Qwen2 de 0,5B; el artefacto serializado ocupa 219,73 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP16 safetensors) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`), mas `config.json`, `surgical_manifest.json`, `training_metrics.json` y tokenizer BPE |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`: torre de vision SigLIP congelada de 27 capas, proyector MLP de dos capas y decoder Qwen2 de 24 capas con dimension oculta 1.024, 16 cabezas de atencion y `head_dim` de 64. La cirugia reemplaza el `self_attn` de 18 de las 24 capas (`hybrid_3_1`) por `GoldFinchAHNBlock`, un bloque hibrido de familia SSM que combina atencion de ventana deslizante (con `window_size` configurable, radio efectivo `window_size // 2`) y memoria recurrente con compuertas por cabeza (`gate_init_bias` controla el balance atencion/memoria). Se conservan como anclas cuadraticas las capas 3, 7, 11, 15, 19 y 23, junto con los MLP del decoder, los embeddings y los layernorms del decoder, que se entrenan.

El entrenamiento consistio en destilacion offline mediante la arquitectura de cache de representaciones de NeuralOps, ejecutada en una NVIDIA GeForce RTX 3090 con 0 MB de VRAM de profesor en GPU. Se realizaron 231 pasos de optimizacion (70 en la etapa 1 y 161 en la etapa 2) durante 120,1 segundos, con un pico de 19.336 MB de VRAM. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset de destilacion ni el uso de RLHF o DPO; el unico dataset citado es `derek-thomas/ScienceQA` para evaluacion.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a respuesta a preguntas visuales de tipo STEM.
- Razonamiento multimodal de un solo turno sobre ScienceQA; no hay evidencia de soporte multi-turno conversacional mas alla de la plantilla de chat incluida (`chat_template.json`).
- Capacidad de seguir el formato de respuesta de ScienceQA (seleccion de opcion y explicacion), segun la evaluacion declarada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- Capacidades multilingues limitadas al ingles.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta soporte de audio ni de video.

## Casos de uso

- Evaluacion comparativa de tecnicas de compresion estructural en VLMs: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atencion cuadratica por bloques hibridos SSM en un modelo de 0,5B, con artefacto de 219,73 MB y telemetria de entrenamiento publicada.
- Investigacion en destilacion offline con cache de representaciones: el flujo descrito (profesor sin VRAM en GPU, 231 pasos, 120 segundos en RTX 3090) es replicable para experimentar con otros modelos base LLaVA sin infraestructura de entrenamiento dedicada.
- Prototipado de asistentes de preguntas visuales sobre material educativo STEM en ingles: el modelo responde a preguntas de ScienceQA con imagenes, adecuado para demos de bajo coste en una unica GPU consumer.
- Despliegue en entornos con restricciones de almacenamiento: al ocupar 219,73 MB en FP16 frente a 1,66 GB del base, es viable en contenedores pequenos o dispositivos edge con GPU de 8-12 GB, siempre que se acepte la precision reducida (39,38 %).
- Estudio de arquitecturas hibridas atencion-memoria: los bloques `GoldFinchAHNBlock` con `window_size` y `gate_init_bias` configurables permiten analizar el equilibrio entre atencion local y memoria recurrente por cabeza.
- Base para fine-tuning posterior en dominios STEM especificos en ingles: al conservar la interfaz LLaVA y el tokenizer Qwen2, puede adaptarse con LoRA sobre tareas de VQA acotadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente, `verified: false`) sobre el subconjunto STEM con imagenes de ScienceQA, split de validacion:

| Metrica | Baseline profesor | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 39,38 | 39,38 | +0,00 |
| Perplejidad (PPL) | 2,45 | 3,30 | 3,30 | +0,00 |

La cirugia y la destilacion no producen mejora medible respecto al checkpoint zero-shot: la precision cae 24,37 puntos porcentuales frente al profesor (63,75 % a 39,38 %) y la perplejidad empeora de 2,45 a 3,30. El autor no publica comparativas con otros modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto de pesos ocupa 219,73 MB en FP16, por lo que la inferencia cabe holgadamente en GPUs consumer de 8 GB o menos, sumando el coste de activaciones de un decoder de 1.024 dimensiones y la torre SigLIP.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el entrenamiento se realizo en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 19.336 MB.
- Cabe en GPU consumer: si, en RTX 3060/4060 (8-12 GB) y superiores.
- Opciones de despliegue: el modelo se carga mediante la libreria `neuralops` (`neuralops.hub.load_surgeried_model`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que los bloques `GoldFinchAHNBlock` son una implementacion propia no estandar.
- Latencia y throughput: no disponibles; el unico dato temporal es el entrenamiento (120,1 s para 231 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-goldfinch-ahn-scienceqa` | base 0,5B (artefacto 219,73 MB) | no disponible | 39,38 % precision, PPL 3,30 (autor, no verificado) | MIT | Hugging Face, 31 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | no disponible | 63,75 % precision, PPL 2,45 (declarado por el autor) | no disponible en la informacion | Hugging Face |
| Otras alternativas VLM de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos es frente al propio modelo base, que supera al checkpoint destilado en 24,37 puntos de precision con un artefacto 7,74 veces mayor (1,66 GB frente a 219,73 MB).

## Limitaciones y advertencias

- Precision baja: 39,38 % en ScienceQA, muy por debajo del 63,75 % del modelo base; no es adecuado para tareas STEM donde se exija fiabilidad.
- Resultados no verificados: el `model-index` marca las metricas como `verified: false` y no hay evaluacion independiente.
- La destilacion no aporto mejora (delta +0,00 en precision y perplejidad); el checkpoint equivale funcionalmente al estado zero-shot tras la cirugia.
- Solo ingles: no hay soporte multilingue documentado.
- Dependencia de una libreria no estandar (`neuralops`): los bloques `GoldFinchAHNBlock` no son compatibles con los runners habituales (vLLM, llama.cpp, TGI), lo que complica el despliegue en produccion.
- Riesgo de alucinacion no cuantificado; en VQA de opcion multiple el riesgo se manifiesta como seleccion incorrecta de opcion.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con entradas largas ni con imagenes de alta resolucion.
- Restricciones de licencia: MIT permite uso comercial, pero la licencia se enlaza a un repositorio externo (`github.com/tahamajs/NeuralOps/blob/main/LICENSE`) y no se detalla la licencia del modelo base.
- Adopcion minima (31 descargas, 0 likes) y fecha de creacion futura en los metadatos (2026-11-11), lo que sugiere un artefacto experimental sin validacion de la comunidad.
- El manifiesto quirurgico y los pesos delta requieren el codigo de NeuralOps para reconstruir el modelo completo; no es un checkpoint autonomo estandar.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-goldfinch-ahn-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del bloque: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/goldfinch_ahn.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
