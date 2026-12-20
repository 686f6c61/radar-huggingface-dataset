# tahamajs/llava-qwen-0.5b-spectraformer-attention-scienceqa

## Resumen

`llava-qwen-0.5b-spectraformer-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una cirugia de atencion ("attention surgery") que sustituye la atencion cuadratica de 18 de las 24 capas del decodificador por `SpectraformerAttention`, una atencion lineal en tiempo exacta basada en kernelizacion por caracteristicas aleatorias. Lo publica el autor `tahamajs` dentro del proyecto NeuralOps (Attention Zoo), y se distribuye bajo licencia MIT.

El modelo combina la torre de vision SigLIP congelada del LLaVA-Interleave-Qwen-0.5B original, un proyector MLP de 2 capas y un decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64). La cirugia afecta a 18/24 capas en un patron hibrido `3_1` (se conservan 6 capas cuadraticas como anclas en los indices 3, 7, 11, 15, 19 y 23), y se aplico destilacion de conocimiento sobre el subconjunto con imagenes de ScienceQA.

Su relevancia es fundamentalmente metodologica: sirve como ejemplo reproducible de como sustituir capas de atencion por operadores lineales alternativos en un VLM pequeno, con artefacto de pesos reducido a 259,26 MB (frente a 1,66 GB del base en FP16, un 84,8% menos). El coste es una caida de precision: 38,12% en ScienceQA frente al 63,75% del profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-Interleave (SigLIP congelado + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas), con atencion lineal Spectraformer en 18/24 capas (patron hibrido `3_1`) |
| Parametros totales | no disponible (modelo base de ~0,5B; el artefacto guardado contiene 516 tensores de atencion + layernorms, 271.852.720 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP16; el paquete no incluye variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, solo delta quirurgico de atencion) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`: torre visual SigLIP congelada (27 capas), proyector `multi_modal_projector` de 2 capas MLP y decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. Sobre esa base se aplica una "attention surgery": se reemplazan las capas `language_model.model.layers.{i}.self_attn` en 18 de las 24 capas por `SpectraformerAttention` (familia `linear`), manteniendo 6 capas cuadraticas como anclas en los indices `[3, 7, 11, 15, 19, 23]` bajo el esquema `hybrid_3_1`. Se congelan la torre de vision, el proyector, los MLP del decodificador y los embeddings; solo se reentrenan las atenciones modificadas y los layernorms del decodificador.

El entrenamiento se hizo en dos etapas (Stage 1: 129 pasos; Stage 2: 166 pasos; 295 pasos totales) con destilacion de conocimiento sobre `derek-thomas/ScienceQA`, en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 15.668 MB y una duracion total de 120,2 segundos. La innovacion tecnica es el propio operador `SpectraformerAttention`, una atencion lineal en tiempo exacta mediante kernelizacion por caracteristicas aleatorias, implementada en `neuralops/layers/linear/spectraformer_attention.py`.

## Capacidades

- Generacion de texto e imagen-a-texto conversacional (pipeline `image-text-to-text`).
- Razonamiento visual sobre imagenes STEM (subconjunto con imagenes de ScienceQA).
- Respuesta a preguntas de opcion multiple con formato de letra de opcion.
- Soporte multilingue: solo ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision adicional o audio: no disponible (solo vision por imagen).

## Casos de uso

- Evaluacion de operadores de atencion lineal en VLMs: sirve como checkpoint de referencia para comparar `SpectraformerAttention` frente a atencion cuadratica en un decodificador Qwen2 de 0,5B, midiendo precision y perplejidad en ScienceQA.
- Investigacion sobre cirugia de atencion hibrida: permite reproducir el patron `hybrid_3_1` (6 capas cuadraticas ancla) y analizar el impacto de sustituir capas concretas en un VLM pequeno.
- Destilacion de conocimiento multimodal: el par profesor/alumno documentado (63,75% -> 38,12%) sirve como linea base para estudiar tecnicas de KD sobre datasets STEM con imagenes.
- Prototipado de asistentes educativos STEM en ingles: con 38,12% de precision en ScienceQA, es adecuado solo para demos y pruebas de concepto, no para tutoria en produccion.
- Despliegue en entornos con VRAM muy limitada: el artefacto de 259,26 MB (frente a 1,66 GB del base) permite cargar el checkpoint quirurgico en GPUs consumer modestas para experimentos de investigacion.
- Auditoria de artefactos y reproducibilidad: el paquete incluye `surgical_manifest.json` (`schema_version=neuralops.surgery/v2`, 516 tensores) y `training_metrics.json`, utiles para validar pipelines de cirugia y compresion de modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en ScienceQA, subconjunto con imagenes STEM, split de validacion:

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 42,50 | 38,12 | -4,38 |
| Perplejidad (PPL) | 2,45 | 200,85 | 3,63 | -197,22 |

Telemetria de entrenamiento: RTX 3090 (24 GB), 295 pasos (129 + 166), 120,2 s, pico de VRAM 15.668 MB, timestamp 2026-11-11T10:07:08Z.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso un pico de 15.668 MB en una RTX 3090, y el artefacto de pesos ocupa 259,26 MB en FP16 (mas el base congelado necesario para reconstruir el modelo completo).
- GPU recomendadas: RTX 3090 (24 GB) fue la usada en el entrenamiento; por tamano del base (~0,5B) cabe en GPUs consumer de 8-16 GB, aunque no se han publicado mediciones de inferencia.
- Cabe en consumer GPU: si, previsiblemente en RTX 3060/4060/4090 y similares, siempre que se cargue junto al base congelado; sin datos de latencia.
- Opciones de despliegue: el autor documenta `neuralops.hub.load_surgeried_model` (API publica de NeuralOps Hub); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScienceQA (acc.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-spectraformer-attention-scienceqa` | ~0,5B (base) | no disponible | 38,12% (declarado) | MIT | Hugging Face |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B | no disponible | 63,75% (segun el autor) | no disponible en esta ficha | Hugging Face |
| Otros VLMs de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Caida de precision notable: 38,12% frente al 63,75% del profesor en ScienceQA (-25,63 puntos), lo que limita su uso fuera de investigacion.
- Perplejidad final de 3,63 frente a 2,45 del profesor; el pre-KD era 200,85, lo que indica que la destilacion recupero gran parte pero no todo el rendimiento.
- Solo ingles; no hay soporte multilingue documentado.
- El checkpoint es un delta quirurgico de atencion: requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para reconstruir el modelo completo; no es un paquete autonomo.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) en el model-index.
- No hay datos de sesgos, alucinacion, contexto maximo ni cuantizaciones; en produccion habria que validar todo ello.
- Licencia MIT, pero el enlace de licencia apunta al repositorio NeuralOps en GitHub; conviene revisar los terminos del modelo base por separado.
- El ejemplo de la model card usa el identificador `Hooshaai/llava-qwen-0.5b-spectraformer-attention-scienceqa`, distinto del ID del repositorio (`tahamajs/...`); verificar antes de integrar.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-spectraformer-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de SpectraformerAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/spectraformer_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
