# RenaissanceLabsEU/hemma-gemma-4-12b-v0.5

## Resumen

`hemma-gemma-4-12b-v0.5` es un ajuste fino orientado al sueco del modelo instructivo `google/gemma-4-12B-it`, desarrollado conjuntamente por NAISS y Renaissance Labs dentro de la serie de post-entrenamiento sueca "Hemma". El modelo parte de una arquitectura transformer multimodal (etiqueta `gemma4_unified`, pipeline `image-text-to-text`) con 11.959.730.224 parámetros, y su objetivo es mejorar el rendimiento en tareas del sector público sueco: generación con recuperación aumentada (RAG) sobre documentos reales con citas verificables, reescritura en *klarspråk* (lenguaje claro administrativo), análisis de tablas presupuestarias municipales, selección de herramientas, rechazo de inyección de prompts y reconocimiento de entidades nombradas estructurado.

La innovación metodológica principal es que no aplica SFT previo: entrena directamente con GRPO on-policy (RLVR) desde el checkpoint instructivo, bajo la hipótesis de que el SFT degrada la gramaticalidad base y la calibración de NER en checkpoints ya bien alineados. El entrenamiento se realizó con LoRA (r=16) durante 500 pasos en una única NVIDIA H200 (3,68 GPU-h en Berzelius), con recompensas verificables procedentes de entornos RL suecos deterministas.

