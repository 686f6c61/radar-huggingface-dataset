# SmallAICreator/MiniGPT3-22M

## Resumen

MiniGPT3-22M es un modelo de lenguaje de 27 millones de parámetros (16,5 millones no pertenecientes a embeddings) desarrollado desde cero por SmallAICreator (UltraLabs). Se trata de un modelo híbrido que combina capas Mamba2 con capas de atención tradicional, siguiendo el diseño de capas de NVIDIA Nemotron-H, lo que permite cargarlo con `transformers` (`NemotronHForCausalLM`) y ejecutarlo en llama.cpp sobre dispositivos móviles.

El modelo resuelve el problema de disponer de un generador de texto conversacional extremadamente ligero que pueda ejecutarse en hardware de consumo y teléfonos, sin dependencia de GPUs dedicadas. Es relevante por su enfoque de entrenamiento completo desde cero (37,7B tokens) sobre una arquitectura híbrida poco habitual en modelos de este tamaño, y por publicar pesos en safetensors y GGUF con licencia Apache 2.0.

La arquitectura emplea 24 capas con un patrón de 9 capas Mamba2, 3 capas de atención y 12 capas MLP con activación ReLU², sin codificación posicional explícita (el orden lo aportan las capas Mamba2). El contexto entrenado es de 2.048 tokens y el vocabulario de 16.384 tokens BPE byte-level, heredado de MiniGPT2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + atención (layout Nemotron-H) |
| Parámetros totales | 27.029.070 (21,8M reportados: 16,5M no-embedding + 5,2M embedding) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (entrenado) |
| Tipos de cuantización | F16 (GGUF publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (F16) |

## Arquitectura y entrenamiento

El modelo sigue el layout de capas de NVIDIA Nemotron-H con un patrón `M-M-*-M-M-M-*-M-M-M-*-M-` sobre 24 capas: 9 capas Mamba2, 3 capas de atención y 12 capas MLP con activación ReLU². La anchura es d_model 320, MLP 1280, Mamba2 con 10 cabezas de 64 dimensiones (estado 64) y atención con 5 cabezas de query y 1 de KV de 64 dimensiones. No hay codificación posicional: las capas Mamba2 aportan el orden secuencial y la atención opera sin positional encoding.

El preentrenamiento se realizó en JAX sobre 37,7B tokens: una primera sesión en TPU v5e-8 de Kaggle a LR pico (~36B tokens) y un decaimiento coseno hasta el 2% sobre 2× T4 (~1,7B tokens). La segunda mitad del decaimiento mezcla un conjunto de annealing de conocimiento y matemáticas (aritmética sintética, FineMath, MegaMath, WebInstructSub, Cosmopedia, Wikipedia, TinyStories y wikiHow). Se usaron los optimizadores Muon y AdamW. Posteriormente se aplicó SFT (489 pasos sobre smol-smoltalk 67%, Tulu 3 28%, respuestas destiladas 5% y un conjunto de identidad) y DPO (195 pasos sobre pares de preferencia Anthropic hh-rlhf).

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat `<|user|>…<|end|><|assistant|>…<|end|>`.
- Finalización de texto y continuación de pasajes (variante `pretrain-final`).
- Razonamiento básico y respuesta a preguntas simples de conocimiento general, con fiabilidad limitada.
- Fluidez destacada en predicción de siguiente palabra en contexto largo (LAMBADA), superior a modelos de tamaño similar.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).
- Ejecución en llama.cpp sobre teléfonos mediante el GGUF F16 (54,7 MB).

## Casos de uso

- Demos en dispositivo móvil: el GGUF F16 de 54,7 MB se carga en aplicaciones basadas en llama.cpp con soporte Nemotron-H (por ejemplo L-AI para Android), permitiendo generación de texto offline en teléfonos sin GPU dedicada.
- Experimentación e investigación sobre modelos pequeños: sirve como banco de pruebas para estudiar arquitecturas híbridas Mamba2-atención y técnicas de entrenamiento desde cero con presupuesto reducido.
- Generación de texto creativo breve: haikus, eslóganes, micro-relatos y textos cortos donde la fluidez local prima sobre el conocimiento factual.
- Completado de texto en editores y herramientas de escritura: la variante `pretrain-final` continúa pasajes con buena coherencia local gracias a su rendimiento en LAMBADA.
- Filtrado y clasificación ligera de texto: al ser un modelo conversacional minúsculo, puede adaptarse mediante fine-tuning a tareas de etiquetado simple en entornos con recursos mínimos.
- Educación y divulgación: demostrar el ciclo completo de preentrenamiento, SFT y DPO en un modelo de 22M parámetros que cabe en un teléfono, útil para cursos y tutoriales.
- Prototipado rápido de asistentes conversacionales: permite validar plantillas de chat y flujos de diálogo antes de escalar a modelos mayores, con coste computacional despreciable.

