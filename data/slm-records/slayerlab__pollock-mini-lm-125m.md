# SLM-Records/SlayerLab__pollock-mini-lm-125m

## Resumen

Pollock 1.6 (r008) es un modelo de lenguaje causal en inglés de tipo decoder-only, desarrollado por SlayerLab dentro de la colección SLM-Records, con 127,8 millones de parámetros. Es un experimento educativo entrenado desde cero sobre nanoGPT, con arquitectura GPT-2 modificada mediante bloques SwiGLU, tokenizer byte-level BPE propio de 12.288 tokens y una ventana de contexto máxima de 2.048 tokens. No es un asistente conversacional: es un modelo base de completado de texto.

Su relevancia radica en lo documentado del proceso: publica pesos en safetensors con código custom (`PollockForCausalLM`), detalla la división de optimizadores (Muon para matrices ocultas de attention y MLP, AdamW para embeddings, head y normalizaciones), el presupuesto de entrenamiento (5,39 mil millones de tokens de entrenamiento y una exposición objetivo de 15,73 mil millones) y los checkpoints verificables por SHA-256. Todo ello lo convierte en una referencia práctica para estudios de escalado en el rango sub-130M y para probar técnicas de entrenamiento en hardware asequible.

La versión r008 sustituye el bloque GELU MLP clásico por SwiGLU manteniendo el resto de hiperparámetros (16 capas, 12 cabezas, 768 de embedding, anchura SwiGLU de 2.144) dentro del mismo presupuesto de menos de 128M de parámetros. La licencia es mixta, heredada de los términos de los datasets de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 con SwiGLU (16 capas, 12 cabezas, embedding 768, anchura SwiGLU 2.144) |
| Parametros totales | 127.820.544 parámetros únicos entrenables nativos; 127.975.936 en el artefacto de Transformers (incluye tensores bias a cero) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors sin cuantizar) |
| Idiomas soportados | en (inglés) |
| Licencia | other / mixed-upstream-dataset-terms (términos mixtos heredados de los datasets) |
| Formato de pesos | safetensors (repo de 0,5 GB) con código custom en Transformers |

Datos adicionales relevantes: vocabulario de 12.288 tokens con tokenizer byte-level BPE de pretokenización estilo GPT-2; tokens especiales `<|endoftext|>`, `<|im_start|>`, `<|im_end|>`. SHA-256 del checkpoint de la actualización 32.000: `25b8cac7d5142c75e1be0b42fa24d980896e6f911e912c883566747a3baa56f0`. SHA-256 de `model.safetensors`: `1c1002909119b4913841ee29efd44bd86d62d81f2ae27de01602b64d4af0dbec`.

## Arquitectura y entrenamiento

Pollock 1.6 es un transformer causal decoder-only de 16 capas, 12 cabezas de atención y dimensión de embedding de 768, implementado sobre nanoGPT. La innovación de la revisión r008 frente a r007 es la sustitución del MLP GELU por un bloque SwiGLU de anchura 2.144, ajustado para no superar el límite de 128M de parámetros. El tokenizer es un byte-level BPE propio con pretokenización estilo GPT-2 y un vocabulario cerrado de 12.288 tokens; se mantiene sin cambios entre r007 y r008.

El entrenamiento se realizó sobre `SlayerLab/minimal-en-corpus-5b`, fijado al commit `38bebbd`, una mezcla curada de 15 fuentes en inglés tras filtrado de idioma, deduplicación exacta y aproximada y decontaminación de benchmarks. Se usaron 5.396.605.407 tokens de entrenamiento y 5.238.223 de validación, con un plan de 4 pasadas y 15.728.561.562 tokens objetivo de exposición. El esquema de optimización combino **Muon** (para matrices ocultas elegibles de atención y MLP, con LR de 1e-2 a 1e-3) y **AdamW fused** (para embeddings, head atada y parámetros de normalización, betas 0.9/0.95, LR de 3e-4 a 3e-5); el split de parámetros se valida antes del entrenamiento por solapamiento y completitud.

