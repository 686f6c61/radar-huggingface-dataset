# tahamajs/llava-qwen-0.5b-padre-attention-scienceqa

## Resumen

`llava-qwen-0.5b-padre-attention-scienceqa` es un checkpoint multimodal vision-lenguaje publicado por el usuario tahamajs dentro del proyecto NeuralOps. Se construye sobre `llava-hf/llava-interleave-qwen-0.5b-hf` (torre visual SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con D=1024 y 16 cabezas) y aplica una cirugía de atención que sustituye la softmax por una atención polinómica denominada PADReAttention (Polynomial Attention with Dropout Regularization). El resultado es un artefacto de pesos reducido a 259,12 MB (frente a 1,66 GB del modelo base en FP16, un 84,8 % menos) especializado en preguntas visuales de tipo STEM.

El modelo se ha ajustado por destilación sobre el subconjunto con imagen del dataset ScienceQA (validación), y declara una precisión del 65,62 % y una perplejidad de 2,16, por encima del propio modelo base (63,75 % y 2,45). Su interés radica en demostrar que la sustitución selectiva de la atención en 18 de las 24 capas del decodificador permite reducir drásticamente el tamaño del artefacto manteniendo o mejorando la precisión en una tarea concreta.

Es un modelo de nicho, orientado a investigación en eficiencia de atención y a experimentos de destilación, no a despliegue generalista en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved (torre visual SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas, D=1024, 16 cabezas, head_dim=64) con atencion PADRe en 18/24 capas |
| Parametros totales | No disponible de forma explicita; el modelo base es de 0,5B y el artefacto guardado contiene 498 tensores (259,12 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos guardados en FP16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, formato `attention_only_fp16`), mas `surgical_manifest.json` y ficheros de tokenizer/procesador |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `llava-hf/llava-interleave-qwen-0.5b-hf`: una torre visual SigLIP de 27 capas congelada, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y head_dim 64. La intervención quirúrgica sustituye el módulo de self-attention en 18 de las 24 capas del decodificador por PADReAttention, una atención polinómica con regularización por dropout que reemplaza la softmax por un kernel polinómico centrado y numéricamente estable de la forma (1 + S/order)^order. Se mantienen como anclas cuadráticas las capas 3, 7, 11, 15, 19 y 23 (esquema `hybrid_3_1`). Quedan congelados y excluidos del artefacto la torre visual, el proyector, los MLP del decodificador, los embeddings y las capas de atención ancla.

El ajuste se realiza mediante destilación de conocimiento con la arquitectura de caché offline de representaciones de NeuralOps, sobre una NVIDIA GeForce RTX 3090 de 24 GB y sin VRAM ocupada por el profesor. El proceso consta de 250 pasos de optimización (106 en la etapa 1 y 144 en la etapa 2), con una duración total de 120,2 s y un pico de VRAM de 18.520 MB. El dataset de evaluación y ajuste es `derek-thomas/ScienceQA`, en su subconjunto con imagen y split de validación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de tipo STEM, en particular las del dominio ScienceQA.
- Razonamiento multimodal básico sobre diagramas e ilustraciones científicas.
- Soporte de conversación multi-turno mediante plantilla de chat incluida (`chat_template.json`).
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido, audio ni vídeo.

## Casos de uso

- Evaluación de técnicas de atención eficiente: el modelo sirve como banco de pruebas reproducible para comparar PADReAttention frente a softmax estándar en un mismo backbone, gracias a los manifiestos de cirugía (`surgical_manifest.json`) y a las métricas de telemetría incluidas.
- Investigación en destilación de conocimiento con caché offline: el repositorio documenta el flujo completo (250 pasos, 120,2 s, RTX 3090) y permite replicar experimentos de destilación sin mantener el profesor en GPU.
- Prototipado de asistentes educativos de ciencias: el modelo responde preguntas sobre diagramas e imágenes de libros de texto en inglés, un caso alineado con el dominio de ScienceQA sobre el que se ha ajustado.
- Despliegue en entornos con memoria muy restringida: al ocupar 259,12 MB en FP16, el artefacto cabe en dispositivos edge o en GPUs de gama baja donde el modelo base de 1,66 GB resultaría ajustado.
- Estudio de compresión de modelos multimodales: la reducción del 84,8 % del tamaño con mejora de precisión (+1,87 puntos frente al profesor) lo convierte en una referencia para experimentos de pruning y atención dispersa.
- Generación de datos sintéticos de preguntas visuales: puede usarse para ampliar conjuntos de entrenamiento en dominios STEM en inglés, siempre que se valide la calidad de las respuestas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Precision (%) en ScienceQA (subconjunto con imagen, validacion) | 63,75 | 43,12 | 65,62 | +22,50 |
| Perplejidad en ScienceQA (subconjunto con imagen, validacion) | 2,45 | 2,96 | 2,16 | -0,80 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un artefacto de 259,12 MB en FP16 y un backbone de 0,5B, la inferencia completa (incluida la torre visual SigLIP) debería manejarse con comodidad en GPUs de 8 GB o menos, aunque el dato no está confirmado en la documentación.
- GPU recomendadas: el autor documenta entrenamiento en NVIDIA GeForce RTX 3090 (24 GB) con un pico de 18.520 MB. Para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con al menos 8 GB, dado el tamaño del artefacto; no confirmado por el autor.
- Opciones de despliegue: la model card muestra carga mediante la API pública de NeuralOps (`neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un checkpoint con cirugía de atención propietaria, el soporte en esos motores no está garantizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-padre-attention-scienceqa` | 0,5B (artefacto de 259,12 MB) | No disponible | 65,62 % accuracy, PPL 2,16 | MIT | Hugging Face (52 descargas, 0 likes) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B (1,66 GB en FP16) | No disponible | 63,75 % accuracy, PPL 2,45 | No disponible en la informacion | Hugging Face |
| Otros modelos LLaVA-Qwen de 0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está ajustado específicamente sobre ScienceQA; su rendimiento fuera de ese dominio (preguntas visuales generales, OCR, descripción de imágenes) no está evaluado y previsiblemente será inferior.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación inherente a modelos de 0,5B de parámetros, agravado por el ajuste en un dominio estrecho.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`).
- La atención PADReAttention es una modificación propietaria del proyecto NeuralOps; la carga requiere la librería `neuralops` y no se garantiza compatibilidad con ecosistemas estándar como Transformers, vLLM o llama.cpp.
- El checkpoint guarda únicamente los pesos modificados de atención (498 tensores) más los manifiestos; es necesario el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para reconstruir el modelo completo.
- La licencia MIT permite uso comercial, pero el modelo base y la torre visual SigLIP pueden estar sujetos a sus propias condiciones, no detalladas en la información disponible.
- El repositorio tiene un uso muy bajo (52 descargas, 0 likes) y no consta validación externa de la calidad del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-padre-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de PADReAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/padre_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