## Benchmarks y rendimiento

Resultados de lm-evaluation-harness 0.4.13, 0-shot, fp32, backend HF. El promedio usa arc_e acc_norm, arc_c acc_norm, hellaswag acc_norm, lambada_openai acc, piqa acc_norm y winogrande acc.

| Modelo | Cerebro (no-emb.) | ARC-E | ARC-C | HellaSwag | LAMBADA | PIQA | WinoGrande | Avg |
|---|---|---|---|---|---|---|---|---|
| MiniGPT3-22M `final` | 16,5M | 37,16 | 22,01 | 28,73 | 24,72 | 58,38 | 49,80 | 36,80 |
| MiniGPT3-22M `pretrain-final` | 16,5M | 36,28 | 22,27 | 28,84 | 26,30 | 57,89 | 49,17 | 36,79 |
| MiniGPT2-22M | 15,7M | 40,0 | 23,1 | 28,2 | 23,1 | 58,1 | 50,0 | 37,08 |
| TinyBrainBot-25M v4 base | 25,2M | 42,09 | 24,91 | 28,86 | 22,78 | 60,23 | 52,57 | 38,57 |
| TinyBrainBot-25M v5.1 base | 25,2M | 46,93 | 30,80 | 29,73 | 22,32 | 61,97 | 51,54 | 40,55 |

Para referencia de escala, Pythia-70M (~19M de cerebro) promedia 36,57 en las mismas seis tareas. MiniGPT3 destaca en LAMBADA (+3,5 sobre TinyBrainBot v4, +4,0 sobre v5.1 y +3,2 sobre MiniGPT2) con un cerebro aproximadamente 1,5 veces menor que el de TinyBrainBot.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB en F16 (54,7 MB de pesos GGUF); el modelo completo en fp32 ocupa aproximadamente 108 MB.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650) e incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en cualquier GPU consumer y en teléfonos de gama media mediante llama.cpp.
- Opciones de despliegue: `transformers` con `NemotronHForCausalLM`, llama.cpp (soporte `nemotron_h`), aplicaciones móviles basadas en llama.cpp (L-AI Android). Compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera generación en tiempo real incluso en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros (cerebro) | Contexto | Avg (6 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniGPT3-22M | 16,5M | 2.048 | 36,80 | Apache 2.0 | HF (safetensors + GGUF) |
| MiniGPT2-22M | 15,7M | no disponible | 37,08 | no disponible | HF |
| TinyBrainBot-25M v4 base | 25,2M | no disponible | 38,57 | no disponible | HF |
| TinyBrainBot-25M v5.1 base | 25,2M | no disponible | 40,55 | no disponible | HF |
| Pythia-70M | ~19M | no disponible | 36,57 | Apache 2.0 | HF |

MiniGPT3-22M ofrece un promedio competitivo con un cerebro más pequeño que TinyBrainBot, con ventaja clara en LAMBADA y fluidez de texto, pero por detrás en tareas de conocimiento y razonamiento (ARC, PIQA, WinoGrande).

## Limitaciones y advertencias

- Conocimiento del mundo muy limitado: es un modelo de 22M de parámetros que falla en hechos y aritmética.
- Riesgo alto de alucinación y de repetición en generaciones largas.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explícitamente su uso para respuestas que requieran fiabilidad.
- No apto para producción en tareas críticas: úsese para experimentación, demos en dispositivo e investigación sobre modelos pequeños.
- No dispone de tool calling ni de razonamiento multi-paso documentados, lo que limita su integración en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SmallAICreator/MiniGPT3-22M
- Perfil del autor (incluye MiniGPT2): https://huggingface.co/SmallAICreator
- TinyBrainBot-25M v4 base: https://huggingface.co/nkthebass/tinybrainbot-25m-v4-base
- TinyBrainBot-25M v5.1 base: https://huggingface.co/nkthebass/tinybrainbot-25m-v5.1-base
- Aplicación L-AI para Android: https://huggingface.co/SmallAICreator/L-AI-Android
