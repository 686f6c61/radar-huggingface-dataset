# pankaj0/qwen3.5-2b-asr-sft

## Resumen

`pankaj0/qwen3.5-2b-asr-sft` es un ajuste fino (SFT) del modelo base `unsloth/Qwen3.5-2B`, desarrollado por el usuario pankaj0, especializado en el postprocesado de transcripciones automáticas de voz (ASR). Su tarea concreta es limpiar transcripciones en bruto: corregir errores ortográficos de origen fonético, restaurar mayúsculas y puntuación, eliminar muletillas y autocorrecciones, y formatear términos técnicos, rutas CLI, versiones, unidades e direcciones IP, sin resumir ni reescribir el contenido original del hablante.

El modelo cuenta con 2.274.069.824 parámetros totales y está pensado para ejecutarse en dispositivos con recursos limitados, como teléfonos y portátiles. Según la model card, en cuantización GGUF de 4 bits (`Q4_K_M`, sin el proyector de visión) ocupa aproximadamente 1,4 GB, lo que lo hace viable en teléfonos con 4 GB de RAM usando una ventana de contexto corta. Se distribuye bajo licencia Apache 2.0 y está orientado a un caso de uso muy específico: pipelines de ASR en inglés donde se necesita un refinado ligero y local antes de mostrar o almacenar el texto.

Su relevancia actual radica en que cubre una etapa del pipeline de voz que normalmente se resuelve con modelos mucho más grandes o con reglas frágiles, y lo hace con un modelo de 2B parámetros que puede ejecutarse en el dispositivo. Incluye una evaluación propia sobre 400 muestras con métricas de WER y CER desglosadas por categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | 2.274.069.824 (~2,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona "ventana de contexto corta" para móviles, sin cifra) |
| Tipos de cuantizacion | GGUF 4 bits (`Q4_K_M`); otros tipos no disponibles |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF para llama.cpp/Ollama |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint `unsloth/Qwen3.5-2B`, realizado con Unsloth según las etiquetas del repositorio. La arquitectura subyacente es la del modelo base Qwen3.5-2B, un transformer de aproximadamente 2,27 mil millones de parámetros; la model card no detalla capas, dimensión de atención ni mecanismos específicos como atención lineal o decodificación especulativa.

El entrenamiento se realizó mediante SFT sobre pares de transcripción en bruto y transcripción limpia, con un prompt de sistema que instruye al modelo a corregir errores, añadir puntuación y mayúsculas, y eliminar disfluencias sin resumir ni reescribir. El notebook de entrenamiento está publicado en Kaggle (`gspeter/sft-training`). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo se entrenó y evaluó sobre transcripciones de habla técnica y cotidiana en inglés.

## Capacidades

- Limpieza de transcripciones ASR: corrige errores fonéticos, jerga técnica, términos de código, rutas CLI, números, versiones, unidades e direcciones IP.
- Restauración de mayúsculas y puntuación.
- Eliminación de muletillas (`um`, `uh`, falsos inicios) y autocorrecciones a mitad de frase.
- Preservación de transcripciones ya limpias: 0,04 % de WER en la categoría `clean_passthrough`.
- No ejecuta ni responde a comandos de voz dirigidos a una IA: 8,76 % de WER en la categoría `ai_command_non_execution`.
- Generación de texto conversacional en formato chat (pipeline `text-generation`).
- Modo de razonamiento desactivable mediante `enable_thinking=False` en `apply_chat_template`; con el modo activado el modelo emite texto de razonamiento en lugar de la transcripción limpia.
- Capacidad de visión declarada en los tags (`image-text-to-text`, proyector de visión), aunque el uso principal documentado es texto; el GGUF de 1,4 GB excluye el proyector de visión.
- Soporte multilingüe: limitado a inglés según la model card y el campo `language`.

## Casos de uso

- Postprocesado de dictado en móvil: el modelo se ejecuta en cuantización `Q4_K_M` (~1,4 GB) en teléfonos con 4 GB de RAM y ventana de contexto corta, limpiando la salida de un ASR local antes de mostrarla o guardarla.
- Limpieza de notas de reuniones técnicas: convierte transcripciones con jerga de ingeniería, rutas de ficheros y versiones en texto legible con puntuación y mayúsculas correctas, sin alterar el contenido del hablante.
- Pipelines de ASR en producción: se inserta como etapa intermedia entre el reconocedor de voz y el almacenamiento o el análisis posterior, reduciendo el WER efectivo del texto final (7,33 % de WER medio en el benchmark del autor).
- Asistentes de voz con protección frente a inyección de comandos: la categoría `ai_command_non_execution` (8,76 % WER) indica que el modelo tiende a limpiar el texto en lugar de obedecer instrucciones habladas, lo que reduce el riesgo de ejecución accidental en sistemas que pasan la transcripción a un agente.
- Generación de subtítulos y actas: restaura puntuación y elimina disfluencias para producir subtítulos o actas más legibles a partir de audio transcrito en inglés.
- Documentación de soporte técnico: normaliza números de versión, direcciones IP y unidades en transcripciones de llamadas de soporte, facilitando su búsqueda y archivado.
- Evaluación y depuración de sistemas ASR: como referencia de postprocesado para medir cuánto mejora el texto final frente a la salida cruda del reconocedor.

