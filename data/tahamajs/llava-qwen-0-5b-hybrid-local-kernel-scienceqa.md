# tahamajs/llava-qwen-0.5b-hybrid-local-kernel-scienceqa

## Resumen

`llava-qwen-0.5b-hybrid-local-kernel-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` por el autor tahamajs, dentro de su proyecto NeuralOps. El modelo sustituye el mecanismo de atencion cuadratica en 18 de las 24 capas del decoder Qwen2 por un operador de atencion hibrida con kernel local (`HybridLocalKernelAttention`, clave de registro `hybrid_local_kernel`), manteniendo 6 capas ancla cuadraticas en los indices `[3, 7, 11, 15, 19, 23]`. El objetivo es explorar cirugia de atencion y compresion de pesos en VLMs pequenos, con evaluacion sobre el subconjunto STEM con imagenes de ScienceQA.

El checkpoint se distribuye como un delta modular de pesos (`attention_weights.safetensors`, 62,84 MB) que debe cargarse sobre el modelo base mediante la API `neuralops.hub.load_surgeried_model`, no como un paquete autonomo. El autor reporta una precision del 31,25 % en ScienceQA (validacion) tras destilacion de conocimiento, frente al 63,75 % del modelo profesor, es decir, sin mejora neta respecto al estado pre-destilacion. Es relevante como referencia tecnica de atencion hibrida local y como caso de estudio de compresion de artefactos (-96,3 % de tamano frente al base FP16), no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atencion hibrida local en 18/24 capas |
| Parametros totales | No disponible de forma explicita; el modelo base es Qwen-0.5B (aproximadamente 0,5 mil millones en el decoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos serializados en FP16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (delta modular FP16 de 62,84 MB, requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, cuya arquitectura combina una torre de vision SigLIP congelada de 27 capas, un proyector multimodal MLP de 2 capas y un decoder Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas de atencion y `head_dim` de 64. La intervencion de NeuralOps reemplaza la atencion cuadratica por `HybridLocalKernelAttention` en 18 de las 24 capas (esquema `hybrid_3_1`), conservando atencion cuadratica en las capas ancla `[3, 7, 11, 15, 19, 23]`. Solo se modifican y guardan las 18 capas afectadas (`language_model.model.layers.{i}.self_attn`) y los layernorms del decoder entrenados; la torre de vision, el proyector, los MLP del decoder y los embeddings permanecen congelados y excluidos del artefacto.

El entrenamiento se realizo mediante destilacion de conocimiento con la arquitectura de cache offline de representaciones de NeuralOps (seccion 21.1), sobre una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM dedicada al profesor. Se ejecutaron 88 pasos de optimizacion (29 en etapa 1 y 59 en etapa 2) durante 121,3 segundos, con un pico de VRAM de 17.124 MB. El dataset declarado es `derek-thomas/ScienceQA`, evaluado en el subconjunto STEM con imagenes del split de validacion. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`), con formato conversacional.
- Razonamiento visual de preguntas y respuestas de opcion multiple en el dominio STEM de ScienceQA.
- Procesamiento de imagenes mediante el preprocesador SigLIP incluido en el repositorio.
- Soporte de plantilla de chat (`chat_template.json`) para conversaciones de un turno o multi-turno.
- Capacidad de tool calling: no disponible.
- Capacidad de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.
- Capacidades especiales (modo pensamiento, audio, vision adicional): no disponible.

## Casos de uso

- Investigacion en cirugia de atencion: el modelo permite reproducir el reemplazo de atencion cuadratica por `HybridLocalKernelAttention` en 18/24 capas y medir el impacto en precision sobre ScienceQA, comparando contra el modelo base y contra el profesor.
- Estudio de compresion de artefactos: el delta de 62,84 MB frente a los 1,66 GB del base FP16 sirve para evaluar estrategias de distribucion modular de pesos en VLMs pequenos.
- Validacion de pipelines de destilacion offline: el flujo de cache de representaciones con 0 MB de VRAM de profesor es replicable en GPUs de consumo como la RTX 3090 para experimentos de KD en modelos de 0,5B.
- Prototipado de VQA educativa en ingles: con 31,25 % de precision solo es adecuado para pruebas internas de formato, no para tutoria real de preguntas STEM con imagenes.
- Benchmark de operadores de atencion: el manifiesto quirurgico (`surgical_manifest.json`) y las metricas permiten integrar el checkpoint en suites comparativas de operadores hibridos dentro de NeuralOps.
- Reproducibilidad de experimentos: el repositorio incluye `training_metrics.json` y telemetria completa (pasos, duracion, VRAM pico) para auditar resultados en entornos de investigacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados):

| Metrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Precision (%) en ScienceQA (subconjunto STEM con imagenes, validacion) | 63,75 | 31,25 | 31,25 | +0,00 |
| Perplejidad (PPL) | 2,45 | — | — | — |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento consumio un pico de 17.124 MB en una RTX 3090 de 24 GB. Al tratarse de un delta sobre un modelo base de aproximadamente 0,5B en FP16, la inferencia completa requiere cargar el base (1,66 GB de pesos) mas el delta de 62,84 MB.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) es la hardware de referencia del autor; cualquier GPU con al menos 8 GB de VRAM deberia poder cargar el modelo base en FP16, aunque no se han publicado mediciones de inferencia.
- Compatibilidad con GPU de consumo: si, previsiblemente en RTX 3090, RTX 4090 y GPUs con 8 GB o mas; no confirmado por el autor.
- Opciones de despliegue: la ruta documentada es `neuralops.hub.load_surgeried_model` con `transformers` y `torch`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-hybrid-local-kernel-scienceqa` | ~0,5B (decoder) | No disponible | 31,25 % (validacion, subconjunto con imagenes) | MIT | Hugging Face, requiere NeuralOps |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B (decoder) | No disponible | No disponible | No disponible | Hugging Face, transformers |
| Modelo profesor de la destilacion | No disponible | No disponible | 63,75 % (validacion, subconjunto con imagenes) | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Precision baja: 31,25 % en ScienceQA frente al 63,75 % del profesor, sin mejora tras la destilacion (+0,00 % de delta); el modelo no es fiable para tareas reales de VQA STEM.
- Dependencia del modelo base: el checkpoint es un delta modular de 62,84 MB y no funciona de forma autonoma; requiere `llava-hf/llava-interleave-qwen-0.5b-hf` y la libreria NeuralOps.
- Idioma: solo ingles; no hay soporte multilingue declarado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado por el autor; con una precision del 31,25 % en opcion multiple, el riesgo en generacion abierta es alto.
- Licencia MIT: permite uso comercial, pero el modelo base y el dataset ScienceQA tienen sus propias condiciones que deben revisarse por separado.
- Caveat de produccion: los resultados no estan verificados (`verified: false`), la evaluacion se limita a un subconjunto de validacion y no hay datos de contexto maximo, cuantizacion ni latencia.
- Madurez: 36 descargas y 0 likes en Hugging Face; proyecto de investigacion, no un modelo soportado para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-hybrid-local-kernel-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/hybrid_local_kernel_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
