# OpenAgents/zealot-base-96m-v1

## Resumen

`zealot-base-96m-v1` es un encoder bidireccional no generativo de 94,57 millones de parámetros desarrollado por OpenAgents como tronco compartido ("trunk") de su familia de modelos Zealot, orientada a tareas de agente de programación y estado de harness. Se ha entrenado desde cero en Coax (`OpenAgentsInc/psionic`) sobre 115.000 millones de tokens de código y trazas de harness de agentes de código, depurados mediante un sistema de decontaminación en tres capas (`ExposureLedger`) que reporta cero documentos filtrados frente a benchmarks como SWE-bench, LiveCodeBench, SciCode o CyberGym.

Su relevancia radica en que no es un modelo de chat ni de generación de texto, sino un backbone de extracción de características que alimenta a los modelos derivados `zealot-gate-96m-q8-v1` (Zealot-Gate, Zealot-Watchdog y Zealot-Redact) dentro de Psionic Code. El autor declara una latencia P99 inferior a 2,5 ms en Apple Silicon y una arquitectura pensada para operar como "system one" (decisión rápida y barata) sin necesidad de mantener caché KV de un LLM de frontera.

Con una ventana de 4.096 tokens, tokenizador BPE de 32.768 entradas con etiquetas estructurales de harness y licencia Apache 2.0, el modelo se posiciona como una pieza de infraestructura ligera para predicción de estado de ejecución (códigos de salida, diagnósticos) y clasificación de spans en pipelines de agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (GQA, 12 cabezas Q / 2 KV, `d_head = 64`), `QK-RMSNorm`, puerta sigmoide en la salida de atención, skip de valor `x0` |
| Parámetros totales | 94.571.296 (metadatos del Hub: 119.712.528) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (`RoPE theta = 50.000`), ventana deslizante local `W = 512` en proporción 3:1 con capas globales en `{3, 7, 11, 15}` |
| Tipos de cuantización | `FeQ8` simétrico (95,19 MB); el repo publica pesos BF16 (239,45 MB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16) |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional de 16 capas con `d_model = 768` y FFN SwiGLU de `d_ff = 1.280`. Emplea atención agrupada (GQA) con 12 cabezas de consulta y 2 de clave/valor, normalización `QK-RMSNorm`, una puerta sigmoide sobre la salida de atención y un skip de valor `x0`. El esquema híbrido de contexto combina capas con ventana deslizante local de 512 tokens y capas globales en las posiciones 3, 7, 11 y 15, con `RoPE theta = 50.000` para soportar hasta 4.096 tokens. El tokenizador `zealot-bpe-32k.zbpe` tiene 32.768 entradas (128 × 256) y es un BPE a nivel de byte sin pérdida para código, CLI, ANSI y diffs, más 16 etiquetas estructurales de harness con round-trip del 100 % vía `#forall`.

El entrenamiento se realizó en dos fases sobre un total de 115.000 millones de tokens: una Fase 1 de 100.000 millones con contexto de 1.024 y una Fase 2 de 15.000 millones con contexto de 4.096. El optimizador es Per-Head Muon / `Dion3` en StableHLO, con Gram Newton-Schulz en `f16`/`f32`, Cautious Weight Decay y planificación WSD. La decontaminación usa `ExposureLedger` con SHA-256, MinHash de 13 gramos con Jaccard ≥ 0,50 y ascendencia de repositorio/commit, reportando cero documentos filtrados frente a TB 2.0, TB 4.1 (dev/confirm/vault), SWE-bench, LiveCodeBench, SciCode y CyberGym.

## Capacidades

- Extracción de características bidireccional sobre código y trazas de harness de agentes.
- Predicción de spans de estado de ejecución: códigos de salida (`[EXIT_CODE]`) y diagnósticos (`[DIAG]`).
- Predicción de resultado (outcome) y modelado de lenguaje enmascarado (MLM) sobre código fuente.
- Procesamiento de contexto de hasta 4.096 tokens con ventana local de 512.
- Tokenización sin pérdida de bytes para código, CLI, secuencias ANSI y diffs.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No dispone de soporte declarado de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponible.

## Casos de uso

