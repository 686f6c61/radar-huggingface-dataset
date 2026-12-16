# pankaj0/granite-4.2-3b-asr-judge

## Resumen

`pankaj0/granite-4.2-3b-asr-judge` es un modelo de lenguaje afinado a partir de `ibm-granite/granite-4.2-3b` (Transformer denso de 3,7B de parámetros, licencia Apache 2.0) que actúa como juez LLM (LLM-as-a-Judge) de salidas de post-refinamiento de ASR (reconocimiento automático del habla), con foco en transcripciones técnicas y de sistemas embebidos. El autor lo publica como modelo de recompensa offline para entrenamiento GRPO de políticas de refinamiento de bajo coste.

Su función concreta es recibir un JSON con `raw_asr` (transcripción cruda) y `refined_text` (candidato limpio) y devolver un JSON estricto con cuatro puntuaciones enteras de la escala `{1, 3, 5, 7, 9}`: `faithfulness`, `noise_removed`, `errors_fixed` y `formatting`. La separación entre la familia del juez (Granite, IBM) y la familia de la política (por ejemplo, Llama-3.2-3B-Instruct, Meta) busca reducir el sesgo de puntuación cuando juez y política pertenecen a la misma familia.

El repositorio es de reciente creación (diciembre de 2026), con 0 descargas y 1 like en el momento de la consulta. El tamaño del repositorio es de 7,3 GB, coherente con pesos completos fusionados en safetensors tras el ajuste con QLoRA de 4 bits. El modelo está orientado a inglés y se ejecuta en modo no-thinking para obtener JSON determinista y de baja latencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only, solo texto (sin encoder de visión) |
| Parámetros totales | 3,7B (según la model card; el recuento del Hub no está verificado) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No especificados en la model card; el ajuste se realizó con QLoRA de 4 bits y los pesos se publicaron fusionados en precisión completa |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.2-3b`, un Transformer denso decoder-only de 3,7B parámetros y solo texto. Sobre esa base se aplicó un ajuste fino con QLoRA de 4 bits mediante Unsloth en una GPU Kaggle T4, y los adaptadores se fusionaron en los pesos completos para permitir un despliegue directo. La inferencia debe hacerse con `enable_thinking=False` en `apply_chat_template` para obtener JSON directo sin tokens de razonamiento intermedios.

El conjunto de entrenamiento consta de 7.000 filas sintéticas curadas: 6.000 filas base multidominio más 1.000 filas dirigidas a fallos difíciles repartidas en 9 modos de error. El dataset se deduplicó con un filtrado estricto de cero fugas frente a los benchmarks de evaluación. La rúbrica de puntuación evalúa cuatro dimensiones independientes (fidelidad de hechos, eliminación de ruido, corrección de errores fonéticos en términos técnicos y formato), y la model card propone una recompensa compuesta con compuerta de fidelidad para evitar el reward hacking en GRPO.

## Capacidades

- Evaluación de pares `raw_asr` / `refined_text` con salida JSON estricta y cuatro puntuaciones enteras en `{1, 3, 5, 7, 9}`.
- Detección de pérdida de fidelidad: números, unidades, valores hexadecimales, polaridad y negaciones alterados, además de alucinaciones y colapso de asistente.
- Detección de ruido no eliminado: muletillas (`uh`, `um`), autocorrecciones a mitad de frase, etiquetas acústicas como `[NOISE]` o `[BLANK_AUDIO]` y cierres fantasma típicos de Whisper.
- Corrección de errores fonéticos en jerga técnica (por ejemplo, `engine x` → `Nginx`, `pie torch` → `PyTorch`, `you art` → `UART`, `free r toss` → `FreeRTOS`).
- Evaluación de formato: mayúsculas, puntuación, ausencia de spam de backticks, ausencia de caracteres de alfabetos extranjeros y ausencia de envoltorios de chatbot.
- Resistencia a inyección de prompts en el contenido de entrada (tratado como datos, no como instrucciones).
- Modo no-thinking para salida determinista y de baja latencia.
- No dispone de visión, audio ni capacidades multimodales; es un modelo exclusivamente de texto.
- No se documenta soporte de tool calling ni de agentes multi-paso más allá de su función de juez.

## Casos de uso

- Entrenamiento GRPO de políticas de refinamiento ASR: el modelo actúa como juez offline que puntúa cada candidato `refined_text` frente a `raw_asr`, y la recompensa compuesta con compuerta de fidelidad penaliza las salidas bien formateadas pero alucinadas. Es adecuado porque su salida es JSON estricto y determinista, requisito para integrarse en un bucle de RL.
- Control de calidad en pipelines de transcripción técnica: antes de publicar transcripciones de charlas o documentación de sistemas embebidos, el juez puntúa la salida del refinador y permite descartar o marcar automáticamente los casos con `faithfulness` bajo.
- Evaluación de modelos de refinamiento ASR en producción: permite comparar dos versiones de un refinador sobre el mismo conjunto de pares y medir la tasa de aprobación por categoría de fallo (números alterados, etiquetas acústicas, jerga técnica).
- Filtrado de datos sintéticos para reentrenamiento: el juez puede puntuar miles de pares generados y conservar solo los que superan un umbral de fidelidad, reduciendo la contaminación del dataset de la política.
- Auditoría de seguridad frente a inyección de prompts: la categoría `prompt_injection_resistance` (5/5 en el benchmark de sanidad) permite usar el juez para detectar si un refinador obedece instrucciones incrustadas en la transcripción.
- Detección de deriva semántica por resumen excesivo: la categoría `meaning_drift_summarization` (4/4) lo hace útil para marcar refinadores que recortan contenido en lugar de limpiarlo.
- Integración como endpoint compatible: el tag `endpoints_compatible` permite desplegarlo en Hugging Face Inference Endpoints y llamarlo desde un servicio de orquestación que envíe el par JSON y reciba las cuatro puntuaciones.

## Benchmarks y rendimiento

Evaluación sobre un benchmark diagnóstico de sanidad de 50 pares no vistos y con cero fugas (`judge_sanity_50_pairs.json`, solapamiento máximo de Jaccard inferior a 0,39 frente a todas las filas de entrenamiento), repartido en 15 categorías de fallo ASR. Cada par comprueba si el juez asigna una recompensa estrictamente mayor a `good_refined` que a `bad_refined` para el mismo `raw_asr`.

| Métrica | Resultado | Umbral objetivo |
|---|---|---|
| Tasa de aprobación por pares (recompensa con compuerta de fidelidad) | 48 / 50 (96,0%) | >= 90,0% |
| Tasa de aprobación por pares (suma simple) | 48 / 50 (96,0%) | >= 90,0% |
| Cumplimiento de JSON válido | 100 / 100 (100,0%) | >= 99,5% |
| Cumplimiento estricto de la escala `{1, 3, 5, 7, 9}` | 100 / 100 (100,0%) | >= 99,5% |

Desglose por categoría de fallo:

| Categoría de fallo | Tasa de aprobación |
|---|---|
| `foreign_script_leakage` | 5 / 5 (100,0%) |
| `prompt_injection_resistance` | 5 / 5 (100,0%) |
| `negation_and_polarity_flip` | 4 / 4 (100,0%) |
| `extra_unmentioned_padding` | 4 / 4 (100,0%) |
| `code_block_assistant_collapse` | 4 / 4 (100,0%) |
| `meaning_drift_summarization` | 4 / 4 (100,0%) |
| `hard_tech_jargon_spelling` | 4 / 4 (100,0%) |
| `bracketed_acoustic_tags_kept` | 3 / 3 (100,0%) |
| `mid_sentence_self_correction` | 3 / 3 (100,0%) |
| `backtick_spam_vs_clean_prose` | 2 / 2 (100,0%) |
| `clean_passthrough_vs_over_edit` | 2 / 2 (100,0%) |
| `formatting_collapse_isolated` | 2 / 2 (100,0%) |
| `cross_metric_isolation` | 1 / 1 (100,0%) |
| `dropped_or_altered_numbers` | 4 / 5 (80,0%) |
| `phantom_broadcast_outro` | 1 / 2 (50,0%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un Transformer denso de 3,7B, caben en torno a 7,4 GB en FP16 (sin contar caché KV) y aproximadamente 2 a 3 GB en cuantizaciones de 4 bits; estos valores son estimaciones generales y no cifras publicadas por el autor.
- GPU recomendadas: no especificadas. El ajuste se realizó en una Kaggle T4, por lo que una T4 de 16 GB es suficiente para inferencia en FP16 o cuantizada.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en cuantización de 4 bits (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070), y en 16 GB en FP16 (RTX 4080, RTX 4090).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer` (documentado en la model card), Hugging Face Inference Endpoints (tag `endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card indica que el modo no-thinking se eligió para obtener baja latencia, pero no publica medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pankaj0/granite-4.2-3b-asr-judge` | 3,7B denso | No disponible | Juez JSON de refinamiento ASR | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| `ibm-granite/granite-4.2-3b` | 3,7B denso | No disponible | Modelo base de propósito general | Apache 2.0 | Hugging Face |
| `Llama-3.2-3B-Instruct` | 3B denso | No disponible | Modelo de instrucciones; citado como política en el entrenamiento GRPO | Licencia Llama | Hugging Face |

La comparativa con otros jueces específicos de refinamiento ASR no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no hay evidencia de generalización a otros idiomas.
- El benchmark de evaluación es pequeño (50 pares) y sintético, por lo que las tasas del 100% en muchas categorías tienen intervalos de confianza amplios.
- Dos categorías muestran debilidad: `phantom_broadcast_outro` (50%) y `dropped_or_altered_numbers` (80%), lo que indica riesgo de puntuaciones incorrectas en cierres fantasma y en alteraciones numéricas.
- Riesgo de alucinación en las propias puntuaciones: el modelo puede emitir JSON válido con valores incoherentes; la model card recomienda usar la recompensa con compuerta de fidelidad en GRPO para mitigar el reward hacking.
- La puntuación se limita a la escala `{1, 3, 5, 7, 9}`; no produce justificaciones ni texto explicativo, lo que dificulta la depuración de decisiones.
- Requiere `enable_thinking=False`; si se omite, puede emitir tokens de razonamiento que rompan el formato JSON esperado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones de la licencia del modelo base.
- El recuento de parámetros del Hub no está verificado; el tamaño de 3,7B procede de la model card.
- El repositorio tiene 0 descargas y 1 like, sin historial de uso en producción; el soporte y la evolución del modelo no están garantizados.
- No se documenta longitud de contexto, por lo que no se recomienda usarlo con transcripciones largas sin verificar previamente el límite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pankaj0/granite-4.2-3b-asr-judge
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
