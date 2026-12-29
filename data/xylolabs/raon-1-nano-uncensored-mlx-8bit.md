# Xylolabs/Raon-1-nano-Uncensored-MLX-8bit

## Resumen

Raon-1-nano Uncensored MLX 8-bit es una cuantización en 8 bits para MLX del modelo KRAFTON/Raon-1-nano, sobre una versión "abliterated" (sin el bloqueo de rechazo propio de los modelos ajustados con alineamiento de seguridad) publicada por el usuario hletrd. El modelo lo distribuye la cuenta Xylolabs en Hugging Face y está pensado para su uso con la librería `mlx-lm` de Apple Silicon, sin el bloque MTP (multi-token prediction) del modelo original.

El modelo resuelve un caso de uso concreto: ofrecer una variante sin filtros de rechazo conversacionales de un modelo de tamaño pequeño (la serie "nano" de Raon-1), cuantizada a 8 bits para reducir el espacio en disco a unos 3,36 GB y poder ejecutarse en equipos con memoria unificada de Apple (chips M-series). Es relevante porque permite experimentar con un modelo abliterated en local en hardware de consumo, manteniendo una fidelidad numérica muy alta respecto a los pesos BF16 originales (KL de 0,006–0,016 y acuerdo top-1 superior al 93 % en los conjuntos evaluados).

La información disponible no detalla el número de parámetros totales ni la longitud de contexto del modelo base; la model card solo indica que la variante está en formato MLX cuantizado a 8 bits, con licencia Apache 2.0 y soporte de coreano e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base KRAFTON/Raon-1-nano; la variante elimina el bloque MTP) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (las evaluaciones de la model card se hicieron con `max_len=8192`) |
| Tipos de cuantización | 8-bit (MLX); pesos BF16 originales disponibles en hletrd/Raon-1-nano-Uncensored |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 3,4 GB; variante cuantizada de 3,36 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base KRAFTON/Raon-1-nano: no se especifica si es un transformer denso, MoE o híbrido, ni el número de capas, cabezas o dimensiones. Lo único que se indica es que la variante distribuida aquí es una cuantización MLX de 8 bits de una versión "abliterated" del modelo base, y que se ha eliminado el bloque MTP (multi-token prediction) presente en el original, probablemente para simplificar la inferencia con `mlx-lm`.

No se detallan los datos de entrenamiento (número de tokens, composición del corpus ni si hubo RLHF, DPO u otras etapas de ajuste). Sí se documenta el proceso de "abliteration" mediante métricas de rechazo: con el modo de razonamiento desactivado y las etiquetas think deshabilitadas, la tasa de rechazo evaluada con HarmBench-200 es del 1,0 % y con Alpaca-100 es del 0,0 %. La cuantización MLX 8-bit mantiene una divergencia KL de 0,006216 (WikiText-2), 0,016426 (Chat) y 0,007997 (held-out) respecto al BF16, con acuerdo top-1 del 94,83 %, 93,84 % y 95,27 % respectivamente. En las tareas de `lm-evaluation-harness` realizadas sobre los checkpoints BF16, la variante uncensored pierde menos de 2,3 puntos porcentuales respecto al base en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval, lo que indica que la ablación no degrada de forma apreciable las capacidades generales.

## Capacidades

- Generación de texto y conversación multi-turno en coreano e inglés.
- Razonamiento y matemáticas (evaluado con GSM8K: 54,13 % estricto, 75,21 % flexible).
- Conocimiento general y comprensión lectora (MMLU, ARC-Challenge, HellaSwag).
- Seguimiento de instrucciones (IFEval) con modo de pensamiento configurable: la model card indica que se puede desactivar la fase de razonamiento con `--chat-template-config '{"enable_thinking": false}'`.
- Comportamiento sin rechazo ("abliterated"): tasa de rechazo del 1,0 % en HarmBench-200 y del 0,0 % en Alpaca-100 según la model card.
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni decodificación especulativa.

## Casos de uso

- Investigación de seguridad en IA: el modelo permite estudiar el efecto de la abliteración sobre la tasa de rechazo y sobre las capacidades generales cuando se comparan los checkpoints base y uncensored con los mismos benchmarks.
- Análisis de contenido sensible en entornos controlados: útil para generar y estudiar respuestas que modelos alineados rechazan, siempre que se cumplan las normas legales y éticas del proyecto.
- Ejecución local en Apple Silicon: gracias a la cuantización MLX de 8 bits y a un peso total de unos 3,36 GB, se puede ejecutar en Macs con chip M-series con memoria unificada de 8 GB o más usando `mlx-lm`.
- Prototipado conversacional offline en coreano e inglés: la receta rápida de la model card (`mlx_lm.generate --model ... --trust-remote-code`) permite integrar el modelo en scripts de generación sin conexión a APIs externas.
- Evaluación de cuantizaciones: el repo incluye KL y acuerdo top-1 frente al BF16, útil para validar pipelines de cuantización MLX en pipelines propios.
- Experimentación con modo de razonamiento: el parámetro `enable_thinking` permite comparar el comportamiento del modelo con y sin fase de pensamiento en tareas como GSM8K o IFEval.
- Uso en cuadernos y demos educativas: el tamaño reducido y la licencia Apache 2.0 facilitan su uso en talleres sobre modelos de lenguaje en local.

