# wesjos/Qwen3.8-27B-gpt4o-LoRA

## Resumen

`wesjos/Qwen3.8-27B-gpt4o-LoRA` es un adaptador LoRA (formato PEFT) entrenado con DPO sobre el modelo base `Qwen/Qwen3.8-27B`, un backbone híbrido de 64 capas que combina 16 capas de atención completa con 48 capas de Gated DeltaNet (atención lineal). Lo publica el usuario wesjos y su objetivo declarado es transferir el estilo de GPT-4o (respuestas estructuradas, con viñetas, frases cortas y menos preámbulo) y su calidez conversacional a un modelo de 27B, replicando una receta ya aplicada a un hermano de 4B (`wesjos/Qwen3.5-4B-gpt4o`).

El adaptador se entrenó sobre preferencias destiladas de GPT-4o procedentes del dataset `trentmkelly/gpt-4o-distil`, con optimización de preferencias DPO. El repositorio pesa 0,3 GB (solo los pesos del adaptador, no el modelo completo) y se distribuye bajo licencia Apache-2.0 heredada del linaje del modelo base. Es relevante porque demuestra una técnica de bajo coste (un LoRA de pocos cientos de MB) para ajustar el tono y la estructura de salida de un modelo grande sin reentrenarlo por completo, y publica métricas de evaluación del propio objetivo DPO (exactitud de recompensa Σlogp) sobre un conjunto de test retenido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 capas (16 de atención completa + 48 de Gated DeltaNet, atención lineal) |
| Parámetros totales | 27B (modelo base); el adaptador LoRA no reporta su número de parámetros |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la ficha; el ejemplo de uso emplea base NF4 (unsloth bnb-4bit); existe build GGUF del adaptador |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); build GGUF separada |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen3.8-27B` es un transformer híbrido de 64 capas: 16 capas usan atención completa y 48 usan Gated DeltaNet, un mecanismo de atención lineal. Sobre ese backbone se entrena un adaptador LoRA mediante DPO (Direct Preference Optimization) con pares de preferencia destilados de GPT-4o, extraídos del dataset `trentmkelly/gpt-4o-distil`. El `adapter_config.json` apunta a la base cuantizada en NF4 de unsloth (`unsloth/Qwen3.8-27B-unsloth-bnb-4bit`) usada durante el entrenamiento.

La innovación destacable no es arquitectónica sino de metodología: se aplica la misma receta DPO del release de 4B escalada a un backbone de 27B, y se evalúa con la métrica que el propio DPO optimiza (exactitud de recompensa Σlogp) sobre un split de test retenido de 291 pares, con `prompt_id` que nunca cruza entre splits. El autor advierte explícitamente de un artefacto de longitud y recomienda reportar Σlogp en lugar del promedio por token.

## Capacidades

- Generación de texto conversacional en inglés con estilo estructurado (encabezados, viñetas, párrafos cortos, emojis) imitando el formato de GPT-4o.
- Calidez conversacional: el autor describe que el modelo "reacciona antes de aconsejar", pregunta de vuelta, recuerda lo dicho antes y mantiene respuestas breves.
- Razonamiento y conversación casual (hay demos de chat casual y de razonamiento en el repositorio).
- Generación de código, matemáticas, tool calling o capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistentes conversacionales con tono cercano: el adaptador está entrenado específicamente para producir respuestas cálidas, breves y estructuradas, adecuadas para chatbots de atención al usuario donde se busca un registro informal pero ordenado.
- Reescritura y homogeneización de estilo: aplicar el LoRA sobre el base para reformatear salidas largas en listas y párrafos cortos, útil en pipelines de generación de documentación o resúmenes.
- Prototipado rápido de ajuste de tono: al ser un adaptador de 0,3 GB, permite experimentar con distintos estilos sobre el mismo backbone sin duplicar los 27B de pesos.
- Investigación en destilación de preferencias: el repositorio publica la métrica DPO y el split de evaluación, lo que lo hace útil como referencia reproducible para estudiar transferencia de estilo desde GPT-4o a modelos abiertos.
- Evaluación comparativa 4B vs 27B: el autor compara explícitamente ambos tamaños con la misma receta, sirviendo como caso de estudio de escalado de DPO.
- Despliegue en entornos con VRAM limitada mediante la build GGUF del adaptador (`wesjos/Qwen3.8-27B-gpt4o-LoRA-GGUF`) sobre una cuantización del base en llama.cpp.

## Benchmarks y rendimiento

Evaluación sobre el split `test` retenido, 291 pares, métrica = exactitud de recompensa Σlogp (aleatorio = 0,5):

| Modelo | Exactitud de recompensa (Σlogp) | Margen medio |
|---|---|---|
| Este adaptador (27B) | 0,9966 (290/291) | +6038 |
| Hermano 4B, misma receta | 0,9725 (283/291) | +393,9 |

Generación greedy sobre 20 prompts: el adaptador de 27B iguala la estructura de GPT-4o (encabezados, viñetas, emojis, párrafos cortos) con contenido más rico; longitud de salida p50 ≈ 2374 caracteres (4B ≈ 1914, referencia GPT-4o ≈ 2000–2800).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El ejemplo de uso carga el base en NF4 de 4 bits (`unsloth/Qwen3.8-27B-unsloth-bnb-4bit`) con `device_map={"": 0}`, lo que sugiere que el autor lo ejecutó en una única GPU; un modelo de 27B en 4 bits ocupa del orden de 14–16 GB de pesos, más overhead de contexto y activaciones.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar GPUs de 24 GB o más (RTX 4090, A6000, A100 40/80 GB, H100) según cuantización y longitud de contexto, pero el autor no lo especifica.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 (24 GB) con cuantización de 4 bits, aunque no está confirmado en la información proporcionada.
- Opciones de despliegue: `transformers` + `peft` (ejemplo oficial), llama.cpp mediante la build GGUF del adaptador (`wesjos/Qwen3.8-27B-gpt4o-LoRA-GGUF`), y cualquier runtime compatible con el base Qwen3.8-27B. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (métrica DPO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wesjos/Qwen3.8-27B-gpt4o-LoRA` (este) | 27B (base) + LoRA | No disponible | 0,9966 (290/291) | Apache-2.0 | HF, PEFT + GGUF |
| `wesjos/Qwen3.5-4B-gpt4o` | 4B (base) + LoRA | No disponible | 0,9725 (283/291) con misma receta | No disponible | HF |
| `wesjos/Qwen3.8-27B-gpt4o` | 27B | No disponible | No disponible (pesos BF16 completos) | Apache-2.0 (heredada) | HF |

