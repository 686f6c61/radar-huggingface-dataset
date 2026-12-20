# tahamajs/llava-qwen-0.5b-delta-product-attention-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-delta-product-attention-scienceqa` es un checkpoint experimental de un modelo de visión-lenguaje (VLM) derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el usuario tahamajs dentro de su proyecto NeuralOps. La propuesta no es un modelo nuevo entrenado desde cero, sino una "cirugía de atención" (attention surgery): se sustituye la atención cuadrática estándar de 18 de las 24 capas del decodificador Qwen2 por un operador denominado `DeltaProductAttention`, basado en productos de Householder y atención PaTH, con el objetivo de mantener isometría estricta y espectro acotado a lo largo de la secuencia.

El checkpoint se evalúa sobre el subconjunto con imagen de ScienceQA (validación) y se distribuye como un delta de pesos en FP16 de 180,83 MB, lo que supone un 89,4 % menos que el modelo base completo (1,66 GB). Es relevante como ejemplo de técnica de compresión y sustitución de operadores de atención en modelos multimodales pequeños (0,5B), aunque los resultados empíricos publicados muestran que la sustitución degrada de forma severa el rendimiento respecto al profesor original: 35,62 % de precisión frente al 63,75 % del baseline, y una perplejidad de 1,8 millones frente a 2,45.

El modelo está pensado para investigación en eficiencia de atención y destilación de conocimiento, no para uso en producción. Su licencia es MIT y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas con atención sustituida por `DeltaProductAttention` (esquema híbrido 3:1) |
| Parametros totales | No disponible de forma explícita; el modelo base es de aproximadamente 0,5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en FP16 safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, delta quirúrgico de 180,83 MB) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`: una torre de visión SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas y `head_dim` de 64. La intervención quirúrgica afecta a 18 de las 24 capas del decodificador (esquema `hybrid_3_1`), sustituyendo las capas `self_attn` por el operador `DeltaProductAttention`, de la familia `gated`, implementado en `neuralops/layers/gated/flagship_fla.py`. Se mantienen como anclas cuadráticas las capas 3, 7, 11, 15, 19 y 23, y se congelan la torre de visión, el proyector, los MLP del decodificador y los embeddings. También se entrenan los layernorms del decodificador.

El entrenamiento se realizó mediante destilación de conocimiento con la arquitectura de caché offline de representaciones de NeuralOps, sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM dedicados al profesor en GPU. Se ejecutaron 82 pasos de optimización (26 en la etapa 1 y 56 en la etapa 2) en 120,4 segundos, con un pico de VRAM de 16.645 MB. El operador `DeltaProductAttention` acumula el estado mediante reflexiones ortogonales de Householder a lo largo de la secuencia, lo que garantiza isometría estricta, espectro acotado y preservación de norma en la dimensión secuencial.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de tipo STEM (el checkpoint está ajustado y evaluado sobre ScienceQA).
- Conversación multimodal de un solo turno o multiturno según la plantilla de chat incluida (`chat_template.json`).
- Razonamiento visual básico sobre diagramas e imágenes científicas del conjunto ScienceQA.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: no se declaran modos de pensamiento, audio ni otras modalidades más allá de imagen y texto.

## Casos de uso

- Investigación en eficiencia de atención: el checkpoint sirve como banco de pruebas para medir el impacto de sustituir atención cuadrática por operadores lineales o gated en un VLM pequeño, comparando directamente contra el modelo base `llava-interleave-qwen-0.5b-hf`.
- Experimentos de destilación de conocimiento con caché offline: el pipeline de NeuralOps permite reproducir la destilación en una única GPU de consumo (RTX 3090) sin cargar el profesor en VRAM, útil para validar metodologías de compresión.
- Evaluación de compresión de artefactos: el delta de 180,83 MB frente a los 1,66 GB del modelo base permite estudiar esquemas de distribución de pesos quirúrgicos y su reconstrucción en tiempo de carga.
- Docencia y divulgación sobre arquitecturas VLM: al ser un modelo de 0,5B con un manifiesto quirúrgico explícito (`surgical_manifest.json`), resulta adecuado para explicar cómo se compone un LLaVA (torre de visión, proyector, decodificador) y qué capas se modifican.
- Prototipado de asistentes educativos sobre ScienceQA en entornos de laboratorio: aunque la precisión es baja (35,62 %), permite construir demos internas de pregunta-respuesta visual sobre el conjunto de validación.
- Análisis de estabilidad numérica de operadores gated: la perplejidad extrema registrada (1.823.153,49) convierte al checkpoint en un caso de estudio sobre desalineación entre representaciones del profesor y del alumno tras la cirugía de atención.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto STEM con imagen, validación) | 63,75 | 35,62 | 35,62 | +0,00 |
| Perplejidad en ScienceQA (subconjunto STEM con imagen, validación) | 2,45 | 1.823.153,49 | 1.823.153,49 | +0,00 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto de pesos ocupa 180,83 MB en FP16 y el paquete completo 196,02 MB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para el checkpoint en FP16; el entrenamiento registrado se hizo en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 16.645 MB.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: la librería declarada es `neuralops`, con carga mediante `neuralops.hub.load_surgeried_model`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor solo reporta telemetría de entrenamiento (82 pasos en 120,4 segundos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-delta-product-attention-scienceqa` | ~0,5B (base) | No disponible | 35,62 % accuracy; PPL 1.823.153,49 | MIT | Hugging Face (74 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B | No disponible | 63,75 % accuracy; PPL 2,45 (según la model card) | No disponible en la información | Hugging Face |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el modelo base muestra una caída de 28,13 puntos porcentuales en precisión y un aumento de la perplejidad de más de seis órdenes de magnitud tras la cirugía de atención y la destilación.

## Limitaciones y advertencias

- Degradación severa del rendimiento: la precisión cae del 63,75 % del profesor al 35,62 %, y la perplejidad pasa de 2,45 a 1.823.153,49, lo que indica una desalineación grave de las distribuciones de salida.
- La destilación no aportó mejora medible: el delta entre pre-KD y post-KD es de +0,00 en ambas métricas.
- Riesgo alto de alucinación y de respuestas incoherentes, coherente con la perplejidad registrada.
- Modelo solo en inglés; no se declara soporte multilingüe.
- Licencia MIT, permisiva para uso comercial, pero el estado experimental del checkpoint desaconseja su uso en producción.
- El checkpoint se distribuye como delta quirúrgico y requiere la librería `neuralops` y el modelo base para su carga; no es un artefacto autónomo en formatos estándar como GGUF.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el `model-index`.
- No hay información sobre longitud de contexto, sesgos conocidos ni evaluación fuera de ScienceQA.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-delta-product-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/flagship_fla.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
