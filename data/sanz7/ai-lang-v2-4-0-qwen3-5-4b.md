# sanz7/ai-lang-v2.4.0-qwen3.5-4b

## Resumen

AI-Lang v2.4.0 Qwen3.5-4B es un modelo de lenguaje derivado de Qwen/Qwen3.5-4B mediante un ajuste fino con OPLoRA (una variante ortogonal de LoRA) y un sistema propietario denominado HSRM (router de enrutamiento con sonda CUDA Graph de latencia sub-milisegundo). Lo desarrolla el usuario sanz7 y se distribuye bajo licencia Apache 2.0. El modelo está orientado al razonamiento declarativo y a la resolución de problemas matemáticos y lógicos en un formato compacto de pasos etiquetados, con especial énfasis en evitar el olvido catastrófico del modelo base.

El checkpoint publicado es la fusión nativa en bfloat16 del adaptador OPLoRA sobre los pesos de Qwen3.5-4B, con 4.659.865.088 parámetros totales (aproximadamente 4,66 mil millones) y un tamaño de repositorio de 9,4 GB. Incluye además el adaptador ligero (81 MB), la sonda HSRM precompilada y una configuración de router bloqueada por SHA-256. El modelo se presenta como text-only: los módulos multimodales del modelo base (visual, vision_tower, audio_tower, embed_vision, embed_audio) se podan en memoria tras la carga para mantenerse por debajo de los 10 GB de VRAM en inferencia.

La relevancia actual del modelo radica en su enfoque híbrido: combina un modelo de lenguaje compacto con un kernel determinista de resolución simbólica (AI-Kernel) y un router de enrutamiento por voz (voi-routing), logrando mejoras medibles en benchmarks matemáticos (GSM8K, MATH-500, SVAMP) con respecto al modelo base y a un sistema multiagente de referencia, manteniendo simultáneamente el rendimiento en tareas de inteligencia general (MMLU, ARC-Challenge, BBH).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con fusión OPLoRA y router HSRM |
| Parametros totales | 4.659.865.088 (aprox. 4,66 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; el adaptador OPLoRA se distribuye en 81 MB; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado), adaptador OPLoRA (PEFT), hsrm_release.pt, locked_config.json |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer decoder-only, y se ajusta mediante OPLoRA, una variante de LoRA que impone ortogonalidad bilateral exacta en las 128 capas lineales del decoder (el autor reporta un error máximo de ortogonalidad max_rho_k = 2.667e-15 y una pérdida de validación en la fusión del 0,0 %). El resultado es un checkpoint fusionado en bfloat16 que conserva el comportamiento del modelo base (zero-forgetting) mientras incorpora el estilo de razonamiento declarativo del corpus de ajuste.

El entrenamiento se realiza sobre el corpus declarativo propio sanz7/ai-lang-v2.4.0-declarative-corpus (3.738 filas), complementado con GSM8K, MATH-lighteval y SVAMP. El sistema completo incorpora un router HSRM entrenado sobre un pool disjunto (Pool B, N=600) con AUROC fuera de muestra de 0,9006 y latencia de 0,1339 ms en CUDA Graph con batch 1. La innovación técnica principal es la combinación de un kernel determinista de resolución simbólica (AI-Kernel) con el modelo de lenguaje, enrutado por un clasificador ligero que decide cuándo delegar en el kernel y cuándo responder en lenguaje natural. El autor no documenta el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de las fuentes citadas.

## Capacidades

- Generación de texto y razonamiento declarativo en formato compacto de pasos etiquetados con línea final "Answer: <valor>".
- Resolución de problemas matemáticos de aritmética, álgebra y matemáticas de competición (GSM8K, MATH-500, SVAMP).
- Razonamiento lógico y resolución de grids lógicos (ZebraLogic), con rendimiento limitado en esta última categoría.
- Enrutamiento interno mediante HSRM para decidir entre respuesta en lenguaje natural y ejecución en el kernel simbólico determinista.
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: el sistema se describe como multi-agent (tag multi-agent) y soporta modos pure y kernel.
- Capacidades multilingües limitadas a inglés y coreano según la model card.
- Capacidades especiales: modo kernel con sandbox determinista AI-Kernel, sonda HSRM de latencia sub-milisegundo y comparación NL frente a kernel en la CLI.
- Capacidades de visión y audio: podadas en el checkpoint publicado; el modelo es text-only en la práctica.

## Casos de uso

- Resolución automática de problemas matemáticos en entornos educativos: el modelo genera pasos etiquetados compactos y una respuesta final verificable, lo que facilita la corrección automática y la trazabilidad del razonamiento.
- Evaluación de pipelines de razonamiento simbólico: integración del modo kernel para delegar en el sandbox determinista AI-Kernel problemas algebraicos, con latencias medidas de 0,1339 ms en el router y aceleraciones de hasta 4,23x frente a la línea base multiagente.
- Tutoría conversacional de matemáticas en inglés y coreano: el modelo mantiene el formato declarativo y evita relleno conversacional, adecuado para asistentes de estudio que requieren respuestas concisas y verificables.
- Generación de datos sintéticos de razonamiento: el corpus declarativo y el estilo de salida permiten generar trazas de razonamiento estructuradas para entrenar o evaluar otros modelos.
- Investigación sobre olvido catastrófico: el checkpoint fusionado con OPLoRA y las auditorías de paridad (MMLU 71,0 %, ARC-Challenge 94,5 %, BBH 65,3 %) sirven como referencia para estudiar técnicas de ajuste fino que preservan el rendimiento del modelo base.
- Despliegue en GPU de consumo para prototipado: con 8,44 GB de VRAM pico en BF16 sobre una RTX 5080, el modelo cabe en GPUs consumer de gama alta y permite experimentación local sin infraestructura dedicada.
- Enrutamiento adaptativo en sistemas multiagente: el router HSRM y la configuración bloqueada permiten construir sistemas que deciden dinámicamente entre un modelo de lenguaje y un solver simbólico según la consulta.