La configuración de entrenamiento fue secuencia de 2.048 tokens, micro-batch de 6 por GPU con 10 micro-steps de acumulación por GPU y 40 globales, dando un effective batch de 491.520 tokens. El loader aplica una permutación global con semilla fija sobre ventanas invariable de tokens en cada pasada, reparte posiciones disjuntas entre rangos DDP, enmascara el último batch incompleto y registra en cada checkpoint el cursor global, la topología y los ajustes de barajado. El checkpoint publicado es la actualización 32.000 con validation loss de 2,4507743919. La conversión a Transformers 5.15.1 reportó una diferencia máxima absoluta de logits de 0,0 en una muestra determinista `[2, 64]`.

## Capacidades

- Completado y generación de texto en inglés (modelo base, no instruido).
- Modelado de lenguaje en sentido estricto: predicción del siguiente token y perplejidad de secuencias.
- Razonamiento lingüístico básico evaluado en pares mínimos (BLiMP).
- Comprensión de final de oración y coherencia local a corto plazo (LAMBADA, HellaSwag).
- Sentido común físico y preguntas de ciencia de nivel escolar y universitario básico (PIQA, SciQ, ARC-Easy, ARC-Challenge).
- No soporta tool calling, function calling ni agentes: es un modelo base sin post-entrenamiento instructivo.
- Capacidades multilingües: únicamente inglés; no se reporta un rendimiento en otros idiomas.
- Etiquetas especiales de plantilla (`<|im_start|>`, `<|im_end|>`, `<|endoftext|>`) reservadas en el vocabulario; no hay modo thinking, visión ni audio.

## Casos de uso

- Completado de texto experimental en pipelines de investigación: usar el modelo para medir perplejidad y comparar configuraciones arquitectónicas (GELU vs SwiGLU, por ejemplo) en el rango sub-130M con hardware modesto.
- Banco de pruebas de técnicas de entrenamiento: experimentar con Muon frente a AdamW en la partición de parámetros o con esquemas de permutación y barajado del loader, partiendo de un checkpoint reproducible por SHA-256.
- Generación de texto para evaluación lingüística: ejecutar BLiMP o pares mínimos sobre el checkpoint para estudiar el apoyo de un modelo de 128M a fenómenos sintácticos; su 78,04 % de acierto en BLiMP lo hace útil como línea base.
- Estudio de escalado en modelos pequeños: usar el presupuesto de 15,73 mil millones de tokens objetivo como referencia para calibrar experimentos propios en el orden de 100-200M de parámetros.
- Fine-tuning ligero para tareas de texto muy acotadas (clasificación o etiquetado y completado de plantillas) sobre corpus en inglés dentro de la ventana de 2.048 tokens, aprovechando el tamaño reducido de los pesos (0,5 GB) para caber en una única GPU de consumo.
- Educación y docencia de arquitecturas transformer: el código custom `PollockForCausalLM` y la historia técnica en `training-history/r008.md` sirven como material didáctico para explicar SwiGLU, tokenización BPE byte-level y validación de splits.
- Pruebas de integración de infraestructura: dado el bajo coste computacional, se puede desplegar como servicio de referencia en CI para validar cuantizaciones, motores de inferencia o pipelines de tokenización antes de mover cargas a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---:|---:|
| Modelado de lenguaje | Minimal EN validation (split completo) | Full-validation loss | 2,4507743919 |
| Pares mínimos lingüísticos | BLiMP | Accuracy | 0,780358209 |
| Modelado de lenguaje | LAMBADA OpenAI | Accuracy | 0,3132156026 |
| Modelado de lenguaje | LAMBADA OpenAI | Perplexity | 42,073792848 |
| Completado de opción múltiple | HellaSwag | Normalized accuracy | 0,3043218482 |
| Razonamiento físico elemental | PIQA | Normalized accuracy | 0,6169749728 |
| Preguntas de ciencia | SciQ | Normalized accuracy | 0,643 |
| Preguntas de ciencia elementales | ARC-Easy | Normalized accuracy | 0,4255050505 |
| Preguntas de ciencia avanzadas | ARC-Challenge | Normalized accuracy | 0,2474402730 |

