# tahamajs/llava-qwen-0.5b-fusion-attn-scienceqa

## Resumen

`llava-qwen-0.5b-fusion-attn-scienceqa` es un checkpoint experimental de visión-lenguaje publicado por el usuario tahamajs dentro de su proyecto NeuralOps. Se trata de una cirugía de atención (*attention surgery*) aplicada sobre el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`: se sustituye la atención densa de 18 de las 24 capas del decodificador Qwen2 por un operador híbrido denominado FUSIONATTN, que alterna atención densa y atención dispersa con *block gating* según la longitud de la secuencia.

El modelo está ajustado mediante destilación de conocimiento sobre el subconjunto con imágenes de ScienceQA (STEM, split de validación) y se distribuye como un delta quirúrgico de pesos en safetensors (148,77 MB) en lugar del modelo completo (1,66 GB en FP16). Su relevancia es principalmente metodológica: demuestra que es posible comprimir un VLM pequeño (~0,5B parámetros) reduciendo el artefacto en un 91,3 % y recuperando parte del rendimiento perdido con destilación (de 31,87 % a 43,75 % de precisión en ScienceQA), aunque sigue lejos del profesor original (63,75 %).

Es un modelo de nicho, con 31 descargas y sin verificación independiente de sus métricas, orientado a investigación en eficiencia de atención y no a despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas con atención híbrida FUSIONATTN |
| Parametros totales | Aproximadamente 0,5B (heredados del base `llava-interleave-qwen-0.5b-hf`); no se detalla el desglose exacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en FP16 safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (delta quirúrgico `attention_weights.safetensors`, FP16) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM compuesto por una torre de visión SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión 1024 y 16 cabezas de 64 dimensiones. La modificación quirúrgica afecta a 18 de las 24 capas del decodificador (`hybrid_3_1`): se reemplaza la autoatención por el operador FUSIONATTN, una atención híbrida con dos rutas de ejecución: atención densa para secuencias cortas (N ≤ 128) o atención cruzada, y atención dispersa con *block gating* para secuencias largas. Se mantienen como anclas cuadráticas las capas [3, 7, 11, 15, 19, 23], y quedan congelados la torre de visión, el proyector, los MLP del decodificador y los embeddings; solo se entrenan las atenciones modificadas y los layernorm del decodificador.

El ajuste se realizó mediante destilación de conocimiento con la arquitectura de caché offline de representaciones de NeuralOps, sobre el dataset `derek-thomas/ScienceQA` (subconjunto con imágenes, validación). El entrenamiento se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB con 233 pasos de optimización (77 en la etapa 1 y 156 en la etapa 2), una duración de 120,4 s y un pico de VRAM de 14.613 MB. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Respuesta visual a preguntas (*visual question answering*) sobre imágenes de contenido STEM, en particular ejercicios de ScienceQA.
- Generación de texto multimodal condicionada a una imagen y una pregunta textual con formato de opción múltiple.
- Razonamiento visual básico sobre figuras y diagramas científicos sencillos.
- Conversación de un solo turno con plantilla de chat (`chat_template.json` incluido).
- No se documenta soporte de *tool calling*, *function calling*, agentes, razonamiento multi-paso ni modo de pensamiento extendido.
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de audio ni de vídeo.

## Casos de uso

- Investigación en eficiencia de atención: sirve como referencia reproducible para comparar operadores híbridos (FUSIONATTN) frente a atención densa en un VLM pequeño, gracias a la inclusión de `surgical_manifest.json` y `training_metrics.json`.
- Evaluación de técnicas de destilación de conocimiento: el par de métricas pre-KD (31,87 %) y post-KD (43,75 %) permite medir la ganancia de la destilación sobre un checkpoint comprimido.
- Prototipado de tutores de ciencias en inglés: el modelo puede responder preguntas de opción múltiple sobre figuras STEM en un entorno de demostración, siempre que se acepte su precisión moderada.
- Experimentos de cirugía de pesos (*weight surgery*): el delta de 148,77 MB permite aplicar y revertir modificaciones sobre el modelo base sin almacenar una copia completa.
- Pruebas de despliegue en hardware de gama media: al ser un modelo de ~0,5B y un artefacto de 148,77 MB, cabe en GPUs de consumo para experimentación local.
- Benchmarking interno de pipelines multimodales: puede usarse como caso de prueba de integración de la librería `neuralops.hub` y de su API `load_surgeried_model`.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imágenes, validación) | 63,75 | 31,87 | 43,75 | +11,88 |
| Perplejidad en ScienceQA (subconjunto con imágenes, validación) | 2,45 | 20,78 | 6,12 | -14,66 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del base (~0,5B parámetros) y el delta FP16 de 148,77 MB, la inferencia completa en FP16 requiere aproximadamente 1,7 GB de pesos más la torre de visión y las activaciones.
- GPU recomendadas: el autor entrenó en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 14.613 MB, pero para inferencia un modelo de este tamaño cabe en GPUs de consumo inferiores.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4-8 GB de VRAM, aunque no se han publicado mediciones específicas.
- Opciones de despliegue: la model card solo documenta la API `neuralops.hub.load_surgeried_model`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato de delta quirúrgico probablemente requiera cargar primero el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-fusion-attn-scienceqa` | ~0,5B | No disponible | 43,75 % accuracy (no verificado) | MIT | Hugging Face (31 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B | No disponible | 63,75 % accuracy según el autor | No disponible en la información | Hugging Face |
| Otros VLM de ~0,5B (p. ej. variantes LLaVA-Qwen) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

La comparación directa más relevante es con su propio modelo base: el checkpoint quirúrgico reduce el artefacto en disco un 91,3 % (de 1,66 GB a 148,77 MB) a cambio de una caída de 20 puntos porcentuales en precisión frente al profesor. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Las métricas declaradas (43,75 % de accuracy, 6,12 de perplejidad) están marcadas como `verified: false`; no han sido reproducidas de forma independiente.
- La precisión es notablemente inferior a la del modelo base (63,75 %), por lo que no es adecuado para tareas donde se exija fiabilidad alta.
- Riesgo de alucinación elevado en preguntas visuales fuera de la distribución de ScienceQA, dado el ajuste específico sobre ese dataset.
- Idioma limitado al inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada; el operador FUSIONATTN cambia de ruta densa a dispersa a partir de N > 128, lo que puede afectar a la calidad en secuencias largas.
- El artefacto es un delta quirúrgico que depende del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`; no es un checkpoint autónomo y requiere la librería `neuralops` para cargarse.
- La licencia MIT se aplica al código del proyecto NeuralOps; conviene revisar también los términos del modelo base y del dataset ScienceQA antes de un uso comercial.
- Proyecto con muy poca tracción (31 descargas, 0 likes) y sin soporte comunitario documentado; no se recomienda en producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-fusion-attn-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de FUSIONATTN: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/fusion_attn.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
