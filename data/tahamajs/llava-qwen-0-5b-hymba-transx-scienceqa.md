# tahamajs/llava-qwen-0.5b-hymba-transx-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-hymba-transx-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una técnica de "attention surgery" y destilación de conocimiento implementada en la librería NeuralOps. El autor, tahamajs, sustituye las capas de auto-atención cuadrática de 18 de las 24 capas del decodificador Qwen2 por bloques híbridos `HymbaTransXBlock` (familia SSM), manteniendo congelados el vision tower SigLIP, el proyector MLP y 6 capas de anclaje cuadráticas.

El modelo está especializado en razonamiento visual STEM sobre el dataset ScienceQA y se distribuye como un delta quirúrgico comprimido de 296,11 MB (frente a los 1,66 GB del base en FP16, un 82,6 % menos). Es relevante como ejemplo reproducible de compresión de VLMs mediante sustitución de atención por modelos de espacio de estados, con telemetría de entrenamiento completa y evaluación empírica declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA Interleave (SigLIP vision tower + MLP projector + decodificador Qwen2 de 24 capas) con 18/24 capas sustituidas por `HymbaTransXBlock` (SSM híbrido, esquema `hybrid_3_1`) |
| Parametros totales | No disponible (base Qwen2-0.5B; checkpoint delta de 296,11 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP16 safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) + manifiesto JSON |
| Libreria | `neuralops` |
| Dimension del decodificador | D=1024, H=16 cabezas, head_dim=64 |
| Capas de anclaje cuadraticas | 6 (índices 3, 7, 11, 15, 19, 23) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina un vision tower SigLIP congelado de 27 capas, un proyector MLP de 2 capas y un decodificador Qwen2 de 24 capas. La intervención quirúrgica reemplaza las capas `self_attn` de 18 de las 24 capas por bloques `HymbaTransXBlock`, un híbrido de transformer diferencial y modelo de espacio de estados (SSM) con patrón `hybrid_3_1`. Se conservan 6 capas de atención cuadrática como anclas y se congelan el vision tower, el proyector, los MLP del decodificador y los embeddings. También se entrenan los layernorms del decodificador.

El ajuste se realizó mediante destilación de conocimiento offline con caché de representaciones (NeuralOps Offline Representation Caching Architecture, §21.1), en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM del profesor. Se ejecutaron 16 pasos de optimización (5 en Stage 1 y 11 en Stage 2) en 121,8 segundos, con un pico de VRAM de 21.465 MB. El dataset de evaluación y ajuste es `derek-thomas/ScienceQA`, subconjunto STEM con imágenes.

## Capacidades

- Generación de texto condicionada a imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de razonamiento STEM (ScienceQA).
- Formato conversacional con plantilla de chat (`chat_template.json`).
- Procesamiento de imágenes mediante preprocesador SigLIP.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de tool calling, agentes, modo thinking ni audio.

## Casos de uso

- Evaluación de técnicas de compresión de VLMs: el checkpoint sirve como referencia reproducible para medir la pérdida de precisión al sustituir atención por SSM en 18 de 24 capas, con delta declarado de +3,13 % de accuracy tras destilación respecto al estado pre-KD.
- Investigación en atención híbrida: permite estudiar el efecto de mantener 6 capas cuadráticas de anclaje frente a un reemplazo completo, útil para diseñar arquitecturas eficientes en memoria.
- Despliegue en entornos con VRAM limitada: el artefacto de 296,11 MB (82,6 % menor que el base FP16) facilita pruebas en GPUs de consumo como la RTX 3090 usada en el entrenamiento.
- Prototipado de asistentes educativos STEM en inglés: responde preguntas de ciencias con imagen asociada sobre el dominio ScienceQA.
- Benchmarking de pipelines de destilación offline: la telemetría completa (pasos, duración, VRAM pico) permite reproducir y comparar configuraciones de NeuralOps.
- Integración en pipelines de investigación con la API `neuralops.hub.load_surgeried_model` para cargar checkpoints quirúrgicos de forma modular.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados):

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) — ScienceQA (image-bearing STEM, validation) | 63,75 | 38,12 | 41,25 | +3,13 |
| Perplexity — ScienceQA (image-bearing STEM, validation) | 2,45 | 2.206,83 | 3,29 | -2.203,54 |

## Requisitos de hardware

- Entrenamiento documentado en NVIDIA GeForce RTX 3090 (24 GB), con pico de 21.465 MB de VRAM.
- El artefacto serializado ocupa 296,11 MB en FP16, por lo que la inferencia cabe holgadamente en GPUs de consumo (RTX 3090, RTX 4090, RTX 3090 Ti, A100, H100).
- No se dispone de estimaciones de VRAM de inferencia completas ni de latencia/throughput declaradas.
- Opciones de despliegue: la model card solo documenta la API `neuralops.hub.load_surgeried_model`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-hymba-transx-scienceqa` | Delta 296,11 MB sobre Qwen2-0.5B | No disponible | 41,25 % accuracy (autor) | MIT | HF (39 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B | No disponible | 63,75 % (teacher baseline declarado) | No disponible | HF |
| Otros VLMs de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La accuracy final (41,25 %) es sustancialmente inferior al teacher baseline (63,75 %), con una caída de 22,5 puntos porcentuales.
- Solo soporta inglés y está especializado en ScienceQA; el rendimiento fuera de ese dominio no está documentado.
- Los resultados no están verificados (`verified: false`) y proceden del propio autor.
- El checkpoint es un delta quirúrgico: requiere la librería `neuralops` y el modelo base para su carga, no es un paquete autónomo estándar de transformers.
- Licencia MIT, pero el enlace de licencia apunta al repositorio NeuralOps; conviene revisar los términos del modelo base antes de uso comercial.
- No se documentan sesgos, riesgo de alucinación ni límites de contexto; al ser un modelo de 0,5B, el riesgo de alucinación es alto.
- Solo 39 descargas y 0 likes: ecosistema muy reducido, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-hymba-transx-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del bloque SSM: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/hymba_transx.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
