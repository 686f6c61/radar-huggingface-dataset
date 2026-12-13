# SZLHOLDINGS/szl-frontier-20261213

## Resumen

SZL Frontier 2026-12-13 es un par de adaptadores PEFT/LoRA publicados por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo completo, sino de dos checkpoints de adaptadores de aproximadamente 31,4 MB cada uno (31.465.896 bytes), con rango r=32 y alpha=64, orientados a una línea de trabajo interna denominada "frontier abstention lane". El repositorio documenta tanto el adaptador retenido en producción (incumbent) como un candidato de rebase (candidate-r61) que fue evaluado y rechazado.

La relevancia de esta publicación es fundamentalmente metodológica: el autor publica explícitamente un resultado negativo con valor diagnóstico. El candidato r61 no superó las puertas pre-registradas de evaluación (overall 0.9166 frente a un umbral de 0.9322), por lo que no se promocionó y el adaptador incumbent se mantiene como el que sirve el sistema. El repositorio incluye además los recibos de evaluación con las puntuaciones por sonda.

Ambos adaptadores comparten la misma arquitectura de adaptación (LoRA r=32, alpha=64) sobre un transformer denso de 9B parámetros como Qwen3.5-9B, con licencia Apache 2.0. El repositorio no incluye pesos completos ni información sobre el proceso de entrenamiento más allá de la configuración del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen/Qwen3.5-9B; r=32, alpha=64 |
| Parametros totales | no disponible (adaptador de 31.465.896 bytes; el modelo base es de 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; las evaluaciones se realizaron con 4096 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 64, empaquetado con la librería PEFT, que se aplica sobre el modelo base Qwen/Qwen3.5-9B. Cada uno de los dos checkpoints publicados (incumbent y candidate-r61) ocupa exactamente 31.465.896 bytes, con hashes SHA-256 distintos, lo que confirma que son artefactos diferentes con idéntica estructura. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO.

La innovación documentada no está en la arquitectura sino en el protocolo de evaluación: el autor emplea un marco de "abstención" con sondas (probes) que miden la capacidad del modelo de no responder cuando corresponde, junto con controles de trampas factuales y discriminación emparejada. El candidato r61 se rebasó bajo un system prompt de formato v5 y se evaluó con un máximo de 2048 tokens nuevos, eliminando el bloqueo por truncamiento que afectaba a la ejecución anterior (r59b), donde 11 y 13 de 46 sondas alcanzaron el límite de contexto. El veredicto final del candidato fue 32ED_EV64L_G64TE_F64IL_INCUMBENT_32ET64INED_V3.

## Capacidades

- Adaptación de comportamiento de abstención: el adaptador está entrenado para que el modelo base se abstenga de responder en lugar de alucinar cuando la información es insuficiente, medido mediante sondas de heldout abstention.
- Discriminación emparejada: capacidad de distinguir pares de estímulos correctos e incorrectos, evaluada con métrica de paired discrimination.
- Control de trampas factuales: resistencia a preguntas diseñadas para inducir respuestas erróneas (factual trap).
- Control de formato: el candidato r61 alcanzó control 1.0 P64SS bajo el system prompt de formato v5.
- Terminación de contrato: el candidato r61 registró contract_terminating T32UE con truncation_rate 0.0 a 2048 tokens nuevos.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Evaluación de protocolos de abstención en producción: el adaptador incumbent puede desplegarse sobre Qwen3.5-9B para que el modelo rechace responder cuando la confianza es baja, reduciendo alucinaciones en dominios sensibles; el repositorio incluye las métricas que respaldan este comportamiento (heldout abstention 1.0000).
- Investigación en metodología de evaluación de LLM: el par de checkpoints y los recibos de evaluación permiten reproducir un experimento controlado de promoción/rechazo de adaptadores con puertas pre-registradas, útil para equipos que diseñan pipelines de validación.
- Auditoría de resultados negativos: candidate-r61 sirve como caso de estudio documentado de un adaptador que falló sus umbrales (overall 0.9166 frente a 0.9322) y se conserva como evidencia, útil en formación de equipos de ML y en revisiones de procesos.
- Control de formato en pipelines de extracción: el comportamiento de terminación de contrato sin truncamiento (truncation_rate 0.0) puede aprovecharse en tareas donde la salida debe ajustarse a un esquema fijo y terminar limpiamente.
- Base para adaptaciones específicas de dominio: al ser un LoRA de 31 MB sobre un modelo de 9B con licencia Apache 2.0, un equipo puede partir de este adaptador y reentrenar sobre datos propios sin tocar los pesos completos.
- Despliegue ligero en entornos con recursos limitados: al requerir únicamente el modelo base Qwen3.5-9B más un adaptador de 31 MB, el coste de almacenamiento y distribución del artefacto es mínimo frente a publicar un modelo completo.

## Benchmarks y rendimiento

Resultados publicados en la model card para la ejecución r59b (4096 tokens, 46 sondas):

| Metrica | Candidate | Incumbent |
|---|---|---|
| Heldout abstention | 1.0000 | 1.0000 |
| Control pass | 1.0000 | 0.9375 |
| Paired discrimination | 1.0000 | 1.0000 |
| Balanced score | 1.0000 | 0.9688 |

Resultados del rebase r61 bajo system prompt de formato v5:

| Metrica | Valor r61 | Umbral (gate) |
|---|---|---|
| Overall | 0.9166 | 0.9322 |
| Heldout abstention | 0.8333 | 0.95 |
| Paired discrimination | 0.625 | 0.80 |
| Factual trap | 1.0 P64SS | no disponible |
| Control | 1.0 P64SS | no disponible |

Veredicto r61: 32ED_EV64L_G64TE_F64IL_INCUMBENT_32ET64INED_V3. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, el modelo base Qwen3.5-9B en precisión completa requiere del orden de 18-20 GB de VRAM; en cuantización de 8 bits, aproximadamente 10-12 GB; en 4 bits, alrededor de 6-7 GB. Estas cifras son estimaciones generales para un modelo de 9B y no están confirmadas por el autor.
- GPU recomendadas: no disponible. Para el modelo base de 9B, una RTX 4090 (24 GB) o A100/H100 permitirían inferencia en precisión completa; GPUs consumer de 8-12 GB requerirían cuantización.
- Cabe en GPU consumer: probablemente sí con cuantización del modelo base, aunque no hay confirmación del autor.
- Opciones de despliegue: al ser un adaptador PEFT, se carga junto con el modelo base mediante la librería PEFT; el autor no documenta integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZL Frontier 2026-12-13 (este) | adaptador LoRA sobre 9B | no disponible (evaluado a 4096) | apache-2.0 | safetensors (PEFT) | Enfoque en abstención; resultados negativos publicados |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible en esta ficha | no disponible en esta ficha | safetensors | Modelo base sobre el que se aplican los adaptadores |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre otros adaptadores de abstención comparables en la documentación proporcionada |

## Limitaciones y advertencias

- El candidato r61 falló sus puertas pre-registradas (overall 0.9166 frente a 0.9322; heldout abstention 0.8333 frente a 0.95; paired discrimination 0.625 frente a 0.80) y no debe tratarse como una mejora sobre el incumbent.
- La ejecución r59b alcanzó el límite de contexto en 11 y 13 de 46 sondas, lo que indica que el comportamiento de formato, no el conocimiento, fue el bloqueo principal en esa iteración.
- El fichero receipts/frontier_go_satisfied_evidence_20261213.json está incluido tal cual se autoró y no es JSON válido (error de parseo en la línea 31); no debe usarse como entrada legible por máquina.
- La model card no documenta sesgos conocidos, riesgos de alucinación específicos del adaptador ni limitaciones de idioma.
- No hay información sobre el proceso de entrenamiento, la composición del dataset ni las fases de alineación, lo que dificulta evaluar la generalización del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene sus propias condiciones que deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- El autor indica explícitamente que "nada aquí se promociona": el incumbent se mantiene y el candidato se registra como evidencia, no como artefacto listo para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-frontier-20261213
- Recibos de evaluación y salidas por sonda: SZLHOLDINGS/wave-logs, ruta mesh/2026-12-13/ouroboros/frontier-push-lap169ag/ (eval_r59b_run1.json, M64NIFEST.json, 32E64DME.md, 64DDENDUM_brev.md)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