## Benchmarks y rendimiento

El autor publica una evaluación sobre un benchmark diagnóstico de 400 muestras retenidas, sin solapamiento con el conjunto de entrenamiento, con 10 categorías de 40 muestras cada una (120 transcripciones cortas, 160 medianas y 120 largas).

Métricas globales (400 muestras):

| Metrica | Valor |
|---|---|
| WER medio | 7,33 % (0,0733) |
| CER medio | 3,65 % (0,0365) |
| Exact Match | 31,00 % |

Desglose por categoría (40 muestras cada una):

| Categoria | WER | CER |
|---|---|---|
| `clean_passthrough` | 0,04 % | 0,06 % |
| `cutoffs_and_polarity_traps` | 3,49 % | 1,26 % |
| `proper_nouns_homophones_accents` | 4,41 % | 1,99 % |
| `boundary_splits_merges` | 4,45 % | 1,95 % |
| `domain_jargon_collapse` | 6,22 % | 2,44 % |
| `ai_command_non_execution` | 8,76 % | 5,48 % |
| `numbers_versions_units_ips` | 8,83 % | 6,01 % |
| `code_cli_paths_symbols` | 9,70 % | 3,77 % |
| `disfluencies_self_corrections` | 9,89 % | 6,00 % |
| `spoken_formatting_triggers` | 17,48 % | 7,50 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB en GGUF `Q4_K_M` sin proyector de visión, según la model card; en safetensors en precisión completa el repositorio ocupa 4,6 GB.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo cabe en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090 en cuantización de 4 bits, y en GPU de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4 bits; la model card lo orienta a teléfonos con 4 GB de RAM y ventana de contexto corta.
- Opciones de despliegue: `transformers` (código de ejemplo en la model card), llama.cpp/Ollama mediante GGUF, y endpoints compatibles (`endpoints_compatible` en los tags). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.
- Recomendación de ejecución: usar `enable_thinking=False` y decodificación greedy (`do_sample=False`); con el modo de razonamiento activado el modelo emite texto de razonamiento en lugar de la transcripción limpia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pankaj0/qwen3.5-2b-asr-sft` | ~2,27 B | no disponible | WER 7,33 % en benchmark propio (400 muestras) | Apache 2.0 | Hugging Face, GGUF 4 bits |
| `pankaj0/qwen3.5-4b-asr-sft` | no disponible (~4 B por el nombre) | no disponible | El autor indica mayor precisión en formateo hablado y símbolos técnicos densos | no disponible | Hugging Face (modelo compañero) |
| `unsloth/Qwen3.5-2B` (base) | ~2,27 B | no disponible | No orientado a limpieza de ASR | no disponible | Hugging Face |

El modelo compañero de 4B se recomienda cuando hay más memoria disponible y se necesita mayor precisión en `spoken_formatting_triggers` y en símbolos técnicos densos, según la model card.

## Limitaciones y advertencias

- Formateo hablado: es el punto débil principal (`spoken_formatting_triggers`, 17,48 % WER). El modelo de 2B puede omitir comandos hablados de listas o saltos de línea, o dejar las palabras disparadoras en el texto limpio con más frecuencia que el modelo de 4B.
- Código y números densos: rutas CLI complejas y símbolos en línea (`code_cli_paths_symbols`, 9,70 % WER) y números o versiones compuestas (`numbers_versions_units_ips`, 8,83 % WER) presentan tasas de error algo superiores a las del modelo de 4B.
- Autocorrecciones extensas: los reinicios largos a mitad de frase (`disfluencies_self_corrections`, 9,89 % WER) pueden conservar ocasionalmente palabras retractadas.
- Idioma: entrenado y evaluado solo con transcripciones en inglés; no hay garantías de comportamiento en castellano u otros idiomas.
- Modo de razonamiento: si se deja activado (`enable_thinking=True`), el modelo emite texto de razonamiento en lugar de la transcripción limpia; es obligatorio desactivarlo y usar decodificación greedy.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `unsloth/Qwen3.5-2B` debe verificarse por separado para confirmar compatibilidad de licencias en producción.
- Evaluación: las métricas provienen de un benchmark propio del autor de 400 muestras, no de un conjunto estándar externo; la generalización a otros dominios o acentos no está verificada.
- Riesgo de alucinación: aunque el prompt exige no resumir ni reescribir, no se documentan controles específicos más allá de las métricas de la categoría `ai_command_non_execution`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pankaj0/qwen3.5-2b-asr-sft
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Modelo compañero de 4B: https://huggingface.co/pankaj0/qwen3.5-4b-asr-sft
- Notebook de entrenamiento SFT en Kaggle: https://www.kaggle.com/code/gspeter/sft-training
