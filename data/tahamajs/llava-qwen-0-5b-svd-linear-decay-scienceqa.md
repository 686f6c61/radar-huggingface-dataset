# tahamajs/llava-qwen-0.5b-svd-linear-decay-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-svd-linear-decay-scienceqa` es un checkpoint experimental de tipo vision-language model (VLM) publicado por el usuario tahamajs dentro del proyecto NeuralOps. Se construye sobre `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de visión SigLIP congelada, proyector MLP de dos capas y decoder Qwen2 de 24 capas con dimensión oculta 1024 y 16 cabezas de atención) y aplica una cirugía de atención denominada `svd_linear_decay`: sustituye la atención cuadrática por una atención lineal con recurrencia de decaimiento exponencial y factorización de rango bajo mediante SVD en 18 de las 24 capas del decoder.

El objetivo declarado es explorar la compresión y aceleración de VLMs pequeños mediante atención lineal O(N) con decaimiento temporal, manteniendo seis capas de atención cuadrática como anclas (índices 3, 7, 11, 15, 19 y 23) y aplicando destilación de conocimiento desde el modelo profesor. El artefacto resultante pesa 80,71 MB (frente a 1,66 GB del base en FP16), lo que supone una reducción del 95,3 % en el peso serializado.

Su relevancia es principalmente metodológica: sirve como referencia reproducible de cirugía de atención sobre un VLM de 0,5B y como banco de pruebas para experimentos de destilación y atención lineal en tareas STEM multimodal (ScienceQA). No es un modelo listo para producción: la precisión final en ScienceQA (31,25 %) es muy inferior a la del profesor (63,75 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM híbrido: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atención lineal SVD con decaimiento en 18 capas y atención cuadrática en 6 capas ancla |
| Parametros totales | No disponible de forma explícita; el modelo base es de 0,5B y el artefacto guardado contiene 426 tensores con 80,71 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos guardados en FP16 safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, `attention_weights.safetensors`, solo delta de atención) + JSON de manifiesto y configuración |

## Arquitectura y entrenamiento

La arquitectura parte de `llava-hf/llava-interleave-qwen-0.5b-hf`: un VLM compuesto por una torre de visión SigLIP congelada de 27 capas, un proyector multimodal MLP de dos capas y un decoder de lenguaje Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y head_dim 64. Sobre esta base se aplica una cirugía de atención en 18 de las 24 capas (`hybrid_3_1`), sustituyendo la atención cuadrática estándar por el operador `DecayDecayLinearAttention` (`svd_linear_decay`), que combina factorización SVD de rango bajo con un kernel de decaimiento temporal exponencial. El operador implementa una recurrencia lineal O(N) del tipo S_t = λ·S_{t-1} + K_tᵀ·V_t, O_t = Q_t·S_t, con prefix-scans acumulativos por chunks que evitan materializar matrices densas N×N. Se conservan seis capas de atención cuadrática como anclas en los índices 3, 7, 11, 15, 19 y 23. La torre de visión, el proyector, los MLPs del decoder y los embeddings permanecen congelados y no se guardan en el artefacto.

El entrenamiento se realizó con destilación de conocimiento en dos etapas (35 pasos en la etapa 1 y 71 en la etapa 2, total 106 pasos) sobre el dataset `derek-thomas/ScienceQA`, en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 12.502 MB y una duración total de 121,0 s. También se entrenaron las layernorms del decoder. El resultado de la destilación reduce la perplejidad de 12,43 (zero-shot tras la cirugía) a 3,17, pero la precisión cae de 39,38 % a 31,25 %, todavía muy lejos del 63,75 % del profesor.

## Capacidades

- Generación de texto e imagen-texto a texto (pipeline `image-text-to-text`), orientada a preguntas visuales sobre contenido STEM.
- Razonamiento multimodal básico sobre imágenes y preguntas de ciencias (ScienceQA).
- Soporte conversacional con plantilla de chat (`chat_template.json` incluido).
- Capacidad multilingüe limitada al inglés.
- Atención lineal O(N) en 18 capas, lo que en teoría reduce el coste computacional en secuencias largas frente a la atención cuadrática.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, audio ni visión de vídeo.

