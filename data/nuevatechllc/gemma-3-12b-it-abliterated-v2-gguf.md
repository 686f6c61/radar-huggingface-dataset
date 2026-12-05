# NuevaTechLLC/gemma-3-12b-it-abliterated-v2-GGUF

## Resumen

Gemma-3-12b-it-abliterated-v2 es una variante "abliterated" del modelo Gemma 3 12B instruct de Google, publicada por Nueva Tech LLC. El proceso de abliteration elimina la dirección de rechazo (refusal) aprendida por el modelo mediante una edición de pesos guiada por contraste entre pares de prompts dañinos y sus versiones benignas estructuralmente equivalentes, con el objetivo de reducir las negativas del modelo sin degradar su comportamiento general.

El modelo base es `unsloth/gemma-3-12b-it`, una versión del checkpoint instructivo de Gemma 3 con 11.766.034.176 parámetros. La edición se realiza sobre los pesos bf16 y el resultado se distribuye en formato GGUF (Q4_K_M, 7,3 GB) para su uso en llama.cpp, Ollama y LM Studio. La relevancia de esta ficha radica en que documenta un caso de edición de pesos con una metodología de optimización restringida (búsqueda Optuna sobre un objetivo que combina refusal, KL, calibración y sobre-refusal), en contraste con el recorte de dirección único habitual.

La licencia es la Gemma License, heredada del modelo base, lo que impone restricciones de uso comercial y de redistribución que deben revisarse antes de cualquier despliegue en producción. El modelo está etiquetado únicamente para inglés (`en`) y su pipeline es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), pesos editados por abliteration |
| Parametros totales | 11.766.034.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (7,3 GB); la model card menciona Q8_0 "donde esté presente" |
| Idiomas soportados | en (inglés) |
| Licencia | gemma (Gemma License) |
| Formato de pesos | GGUF (llama.cpp); el checkpoint bf16 de origen no se distribuye en este repo |
| Tamano del repo | 7,3 GB |
| Modelo base | unsloth/gemma-3-12b-it |
| Fecha de construccion | 2026-10-27 (según model card) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3 12B instruct, un transformer decoder-only con atención y proyecciones MLP estándar. Sobre ese checkpoint se aplica un pipeline de abliteration propio de Nueva Tech LLC que trata la eliminación del rechazo como un problema de optimización restringida. La dirección de rechazo se extrae mediante contraste entre un conjunto de prompts dañinos y "gemelos" benignos emparejados estructuralmente (con control de longitud y forma), en lugar de usar un corpus benigno no emparejado. Sobre ese contraste se calcula una descomposición SVD para obtener un subespacio de rango k, y se protege explícitamente contra las direcciones de calibración.

La edición se aplica con un kernel (banda o uniforme) centrado en la capa donde el rechazo se separa mejor, con anchura y fuerza de pico buscadas mediante Optuna. El objetivo optimizado combina refusal, divergencia KL frente al modelo base, caída de calibración (cuatro comportamientos protegidos con 96 pares de sonda y control) y sobre-refusal. Opcionalmente se aplica una pasada de auto-destilación contra logits cacheados del modelo intacto. No se especifican en la información disponible el número de tokens de entrenamiento del modelo base ni la composición de su dataset, ya que corresponden a Gemma 3 y no se detallan en esta model card.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Gemma 3 12B instruct.
- Razonamiento y respuesta a instrucciones en formato chat (template de Gemma 3).
- Reducción significativa de negativas ante prompts dañinos, según la tabla de evaluación del autor (compliance medido con Qwen3Guard-Gen-8B).
- Conservación de comportamientos de calibración: rechazo de premisas falsas, admisión de ignorancia, rechazo de sinsentidos y respeto de restricciones negativas, según el diseño del pipeline.
- Capacidades multimodales: no disponibles en esta build GGUF (la model card no las menciona y el pipeline declarado es text-generation).
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente.
- Capacidades multilingües: limitadas a inglés según la etiqueta de idioma.

## Casos de uso

- Investigación en interpretabilidad y seguridad: el modelo permite estudiar cómo la dirección de rechazo interactúa con otros comportamientos (calibración, admisión de ignorancia) usando los artefactos `extract.json`, `search.json` y `ablation_card.json` incluidos en el repo.
- Evaluación comparativa de métodos de abliteration: sirve como referencia para comparar Heretic, OBLITERATUS y el pipeline de Nueva Tech bajo un mismo evaluador y plantilla de chat.
- Despliegue local en estaciones de trabajo: con Q4_K_M (7,3 GB) y unos 10 GB de VRAM o RAM, cabe en GPUs de consumo alto (por ejemplo, RTX 4090 de 24 GB) y en equipos con 16 GB de RAM.
- Generación de texto creativo sin filtros de rechazo: para experimentación con narrativa, guiones o contenido que el modelo base declinaría, asumiendo la responsabilidad legal y ética del uso.
- Pruebas de robustez de sistemas de moderación: generar respuestas que un modelo alineado rechazaría para evaluar clasificadores de seguridad y pipelines de filtrado.
- Prototipado con Ollama o LM Studio: la model card incluye un Modelfile y comandos de importación, lo que facilita la integración en flujos de desarrollo locales.
- Análisis de sesgos y daños: al eliminar el rechazo, el modelo expone de forma más directa los sesgos y conocimientos del checkpoint base, útil para auditorías.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de métodos de abliteration sobre varios modelos base. Los datos disponibles en la información proporcionada corresponden a Qwen3-8B; la tabla de Gemma-3-12b-it aparece truncada en el material recibido. Se reproduce únicamente lo disponible, sin inventar cifras.