No se dispone de datos de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés declarado; no hay evidencia de soporte multilingüe.
- La métrica publicada (exactitud de recompensa Σlogp) es la que optimiza DPO y está sujeta a un artefacto de longitud que el propio autor reconoce; no sustituye a benchmarks estándar de capacidad.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos no documentados.
- El adaptador depende de un base concreto: el `adapter_config.json` apunta a la versión NF4 de unsloth; usarlo con otros pesos requiere cargar el BF16 completo (`wesjos/Qwen3.8-27B-gpt4o`) o la build GGUF.
- La licencia Apache-2.0 se hereda del linaje del base, pero el autor advierte que el linaje de datos DPO (derivado CC-BY-SA-4.0 de `trentmkelly/gpt-4o-distil`) es un artefacto de investigación con caveats propios; conviene revisar la ficha del dataset antes de uso comercial.
- Repositorio con muy poca tracción (69 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento ni de validación por terceros.
- No hay información sobre longitud de contexto efectiva, tool calling ni capacidades de agente.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/Qwen3.8-27B-gpt4o-LoRA
- Modelo completo BF16: https://huggingface.co/wesjos/Qwen3.8-27B-gpt4o
- Build GGUF del adaptador: https://huggingface.co/wesjos/Qwen3.8-27B-gpt4o-LoRA-GGUF
- Hermano 4B: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Base NF4 usada en entrenamiento: https://huggingface.co/unsloth/Qwen3.8-27B-unsloth-bnb-4bit
- Dataset: https://huggingface.co/datasets/trentmkelly/gpt-4o-distil
- Demo (chat casual): https://huggingface.co/wesjos/Qwen3.8-27B-gpt4o-LoRA/resolve/main/demo/friend.png
- Demo (razonamiento): https://huggingface.co/wesjos/Qwen3.8-27B-gpt4o-LoRA/resolve/main/demo/reasoning.png
