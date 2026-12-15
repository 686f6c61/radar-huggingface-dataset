# wilsonfwang/dito-hss-jamba2-3b

## Resumen

DiTo-HSS (Jamba2-3B LoRA, v1.1) es un adaptador LoRA de bajo rango sobre el modelo base `ai21labs/AI21-Jamba2-3B` desarrollado por wilsonfwang, Zhao y Liu (WI 2026), especializado en diarización de hablantes en textos literarios de contexto largo y atribución de citas mediante "token-grounded hybrid state spaces". El modelo resuelve el problema de identificar qué personaje pronuncia cada cita en novelas, un reto clásico de PLN literario donde los métodos basados en ventanas cortas pierden coherencia global.

El adaptador añade 34 tokens especiales de hablante (`[SP_000001]`–`[SP_000033]` y `[SP_UNKNOWN]`) con embeddings explícitamente entrenables, y genera asignaciones estructuradas `[Q1]:[SP_######]` sobre ventanas de hasta 1.024 tokens. Se apoya en la arquitectura híbrida Transformer–Mamba SSM de Jamba2-3B, que combina atención clásica con capas de espacio de estados para manejar contexto largo con menor coste computacional. Es relevante porque demuestra que un adaptador LoRA pequeño (repo de 0,8 GB) puede superar el 82% de precisión agregada en atribución de citas sobre novelas completas sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Transformer–Mamba SSM (base AI21-Jamba2-3B) + adaptador LoRA |
| Parametros totales | No disponible (base Jamba2-3B: ~3.000 M; adaptador LoRA r=16) |
| Parametros activos | No disponible |
| Longitud de contexto | Ventanas de evaluación de hasta 1.024 tokens (contexto nativo de Jamba2-3B no especificado en la ficha) |
| Tipos de cuantizacion | bf16 (entrenamiento e inferencia de referencia); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA + tokenizer redimensionado) |

## Arquitectura y entrenamiento

El modelo parte de AI21-Jamba2-3B, una arquitectura híbrida que intercala bloques de atención Transformer con capas Mamba (SSM) para reducir el coste de atención en secuencias largas. Sobre esa base se aplica un LoRA en `bf16` con rango `r=16` y `lora_alpha=32`, junto con embeddings entrenables para 34 tokens de hablante añadidos al vocabulario. La adaptación sigue un esquema de dos etapas denominado Speaker Token Injection (STI) con consolidación de alias sin gold y generación estructurada `[Q1]:[SP_######]` sobre ventanas de hasta 1.024 tokens.

El entrenamiento usa una mezcla de 35% PDNC y 65% Silver98, excluyendo las cuatro novelas de evaluación. Se aplican varias técnicas de aumento: randomización dinámica de tokens de hablante, dropout del 50% de cláusulas de atribución interiores para forzar cadenas implícitas de turnos de palabra, corrupción de historial rival y una pérdida de ranking rival con margen (`weight = 0.08`). La evaluación emplea consolidación de alias v2 sin gold (emparejamiento por género de pronombres, fusión de títulos de rol, propagación de alias exactos) y votación por permutación en 3 pasadas con arranque de arrastre causal (`conf >= 0.75`). Esta versión v1.1 difiere del manuscrito WI 2026 original, que usaba QLoRA de 4 bits y obtenía 82,6% global / 75,4% no explícito.

## Capacidades

- Diarización de hablantes en textos literarios: identifica qué personaje pronuncia cada cita marcada con `[Q#]`.
- Atribución de citas explícitas e implícitas (turnos de palabra sin verbo de habla).
- Generación estructurada de asignaciones `[Q#]:[SP_######]` en un único forward pass.
- Manejo de contexto largo mediante ventanas de hasta 1.024 tokens con arrastre causal entre ventanas.
- Consolidación de alias de personajes (nombres, pronombres, títulos de rol).
- Capacidad de marcar hablantes no resolubles con `[SP_UNKNOWN]`.
- Solo inglés; no se documentan capacidades multilingües, de código, matemáticas, visión, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Análisis literario automatizado: procesar novelas completas para construir grafos de diálogo entre personajes, usando las ventanas de 1.024 tokens y la consolidación de alias para mantener coherencia entre capítulos.
- Extracción de guiones y adaptaciones: convertir prosa narrativa en guiones estructurados con hablante asignado por réplica, aprovechando la salida `[Q#]:[SP_######]`.
- Sistemas de audiolibros con voces diferenciadas: asignar cada cita a un personaje para dirigir la síntesis de voz por hablante.
- Investigación en PLN literario: reproducir y comparar resultados sobre el corpus PDNC con un checkpoint ligero (0,8 GB) sobre Jamba2-3B.
- Detección de estilo narrativo: analizar la proporción de atribuciones explícitas frente a implícitas por autor o novela como señal estilométrica.
- Búsqueda y recuperación de citas: indexar citas por personaje para motores de búsqueda semántica sobre obras literarias.
- Herramientas editoriales: asistir a editores en la revisión de coherencia de diálogos y atribuciones en manuscritos.