## Casos de uso

- Investigación en eficiencia de atención: el checkpoint permite reproducir y comparar el efecto de sustituir atención cuadrática por atención lineal con decaimiento en un VLM de 0,5B, midiendo el impacto en precisión y perplejidad sobre ScienceQA.
- Banco de pruebas para destilación de conocimiento: sirve para estudiar cuánta capacidad recupera un modelo cirugizado mediante KD (de 39,38 % a 31,25 % de precisión y de 12,43 a 3,17 de perplejidad en este caso).
- Prototipado de VLMs ligeros en entornos con VRAM limitada: el artefacto de 80,71 MB en FP16 cabe en cualquier GPU consumer y permite experimentar con atención lineal sin infraestructura pesada.
- Evaluación de operadores de atención en la librería NeuralOps: el repositorio incluye manifiesto quirúrgico (`surgical_manifest.json`) y métricas de entrenamiento (`training_metrics.json`) que facilitan la auditoría de la cirugía.
- Experimentos académicos de preguntas visuales STEM: como referencia de línea base degradada frente al profesor para estudiar curvas de recuperación con más pasos de KD o datasets adicionales.
- Análisis de compromiso precisión-compresión: útil para cuantificar cuánto peso se puede eliminar (95,3 % en este caso) a cambio de qué pérdida de precisión en tareas multimodales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Profesor (base) | Zero-shot tras cirugia | Final tras KD | Delta final vs. zero-shot |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto STEM con imagen, validation) | 63,75 | 39,38 | 31,25 | -8,13 |
| Perplejidad | 2,45 | 12,43 | 3,17 | -9,26 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto de pesos de atención ocupa 80,71 MB en FP16; el modelo completo requiere cargar además la torre SigLIP, el proyector y el decoder Qwen2 base, por lo que la VRAM real de inferencia es mayor y no está documentada.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 12.502 MB de VRAM; para inferencia debería caber en GPUs consumer de gama media-alta (RTX 3060 12 GB o superior), aunque no se han publicado mediciones específicas.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del modelo base (0,5B) y el artefacto de 80,71 MB; no hay datos confirmados de latencia ni throughput.
- Opciones de despliegue: la librería declarada es `neuralops` (API `neuralops.hub.load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-svd-linear-decay-scienceqa` | 0,5B (base) | No disponible | 31,25 % accuracy, 3,17 PPL | MIT | Hugging Face (63 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | No disponible | 63,75 % accuracy, 2,45 PPL | No disponible en la información | Hugging Face |
| Otros VLMs de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

El checkpoint cirugizado pierde 32,5 puntos de precisión respecto al profesor en ScienceQA, a cambio de reducir el peso serializado un 95,3 % (de 1,66 GB a 80,71 MB) y de introducir atención lineal O(N) en 18 capas.

## Limitaciones y advertencias

- Precisión muy degradada: 31,25 % frente al 63,75 % del modelo base en ScienceQA; no es apto para uso en producción sin un ciclo adicional de entrenamiento o destilación.
- El artefacto guardado contiene solo los pesos de atención modificados (delta de 80,71 MB), no el modelo completo; es necesario cargarlo junto al modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`.
- Idiomas: solo inglés; no hay soporte documentado para castellano ni otros idiomas.
- Sesgos conocidos: no documentados por el autor; al derivar de un VLM pequeño entrenado principalmente en inglés, es esperable heredar sesgos del modelo base y del dataset ScienceQA.
- Riesgo de alucinación: no evaluado específicamente; en un modelo con precisión del 31 % en su tarea objetivo el riesgo es alto.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base y los datos de ScienceQA tienen sus propias condiciones que deben verificarse.
- Longitud de contexto: no disponible; la atención lineal con decaimiento puede degradar el recuerdo a largo plazo respecto a la atención cuadrática.
- Verificación: los resultados de benchmarks están marcados como `verified: false` en el model-index; no han sido validados de forma independiente.
- Dependencia de la librería `neuralops`: el formato de pesos y el manifiesto quirúrgico son específicos de esa librería, lo que limita la portabilidad a otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-svd-linear-decay-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/svd_linear_decay.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
