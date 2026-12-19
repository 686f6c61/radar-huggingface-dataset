# queelius/big-probs-phase1-models

## Resumen

`queelius/big-probs-phase1-models` es un repositorio de checkpoints promocionados del programa de investigación `verification-stack` (anteriormente `big-probs`), mantenido por el autor `queelius`. No se trata de un modelo base nuevo, sino de una colección de checkpoints derivados de `Qwen/Qwen2.5-1.5B` obtenidos mediante técnicas de reinforcement learning, cada uno asociado a una "pista" (track) experimental distinta: RL on-policy con prefijo, GRPO con muestras nulas y RL diferido con CCMV.

El propósito del repositorio es archivar únicamente los checkpoints "campeones" promocionados tras ablaciones multi-semilla, mientras que el resto de experimentos permanece en un registro ligero en GitHub. Los tres tracks reportan métricas verificadas sobre GSM8K, MBPP y SVAMP, con ganancias notables respecto al modelo base o al SFT en algunos casos.

El modelo subyacente es `Qwen2.5-1.5B`, un transformer de 1.5B parámetros con licencia MIT en este repositorio. El tamaño total del repo es de 3.2 GB, correspondiente al checkpoint completo en `bf16` del Track 1 (3.09 GB) más los LoRA de los Tracks 2 y 3 (36 MB cada uno).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-1.5B) |
| Parametros totales | 1.5B (modelo base Qwen2.5-1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B) |
| Tipos de cuantizacion | No disponible (checkpoints en bf16 y LoRA r=16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint completo bf16 y adaptadores LoRA) |

## Arquitectura y entrenamiento

Los checkpoints se basan en `Qwen/Qwen2.5-1.5B`, un transformer decoder-only de 1.5B parámetros. Sobre este modelo base se aplican tres pipelines de reinforcement learning distintos:

- **Track 1 (On-Policy Prepended RL):** RL on-policy con prefijo, checkpoint completo en bf16 (3.09 GB). Reporta 51.0% en GSM8K, 86.7% en OOD SVAMP (+20.6 pp frente a SFT), 82.0% en Cloze, relL2=0.0464 y CKA=0.9991.
- **Track 2 (Phi-4 Test + 4-Null GRPO):** GRPO con muestras de test y cuatro nulas, adaptador LoRA r=16 (36 MB). Reporta 42.0% en MBPP-100 greedy no visto, 38.25% en modo muestreado y 0.0% de "spec-echo AST docstring bloat".
- **Track 3 (Capped CCMV Delayed RL):** RL diferido con CCMV acotado, LoRA r=16 (36 MB). Reporta 64.0% en GSM8K-100 EM (frente a 41.0% del base), ECE=0.135, r=+0.776 y w4=0.0052 (98.3% de decaimiento de bloat).

El repositorio incluye etiquetas asociadas a `verification-stack`, `latent-cot`, `anti-goodhart`, `peer-prediction` y `ccmv`, lo que indica que las innovaciones técnicas giran en torno a mecanismos de verificación, cadenas de pensamiento latentes y mitigación de recompensas mal especificadas (anti-Goodhart). No se proporcionan detalles sobre el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento matemático (GSM8K, SVAMP).
- Generación de código (MBPP-100) con evaluación greedy y muestreada.
- Cloze completion (82.0% en Track 1).
- Entrenamiento con técnicas de RL on-policy, GRPO y RL diferido (CCMV).
- Soporte de cadenas de pensamiento latentes (latent-cot) según las etiquetas del repo.
- Mecanismos anti-Goodhart y peer-prediction según las etiquetas del repo.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- **Investigación en RL para LLMs:** los tres tracks sirven como referencia reproducible para comparar algoritmos de RL (on-policy con prefijo, GRPO con nulas, RL diferido con CCMV) sobre un mismo modelo base de 1.5B, con métricas verificadas y semillas fijas (2047, 2031, 2046).
- **Razonamiento matemático de dominio acotado:** el Track 3 alcanza 64.0% en GSM8K-100 EM frente al 41.0% del base, lo que lo hace adecuado para prototipos de resolución de problemas aritméticos de primaria/secundaria en entornos de investigación.
- **Generación de código en benchmarks controlados:** el Track 2 reporta 42.0% en MBPP-100 greedy no visto, útil para evaluar pipelines de generación de código con adaptadores LoRA ligeros (36 MB) que se pueden superponer al modelo base sin duplicar pesos.
- **Estudio de calibración y sobreconfianza:** el Track 3 reporta ECE=0.135 y correlación r=+0.776, relevante para investigaciones sobre calibración de modelos y detección de alucinaciones en tareas matemáticas.
- **Análisis de "bloat" en cadenas de razonamiento:** las métricas w4=0.0052 y 98.3% de decaimiento de bloat, junto con el 0.0% de spec-echo AST docstring bloat del Track 2, permiten estudiar cómo el RL afecta a la verbosidad de las cadenas de pensamiento.
- **Reproducibilidad de experimentos:** el repositorio acompaña un ledger con 55 ejecuciones completadas y 97 claims con SHA-256, lo que lo hace adecuado para auditorías y replicaciones de resultados de RL.

