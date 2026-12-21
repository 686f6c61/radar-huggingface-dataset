# tahamajs/llava-qwen-0.5b-projection-factorized-attn-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-projection-factorized-attn-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor tahamajs dentro del proyecto NeuralOps. No es un modelo entrenado desde cero, sino el resultado de una cirugía de atención sobre el modelo base: se sustituyen las capas de auto-atención cuadrática de 18 de las 24 capas del decoder Qwen2 por una variante factorizada por proyecciones basada en SVD (`ProjectionFactorizedAttention`), manteniendo congelados el tower de visión SigLIP, el proyector MLP de dos capas, las embeddings y los MLPs del decoder.

El objetivo es la compresión de modelos multimodales: el artefacto serializado de pesos ocupa 80,71 MB frente a los 1,66 GB del base en FP16, una reducción del 95,3 % (21,08 veces más pequeño). Para recuperar calidad tras la cirugía se aplicó destilación de conocimiento offline con caché de representaciones sobre una RTX 3090, partiendo de un modelo que caía al 31,87 % de precisión en ScienceQA y llevándolo al 52,50 %, frente al 63,75 % del profesor original.

Es relevante ahora porque ejemplifica una línea de trabajo práctica en IA abierta: reducir drásticamente el coste de almacenamiento y cómputo de VLMs pequeños mediante cirugía arquitectónica y destilación, con licencia MIT y pesos en safetensors, en lugar de reentrenar modelos completos. El alcance es experimental y de nicho (evaluación en ScienceQA), no un modelo listo para producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (SigLIP vision tower congelado + proyector MLP de 2 capas + decoder Qwen2 de 24 capas, D=1024, H=16, head_dim=64); 18/24 capas con atención factorizada por proyecciones (SVD) y 6 capas ancla cuadráticas en índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible (el artefacto serializado contiene 426 tensores y ocupa 80,71 MB en FP16; no se declara el recuento de parámetros del modelo completo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos serializados en FP16; el autor no documenta variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, solo pesos delta de atención y layernorms entrenados) |

## Arquitectura y entrenamiento

El modelo base es `llava-interleave-qwen-0.5b-hf`: un tower de visión SigLIP de 27 capas congelado, un proyector MLP de dos capas y un decoder Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas y head_dim 64. Sobre esa arquitectura, NeuralOps aplica una cirugía selectiva: se reemplazan las capas `self_attn` de 18 de las 24 capas del decoder por `ProjectionFactorizedAttention`, una atención lineal factorizada mediante SVD que reduce el coste de las proyecciones. Se conservan como anclas cuadráticas las capas 3, 7, 11, 15, 19 y 23, lo que da un patrón híbrido 3:1. Solo se serializan los pesos modificados (atención y layernorms del decoder); el vision tower, el proyector, las embeddings y los MLPs quedan excluidos del artefacto.

