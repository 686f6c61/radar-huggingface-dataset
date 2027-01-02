# XiajieGuo/vyutpatti-tangut-8b-sft

## Resumen

Vyutpatti-Tangut-8B es un ajuste fino (SFT) experimental del modelo Qwen/Qwen3-8B orientado a filología de la lengua tangut (xixia), con especial énfasis en textos budistas y terminología especializada. Lo desarrolla XiajieGuo y se publica en Hugging Face bajo licencia Apache 2.0. El modelo amplía el vocabulario del Qwen3-8B con 6.176 tokens atómicos de tangut y 6.073 embeddings inicializados semánticamente, manteniendo `embed_tokens` y `lm_head` sin atar (untied) y descongelados durante el entrenamiento.

El problema que aborda es la ausencia de capacidades sólidas para el tangut en modelos generales: un idioma muerto con escritura logográfica compleja y un corpus limitado. El modelo se entrenó con 3 épocas de CPT sobre el corpus v3.1 (unas 2,0M de tokens por época) seguidas de 2 épocas de SFT con longitud máxima de 1.280 tokens, todo en una única pasada sobre una A100 de 40 GB.

Es relevante ahora como primera ampliación de escala del diseño de tokenizador nativo de tangut a un modelo de 8B, aunque el propio autor advierte de que está infraentrenado y rinde peor que la línea de 4B en casi todas las suites. Debe tratarse como material de investigación y borrador filológico, no como herramienta de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3-8B |
| Parametros totales | 8.239.494.144 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (SFT con MAX_LEN=1280) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tangut (txg), chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8.239.494.144 parámetros, y le añade 6.176 tokens atómicos de tangut al vocabulario, junto con 6.073 embeddings inicializados semánticamente. Las matrices `embed_tokens` y `lm_head` permanecen sin atar (untied) y se descongelaron durante el ajuste usando el optimizador `paged_adamw_8bit` en una sola A100-40GB.

El entrenamiento se hizo en una única pasada: 3 épocas de continuación de preentrenamiento (CPT) sobre el corpus v3.1 (aproximadamente 2,0M de tokens por época, con `cpt_train_loss = 1.0739`), seguidas de 2 épocas de SFT con `MAX_LEN=1280` y `sft_eval_loss = 0.2945`. El autor señala que el conjunto de validación difiere de las ejecuciones anteriores de la línea 4B, por lo que las pérdidas no son comparables. A diferencia de la línea 4B, que acumuló varias rondas de CPT/SFT incluyendo un currículo de fonología *Wenhai* de 5.605 caracteres, esta versión de 8B no incorpora esas rondas adicionales.

## Capacidades

- Generación de texto y traducción entre tangut y chino o inglés, con soporte específico para vocabulario filológico de budismo.
- Recuperación aumentada (Few-Shot RAG) en tareas de traducción y terminología sobre textos budistas.
- Reparación determinista de glosas `\glb` en el corpus *Leilin* V4 (medida tras post-proceso `GX2024.11`).
- Sondeo de anti-alucinación mediante plantillas de rechazo entrenadas.
- Procesamiento multilingüe limitado a tangut (txg), chino (zh) e inglés (en).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- Capacidad de parafraseo y respuesta bilingüe orientada a glosario filológico.

## Casos de uso

- Apoyo a la traducción de textos budistas tangut al chino o al inglés: el modelo procesa fragmentos de sūtras y genera borradores de traducción con terminología especializada, útil como primera capa antes de la revisión de un filólogo.
- Revisión de glosas interlineales: dado un texto tangut con anotaciones `\glb`, el modelo puede completar y reparar etiquetas gramaticales, aunque los resultados requieren verificación experta.
- Construcción de léxicos y glosarios: el modelo reproduce terminología budista (por ejemplo, 60 términos budistas y 40 verbos medidos en las suites), lo que permite acelerar la extracción de equivalentes para bases de datos filológicas.
- Exploración de fonología *Wenhai*: a pesar del rendimiento bajo en esa suite (34,33% en modo RAG), puede servir de apoyo inicial en la consulta de lecturas fonológicas, siempre con revisión manual.
- Investigación sobre tokenizadores nativos para lenguas logográficas: su diseño de vocabulario extendido con embeddings inicializados semánticamente es un caso de estudio para quienes trabajan en idiomas de baja recursos.
- Sistemas de recuperación documental filológica: integrado con RAG sobre corpus budistas, puede servir para localizar paralelos y citas canónicas en borradores automáticos.
- Evaluación comparativa de modelos: sirve como referencia experimental para medir el efecto de escalar de 4B a 8B en un dominio de lengua muerta.