No se han publicado resultados de benchmarks comparativos con modelos de referencia en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32 con 128M de parámetros: entorno a 0,5-0,6 GB por pesos más activaciones y KV cache para 2.048 tokens; cabe holgadamente en cualquier GPU de consumo actual.
- En fp16/bf16, los pesos ocupan aproximadamente 256 MB (alrededor de 0,25 GB), con overhead adicional de activaciones y caché de atención.
- GPU recomendadas: cualquier tarjeta con 2-4 GB de VRAM (RTX 3060, RTX 4090, T4, L4); también funciona en CPU con `llama.cpp` o Transformers en modo CPU, aunque más lento.
- Sí cabe en GPU de consumo: en RTX 3060 o superior se puede ejecutar con margen amplio; incluso en GPUs integradas o memoria unificada puede ser viable en cuantizaciones baja.
- Opciones de despliegue: transformadores con el código custom `PollockForCausalLM`, `vLLM` o `TGI` tras conversión (no se confirma compatibilidad en la información disponible), `llama.cpp`/`Ollama` si se convierte a GGUF (no se publica conversión).
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 128M de parámetros y 2.048 tokens de contexto, la latencia debería ser muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Pollock 1.6 (r008) | 127,8M | 2.048 | Términos mixtos de datasets de origen | Hugging Face (SLM-Records/SlayerLab__pollock-mini-lm-125m) |
| GPT-2 small | 124M | 1.024 | MIT | Hugging Face (openai-community/gpt2) |
| nanoGPT ejemplo (124M) | 124M | 1.024 | MIT (código) | GitHub (karpathy/nanoGPT) |
| DistilGPT-2 | 82M | 1.024 | Apache-2.0 | Hugging Face (distilbert/distilgpt2) |

No se dispone de datos comparativos de benchmarks con estas alternativas en la información proporcionada; la comparativa se limita a tamaño, contexto, licencia y disponibilidad. Tampoco se han encontrado modelos de la misma categoría con resultados directamente comparables publicados en la model card.

## Limitaciones y advertencias

- Modelo base sin post-entrenamiento instructivo: no responde preguntas ni sigue instrucciones de forma fiable; está diseñado para completar texto.
- Sesgos conocidos: no se documentan análisis de sesgo; al entrenarse sobre una mezcla de 15 fuentes en inglés sin filtrado demográfico declarado, es esperable que reproduzca sesgos presentes en el corpus.
- Riesgo de alucinación: elevado para un modelo de 128M; los resultados en HellaSwag (0,30) y ARC-Challenge (0,25) indican un razonamiento limitado más allá de la coherencia local.
- Limitaciones de contexto e idioma: ventana máxima de 2.048 tokens y soporte exclusivo de inglés; no hay multilingüismo degradado documentado, simplemente no está cubierto.
- Restricciones de licencia: `mixed-upstream-dataset-terms` con enlace a `LICENSE.md`; los términos heredados de los datasets pueden imponer condiciones adicionales para uso comercial. Revisar antes de cualquier despliegue productivo.
- Uso no recomendado: el autor indica explícitamente que no es para producción ni para aplicaciones de alto riesgo.
- Los resultados de benchmarks están marcados como no verificados por el autor; el número de descargas y likes en el Hub es cero, lo que sugiere poca validación comunitaria.
- Licencia del código y compatibilidad con motores estándar: el modelo requiere código custom (`PollockForCausalLM`) y no se debe esperar que `GPT2LMHeadModel` funcione sin ajustes; las conversiones a GGUF no están publicadas.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/SLM-Records/SlayerLab__pollock-mini-lm-125m)
- [Licencia](https://huggingface.co/SlayerLab/pollock-mini-lm-125m/blob/main/LICENSE.md)
- [Dataset SlayerLab/minimal-en-corpus-5b](https://huggingface.co/datasets/SlayerLab/minimal-en-corpus-5b)
- [nanoGPT (referencia de implementación)](https://github.com/karpathy/nanoGPT)
- [Historia técnica r008](https://huggingface.co/SlayerLab/pollock-mini-lm-125m/blob/main/training-history/r008.md)
- [Changelog](https://huggingface.co/SlayerLab/pollock-mini-lm-125m/blob/main/CHANGELOG.md)
