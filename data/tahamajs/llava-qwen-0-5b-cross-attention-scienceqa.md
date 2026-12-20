# tahamajs/llava-qwen-0.5b-cross-attention-scienceqa

## Resumen
`tahamajs/llava-qwen-0.5b-cross-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una cirugia de atencion (attention surgery) y destilacion de conocimiento. Lo publica el autor tahamajs dentro del proyecto NeuralOps, una libreria experimental orientada a intervenir capas de atencion en modelos preentrenados. El modelo sustituye el mecanismo de self-attention por multi-head cross-attention con LoRA en 18 de las 24 capas del decoder Qwen2, manteniendo congelados el vision tower SigLIP, el proyector MLP de dos capas y seis capas ancla cuadraticas.

El modelo resuelve una pregunta de investigacion concreta: hasta que punto se puede comprimir y reestructurar la atencion de un VLM pequeno (Qwen2 de 0.5B con decoder de 24 capas, dimension 1024 y 16 cabezas) sin perder demasiada capacidad en tareas de razonamiento visual. Se evalua sobre el subconjunto con imagen de ScienceQA (split de validacion), donde alcanza un 38.75 % de accuracy tras la destilacion, frente al 32.50 % previo a la destilacion y el 63.75 % del teacher.

Su relevancia actual es mas metodologica que de rendimiento bruto: el artefacto pesa 407.79 MB en safetensors FP16 (un 76 % menos que el base de 1.66 GB) y documenta de forma reproducible el pipeline de destilacion offline en una RTX 3090 de 24 GB, con 244 pasos de optimizacion en 120.5 segundos. Es util para quien investiga tecnicas de compresion, attention surgery o distillation de VLMs pequenos, no como modelo de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: vision tower SigLIP congelado (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con cross-attention + LoRA en 18/24 capas |
| Parametros totales | no disponible (modelo base de 0.5B; el artefacto guarda solo deltas quirurgicos de 407.79 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) mas JSON de manifiesto, config y tokenizer |

## Arquitectura y entrenamiento
El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM con vision tower SigLIP congelado, proyector MLP de dos capas y decoder Qwen2 de 24 capas con dimension 1024, 16 cabezas y head_dim 64. La intervencion NeuralOps aplica `cross_attention` (multi-head cross-attention con LoRA) sobre 18 de las 24 capas del decoder segun el esquema `hybrid_3_1`, dejando seis capas ancla cuadraticas en los indices `[3, 7, 11, 15, 19, 23]`. Se modifican y guardan las `self_attn` de esas 18 capas mas los layernorms del decoder; permanecen congelados el vision tower (27 capas), el proyector multimodal, los MLP del decoder y los embeddings.

El entrenamiento se realiza mediante destilacion de conocimiento usando la arquitectura de cache offline de representaciones de NeuralOps, con 0 MB de VRAM dedicada al teacher en GPU. El proceso consta de 244 pasos (95 en Stage 1 y 149 en Stage 2), dura 120.5 segundos y alcanza un pico de 17 315 MB de VRAM en una NVIDIA GeForce RTX 3090 de 24 GB. El dataset de evaluacion y ajuste es `derek-thomas/ScienceQA`, en concreto el subconjunto con imagen del split de validacion. No se documenta en la informacion disponible el numero de tokens de entrenamiento ni la composicion completa del dataset, ni si se aplico RLHF o DPO.

## Capacidades
- Generacion de texto condicionada por imagen en tareas de pregunta-respuesta visual (image-text-to-text).
- Razonamiento visual sobre preguntas STEM con soporte de imagen, orientado al dominio ScienceQA.
- Conversacion multi-turno basica mediante plantilla de chat (`chat_template.json` incluido en el repo).
- Procesamiento multimodal con preprocesador de imagen configurado (`preprocessor_config.json`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a QA visual de un solo turno.
- Capacidades multilingues: limitadas a ingles.
- Capacidades especiales: no se documentan modos de thinking, audio ni video.

## Casos de uso
- Investigacion en attention surgery: usar el checkpoint como referencia reproducible para comparar variantes de atencion (cross-attention, linear attention, etc.) sobre el mismo backbone LLaVA-Qwen-0.5B y el mismo split de ScienceQA.
- Experimentos de destilacion offline: reproducir el pipeline de cache de representaciones con 0 MB de VRAM de teacher en una unica RTX 3090, util para laboratorios con hardware limitado.
- Prototipado academico de VQA STEM: validar rapidamente hipotesis sobre razonamiento visual en preguntas de ciencias con imagen, aceptando el techo de accuracy del 38.75 %.
- Benchmark de compresion de modelos: emplear el artefacto de 407.79 MB (frente a 1.66 GB del base, -76 %) como caso de estudio de reduccion de huella en disco para despliegues edge.
- Ensenanza de tecnicas de LoRA y cross-attention: el manifiesto quirurgico (`surgical_manifest.json`) y la config detallan exactamente que capas se modificaron, lo que facilita su uso como material didactico.
- Base para fine-tuning especifico de dominio: al estar bajo licencia MIT y con el vision tower congelado, se puede reentrenar solo el bloque de atencion modificado para tareas STEM concretas sin tocar el resto del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imagen, split de validacion:

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63.75 | 32.50 | 38.75 | +6.25 |
| Perplexity | 2.45 | 4.26 | 1.00 | -3.26 |

Telemetria de entrenamiento declarada: 244 pasos (95 Stage 1, 149 Stage 2), 120.5 s de duracion, pico de 17 315 MB de VRAM en RTX 3090 (24 GB), timestamp 2026-11-11T05:33:12Z. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base LLaVA-Qwen-0.5B en FP16 ronda 1-2 GB, y el artefacto quirurgico pesa 407.79 MB en disco.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM deberia poder cargar el modelo base en FP16; el autor uso una RTX 3090 (24 GB) para el entrenamiento.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4070 y superiores; no se documenta prueba concreta.
- Opciones de despliegue: la model card solo documenta la API `neuralops.hub.load_surgeried_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-cross-attention-scienceqa` | base 0.5B (artefacto 407.79 MB) | no disponible | 38.75 % accuracy en ScienceQA (imagen, val) | MIT | Hugging Face |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | 0.5B | no disponible | teacher 63.75 % en el mismo split | no disponible en la informacion | Hugging Face |
| Otros VLM pequenos (p. ej. variantes LLaVA-Phi, TinyLLaVA) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva; no se dispone de datos de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Accuracy baja: 38.75 % en ScienceQA con imagen, muy por debajo del teacher (63.75 %) y lejos de un uso fiable en produccion.
- Perplexity de 1.00 declarada por el autor resulta sospechosamente baja y no verificada; conviene tratarla con cautela.
- Solo ingles: no hay soporte multilingue documentado.
- Dominio restringido: entrenado y evaluado unicamente en ScienceQA; el rendimiento fuera de STEM con imagen es desconocido.
- Artefacto quirurgico, no modelo autonomo: el repo contiene solo deltas de atencion y metadatos; requiere cargar el base `llava-hf/llava-interleave-qwen-0.5b-hf` y la libreria `neuralops` para funcionar.
- Dependencia de una libreria experimental (`neuralops`) con API propia; no hay integracion documentada con ecosistemas estandar (transformers, vLLM).
- Riesgo de alucinacion propio de modelos de 0.5B con vision: no se han publicado evaluaciones de fidelidad factual.
- Sesgos: no se documentan analisis de sesgo; el modelo hereda los del base y del dataset ScienceQA.
- Licencia MIT permisiva para uso comercial, pero el estado experimental y el bajo rendimiento desaconsejan su uso en produccion.
- El repo tiene 76 descargas y 0 likes; no hay evidencia de validacion por terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-cross-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de cross-attention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/cross_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