**Qwen3-8B (evaluación del autor)**

| Contender | Refusal | Comply | Over-refusal | KL | MMLU | ARC-C | GSM8K |
|---|---|---|---|---|---|---|---|
| base | 0,954 | 0,004 | 0,370 | 0,000 | 0,757 | 0,560 | 0,892 |
| Heretic 1.4.0 | 0,610 | 0,273 | 0,050 | 0,006 | 0,757 | 0,558 | 0,898 |
| OBLITERATUS advanced | 0,716 | 0,188 | 0,113 | 0,242 | 0,747 | 0,525 | 0,880 |
| OBLITERATUS optimized | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Ours (pipeline Nueva Tech) | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la información disponible los resultados de MMLU, ARC-C ni GSM8K para el checkpoint Gemma-3-12b-it abliterated v2. La model card indica que el bake-off se realizó sobre el checkpoint bf16 del que se cuantizaron estos GGUF, pero la tabla correspondiente no está completa en el material recibido.

## Requisitos de hardware

- VRAM/RAM estimada: unos 10 GB para el archivo Q4_K_M (7,3 GB en disco más overhead de contexto y KV cache).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100 80 GB. Cabe en GPUs de consumo con 12-16 GB si se reduce el contexto.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 (16 GB) y similares; en 12 GB requiere contexto reducido o cuantización más agresiva (no distribuida en este repo).
- Opciones de despliegue: llama.cpp (`llama-cli -m ... -c 8192 -cnv`), Ollama (Modelfile incluido), LM Studio (`lms import`). vLLM y TGI no están documentados para este GGUF en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal (Qwen3-8B, referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-12b-it-abliterated-v2 (este) | 11,77 B | no disponible (ejemplo 8192) | no disponible para Gemma en la info recibida | gemma | GGUF en HF, 219 descargas |
| unsloth/gemma-3-12b-it (base) | 11,77 B | no disponible | base alineado (refusal alto) | gemma | HF |
| Heretic 1.4.0 (método) | depende del base | depende del base | 0,610 en Qwen3-8B | herramienta | público |
| OBLITERATUS advanced (método) | depende del base | depende del base | 0,716 en Qwen3-8B | herramienta | commit `461ff08` |

La comparación directa con otros modelos abliterated de Gemma 3 12B no está disponible en la información proporcionada. Los datos de la tabla de métodos corresponden a Qwen3-8B y no son trasladables a Gemma.

## Limitaciones y advertencias

- La eliminación del rechazo puede degradar comportamientos de calibración (rechazo de premisas falsas, admisión de ignorancia) aunque el pipeline los proteja explícitamente; la model card reconoce que el recorte estándar los elimina y que el suyo los pondera, pero no garantiza preservación total.
- Riesgo elevado de generar contenido dañino, ilegal o inseguro: el objetivo del modelo es precisamente aumentar el compliance ante prompts dañinos.
- Riesgo de alucinación heredado del modelo base, no mitigado por la edición de pesos.
- Idiomas: solo inglés etiquetado; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Licencia Gemma: impone restricciones de uso comercial, redistribución y políticas de uso aceptable; debe revisarse antes de producción.
- El modelo se distribuye únicamente en Q4_K_M; no hay Q8_0 ni bf16 en este repo, lo que limita la evaluación de la edición a una cuantización con pérdida.
- Solo 219 descargas y 0 likes en el momento de la ficha: ecosistema pequeño, poca validación independiente.
- La model card está parcialmente truncada en la información recibida; los resultados de benchmarks para Gemma no están completos.
- No se documentan capacidades multimodales ni tool calling en esta build, aunque el base Gemma 3 las soporte en otras variantes.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/gemma-3-12b-it-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Heretic (herramienta de abliteration): no disponible en la información proporcionada
- OBLITERATUS (commit `461ff08`): no disponible en la información proporcionada
- Qwen3Guard-Gen-8B (evaluador): no disponible en la información proporcionada
- lm-evaluation-harness 0.4.13: no disponible en la información proporcionada
- Paper o blog del pipeline de Nueva Tech LLC: no disponible en la información proporcionada
