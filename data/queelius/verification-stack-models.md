# queelius/verification-stack-models

## Resumen

`queelius/verification-stack-models` es un repositorio de checkpoints de PyTorch publicados como parte del piloto de investigación Big-Probs Phase 1, centrado en el estudio de interfaces de razonamiento latente (latent chain-of-thought) combinadas con aprendizaje por refuerzo auto-supervisado sin profesor en modelos Transformer decoder-only de escala muy reducida. No es un modelo de propósito general, sino un conjunto de artefactos experimentales (siete variantes) que sirven para validar pipelines de entrenamiento y metodología, no para despliegue en producción.

El autor, queelius, entrena variantes con presets `micro-small` y `micro-large` de entre 984.192 y 2.853.312 parámetros, comparando interfaces discretas (pause tokens, NTP supervisado) frente a interfaces continuas o híbridas de pensamiento latente, y recompensas de RL basadas en scoring proper con anclaje congelado (Dr. GRPO + DAPO Clip-Higher). El objetivo declarado es comprobar si el RL auto-supervisado sin profesor y las interfaces latentes permiten a modelos pequeños superar a controles con pause tokens y a baselines con FLOPs equivalentes.

La relevancia actual del repositorio es metodológica: publica telemetría de entrenamiento, diagnósticos de fidelidad causal del pensamiento, calibración distribucional y veredictos de falsación reproducibles. El veredicto de la pista principal del piloto es `FALSIFIED`, es decir, ninguna variante latente ni de RL superó simultáneamente al control de pause tokens (B3, 0,0 %) y al baseline con FLOPs equivalentes (B2, 6,2 %). El repositorio es útil como referencia negativa y como infraestructura reproducible para experimentos de latent-CoT a pequeña escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (variantes: NTP supervisado, pause tokens, latent continuo, híbrido latente) |
| Parametros totales | 984.192 (micro-small) a 2.853.312 (micro-large); variantes latentes entre 1.000.704 y 1.033.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

Se trata de Transformers decoder-only de escala micro, con presets `micro-small` (~984K parámetros) y `micro-large` (~2,85M). El repositorio explora cuatro interfaces de cómputo: NTP supervisado puro (B1, B2), pause tokens (B3), pensamiento latente continuo (B4) e híbrido latente (I2-Hybrid). Las variantes de RL (RL-R1, RL-R3) usan interfaz discreta con recompensas basadas en scoring proper (`R1_exact` y `R3_brier`) bajo esquema `T2_self`, es decir, auto-supervisado sin profesor.

El entrenamiento combina una fase supervisada (80 pasos en los brazos B1-B4) con una fase de RL (20 pasos en I2-Hybrid, RL-R1 y RL-R3), usando Dr. GRPO con DAPO Clip-Higher, `group_size=4`, `thought_len=6`, `n_ahead=4`, `seed=42` y `n_train=600`. El dataset es `queelius/big-probs-phase1-data`, estratificado por profundidad de salto (`d={2,4}` en distribución, `d={6,8}` fuera de distribución). La innovación metodológica es el uso de recompensas de scoring proper con ancla congelada y la comparación controlada contra pause tokens y baselines con FLOPs emparejados; no hay innovaciones de arquitectura tipo atención lineal o decodificación especulativa.

## Capacidades

- Generación de texto autoregresiva a escala micro, limitada a tareas sintéticas de razonamiento multi-salto del dataset de fase 1.
- Razonamiento multi-paso con profundidades de salto de 2 a 8, con caída acusada fuera de distribución (d=6 y d=8).
- Interfaz de pensamiento latente continuo (B4) e híbrida (I2-Hybrid) con `thought_len=6`.
- Aprendizaje por refuerzo auto-supervisado sin profesor (Dr. GRPO + DAPO Clip-Higher) en las variantes RL.
- Calibración distribucional evaluada con ECE y Brier score en dos regímenes (determinista y aleatorio).
- Diagnósticos de fidelidad causal del pensamiento mediante swap y truncación format-matched.
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Reproducción de experimentos de latent-CoT a pequeña escala: el repositorio incluye checkpoints, telemetría y artefactos de evaluación que permiten replicar el piloto completo en CPU, útil para validar pipelines antes de escalar a modelos de 160M/410M/1.0B.
- Referencia negativa en investigación de RL para razonamiento: el veredicto `FALSIFIED` documenta que, en este régimen, las interfaces latentes y el RL auto-supervisado no superan a los controles, lo que sirve como baseline citable en publicaciones.
- Estudio de fidelidad del pensamiento: los diagnósticos de swap y truncación permiten analizar si el cómputo latente es causalmente relevante, con métricas reproducibles (`ΔNLL_swap`, `ΔNLL_trunc`).
- Evaluación de calibración en modelos pequeños: las tablas de ECE y Brier en regímenes determinista y aleatorio sirven para estudiar sobreconfianza en modelos de escala micro.
- Docencia y formación: los siete brazos con diferencias controladas (parámetros, FLOPs, interfaz, recompensa) son un material didáctico compacto para explicar diseño experimental en RL y latent-CoT.
- Validación de infraestructura de entrenamiento: al ejecutarse en CPU con `n_train=600` y 80 pasos supervisados, sirve para probar pipelines de RLVR, logging de telemetría y evaluación antes de consumir GPU H100.

