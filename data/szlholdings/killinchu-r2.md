# SZLHOLDINGS/killinchu-r2

## Resumen

killinchu-r2 es un adaptador LoRA (PEFT) publicado por SZL Holdings sobre el modelo base `unsloth/Qwen3.5-0.8B`. No se trata de un modelo completo, sino de un ajuste fino de bajo rango (rsLoRA, rank 8, alpha 16) aplicado sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) de un transformer de aproximadamente 0,8 mil millones de parámetros. El adaptador se entrenó con QLoRA sobre el dataset propietario `SZLHOLDINGS/szl-1-doctrine-sft` más turnos verticales gobernados, en una ejecución de 120 pasos y 59 filas con una pérdida de entrenamiento medida de 1,6929.

La relevancia del artefacto es fundamentalmente metodológica: el autor acompaña los pesos con un sistema de "receipts" (recibos) auditables en formato `szl.training_receipt.v2`, con hashes SHA-256, revisión exacta del modelo base y del dataset, y una evaluación de humo (`smoke-eval-r1.json`) que registra salidas medidas sin reclamar puntuaciones de calidad. La model card es explícita en que el entrenamiento completado no equivale a aprobación de despliegue y que el modelo no está desplegado.

Por tanto, killinchu-r2 debe evaluarse como un adaptador experimental y de nicho, orientado a un vertical concreto ("estate-vertical") y con filosofía "fail-closed", más que como un modelo de propósito general. No se publican datos de benchmarks, idiomas soportados ni evaluaciones sustantivas de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-0.8B) + adaptador LoRA (rsLoRA) |
| Parametros totales | ~0,8B en el modelo base; el adaptador LoRA añade un conjunto reducido de parámetros de bajo rango (no cuantificado en la card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrenó con QLoRA; no se listan cuantizaciones de inferencia) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`), PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen3.5-0.8B` (revisión `2fc06364715b967f1860aea9cf38778875588b17`), un transformer decoder-only de la familia Qwen3.5. El ajuste es un LoRA con rsLoRA de rank 8 y alpha 16 restringido a las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), entrenado con QLoRA. La semilla declarada es 20260721 y el dataset es `SZLHOLDINGS/szl-1-doctrine-sft` (revisión `903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb`) combinado con "governed vertical turns".

El recibo de entrenamiento registra 59 filas, 120 pasos y una pérdida de entrenamiento medida de 1,6929, con estado `MEASURED`. El autor describe un "corte" de clase OSINT courier con patrón "attention-only (chaski)" para que el runner no pueda autorizar payloads, lo que sugiere un diseño de seguridad orientado a restringir capacidades de generación de contenido operativo. No se documentan número de tokens de entrenamiento, composición detallada del dataset, ni fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional sobre el modelo base Qwen3.5-0.8B.
- Ajuste orientado a un vertical específico ("estate-vertical") con turnos gobernados.
- Comportamiento "fail-closed" declarado: el diseño busca que el modelo rechace o se detenga ante entradas fuera de su ámbito.
- Herencia de las capacidades del modelo base (no verificadas en la card para este adaptador).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito para este adaptador.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de pipelines de ajuste fino reproducible: el adaptador sirve como ejemplo de entrenamiento QLoRA con recibos auditables (hashes, revisiones, pérdida medida) para equipos que necesitan trazabilidad de experimentos.
- Prototipado de asistentes de dominio restringido: al estar ajustado sobre un vertical concreto, puede usarse para probar respuestas acotadas a un ámbito definido antes de invertir en un modelo mayor.
- Investigación sobre seguridad "fail-closed": útil para estudiar cómo un adaptador de bajo rango modifica el comportamiento de rechazo de un modelo base pequeño.
- Docencia y demostraciones de PEFT: su tamaño (~0,8B) y formato de adaptador permiten cargarlo con `transformers` + `peft` en entornos modestos para ilustrar el flujo de adaptadores LoRA.
- Pruebas de integración de recibos de entrenamiento: equipos de MLOps pueden validar herramientas que consuman el esquema `szl.training_receipt.v2`.
- Baseline interno para comparar futuros adaptadores del mismo vertical, dado que la pérdida de entrenamiento (1,6929) queda registrada y es reproducible con la semilla declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card únicamente referencia una evaluación de humo (`evaluations/smoke-eval-r1.json`) que registra salidas medidas sin reclamar puntuaciones de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo base de ~0,8B en FP16 se sitúa típicamente en torno a 2 GB, y en cuantización de 4 bits por debajo de 1 GB, aunque la card no lo confirma.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo base cabría en GPUs de consumo.
- ¿Cabe en GPU de consumo? Probablemente sí, dado el tamaño del base (~0,8B), pero no está confirmado en la card.
- Opciones de despliegue: carga mediante `transformers` + `peft` (formato de adaptador PEFT). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| killinchu-r2 (este) | base ~0,8B + LoRA | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible en esta ficha | según modelo base | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con otros adaptadores o modelos de la misma categoría.

## Limitaciones y advertencias

- El autor declara explícitamente que el entrenamiento completado no constituye aprobación de despliegue y que el modelo no está desplegado.
- Dataset de entrenamiento muy reducido (59 filas, 120 pasos), lo que limita la generalización y aumenta el riesgo de sobreajuste.
- No se publican benchmarks, evaluaciones sustantivas ni datos de idiomas soportados.
- Riesgo de alucinación inherente a un modelo base pequeño; no cuantificado.
- Sesgos conocidos: no documentados.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/Qwen3.5-0.8B` antes de producción.
- El adaptador está restringido a proyecciones de atención; su efecto sobre capacidades fuera del vertical es incierto.
- La nomenclatura y estructura de la card (recibos, "fail-closed", vertical propietario) dificultan la reproducibilidad por terceros sin acceso al dataset y al repositorio de control.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/killinchu-r2
- Repositorio GitHub (wiring canónico): https://github.com/szl-holdings/killinchu
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/killinchu-r2/blob/3825a37d53c6bc3f5d9fdeed8234f52c240d7edc/adapter-unsloth/training_receipt.json
- Evaluación de humo: https://huggingface.co/SZLHOLDINGS/killinchu-r2/blob/3825a37d53c6bc3f5d9fdeed8234f52c240d7edc/evaluations/smoke-eval-r1.json