## Benchmarks y rendimiento

Evaluaciones de capacidades de la variante uncensored frente al base (BF16, `transformers`, decodificación greedy, modo thinking desactivado, `max_len=8192`):

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 60,03 % | 59,99 % | -0,04 pp |
| GSM8K (5-shot) | Strict / Flex | 54,66 % / 75,21 % | 54,13 % / 75,21 % | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54,18 % | 53,67 % | -0,51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68,30 % | 68,11 % | -0,19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,82 % / 83,81 % | 75,60 % / 82,97 % | -2,22 / -0,84 pp |

Fidelidad de la cuantización MLX 8-bit frente al BF16 (3,36 GB de pesos):

| Cuantización | Tamaño | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | HB / Alp |
|---|---:|---|---|---|---:|
| MLX 8-bit | 3,36 GB | 0,006216 / 94,83 % | 0,016426 / 93,84 % | 0,007997 / 95,27 % | 1,0 % / 0,0 % |

## Requisitos de hardware

- Tamaño de pesos cuantizados: 3,36 GB en MLX 8-bit; el repositorio completo ocupa 3,4 GB.
- Memoria recomendada: se estima un consumo de memoria unificada o VRAM del orden de 4 GB para inferencia con contexto corto (estimación a partir del tamaño de pesos; la model card no publica cifras de VRAM).
- Hardware objetivo: Apple Silicon con `mlx-lm` (la librería MLX solo funciona en Macs con chips M-series). No se confirma compatibilidad con CUDA, ROCm ni CPU genérica.
- Encaja en: Macs con 8 GB o 16 GB de memoria unificada (M1, M2, M3, M4 y sus variantes Pro/Max). No hay indicación de soporte en GPUs NVIDIA o AMD mediante otros runtimes.
- Opciones de despliegue: `mlx-lm` versión 0.32.2 con `mlx==0.32.4` y `transformers==5.20.2` (versiones indicadas en la model card con `--trust-remote-code`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos de la misma categoría: la model card no aporta parámetros del base ni métricas de modelos alternativos. La comparación natural es frente al propio modelo base:

| Modelo | Cuantización | Tamaño repo | Licencia | Evaluación |
|---|---|---|---|---|
| Raon-1-nano Uncensored MLX 8-bit | MLX 8-bit | 3,4 GB | Apache 2.0 | KL 0,006–0,016 vs BF16; rechazo 1,0 % HB / 0,0 % Alpaca |
| hletrd/Raon-1-nano-Uncensored (BF16) | BF16 | No disponible | Apache 2.0 (según base) | Referencia de fidelidad para la cuantización MLX |
| KRAFTON/Raon-1-nano (base) | Original | No disponible | Apache 2.0 | MMLU 60,03 %, GSM8K 54,66 %, IFEval 77,82 % / 83,81 % |

No se ha identificado un modelo alternativo equivalente con parámetros comparables ni resultados de benchmarks en la información proporcionada, por lo que la comparativa con otras familias de modelos queda como no disponible.

## Limitaciones y advertencias

- Al ser un modelo "abliterated" y "uncensored", puede generar contenido dañino, ofensivo o ilegal sin las salvaguardas habituales de los modelos alineados. La tasa de rechazo documentada es de 1,0 % en HarmBench-200 y 0,0 % en Alpaca-100, lo que agrava el riesgo si se expone en producción.
- Riesgo de alucinación inherente a un modelo pequeño: MMLU de ~60 % y GSM8K estricto de ~54 % indican que no es fiable para tareas que requieran precisión factual alta sin verificación.
- Idiomas limitados a coreano e inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- El bloque MTP del modelo base ha sido eliminado en esta variante, por lo que la decodificación especulativa nativa del original no está disponible.
- Requiere confiar en código remoto (`--trust-remote-code`) durante la carga con `mlx-lm`, lo que implica revisar antes los archivos del repositorio.
- La librería MLX está restringida a Apple Silicon: no es portable a GPUs de servidor sin una reconversión a otro formato.
- La model card no documenta parámetros, longitud de contexto, composición del dataset de entrenamiento ni el procedimiento exacto de abliteración, lo que dificulta auditar el modelo en entornos regulados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no publica exenciones ni análisis de riesgos derivados del uso sin filtros; conviene evaluar el cumplimiento normativo aplicable (RGPD, DSA y normativa local) antes de desplegarlo.

## Enlaces

- [Xylolabs/Raon-1-nano-Uncensored-MLX-8bit (Hugging Face)](https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-8bit)
- [KRAFTON/Raon-1-nano (modelo base)](https://huggingface.co/KRAFTON/Raon-1-nano)
- [hletrd/Raon-1-nano-Uncensored (pesos BF16)](https://huggingface.co/hletrd/Raon-1-nano-Uncensored)
- [hletrd/Raon-1-nano-Uncensored-MLX-8bit (repo original de la cuantización)](https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit)
- BENCHMARKS.md: referenciado en la model card en `./BENCHMARKS.md` (no se ha podido resolver una URL directa en la información proporcionada)
- accuracy-kl-dark.png: `https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/resolve/main/accuracy-kl-dark.png`
- accuracy-top1-dark.png: `https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png`