- Clasificación de estado de ejecución en pipelines de agentes: el modelo predice spans `[EXIT_CODE]` y `[DIAG]` con exactitud declarada del 98,55 % y 98,65 %, lo que permite etiquetar automáticamente la salida de un comando o test sin invocar un LLM generativo.
- Watchdog de agentes de código: como tronco de `Zealot-Watchdog`, se usa para detectar desviaciones o condiciones anómalas en la traza de ejecución con latencia P99 inferior a 2,5 ms en Apple Silicon, sin coste de caché KV.
- Redacción de secretos en logs: como tronco de `Zealot-Redact`, sirve para identificar spans sensibles en salidas de CLI, diffs o trazas antes de persistirlas o mostrarlas.
- Filtrado de contexto para LLM de frontera: al ser un encoder barato, puede puntuar fragmentos de código o trazas y decidir qué se envía al modelo generativo, reduciendo el coste de contexto.
- Detección de fugas en evaluación de modelos: el propio esquema `ExposureLedger` y los benchmarks de harness permiten emplear el modelo para auditar si un dataset de evaluación contiene código o trazas ya vistos.
- Análisis offline de repositorios: extracción de embeddings de código para búsqueda, deduplicación o agrupación de fragmentos, aprovechando el tokenizador byte-level sin pérdida.
- Preentrenamiento y ajuste fino de cabezas específicas: al ser un tronco reutilizable con licencia Apache 2.0, se puede congelar y añadir cabezas de clasificación para tareas propias de harness o de código.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Métrica | Fase 1 (`step-040000`, 100B tok) | Fase 2 (`zealot-base-96m-v1`, +15B 4K tok) | Delta |
|---|---:|---:|---:|
| `code1k_nll` | 0,245293 | 0,211588 | −13,74 % |
| `h512_nll` | 0,343216 | 0,247702 | −27,83 % |
| `h1k_nll` | 0,367052 | 0,237477 | −35,30 % |
| `h2k_nll` | 0,388890 | 0,266142 | −31,56 % |
| `h4k_nll` | 0,347016 | 0,226292 | −34,79 % |
| `h4k_ppl` | 1,4148 | 1,2539 | −11,37 % |
| Exactitud de span `[EXIT_CODE]` | 92,75 % | 98,55 % | +5,80 pp |
| Exactitud de span `[DIAG]` | 52,74 % | 98,65 % | +45,91 pp |

Conjunto de evaluación: Psionic Zealot Held-Out 4K Harness Suite (`openagents/zealot-harness-eval-4k`), con verificación de fuga cero vía `ExposureLedger`. La métrica `1K Source-Code MLM NLL` reportada en el `model-index` es 0,211588. No se han publicado en la información disponible resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que además no son aplicables a un encoder no generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,24 GB en BF16 (239,45 MB de pesos) y unos 0,10 GB en `FeQ8` (95,19 MB), más activaciones y buffers de atención para 4.096 tokens.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100 ni H100. Funciona en CPU y en Apple Silicon.
- Cabe en GPU de consumo: sí, en cualquier RTX, GTX o iGPU moderna; el cuello de botella es la latencia, no la memoria.
- Opciones de despliegue: al ser un `safetensors` de arquitectura personalizada (`psionic` / `Coax`), no hay soporte declarado en vLLM, llama.cpp, Ollama ni TGI; el despliegue previsto es mediante el runtime de OpenAgents (`OpenAgentsInc/psionic`).
- Latencia: P99 inferior a 2,5 ms en Apple Silicon según el autor; throughput no disponible.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos de la misma categoría. Como referencia estructural, los encoders bidireccionales de tamaño comparable (por ejemplo, la familia BERT-base de 110M de parámetros, con contexto de 512) difieren en contexto (4.096 frente a 512), tokenizador (byte-level con etiquetas de harness frente a WordPiece) y dominio de entrenamiento (código y trazas de agentes frente a texto general). No obstante, no hay datos de rendimiento cruzados en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo no generativo: no puede usarse para chat, generación de texto ni razonamiento libre; solo extrae características y predice spans o resultados.
- Los benchmarks declarados están marcados como `verified: false` y proceden de un conjunto de evaluación propio del autor, no de terceros independientes.
- Contexto máximo de 4.096 tokens; entradas más largas requieren truncado o segmentación.
- Idiomas soportados no disponibles: el entrenamiento se centra en código y trazas de harness, por lo que el rendimiento en lenguaje natural general no está caracterizado.
- Sesgos conocidos: no disponibles; al entrenarse sobre código y trazas de agentes, puede heredar sesgos de esos corpus (por ejemplo, estilos de código o convenciones de CLI concretas).
- Riesgo de alucinación: no aplica en el sentido generativo, pero las predicciones de span y outcome pueden ser erróneas fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios.
- Dependencia del runtime `psionic`/Coax: la arquitectura es personalizada y no está integrada en los ecosistemas habituales de inferencia, lo que puede complicar el despliegue en producción.
- Discrepancia de parámetros: la model card declara 94.571.296 parámetros y los metadatos del Hub 119.712.528; conviene verificar el recuento real antes de planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/OpenAgents/zealot-base-96m-v1
- Repositorio del runtime: `OpenAgentsInc/psionic` (referenciado en la model card; URL no disponible)
- Modelo derivado: `OpenAgents/zealot-gate-96m-q8-v1` (referenciado en la model card; URL no disponible)
- Conjunto de evaluación: `openagents/zealot-harness-eval-4k` (referenciado en el `model-index`; URL no disponible)