## Benchmarks y rendimiento

Resultados reportados por el autor en v2_4_0_release_eval.json, evaluados en una única RTX 5080 (VRAM pico 8,4432 GB, sin solapamiento de contaminación):

| Sistema | 3-Dom Math (N=260) | 5-Dom Overall (N=500) | SVAMP OOD (N=100) |
|---|---:|---:|---:|
| TextMAS NL (base Qwen NF4 ↔ base Gemma NF4) | 83,85 % | 84,40 % | 93,00 % (2.669,46 ms) |
| AI-Lang 2.2 | 76,54 % | 87,80 % | 87,00 % |
| AI-Lang 2.4.0 Pure | 84,62 % | 91,80 % | 90,00 % |
| AI-Lang 2.4.0 +Kernel | 85,77 % | 92,40 % | 90,00 % |

Resultados por dominio (+Kernel frente a TextMAS NL): GSM8K 89,0 % (Pure 90,0 %, TM 93,0 %), MATH-500 78,0 % (Pure 74,0 %, TM 71,0 %), VR Mix 93,3 % (TM 90,0 %), Task1B-Solve 99,2 % (6,01x) y Task1B-Relay 100,0 % (44,3 B de transmisión frente a TM 70,0 % @ 725,6 B).

Auditoría de paridad de olvido cero (merge_parity_audit.json): MMLU 71,0 %, ARC-Challenge 94,5 %, BBH 65,3 %, con media macro de 76,94 % (+7,78 %p sobre la base 69,17 %) y 0,00 % de tokens de control espurios. La sonda HSRM reporta cv_oof_auroc = 0,9006 y latencia CUDA Graph B=1 de 0,1339 ms.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,85–8,44 GB en BF16 nativo (VRAM pico medida de 8,4432 GB en RTX 5080), gracias a la poda en memoria de los módulos multimodales.
- GPU recomendadas: RTX 5080 (validada por el autor), RTX 4090, A100 y H100 por holgura de VRAM; cualquier GPU con al menos 10 GB de VRAM en BF16.
- Cabe en GPU consumer: sí, en RTX 5080 y RTX 4090; en GPUs de 8 GB no cabe en BF16 sin cuantización adicional, que no está documentada.
- Opciones de despliegue: transformers con AutoModelForCausalLM, PEFT para cargar solo el adaptador OPLoRA (81 MB) sobre Qwen/Qwen3.5-4B, y la CLI ai-lang-demo del repositorio GitHub. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la sonda HSRM reporta 0,1339 ms por inferencia en CUDA Graph con batch 1; el resto de latencias end-to-end no está documentado de forma agregada.
- Advertencia de despliegue: en GPUs WSL2 con WDDM no debe configurarse PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-Lang v2.4.0 Qwen3.5-4B | 4,66 B | no disponible | 5-Dom 92,40 % (+Kernel); MMLU 71,0 % | Apache 2.0 | Hugging Face + GitHub |
| Qwen/Qwen3.5-4B (base) | 4 B aprox. | no disponible | Base de referencia; macro MMLU/ARC/BBH 69,17 % | según modelo base | Hugging Face |
| TextMAS NL (Qwen NF4 ↔ Gemma NF4) | sistema multiagente | no disponible | 5-Dom 84,40 %; SVAMP 93,00 % | no disponible | no disponible |

La comparativa se limita a los sistemas reportados por el autor en la model card; no se dispone de datos independientes de terceros ni de otros modelos de 4 B comparables en la información proporcionada.

## Limitaciones y advertencias

- En WildEval/ZebraLogic (N=80) el modo Pure alcanza 38,75 % (+6,25 %p sobre TextMAS NL 32,50 %), pero el modo +Kernel cae a 26,25 % (0,46x wall) porque la síntesis en Python perjudica los puzzles de grid lógico no algebraicos.
- El modelo es text-only en la práctica: los módulos de visión y audio del modelo base se podan en memoria, por lo que no deben esperarse capacidades multimodales.
- Idiomas soportados limitados a inglés y coreano; no se documenta soporte de castellano ni de otros idiomas.
- No se documenta la longitud de contexto efectiva del checkpoint fusionado, lo que impide planificar despliegues con ventanas largas.
- Riesgo de alucinación no cuantificado en la información disponible; el formato declarativo reduce el relleno pero no garantiza la corrección de los pasos intermedios.
- Sesgos conocidos: no documentados por el autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-4B y hereda las condiciones de dicho modelo base, que deben verificarse por separado.
- En GPUs WSL2 con WDDM no debe activarse PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validación comunitaria independiente de los resultados reportados.
- Los benchmarks son autoinformados por el autor y evaluados en una única GPU; no se han replicado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sanz7/ai-lang-v2.4.0-qwen3.5-4b
- GitHub v2.4.0: https://github.com/SYLforge/ai-lang/releases/tag/v2.4.0
- Repositorio GitHub: https://github.com/SYLforge/ai-lang
- Corpus declarativo: https://huggingface.co/sanz7/ai-lang-v2.4.0-declarative-corpus
- Receptor Gemma-4 GPU-PLE OPLoRA: https://huggingface.co/sanz7/ai-lang-v2.4.0-gemma4-e4b-oplora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