## Benchmarks y rendimiento

Resultados publicados por el autor (una única ejecución con decodificación greedy, sin semillas repetidas; conjuntos pequeños):

| Suite | 4B sft-v3.1 | 8B sft |
|---|---:|---:|
| 80 ítems budistas — zero-shot / Few-Shot RAG | 54,22% / 58,25% | 51,47% / 54,40% |
| `Tangut-Bench` macro — zero-shot / RAG | 41,28% / 42,02% | 31,68% / 32,42% |
| `phonology_wenhai` (RAG) | 80,67% | 34,33% |
| 40 sondas de alucinación (score / fabricación) | 98,25% / 2,50% | 95,75% / 5,00% |
| 30 cláusulas *Leilin* V4 tras reparación `\glb` (alineación 1:1 / conservación de caracteres) | 100% / 100% | 96,67% / 100% |
| 60 términos budistas / 40 verbos | 61,80% / 60,62% | 58,48% / 54,96% |

El autor indica que algunos géneros individuales superan al 4B (por ejemplo *Avataṃsaka* con 85,40%), pero cada género solo tiene unos 6-7 frases de test y corresponden a sūtras de origen chino donde domina el recuerdo del canon chino. No se comparan resultados con MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el entrenamiento se realizó en una A100-40GB con `paged_adamw_8bit`.
- GPU recomendadas: A100-40GB (la usada en el ajuste); para inferencia en precisión completa se requiere una GPU con al menos 16 GB de VRAM en bf16/fp16, aunque este dato es una estimación no confirmada en la documentación.
- En GPU de consumo: no se confirma; un modelo de ~8,2B en bf16 no cabe en GPUs de consumo de 24 GB sin cuantización.
- Opciones de despliegue: no disponibles en la información proporcionada; los pesos están en safetensors, por lo que no se documenta compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (suite budista 80 ítems) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Vyutpatti-Tangut-8B (SFT) | 8,24B | no disponible | 51,47% zero-shot / 54,40% RAG | Apache 2.0 | Hugging Face |
| Vyutpatti-Tangut-4B (sft-v3.1) | ~4B (no disponible exacto) | no disponible | 54,22% zero-shot / 58,25% RAG | Apache 2.0 | Hugging Face |
| Qwen3-8B (base) | 8,24B | no disponible | no disponible para tangut | Apache 2.0 | Hugging Face |

La comparativa se limita a la línea del propio autor y al modelo base; no se han encontrado otros modelos públicos de tangut de tamaño comparable en la información disponible.

## Limitaciones y advertencias

- Estado experimental e infraentrenado: el propio autor recomienda usar `vyutpatti-tangut-4b-sft-v3.1` para trabajo real.
- Restauración de lagunas de manuscrito (`□`) no aprendida: `cloze_restore` se mantiene en 12,33% en todos los checkpoints y el modelo tiende a copiar un carácter ya presente en la línea.
- Análisis sintáctico UD débil (~22%).
- Glosado de Leipzig en el `Tangut-Bench` heredado (~37-40%), por debajo del mejor resultado previo v1.2 (49,53%).
- Anti-alucinación limitada a plantillas: el rechazo es fiable en las 40 sondas de estilo entrenado, pero las indicaciones compuestas pueden producir paralelos tibetanos o sánscritos fabricados. No se ha medido el rechazo excesivo.
- Few-Shot RAG puede filtrar contenido: copia ocasionalmente títulos o frases de ejemplos recuperados en sus traducciones.
- Las métricas son automáticas (solapamiento de caracteres y heurísticas de términos clave) sin evaluación humana experta.
- Tamaños de test muy reducidos (80 frases budistas, 40 sondas, 30 cláusulas, 60 términos, 40 verbos, 150 ítems de `Tangut-Bench`) y una sola ejecución por suite.
- En sūtras traducidos del chino, los buenos resultados parciales reflejan memoria del canon chino del modelo base, no comprensión real del tangut; los textos traducidos del tibetano siguen en el 35-50%.
- Las cifras de *Leilin* V4 se miden tras el post-proceso determinista `GX2024.11` `\glb`, no sobre salida cruda.
- Las salidas son borradores académicos que requieren verificación filológica experta.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está validado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-8b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Línea recomendada 4B: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft-v3.1
- Código y informes JSON completos: https://github.com/LeonieGUO/vyutpatti-tangut