El entrenamiento se hizo mediante destilación de conocimiento offline con caché de representaciones (según el autor, arquitectura §21.1 de NeuralOps), sin cargar el profesor en VRAM durante la destilación (0 MB de VRAM de profesor). Se ejecutaron 293 pasos de optimización (132 en la etapa 1 y 161 en la etapa 2) durante 120,5 segundos en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de 16.226 MB de VRAM. El dataset de evaluación y ajuste es `derek-thomas/ScienceQA`, en el subconjunto de validación con imágenes (STEM). No se documenta el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO; por la naturaleza del proceso, el ajuste es de destilación supervisada por representaciones.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`): respuesta a preguntas visuales sobre contenidos STEM.
- Razonamiento visual de opción múltiple en el dominio de ScienceQA (ciencias naturales, matemáticas y ciencias sociales con soporte de imagen).
- Conversación multi-turno básica mediante plantilla de chat (`chat_template.json`).
- Comprensión de imagen a través del tower SigLIP congelado y el proyector MLP del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del propio formato de pregunta-respuesta.
- Capacidad multilingüe limitada al inglés.
- No se documenta modo de razonamiento explícito ni capacidades de audio o vídeo.
- El modelo está pensado para cargarse con la API de NeuralOps (`neuralops.hub.load_surgeried_model`), no como checkpoint estándar de transformers.

## Casos de uso

- Evaluación de técnicas de cirugía de atención: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atención cuadrática por atención factorizada SVD en un VLM pequeño, comparando precisión y perplejidad frente al profesor.
- Investigación en destilación offline con caché de representaciones: reproduce el pipeline de 293 pasos y 120,5 s en una RTX 3090, útil para validar metodologías de destilación sin cargar el profesor en GPU.
- Prototipado de asistentes educativos STEM en inglés: responde preguntas de ScienceQA con imagen asociada, adecuado para demos de bajo coste donde no se requiere precisión de estado del arte.
- Despliegue en entornos con almacenamiento muy restringido: el artefacto de 80,71 MB frente a 1,66 GB permite empaquetar el modelo en dispositivos edge o contenedores pequeños, siempre que se combine con el modelo base congelado.
- Benchmarking de compresión de VLMs: sirve como punto de comparación (52,50 % de precisión, perplejidad 2,64) para otras variantes del zoo de atención de NeuralOps.
- Docencia y divulgación sobre arquitecturas multimodales: el desglose de componentes modificados y congelados facilita explicar cómo se compone un VLM LLaVA y qué efecto tiene tocar solo las capas de atención.
- Validación de pipelines de serialización determinista: los manifiestos (`surgical_manifest.json`, `training_metrics.json`) permiten auditar integridad de pesos y telemetría de entrenamiento en flujos MLOps.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados por terceros):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagen, validación) | 63,75 | 31,87 | 52,50 | +20,63 |
| Perplejidad en ScienceQA (subconjunto con imagen, validación) | 2,45 | 583,14 | 2,64 | -580,50 |

Telemetría de entrenamiento declarada: 293 pasos (132 etapa 1, 161 etapa 2), 120,5 s de duración, pico de 16.226 MB de VRAM en RTX 3090, marca temporal 2026-11-11T09:00:46Z.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El artefacto serializado son 80,71 MB en FP16, pero la inferencia requiere cargar además el modelo base (`llava-interleave-qwen-0.5b-hf`, 1,66 GB en FP16) con el tower SigLIP y el decoder Qwen2.
- GPU recomendadas: el autor reporta entrenamiento en una NVIDIA GeForce RTX 3090 (24 GB) con pico de 16.226 MB; no se documentan requisitos de inferencia.
- Cabe en GPU de consumo: por el tamaño del modelo base (0,5B de parámetros del decoder más SigLIP), es razonable esperar que quepa en GPUs de consumo de 8-16 GB, aunque el autor no lo confirma.
- Opciones de despliegue: la model card solo documenta la carga mediante `neuralops.hub.load_surgeried_model` con la librería `neuralops`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-projection-factorized-attn-scienceqa` | No disponible (base 0,5B decoder + SigLIP) | No disponible | 52,50 % accuracy, PPL 2,64 (validación, subconjunto con imagen) | MIT | Hugging Face, 57 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B decoder + SigLIP | No disponible | 63,75 % accuracy, PPL 2,45 (según el autor) | No disponible en la información proporcionada | Hugging Face |
| Otras variantes del zoo NeuralOps | No disponible | No disponible | No disponible | MIT (según el repo NeuralOps) | No disponible en la información proporcionada |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un artefacto de investigación: solo se serializan pesos delta de atención y layernorms, por lo que no es autocontenido y requiere el modelo base y la librería `neuralops` para funcionar.
- La evaluación se limita a un único dataset (ScienceQA, subconjunto con imagen, validación) y a un único idioma (inglés); no hay evidencia de generalización a otras tareas visuales o dominios.
- La precisión final (52,50 %) está 11,25 puntos por debajo del profesor (63,75 %), por lo que no es adecuado para aplicaciones donde se espere el rendimiento del modelo original.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); deben tratarse con cautela.
- Riesgo de alucinación no cuantificado; al ser un modelo pequeño (0,5B en el decoder) y ajustado a un dominio concreto, la probabilidad de respuestas incorrectas fuera de ScienceQA es alta.
- No hay información sobre sesgos, toxicidad ni evaluación de seguridad.
- Licencia MIT: permite uso comercial, pero el modelo base `llava-interleave-qwen-0.5b-hf` tiene su propia licencia que no se detalla en la información disponible y debe verificarse antes de un uso comercial.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ) ni compatibilidad con servidores de inferencia estándar, lo que limita su integración en producción.
- El contexto máximo no está documentado, lo que impide planificar aplicaciones con conversaciones o documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-projection-factorized-attn-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de la capa: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/projection_factorized_attn.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
