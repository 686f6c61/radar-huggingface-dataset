# tahamajs/llava-qwen-0.5b-regla-attention-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-regla-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor tahamajs dentro del proyecto NeuralOps. Su particularidad es que aplica una cirugia de atencion ("attention surgery") sobre 18 de las 24 capas del decodificador Qwen2, sustituyendo la atencion cuadratica estandar por un operador hibrido denominado ReGLAAttention (Refined Gated Linear Attention), mientras mantiene congelados el torre de vision SigLIP, el proyector multimodal y seis capas de anclaje cuadraticas.

El modelo esta ajustado y destilado sobre el subconjunto con imagenes del dataset ScienceQA, orientado a preguntas de tipo STEM que requieren razonamiento visual. El artefacto serializado pesa 402,31 MB en safetensors FP16, un 76,4 % menos que el modelo base completo (1,66 GB), lo que lo convierte en una pieza interesante para experimentar con operadores de atencion lineal en modelos multimodales pequenos y para desplegar VLM en hardware muy limitado.

Su relevancia actual es doble: por un lado, demuestra un flujo de trabajo reproducible de cirugia y destilacion de atencion sobre un VLM de 0,5B; por otro, sirve como caso de estudio empirico de la degradacion que introduce este tipo de compresion (38,75 % de exactitud frente al 63,75 % del profesor original en ScienceQA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-Interleave: torre de vision SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas con 18 capas sustituidas por ReGLAAttention (hibrida, 3:1) |
| Parametros totales | No disponible de forma explicita; el checkpoint deriva de Qwen2-0.5B (~0,5B en el decodificador) mas el torre de vision SigLIP congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se serializan en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, 840 tensores) + manifest `surgical_manifest.json` (schema `neuralops.surgery/v2`) |

Datos adicionales de arquitectura: dimension del decodificador D=1024, 16 cabezas de atencion con head_dim=64. Las capas con atencion cuadratica conservada son las indices 3, 7, 11, 15, 19 y 23. El torre de vision SigLIP tiene 27 capas y permanece congelado.

## Arquitectura y entrenamiento

El modelo parte de LLaVA-Interleave con backbone Qwen2-0.5B. La cirugia reemplaza el modulo `self_attn` en 18 de las 24 capas del decodificador por el operador `regla_attention` (familia `hybrid`, implementado en `neuralops/layers/hybrid/regla_attention.py`), manteniendo seis capas cuadraticas como anclaje y dejando intactos los MLP, los embeddings, el proyector multimodal y el torre de vision. El esquema de sustitucion se denomina `hybrid_3_1`.

El ajuste se realizo en dos etapas con destilacion de conocimiento (knowledge distillation) desde el modelo profesor, sumando 332 pasos de optimizacion (102 en la etapa 1 y 230 en la etapa 2) durante 120,2 segundos en una NVIDIA RTX 3090, con un pico de VRAM de 6823 MB. El dataset de evaluacion y ajuste es `derek-thomas/ScienceQA`, en su subconjunto con imagenes de tipo STEM. No se detallan en la informacion disponible la composicion completa del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en ingles.
- Respuesta a preguntas visuales de tipo STEM (ScienceQA), con seleccion de opcion entre alternativas.
- Razonamiento multimodal de un solo turno orientado a preguntas academicas con figura.
- Formato conversacional con plantilla de chat (`chat_template.json` incluido).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de audio.
- Capacidad multilingue limitada al ingles segun la metadata del modelo.

## Casos de uso

