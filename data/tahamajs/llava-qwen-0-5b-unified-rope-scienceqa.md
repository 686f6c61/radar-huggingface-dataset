# tahamajs/llava-qwen-0.5b-unified-rope-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-unified-rope-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante la tecnica de "attention surgery" UnifiedRoPE del proyecto NeuralOps. El modelo combina un vision tower SigLIP congelado, un proyector MLP de dos capas y un decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64), y sustituye la atencion cuadratica por un operador rotacional unificado en 18 de las 24 capas del decoder.

El checkpoint se ha ajustado y destilado especificamente sobre el subconjunto con imagenes de ScienceQA (preguntas STEM visuales), alcanzando un 67,5 % de accuracy y una perplejidad de 2,32 en el split de validacion, frente al 63,75 % del modelo base. Su relevancia practica radica en el ahorro de almacenamiento: el artefacto pesa 370,62 MB frente a los 1,66 GB del modelo completo, una reduccion del 78,2 %, manteniendo un rendimiento superior al baseline en la tarea objetivo.

Es un modelo de nicho, orientado a investigacion sobre eficiencia atencional y a tareas de razonamiento visual STEM en ingles, no a proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: vision tower SigLIP congelado (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas con atencion UnifiedRoPE en 18/24 capas (hibrido 3:1) |
| Parametros totales | No disponible de forma explicita; el modelo base es Qwen 0.5B y el artefacto serializado contiene 714 tensores (370,62 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP16 safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, formato `attention_only_fp16`) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, una arquitectura LLaVA interleaved con tower de vision SigLIP congelado, proyector MLP de dos capas y decoder Qwen2 de 24 capas con dimension 1024, 16 cabezas y head_dim 64. La intervencion quirurgica reemplaza la atencion cuadratica por el operador `UnifiedRoPE` (familia `modern`) en 18 de las 24 capas, conservando 6 capas ancla cuadraticas en los indices [3, 7, 11, 15, 19, 23] bajo un esquema hibrido 3:1. Quedan congelados el vision tower, el proyector, los MLP del decoder, los embeddings y las capas ancla; solo se entrenan las capas de atencion modificadas y los layernorms del decoder.

El ajuste se realizo con destilacion de conocimiento en dos etapas (123 + 162 pasos, 285 en total) sobre el dataset `derek-thomas/ScienceQA`. El entrenamiento completo duro 120,5 segundos en una NVIDIA GeForce RTX 3090 con un pico de 16188 MB de VRAM. Segun la model card, la destilacion eleva la accuracy del 59,38 % (zero-shot tras la cirugia) al 67,5 % final, superando el 63,75 % del modelo profesor.

## Capacidades

- Generacion de texto e image-text-to-text conversacional en ingles.
- Razonamiento visual sobre preguntas STEM con imagenes (ScienceQA): interpretacion de figuras, diagramas y preguntas de opcion multiple.
- Respuesta a preguntas visuales de tipo VQA con formato de opcion multiple (letra de opcion).
- Capacidad conversacional basicas mediante `chat_template.json`.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni otras modalidades.

## Casos de uso

- Evaluacion de tecnicas de atencion eficiente: el checkpoint sirve como referencia reproducible para comparar UnifiedRoPE frente a atencion cuadratica en un VLM pequeno, con metricas publicadas (accuracy 67,5 %, PPL 2,32) y telemetria de entrenamiento.
- Investigacion en destilacion de conocimiento para VLMs: permite estudiar el efecto de KD sobre un modelo quirurgicamente modificado (delta de +8,12 puntos de accuracy frente al estado zero-shot).
- Despliegue en entornos con VRAM y disco limitados: el artefacto de 370,62 MB (frente a 1,66 GB del base) facilita prototipos en GPUs de gama consumer.
- Clasificacion y respuesta a preguntas STEM sobre imagenes en pipelines de evaluacion educativa en ingles, restringido al dominio ScienceQA.
- Benchmark interno de robustez de operadores rotacionales: util para validar implementaciones de RoPE unificado antes de escalar a modelos mayores.
- Reproduccion de experimentos de "attention surgery": el `surgical_manifest.json` (schema `neuralops.surgery/v2`, 714 tensores) documenta la topologia exacta de capas modificadas para replicar el procedimiento.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto STEM con imagen, validation) | 63,75 | 59,38 | 67,50 | +8,12 |
| Perplejidad en ScienceQA (subconjunto STEM con imagen, validation) | 2,45 | 2,62 | 2,32 | -0,30 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento consumio 16188 MB en una RTX 3090, por lo que la inferencia en FP16 con el modelo completo deberia situarse muy por debajo de esa cifra.
- GPU recomendadas: cualquier GPU con al menos ~4-6 GB de VRAM para el modelo completo en FP16; el autor uso una RTX 3090 (24 GB) para el ajuste.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060/4060 y superiores, dado el tamano de 0,5B parametros y el artefacto de 370,62 MB.
- Opciones de despliegue: la model card documenta la API `neuralops.hub.load_surgeried_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `attention_only_fp16` con manifiesto quirurgico sugiere que no es directamente compatible con esos servidores sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-unified-rope-scienceqa` | ~0,5B (decoder Qwen2) | No disponible | 67,5 % accuracy, PPL 2,32 (validation, subset con imagen) | MIT | Hugging Face, libreria `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (modelo base) | ~0,5B | No disponible | 63,75 % accuracy, PPL 2,45 (segun la model card) | No disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en el subconjunto STEM con imagen de ScienceQA en validacion; no hay evidencia de generalizacion fuera de ese dominio.
- Solo soporta ingles.
- El checkpoint contiene exclusivamente pesos de atencion modificados y layernorms (formato `attention_only_fp16`); requiere cargar el modelo base y aplicar el manifiesto quirurgico mediante NeuralOps, no es un checkpoint autonomo estandar.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- Riesgo de alucinacion no evaluado; la perplejidad de 2,32 solo cubre el dominio ScienceQA.
- No se documenta longitud de contexto, cuantizaciones soportadas ni compatibilidad con servidores de inferencia habituales.
- Licencia MIT con enlace al repositorio NeuralOps; revisar los terminos del modelo base LLaVA-Qwen antes de uso comercial.
- Uso previsto claramente de investigacion; no se recomienda como modelo de proposito general en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-unified-rope-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de UnifiedRoPE: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/unified_rope.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