## Benchmarks y rendimiento

Evaluación sobre las 4 novelas retenidas de PDNC (semilla 42), modelo único en forward-only sobre ventanas de hasta 1.024 tokens:

| Novela | Ocurrencias con anclaje | No explícitas |
|---|---|---|
| `AlicesAdventuresInWonderland` | 95,61% (1.155 / 1.208) | 85,65% |
| `TheManWhoWasThursday` | 92,02% (1.130 / 1.228) | 85,45% |
| `TheSignOfTheFour` | 84,71% (554 / 654) | 81,36% |
| `AHandfulOfDust` | 74,93% (2.666 / 3.558) | 70,12% |
| **Agregado ocurrencias** | **82,81%** (5.505 / 6.648) | **73,98%** (3.005 / 4.062) |
| **Agregado explícitas** | **96,67%** (2.498 / 2.584) | — |
| **Citas únicas agregadas** | **83,18%** (3.002 / 3.609) | — |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa ~0,8 GB en disco; el modelo base Jamba2-3B en `bf16` requiere aproximadamente 6–7 GB de VRAM (no confirmado en la ficha).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para `bf16`; A100, H100 o RTX 4090 ofrecen margen amplio.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090 y GPUs con 8 GB o más (dato no verificado en la ficha).
- Opciones de despliegue: `transformers` + `peft` (ruta oficial del ejemplo); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiTo-HSS Jamba2-3B LoRA (v1.1) | Base ~3B + LoRA r=16 | Ventanas <= 1.024 tokens | Diarización literaria, atribución de citas | Apache 2.0 | Hugging Face |
| AI21-Jamba2-3B (base) | ~3B | Contexto nativo de Jamba2 | LLM híbrido Transformer–Mamba | Apache 2.0 (según base) | Hugging Face |
| Modelos de atribución de citas basados en BERT/RoBERTa | 100M–400M | 512 tokens típicos | Clasificación por ventana | Variables | Hugging Face |
| Modelos de diarización de audio (p. ej. pyannote) | Variables | No aplica (audio) | Diarización de voz | Variables | Hugging Face |

No se dispone de comparativas publicadas con métricas homogéneas en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no se documenta soporte para otros idiomas.
- Evaluado únicamente en cuatro novelas de PDNC; el rendimiento en otros géneros o registros no está verificado.
- El rendimiento cae notablemente en novelas con muchos personajes y atribuciones implícitas (`AHandfulOfDust`: 74,93%).
- Riesgo de alucinación en asignaciones cuando el hablante no aparece en la ventana de contexto; el modelo puede recurrir a `[SP_UNKNOWN]`, pero no hay garantía.
- Requiere redimensionar el tokenizer y los embeddings (`resize_token_embeddings`) antes de cargar el adaptador; un uso incorrecto produce errores o degradación.
- Depende de la consolidación de alias v2 y de la votación por permutación en 3 pasadas para alcanzar las cifras reportadas; sin ese postprocesado el rendimiento puede ser inferior.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base AI21-Jamba2-3B tiene sus propios términos que deben respetarse.
- El checkpoint v1.1 difiere del publicado en el paper WI 2026 (QLoRA 4 bits frente a LoRA bf16), por lo que las cifras no son directamente comparables.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/wilsonfwang/dito-hss-jamba2-3b
- Modelo base: https://huggingface.co/ai21labs/AI21-Jamba2-3B
- Dataset PDNC: https://huggingface.co/datasets/pdnc (referenciado en la model card)
- Paper WI 2026 (Wang, Zhao y Liu): no disponible como enlace directo en la información proporcionada.
