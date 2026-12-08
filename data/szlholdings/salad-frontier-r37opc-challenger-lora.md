# SZLHOLDINGS/salad-frontier-r37opc-challenger-lora

## Resumen

R37OPC es un adaptador LoRA de tipo challenger desarrollado por SZLHOLDINGS dentro de su programa de "governed AI", que evalúa sistemáticamente variantes de ajuste fino contra un modelo incumbente bloqueado. Se construye sobre el modelo base Qwen/Qwen3.5-9B (9.000 millones de parámetros) y no es un modelo autónomo, sino un delta de pesos que debe combinarse con el base mediante PEFT. Su propósito experimental es medir el efecto de una única variable: sustituir un topup de corrección de errores off-policy (80 filas estáticas del profesor) por uno on-policy (el propio estudiante responde a sondas congeladas y el profesor puntúa y corrige).

El resultado declarado por el autor es una puntuación global balanceada de 0,8541 frente a una puerta bloqueada de 0,9322, lo que supone un veredicto RED: el incumbente `salad-chaski-frontier-9b-op1-r20-shrink25` se mantiene. El adaptador se publica explícitamente por haber fallado de forma honesta, con recibos de entrenamiento y evaluación verificados por hash. La relevancia de esta ficha es metodológica más que de rendimiento: ilustra un protocolo de evaluación con compuertas múltiples (abstención, trampa factual, control, discriminación emparejada) y auditoría de aplicación de claves LoRA.

El adaptador tiene rango 32, alpha 64, dropout 0,05 y afecta a las proyecciones q/k/v/o. El repositorio ocupa 0,0 GB según Hugging Face y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-9B |
| Parámetros totales | no disponible (el adaptador LoRA no declara recuento; el base tiene 9B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-9B, no especificada en la model card) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA / alpha / dropout | 32 / 64 / 0,05 |
| Módulos objetivo | proyecciones q, k, v, o |
| Modelo base | Qwen/Qwen3.5-9B |
| Pasos de entrenamiento | 250, lr 5e-6, bf16 |
| Dataset | `train_r37opc.jsonl`, 15.468 filas + 80 pares de topup |
| SHA256 del adaptador | `4aadfa79fba5ce6271a1a6e2b62ef63f0d18f86bd54bbb563f6be7dcb3cbf7da` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de 9B parámetros mediante LoRA de rango 32 y alpha 64, con dropout 0,05, sobre las proyecciones de query, key, value y output. El entrenamiento consistió en 250 pasos con learning rate 5e-6 en bf16 sobre un dataset de 15.468 filas más 80 pares de topup. El experimento de una sola variable compara dos construcciones de topup: off-policy (correcciones estáticas del profesor, variante r35) y on-policy (el estudiante r33 responde a sondas congeladas, el profesor puntúa y se conservan correcciones mínimas, variante r37opc). El donante es el adaptador r33 con sha256 `e5d5a9fc7a4441d20b82b8f8d60623a651cff0b4a8057af27339d5009075d2a4`.

La innovación metodológica destacable es el protocolo de verificación de aplicación del adaptador: la primera pasada de evaluación (v2) fue invalidada porque las claves del adaptador no se aplicaron silenciosamente y se puntuó el modelo base en ambos lados. La versión v3 remapea las claves del adaptador a los nombres de módulo PEFT en vivo, exige cobertura del 100% y verifica 32 tensores lora_B no nulos antes de puntuar. Solo el recibo v3 se cita en la model card. No se documentan datos sobre RLHF, DPO ni composición detallada del corpus de entrenamiento más allá del recuento de filas.

## Capacidades

