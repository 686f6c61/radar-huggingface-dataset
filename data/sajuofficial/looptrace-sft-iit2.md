# sajuofficial/looptrace-sft-iit2

## Resumen

Looptrace-sft-iit2 es un adaptador LoRA de interpretabilidad entrenado sobre el modelo de investigación `thinkingmachines/TML-d24-varloop-research`, un transformer con bucles ("looped transformer") de 24 capas. Lo desarrolla el usuario `sajuofficial` en el contexto de la competición White Circle Halo (pista ft-inkling, con el lema "Readable is not causal"). El objetivo no es un modelo de propósito general, sino un artefacto de investigación para estudiar si el cómputo de un transformer puede hacerse causalmente legible mediante entrenamiento con intervenciones de intercambio (IIT, interchange intervention training).

El adaptador parte de un SFT supervisado por passes (`looptrace-sft-passsup:checkpoint-825`) y añade 400 pasos de una pérdida de intercambio ("swap loss") implementada en `looptrace/sft_iit.py`, con `IIT_PROB` a 1.0 y profundidades 2-3. La arquitectura del modelo base no se modifica: es un adaptador PEFT que se carga sobre el modelo original.

La relevancia es metodológica: los resultados del test de intercambio en held-out muestran que, tras el entrenamiento, la respuesta sigue al estado intercambiado en el 100% de pares a profundidad 2 y en el 95.9-97.9% a profundidad 3, frente al 0.7-6.3% antes del entrenamiento. Además, intercambiar solo la posición de la respuesta da un 0%, lo que indica que el cómputo reside en los tokens de código y no en el slot de respuesta. Es un resultado de interpretabilidad, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), modelo base `thinkingmachines/TML-d24-varloop-research` de 24 capas; el adaptador es LoRA (PEFT) sin cambios en la arquitectura |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0.2 GB en el repo; los parámetros del modelo base no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el entrenamiento se centra en trazas de código sin CoT) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); checkpoint utilizable: `checkpoint-400/` |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles de 24 capas (variante "varloop" de investigación de Thinking Machines), sobre el que se aplica un adaptador LoRA. El entrenamiento en dos fases: primero un SFT supervisado por passes (`looptrace-sft-passsup:checkpoint-825`), y después 400 pasos adicionales con una pérdida de intercambio ("swap loss") implementada en `looptrace/sft_iit.py`, con probabilidad de intervención `IIT_PROB` fijada a 1.0 y profundidades de intervención 2 y 3.

La innovación técnica es el uso de interchange intervention training (IIT) para forzar que el estado interno en ciertas profundidades sea causalmente responsable de la respuesta. El test de evaluación (`looptrace/patch_passes.py`, semilla 901) intercambia estados entre pares de ejecuciones y mide si la respuesta sigue al estado intercambiado. No se detallan el número de tokens de entrenamiento ni la composición del dataset más allá de que el dominio son trazas de código sin cadena de pensamiento ("no-CoT code tracing").

## Capacidades

- Trazado de ejecución de código sin cadena de pensamiento ("no-CoT code tracing") sobre el modelo base.
- Respuesta condicionada por estados internos en profundidades 2 y 3, verificable mediante tests de intercambio.
- Comportamiento causal medible: la respuesta sigue al estado intercambiado en el 100% de pares a profundidad 2 y 95.9-97.9% a profundidad 3 en held-out.
- Localización del cómputo en los tokens de código, no en el slot de respuesta (intercambiar solo la respuesta da 0%).
- Capacidad limitada a profundidades mayores: 34-61% a profundidad 4 y 7-25% a profundidad 5.
- Generalización cero-shot débil a pares de bucles `for` e `if/else`: 0-14%.
- No se documentan tool calling, function calling, agentes, multilingüismo ni visión.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar el adaptador para estudiar si el estado interno en profundidades concretas es causalmente responsable de la salida, mediante el script `patch_passes.py` con pares y profundidades configurables.
- Reproducción de experimentos de IIT: ejecutar el comando documentado (`--adapter sajuofficial/looptrace-sft-iit2:checkpoint-400 --pairs 300 --depths 2,3`) para replicar los resultados del test de intercambio con semilla 901.
- Auditoría de legibilidad causal: comprobar que un modelo que "parece legible" no lo es necesariamente, comparando el rendimiento antes (0.7-6.3%) y después del entrenamiento con swap loss.
- Estudio de localización de cómputo: analizar por qué intercambiar solo la posición de la respuesta da 0% y el cómputo reside en los tokens de código, informando el diseño de intervenciones futuras.
- Base para experimentos de profundidad: extender el entrenamiento a profundidades 4 y 5, donde el rendimiento cae a 34-61% y 7-25%, para investigar los límites del método.
- Docencia y divulgación: ilustrar con un caso concreto y reproducible cómo se mide la causalidad interna en transformers con bucles, usando los logs en `looptrace/results/`.

## Benchmarks y rendimiento

Resultados del test de intercambio en held-out (`patch_passes.py`, semilla 901):

| Profundidad | Antes del swap training | Despues (adaptador checkpoint-400) |
|---|---|---|
| 2 | 0.7-6.3% | 100% |
| 3 | 0.7-6.3% | 95.9-97.9% |
| 4 | No disponible | 34-61% |
| 5 | No disponible | 7-25% |
| Solo posicion de respuesta | No disponible | 0% |
| Cero-shot en pares `for` e `if/else` | No disponible | 0-14% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el adaptador LoRA ocupa 0.2 GB, pero el modelo base de 24 capas requiere memoria adicional no especificada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base `thinkingmachines/TML-d24-varloop-research`; los scripts de evaluación (`patch_passes.py`) se ejecutan con Python y el adaptador desde Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| looptrace-sft-iit2 | No disponible (LoRA sobre base de 24 capas) | No disponible | IIT sobre transformer con bucles, no-CoT code tracing | Apache-2.0 | Hugging Face (adaptador) |
| looptrace-sft-passsup | No disponible | No disponible | SFT supervisado por passes (fase previa) | No disponible | Hugging Face (adaptador) |
| thinkingmachines/TML-d24-varloop-research | No disponible | No disponible | Modelo base de investigación con bucles | No disponible | Hugging Face |

No se dispone de datos de rendimiento de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo de propósito general: no se documentan capacidades de texto, código o matemáticas fuera del trazado no-CoT.
- Generalización cero-shot muy débil a pares `for` e `if/else` (0-14%).
- El efecto causal decae con la profundidad: 34-61% a profundidad 4 y 7-25% a profundidad 5.
- Intercambiar solo la posición de la respuesta da 0%, lo que limita el uso del método a intervenciones sobre tokens de código.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma; al ser un adaptador de investigación, no hay evaluación de seguridad para producción.
- Licencia Apache-2.0 permite uso comercial del adaptador, pero el modelo base puede tener condiciones propias no detalladas.
- Repo con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni soporte documentado más allá de los enlaces indicados.

## Enlaces

- Hugging Face: https://huggingface.co/sajuofficial/looptrace-sft-iit2
- Writeup: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
- Código (rama `work`, carpeta `looptrace/`): https://github.com/iam-saju/halo
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