## Benchmarks y rendimiento

Resultados publicados en la model card para el tag `micro-pilot-v1` (seed=42, n_train=600, sup_steps=80, rl_steps=20):

| Arm | Params | FLOPs/tok (vs B2) | Exact Acc | Hard-BPB | OOD pass@max_k | Reg3 ECE |
|---|---:|---:|---:|---:|---:|---:|
| B1 | 984.192 | 0,34x | 3,1 % | 2,318 | 31,2 % | 0,005 |
| B2 | 2.853.312 | 1,00x | 6,2 % | 2,266 | 31,2 % | 0,040 |
| B3 | 984.704 | 1,71x | 0,0 % | 2,317 | 31,2 % | 0,032 |
| B4 | 1.000.704 | 1,74x | 3,1 % | 2,272 | 18,8 % | 0,045 |
| RL-R1 | 984.192 | 3,10x | 3,1 % | 2,326 | 31,2 % | 0,026 |
| RL-R3 | 984.192 | 3,10x | 1,6 % | 2,309 | 25,0 % | 0,040 |
| I2-Hybrid | 1.033.600 | 2,51x | 3,1 % | 2,271 | 37,5 % | 0,032 |

Veredicto de la pista 1 §5.5: `FALSIFIED`. Ningún brazo latente ni de RL superó simultáneamente al control de pause tokens B3 (0,0 %) y al baseline B2 con FLOPs equivalentes (6,2 %). El mejor candidato, I2-Hybrid, alcanzó 3,1 % con 2,51x los FLOPs de B2. En precisión por profundidad, todos los brazos caen a 0,0 % en d=4 salvo B1 (12,5 % en d=2) y B2 (6,2 % en d=2). No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para todos los brazos (máximo ~2,85M parámetros); entrenamiento viable en CPU según la propia model card.
- GPU recomendadas: no se requieren GPU para inferencia ni para reproducir el micro-piloto; el autor indica explícitamente que es CPU micro-scale. Para el escalado a 160M/410M/1.0B se mencionan H100 en la fase Stage 1, pero esos checkpoints no están en este repositorio.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo; no hay versiones GGUF, llama.cpp, Ollama, vLLM ni TGI publicadas.
- Latencia y throughput: no disponibles; a esta escala son irrelevantes para producción.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| queelius/verification-stack-models (este) | 0,98M–2,85M | no disponible | Latent-CoT + RLVR auto-supervisado, piloto CPU | MIT | Hugging Face (0 descargas) |
| Alternativas de latent-CoT a escala micro | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de RLVR con GRPO/DAPO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (latent-CoT con RLVR a escala micro) en la documentación proporcionada. La comparativa interna entre los siete brazos del propio repositorio (B1–B4, RL-R1, RL-R3, I2-Hybrid) es la referencia válida para evaluar el rendimiento relativo.

## Limitaciones y advertencias

- Veredicto experimental `FALSIFIED`: el piloto no demuestra ventaja de las interfaces latentes ni del RL auto-supervisado frente a los controles; no debe presentarse como un modelo con capacidades de razonamiento superiores.
- Escala micro: con menos de 3M parámetros, la precisión exacta máxima es del 6,2 % (B2) y cae a 0,0 % en profundidades d=4 en la mayoría de brazos.
- Ámbito restringido: entrenado solo en inglés y sobre el dataset sintético `queelius/big-probs-phase1-data`; no generaliza a tareas abiertas.
- Sin capacidades de tool calling, agentes, visión ni audio.
- Riesgo de alucinación: no evaluado en la información disponible; a esta escala y con este dominio sintético, la generación libre carece de garantías.
- Sesgos: no documentados; el dataset es sintético y estratificado, sin análisis de sesgo publicado.
- Licencia MIT: permite uso comercial, pero el modelo no es apto para producción por su escala y ámbito.
- Sin versiones cuantizadas ni formatos de despliegue estándar (GGUF, vLLM); requiere cargar checkpoints PyTorch directamente.
- Los resultados corresponden a una única semilla (`seed=42`) y a un piloto de 80 pasos supervisados y 20 de RL; la varianza entre semillas no está reportada.

## Enlaces

- Hugging Face: https://huggingface.co/queelius/verification-stack-models
- Código y metodología: https://github.com/queelius/big-probs
- Dataset estratificado: https://huggingface.co/datasets/queelius/big-probs-phase1-data