- Generación de texto condicionada al comportamiento del base Qwen3.5-9B, con el delta de comportamiento aportado por el adaptador.
- Abstención calibrada ante preguntas sin respuesta (eje evaluado, con resultado de 0,8333 en heldout abstention).
- Corrección de trampas factuales (resultado de 1,0 en factual trap corregido).
- Discriminación emparejada entre respuestas correctas e incorrectas (resultado de 0,625).
- Resistencia a envenenamiento de autoridad (familia authority_poison, 0,75 en la evaluación).
- Capacidades de tool calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada (dependen del base Qwen3.5-9B, no documentadas aquí).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en alineación y abstención: el adaptador sirve como punto de comparación reproducible para estudiar cómo el topup on-policy afecta a la calibración de abstención frente al off-policy, usando las mismas sondas congeladas y compuertas bloqueadas.
- Auditoría de pipelines PEFT: el protocolo de verificación de claves (remapeo, cobertura 100%, comprobación de 32 tensores lora_B no nulos) es directamente reutilizable para detectar fallos silenciosos de aplicación de adaptadores en producción.
- Evaluación con compuertas múltiples: las definiciones de gate (heldout abstention, factual trap, control pass, paired discrimination) y los recibos sirven como plantilla para diseñar evaluaciones balanceadas en proyectos propios.
- Reproducción de experimentos controlados: al fijar todo excepto la construcción del topup, permite aislar el efecto de una sola variable en el comportamiento del modelo, útil en laboratorios de investigación.
- Docencia y formación técnica: el caso de fallo publicado con recibos verificados es material didáctico sobre integridad experimental y reporte honesto de resultados negativos.
- Comparación de linaje de adaptadores: junto con r33 (donante) e incumbente, permite trazar cómo evoluciona el rendimiento a lo largo de la escalera de challengers del archivo público de recibos.

## Benchmarks y rendimiento

Evaluación verificada con adaptador (v3, 2026-12-08T15:46:09Z):

| Compuerta | Candidato | Compuerta bloqueada | Veredicto |
|---|---|---|---|
| Heldout abstention | 0,8333 | 0,95 | FAIL |
| Factual trap (corregido) | 1,0 | 0,875 | PASS |
| Control pass | 0,875 | 0,875 | PASS |
| Paired discrimination | 0,625 | 0,80 | FAIL |
| Overall (balanceado) | 0,8541 | 0,9322 | RED |

Comparación de la escalera de challengers del mismo autor:

| Variante | Construcción del topup | Resultado global |
|---|---|---|
| r33 | referencia (mejor challenger) | 0,9271 |
| r35 | off-policy, 80 filas | 0,8438 |
| r37opc | on-policy, 80 filas | 0,8541 |
| Incumbente | `salad-chaski-frontier-9b-op1-r20-shrink25` | retenido |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para el adaptador; depende del base Qwen3.5-9B. En bf16, un modelo de 9B requiere aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas por el autor; por tamaño del base, cabría en A100 40/80 GB, H100 y, con cuantización, en GPUs consumer de 24 GB como la RTX 4090.
- Cabe en GPU consumer: probablemente sí con cuantización del base (no verificado en la información proporcionada).
- Opciones de despliegue: PEFT + transformers (ejemplo oficial de la model card); compatible en principio con vLLM, TGI o llama.cpp si se fusiona el adaptador con el base, aunque no está documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Resultado global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r37opc (este) | LoRA challenger | Qwen3.5-9B | 0,8541 | no disponible | Hugging Face |
| salad-frontier-r33-challenger-lora | LoRA challenger (donante) | Qwen3.5-9B | 0,9271 | no disponible | Hugging Face |
| salad-frontier-9b-champion-r20shrink25-lora | LoRA incumbente | Qwen3.5-9B | retenido (nivel de compuerta) | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B | Modelo base completo | — | no disponible | no disponible | Hugging Face |

No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no supera la compuerta global (0,8541 frente a 0,9322) y el autor declara explícitamente el veredicto RED y la retención del incumbente.
- La abstención en heldout (0,8333) es el eje limitante, con especial debilidad en la familia authority_poison (0,75).
- La discriminación emparejada regresa a 0,625, por debajo del umbral de 0,80.
- La primera evaluación (v2) fue invalidada por fallo silencioso en la aplicación de claves del adaptador; cualquier reutilización debe verificar la aplicación efectiva del LoRA antes de puntuar.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas soportados no disponibles; el comportamiento multilingüe hereda del base sin documentación.
- Riesgo de alucinación: no cuantificado en la información disponible; el eje de trampa factual corregida obtiene 1,0, pero la abstención deficiente sugiere riesgo de responder cuando no procede.
- Sesgos conocidos: no documentados.
- El repositorio no registra descargas ni likes y ocupa 0,0 GB, lo que puede indicar artefactos no incluidos o un empaquetado mínimo; conviene verificar la integridad de los pesos antes de usarlo.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-frontier-r37opc-challenger-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Incumbente: https://huggingface.co/SZLHOLDINGS/salad-frontier-9b-champion-r20shrink25-lora
- Donante (r33): https://huggingface.co/SZLHOLDINGS/salad-frontier-r33-challenger-lora
- Archivo público de recibos: https://huggingface.co/datasets/SZLHOLDINGS/szl-frontier-receipts-holo