Es relevante ahora porque demuestra que el RL con recompensas verificables sobre un modelo base fuerte puede producir mejoras grandes en tareas concretas de dominio (por ejemplo, +20,32 puntos MCC en `skolprov`) con un coste de cómputo muy bajo. La licencia es Gemma Terms of Use y los idiomas declarados son sueco e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta `gemma4_unified`; pipeline `image-text-to-text`) |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; repo de 24,0 GB) |
| Idiomas soportados | sueco (sv), inglés (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-12B-it |
| Biblioteca | transformers |
| Metodo de ajuste | GRPO on-policy (RLVR), LoRA r=16, beta=0,04, lr=1,5e-6, 500 pasos, G=4 |
| Computo de entrenamiento | 1× NVIDIA H200, 3,68 GPU-h (Berzelius) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-4-12B-it`, un transformer multimodal que acepta entradas de imagen y texto (pipeline `image-text-to-text`). No se detalla en la información disponible el número de capas, la dimensión oculta, el mecanismo de atención ni la longitud de contexto nativa del modelo base. Los pesos se distribuyen en safetensors en precisión BF16 tras fusionar el adaptador LoRA.

El entrenamiento es un caso de RLVR (reinforcement learning with verifiable rewards) directo sobre el checkpoint instructivo, sin fase SFT. Se usaron entornos RL suecos deterministas: `RenaissanceLabsEU/svenska-agency-rl-v1` (7 entornos que cubren RAG sueco con citas `[källa: Dokument X]`, comprobaciones de cero números alucinados y abstención, reescritura en *klarspråk*, restricciones de cartas de agencias públicas, análisis de tablas presupuestarias municipales, selección de herramientas y rechazo de inyección de prompts, NER estructurado del sector público y discriminación gramatical) y `naiss-se/svenska-rl` (43 entornos regulatorios y del sector público: Förvaltningslagen, LOU, Skatt, HR). Se añadió un `CascadeRLJudge` con compuerta conformal y un bonus de calidad de +0,35. Hiperparámetros: G=4, beta=0,04, LoRA r=16, lr=1,5e-6, 500 pasos, una H200.

## Capacidades

- Generación de texto conversacional en sueco e inglés.
- Procesamiento de entradas imagen-texto (heredado del pipeline `image-text-to-text` del modelo base).
- RAG con documentos reales y citas verificables en formato `[källa: Dokument X]`.
- Comprobación de abstención y control de números alucinados (entrenado explícitamente para ello).
- Reescritura en *klarspråk* (lenguaje claro administrativo sueco).
- Análisis de tablas presupuestarias municipales.
- Selección de herramientas (tool selection) y rechazo de inyección de prompts.
- Reconocimiento de entidades nombradas (NER) estructurado del sector público.
- Discriminación gramatical del sueco.
- Razonamiento multi-paso verificado (puzles tipo zebra, instrucciones multi-IFEval).
- Traducción inglés-sueco (evaluado en flores-en-sv y wmt24pp-en-sv).
- No se menciona explícitamente soporte de modo "thinking" ni etiquetas think en la información disponible.

## Casos de uso

- Atención al ciudadano en agencias públicas suecas: el modelo está entrenado sobre Förvaltningslagen y restricciones de cartas de agencias, por lo que puede redactar respuestas administrativas ajustadas a la normativa y al estilo *klarspråk*.
- RAG documental con trazabilidad: genera respuestas citando `[källa: Dokument X]` y ha sido entrenado con comprobaciones de abstención y cero números alucinados, lo que lo hace adecuado para asistentes sobre normativa y expedientes.
- Análisis de presupuestos municipales: interpreta tablas presupuestarias y extrae conclusiones estructuradas, una de las tareas incluidas en los entornos de entrenamiento.
- Reescritura administrativa: convierte textos técnicos o jurídicos en lenguaje claro (*klarspråk*) para comunicaciones oficiales.
- Extracción de entidades en documentos del sector público: NER estructurado sobre textos administrativos suecos.
- Asistentes con tool calling y defensa frente a inyección de prompts: útil en despliegues donde el modelo debe elegir herramientas y rechazar instrucciones maliciosas embebidas en documentos.
- Traducción EN→SV en contextos institucionales: resultados evaluados en flores-en-sv (68,27 few-shot) y wmt24pp-en-sv (61,78 few-shot).
- Razonamiento lógico y puzles: `zebra-puzzles-easy-sv` con 90,64 en few-shot, útil para tareas de deducción estructurada.

## Benchmarks y rendimiento

Resultados en EuroEval Swedish (media global de 27 tareas: 57,21). Comparativa en tareas core few-shot frente al modelo base:

| Benchmark (few-shot) | google/gemma-4-12B-it | hemma-gemma-4-12b-v0.5 | Delta |
|---|---:|---:|---:|
| `skolprov` (MCC) | 45,59 | 65,91 | +20,32 |
| `scala-sv` (MCC) | 59,78 | 62,16 | +2,38 |
| `swerec` (MCC) | 78,96 | 80,00 | +1,04 |
| `multi-wiki-qa-sv` (F1) | 76,35 | 77,20 | +0,85 |
| `suc3` (Micro-F1) | 78,58 | 75,37 | -3,21 |
| `swedn` (chrF3++) | 38,73 | 36,64 | -2,09 |

Otros resultados destacados en EuroEval Swedish:

| Tarea | Resultado |
|---|---:|
| `multi-ifeval-sv` (0-shot) | 85,60 |
| `ragtruth-sv` tasa de alucinación (0-shot, menor es mejor) | 0,64 % |
| `zebra-puzzles-easy-sv` (few-shot / 0-shot) | 90,64 / 80,27 |
| `flores-en-sv` (few-shot / 0-shot) | 68,27 / 62,74 |
| `wmt24pp-en-sv` (few-shot / 0-shot) | 61,78 / 52,10 |
| `winogrande-sv` (few-shot / 0-shot) | 48,70 / 40,27 |
| `swedish-facts` (few-shot / 0-shot) | 28,90 / 25,82 |

## Requisitos de hardware

- VRAM estimada: en BF16, los 11,96 B de parámetros requieren aproximadamente 24 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 40-48 GB para inferencia cómoda en BF16.
- Cuantización: el repo publica únicamente safetensors BF16 (24,0 GB); no se ofrecen GGUF ni cuantizaciones oficiales, aunque pueden generarse con herramientas externas.
- GPU recomendadas: A100 40/80 GB, H100, H200 (usada en entrenamiento). En consumer, una RTX 4090 (24 GB) queda justa en BF16 y requeriría cuantización o descarga parcial a CPU.
- Opciones de despliegue: transformers (código de ejemplo en la model card); no se confirma compatibilidad explícita con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hemma-gemma-4-12b-v0.5 | 11,96 B | no disponible | Post-entrenamiento RLVR en sueco | Gemma Terms of Use | Hugging Face |
| google/gemma-4-12B-it | ~12 B | no disponible | Instructivo multimodal base | Gemma Terms of Use | Hugging Face |
| Modelos suecos especializados alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es contra su propio modelo base: gana en `skolprov` (+20,32 MCC), `scala-sv`, `swerec` y `multi-wiki-qa-sv`, pero retrocede en `suc3` (-3,21) y `swedn` (-2,09). No se dispone de datos de otros modelos suecos comparables en la información proporcionada.

## Limitaciones y advertencias

- Especializado en sueco: el rendimiento en inglés u otros idiomas no está evaluado y probablemente sea inferior al del modelo base.
- Regresiones medidas: pierde 3,21 puntos en `suc3` y 2,09 en `swedn` respecto al base, lo que sugiere cierto coste en tareas de comprensión y normalización.
- Conocimiento factual limitado: `swedish-facts` obtiene 28,90 few-shot y 25,82 0-shot, valores bajos que indican riesgo de respuestas incorrectas sobre hechos.
- Razonamiento débil en `winogrande-sv` (48,70 few-shot), cerca del azar.
- Riesgo de alucinación: aunque `ragtruth-sv` reporta 0,64 %, el modelo puede inventar contenido fuera de los entornos entrenados; la abstención solo está garantizada en el formato de citas para el que fue entrenado.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de desplegar en producción.
- Contexto máximo no documentado: no se puede garantizar el comportamiento en ventanas largas.
- Modelo recién publicado (0 descargas, 0 likes): sin validación independiente de la comunidad.
- El ajuste se hizo con LoRA fusionado; no se publican adaptadores separados ni recetas reproducibles completas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RenaissanceLabsEU/hemma-gemma-4-12b-v0.5
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset de entornos RL: https://huggingface.co/datasets/RenaissanceLabsEU/svenska-agency-rl-v1
- Dataset de entornos RL (NAISS): https://huggingface.co/datasets/naiss-se/svenska-rl
- Logs de ejecución: https://learn.renaissancelabs.eu/runs/gemma-4-12b-sv-hemma-v0.5-s3c-rl/
- Leaderboard EuroEval Swedish: https://euroeval.com/leaderboards/swedish
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