- Evaluacion de operadores de atencion lineal en VLMs: el checkpoint permite medir el impacto de sustituir atencion cuadratica por ReGLAAttention en un modelo de 0,5B, comparando directamente con el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` en el mismo benchmark.
- Investigacion academica sobre ScienceQA: util como linea base ligera para experimentos de destilacion o de ajuste fino en el subconjunto con imagenes de STEM, con un artefacto de solo 402 MB facil de versionar y reproducir.
- Despliegue en hardware de gama consumer con VRAM muy reducida: al ocupar un 76,4 % menos de disco que el base en FP16 y entrenar con un pico de 6823 MB en RTX 3090, es adecuado para prototipos en portatiles con GPU de 8 GB o menos.
- Pruebas de integracion con la libreria NeuralOps: el modelo sirve como referencia de carga mediante `neuralops.hub.load_surgeried_model` y del formato de manifest `neuralops.surgery/v2`, util para validar pipelines internos de cirugia de modelos.
- Docencia y divulgacion sobre cirugia de atencion: permite ilustrar de forma practica la diferencia entre capas cuadraticas de anclaje y capas hibridas, y el coste en exactitud de esa sustitucion.
- Analisis de robustez de VLM pequenos: su exactitud del 38,75 % frente al 63,75 % del profesor lo convierte en un caso de estudio sobre degradacion por compresion y sobre que preguntas STEM falla un VLM de este tamano.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el subconjunto con imagenes de ScienceQA, split de validacion:

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Exactitud (%) | 63,75 | 32,50 | 38,75 | +6,25 |
| Perplejidad | 2,45 | 14,87 | 3,20 | -11,67 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento consumio 6823 MB de pico en una RTX 3090, por lo que la inferencia en FP16 con batch pequeno deberia caber en GPUs consumer de 8-12 GB.
- GPU recomendadas: NVIDIA RTX 3090 (24 GB) usada en el entrenamiento; para inferencia son razonables RTX 3060/4060/4070 con 8-12 GB, y GPUs de datacenter como A100 o H100 aunque son sobredimensionadas para 0,5B.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 8 GB o mas en FP16; cabe tambien con folgadez en GPUs de 6 GB si se cuantiza (la cuantizacion no viene documentada).
- Opciones de despliegue: la documentada es la libreria NeuralOps (`neuralops.hub.load_surgeried_model`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; al no existir GGUF publicado, llama.cpp y Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-regla-attention-scienceqa` | ~0,5B en decodificador Qwen2 + SigLIP | No disponible | 38,75 % (autor, no verificado) | MIT | Hugging Face |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/profesor) | ~0,5B en decodificador Qwen2 + SigLIP | No disponible | 63,75 % (segun el autor) | No disponible en la informacion | Hugging Face |
| Alternativas de VLM pequenos (p. ej. otros LLaVA de 0,5-1B) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Exactitud limitada: 38,75 % en ScienceQA, casi 25 puntos por debajo del modelo base, lo que desaconseja su uso en produccion para responder preguntas STEM reales.
- Los artefactos son "delta weights" parciales (solo 18 capas de atencion mas layernorms); cargarlo requiere el modelo base o el pipeline de NeurosOps, no es un checkpoint autonomo en safetensors completo.
- Riesgo de alucinacion: como VLM de 0,5B con destilacion agresiva, es probable que genere respuestas plausibles pero incorrectas en preguntas visuales fuera de la distribucion de ScienceQA.
- Cobertura de idiomas: solo ingles; no se garantiza rendimiento en castellano ni otros idiomas.
- Longitud de contexto no documentada; no debe asumirse una ventana mayor que la del base.
- Licencia MIT, por lo que el uso comercial esta permitido, aunque el modelo base y la torre SigLIP pueden tener condiciones adicionales no detalladas en la ficha.
- La metrica de exactitud y la perplejidad estan marcadas como `verified: false`; son declaraciones del autor no auditadas por terceros.
- El repositorio tiene solo 36 descargas y 0 likes, con lo que hay poca evidencia comunitaria sobre su calidad o estabilidad.
- La libreria `neuralops` no es una libreria estandar de facto como `transformers`; verificar su mantenimiento y compatibilidad antes de integrarla en un pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-regla-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion ReGLAAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/regla_attention.py
- Licencia MIT en repo: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
