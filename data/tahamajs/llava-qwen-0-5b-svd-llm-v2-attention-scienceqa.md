# tahamajs/llava-qwen-0.5b-svd-llm-v2-attention-scienceqa

## Resumen

`llava-qwen-0.5b-svd-llm-v2-attention-scienceqa` es un checkpoint experimental de visión-lenguaje publicado por el usuario tahamajs dentro del proyecto NeuralOps, un "attention surgery zoo" que sustituye capas de atención estándar por variantes factorizadas mediante SVD. El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf` (torre visual SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimensión 1024) y reemplaza la atención de 18 de las 24 capas por el operador `SVDLLMV2Attention`, con adaptadores LoRA entrenables para recuperar capacidad.

El autor lo presenta explícitamente como un resultado negativo y un artefacto de diagnóstico, no como un checkpoint desplegable: tras una destilación capa a capa corta (120,2 segundos en una RTX 3090), la precisión en ScienceQA cae al 38,12 % frente al 63,75 % del modelo base con atención completa. El interés no está en su rendimiento, sino en documentar el modo de fallo de la factorización SVD aplicada a la atención multimodal y en servir de referencia reproducible para investigar técnicas de compresión de atención.

El repositorio pesa 0,1 GB y solo contiene los pesos delta de atención (`attention_weights.safetensors`, 94,82 MB), no el modelo completo, por lo que requiere cargar la base por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre visual SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion SVD factorizada en 18/24 capas |
| Parametros totales | no disponible (el artefacto guardado contiene 498 tensores de atencion en FP16, 94,82 MB; el modelo base completo ocupa 1,66 GB en FP16) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP16 safetensors; el autor no documenta cuantizaciones GGUF ni INT8/INT4) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (solo pesos de atencion modificados, `weights_format=attention_only_fp16`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaVA interleaved de `llava-hf/llava-interleave-qwen-0.5b-hf`: una torre de visión SigLIP congelada que alimenta un proyector MLP de dos capas, conectado a un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y head_dim 64. La intervención quirúrgica sustituye la atención de 18 de las 24 capas (esquema `hybrid_3_1`) por `SVDLLMV2Attention`, una capa de atención factorizada mediante SVD con buffers explícitos U, Sigma y V^H y adaptadores LoRA entrenables. Se mantienen como anclas cuadráticas las capas [3, 7, 11, 15, 19, 23], y quedan congelados la torre visual, el proyector, los MLP del decodificador y los embeddings.

El entrenamiento consistió en una destilación capa a capa offline de 274 pasos (120 en la etapa 1, 154 en la etapa 2), con una duración total de 120,2 segundos y un pico de VRAM de 17.252 MB en una RTX 3090 de 24 GB. No se documenta el número de tokens de entrenamiento, la composición del dataset más allá de ScienceQA, ni si hubo RLHF o DPO. El resultado es un modo de fallo claro: la precisión pasa del 37,50 % en zero-shot al 38,12 % tras destilar, muy lejos del 63,75 % del profesor con atención completa.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a preguntas visuales de tipo STEM.
- Razonamiento visual de opción múltiple sobre ScienceQA (subconjunto con imagen, validación).
- Conversación multimodal básica gracias a la plantilla de chat heredada (`chat_template.json`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: ninguna documentada; el autor lo etiqueta como artefacto de diagnóstico de atención SVD, no como modelo de producción.

## Casos de uso

- Investigación en compresión de atención: el checkpoint sirve para reproducir el modo de fallo de `SVDLLMV2Attention` frente a atención completa en un VLM pequeño, comparando la caída de 25,63 puntos porcentuales en ScienceQA con otras variantes del zoo.
- Estudio de destilación capa a capa: los 274 pasos y 120,2 segundos de entrenamiento documentados permiten calibrar cuánto presupuesto de destilación hace falta para recuperar capacidad tras factorizar la atención.
- Auditoría de artefactos quirúrgicos: el `surgical_manifest.json` con 498 tensores y el esquema `neuralops.surgery/v2` permiten validar pipelines de guardado y carga selectiva de pesos delta.
- Benchmarking de compresión: su huella de 94,82 MB frente a los 1,66 GB del base (reducción del 94,4 %) es un punto de referencia para medir el coste en precisión por byte ahorrado.
- Docencia y divulgación sobre visión-lenguaje: un VLM de 0,5B con torre SigLIP y decodificador Qwen2 es manejable en una sola GPU consumer para explicar cómo se conectan modalidades.
- Diagnóstico de regresiones en pipelines NeuralOps: el modelo actúa como caso de prueba negativo para detectar si una nueva versión del operador SVD mejora o empeora respecto a este resultado.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imagen, split de validación:

| Metrica | Profesor (atencion completa) | Zero-shot pre-KD | Final post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 37,50 | 38,12 | +0,62 |
| Perplexity | 2,45 | 11,61 | 3,04 | -8,57 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base de 0,5B en FP16 ocupa 1,66 GB de pesos, por lo que la inferencia completa debería caber holgadamente en GPUs consumer de 8 GB o más, aunque el autor no publica mediciones de inferencia.
- VRAM de entrenamiento documentada: pico de 17.252 MB en una NVIDIA GeForce RTX 3090 de 24 GB durante la destilación de 120,2 segundos.
- GPU recomendadas: RTX 3090 (24 GB) para reproducción del entrenamiento; para inferencia, cualquier GPU con al menos 8 GB debería ser suficiente según el tamaño del base, aunque no está verificado.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas de 8 GB o superiores, dado que el base completo pesa 1,66 GB en FP16.
- Opciones de despliegue: no disponible; la librería declarada es `neuralops`, no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScienceQA (val, con imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-svd-llm-v2-attention-scienceqa` | 0,5B (base Qwen2 + SigLIP) | no disponible | 38,12 % | MIT | Hugging Face (69 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | no disponible | 63,75 % | no disponible en la informacion | Hugging Face |
| Otras variantes del zoo NeuralOps | no disponible | no disponible | no disponible | MIT (segun el repo) | no disponible |

La única comparación cuantitativa documentada es frente al profesor `llava-interleave-qwen-0.5b-hf`, con una pérdida de 25,63 puntos porcentuales de precisión a cambio de reducir el artefacto de 1,66 GB a 94,82 MB.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: no debe usarse como checkpoint de despliegue, sino como artefacto de diagnóstico.
- Caída de precisión de 25,63 puntos porcentuales respecto al modelo base en ScienceQA, lo que invalida su uso en tareas reales de razonamiento visual.
- Solo contiene pesos delta de atención: es imprescindible cargar la base `llava-hf/llava-interleave-qwen-0.5b-hf` por separado para poder ejecutarlo.
- Entrenamiento extremadamente corto (120,2 segundos, 274 pasos), insuficiente para recuperar la capacidad perdida por la factorización SVD.
- Idioma limitado al inglés; no hay evidencia de capacidades multilingües.
- No se documentan longitudes de contexto, cuantizaciones soportadas ni recetas de despliegue en motores estándar.
- Riesgo de alucinación no evaluado de forma específica; con una precisión del 38 % en preguntas de opción múltiple, la fiabilidad factual es baja.
- Sesgos conocidos: no disponible.
- Licencia MIT, permisiva para uso comercial según el texto de la licencia, pero el autor desaconseja su uso en producción por el rendimiento.
- Métricas declaradas por el autor con `verified: false`; no han sido verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-svd-llm-v2-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador SVD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/svd_llm_v2_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