## Benchmarks y rendimiento

| Track | Modelo base | Benchmark | Resultado | Referencia |
|---|---|---|---|---|
| Track 1 | Qwen2.5-1.5B | GSM8K | 51.0% | — |
| Track 1 | Qwen2.5-1.5B | OOD SVAMP | 86.7% | +20.6 pp vs SFT |
| Track 1 | Qwen2.5-1.5B | Cloze | 82.0% | — |
| Track 1 | Qwen2.5-1.5B | relL2 / CKA | 0.0464 / 0.9991 | — |
| Track 2 | Qwen2.5-1.5B | MBPP-100 greedy (unseen) | 42.0% | — |
| Track 2 | Qwen2.5-1.5B | MBPP-100 sampled | 38.25% | — |
| Track 2 | Qwen2.5-1.5B | Spec-echo AST docstring bloat | 0.0% | — |
| Track 3 | Qwen2.5-1.5B | GSM8K-100 EM | 64.0% | 41.0% base |
| Track 3 | Qwen2.5-1.5B | ECE / r / w4 | 0.135 / +0.776 / 0.0052 | 98.3% bloat decay |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia:** el checkpoint completo en bf16 ocupa 3.09 GB, por lo que se necesitan aproximadamente 4-6 GB de VRAM para inferencia en bf16 con overhead de activaciones y KV cache. Los adaptadores LoRA (36 MB) se superponen al modelo base Qwen2.5-1.5B, que en bf16 ronda los 3 GB.
- **GPU recomendadas:** cualquier GPU con al menos 6-8 GB de VRAM para bf16 (RTX 3060 12GB, RTX 4070, RTX 4090, A100, H100). Para cuantización a 4 bits, GPUs con 4 GB podrían ser suficientes, aunque no se proporcionan checkpoints cuantizados.
- **Consumer GPU:** sí cabe en GPUs de consumo como RTX 3060, RTX 4060 Ti o superiores en bf16; en cuantización 4-bit cabría en GPUs de 4 GB.
- **Opciones de despliegue:** al estar en formato safetensors y basarse en Qwen2.5-1.5B, es compatible con vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión) y transformers. No se proporcionan configuraciones de despliegue específicas en el repositorio.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| queelius/big-probs-phase1-models (Track 3) | 1.5B (LoRA) | No disponible | 64.0% (GSM8K-100 EM) | MIT | Hugging Face |
| Qwen/Qwen2.5-1.5B (base) | 1.5B | No disponible en esta ficha | 41.0% (GSM8K-100 EM según el repo) | Apache 2.0 (modelo base) | Hugging Face |
| Otros modelos de 1.5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa más relevante es contra el propio Qwen2.5-1.5B base, ya que los tres tracks son fine-tunes de RL sobre él. No se dispone de datos de benchmarks de otros modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- **Modelo de investigación:** el repositorio está orientado a investigación en RL y verificación, no a producción generalista. Las métricas reportadas son sobre benchmarks específicos (GSM8K-100, MBPP-100, SVAMP) y no garantizan rendimiento general.
- **Idioma:** solo inglés según el campo `language: en`; no hay evidencia de capacidades multilingües.
- **Contexto:** la longitud de contexto no se especifica en la información proporcionada; se hereda de Qwen2.5-1.5B, pero conviene verificarla antes de usos con contexto largo.
- **Riesgo de alucinación:** no se reportan métricas de alucinación; el ECE=0.135 del Track 3 sugiere calibración imperfecta.
- **Licencia:** MIT para el repositorio, pero el modelo base Qwen2.5-1.5B tiene su propia licencia (Apache 2.0); conviene revisar ambas para uso comercial.
- **Checkpoints parciales:** los Tracks 2 y 3 son adaptadores LoRA r=16, no checkpoints completos; requieren cargar el modelo base Qwen2.5-1.5B para su uso.
- **Reproducibilidad:** las métricas provienen de semillas concretas (2047, 2031, 2046); la varianza entre semillas no se detalla en la información proporcionada.
- **Sin cuantizaciones oficiales:** no se ofrecen versiones GGUF, GPTQ o AWQ en el repositorio.
- **Descargas y likes:** 0 descargas y 0 likes en el momento de la consulta, lo que indica un repositorio reciente y con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/queelius/big-probs-phase1-models
- Repositorio GitHub del programa: https://github.com/queelius/verification-stack
- Dataset de benchmarks: https://huggingface.co/datasets/queelius/verification-stack-data
