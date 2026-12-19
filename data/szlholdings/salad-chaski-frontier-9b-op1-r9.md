# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r9

## Resumen

`salad-chaski-frontier-9b-op1-r9` es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base `Qwen/Qwen3.5-9B`. No es un modelo completo, sino un artefacto de ajuste fino que se carga sobre el modelo base mediante la librería `peft` de Hugging Face. El repositorio ocupa 0,2 GB y contiene cuatro archivos de pesos dentro de la carpeta `final/`, junto con el tokenizador.

El adaptador pertenece a la línea interna "salad-chaski-frontier-9b-op1" del estate de SZLHOLDINGS, descrita en la model card como un programa de "abstention-aware frontier" sobre Qwen3.5-9B. La propia tarjeta lo marca explícitamente como un artefacto histórico y superado ("historical/superseded frontier artifact"), reemplazado por la ronda operativa `SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25` en el momento de la auditoría (2026-12-06).

Su relevancia práctica es limitada: se trata de un artefacto de procedencia interna con cero descargas y cero likes en el momento de la consulta, sin datos públicos de evaluación ni de idiomas. Resulta útil únicamente como referencia de linaje dentro del estate de SZLHOLDINGS o como ejemplo de adaptador LoRA cargable sobre Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Qwen3.5-9B |
| Parametros totales | No disponible (el adaptador pesa 0,2 GB en el repo; el modelo base Qwen3.5-9B tiene 9B según su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en safetensors; la cuantizacion aplica al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT adapter, subcarpeta `final/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT, probablemente LoRA, pensado para aplicarse sobre `Qwen/Qwen3.5-9B` (transformer decoder-only de la familia Qwen 3.5). La model card no detalla el rango LoRA, los módulos objetivo ni los hiperparámetros de entrenamiento. Tampoco se documentan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La única información técnica verificable en la tarjeta es el procedimiento de carga: se instancia el modelo base en `bfloat16`, se envuelve con `PeftModel.from_pretrained` apuntando a la subcarpeta `final/` y se carga el tokenizador desde el mismo repositorio. La generación de ejemplo registrada en la "recepción" de verificación (2026-12-08T03:09:05Z) comienza con el texto `'Thinking Process:\n1.  **'`, lo que sugiere que el adaptador induce un modo de razonamiento con etiquetas think, aunque la tarjeta no lo confirma explícitamente. El repositorio fue auditado con un escaneo de secretos sobre todos los archivos de texto y el historial de git, con cero coincidencias.

## Capacidades

- Generación de texto condicionada por el adaptador sobre Qwen3.5-9B.
- Indicios de modo de razonamiento estructurado (la generación de ejemplo arranca con "Thinking Process"), aunque no documentado formalmente.
- Capacidades heredadas del modelo base Qwen3.5-9B (no detalladas en la tarjeta).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio): no disponible.

## Casos de uso

- Reproducción de linaje interno: cargar el adaptador sobre Qwen3.5-9B para verificar el estado histórico de la línea "salad-chaski-frontier-9b-op1" dentro del estate de SZLHOLDINGS, tal como se documenta en la recepción de verificación en CPU.
- Auditoría de procedencia: usar el repositorio como evidencia de trazabilidad (escaneo de secretos, historial de git, recibos en `SZLHOLDINGS/wave-logs`) en procesos de gobernanza de modelos.
- Experimentación con PEFT: servir como ejemplo mínimo de carga de un adaptador LoRA con `PeftModel.from_pretrained` y subcarpeta `final/` en flujos de transformers.
- Comparación de rondas: contrastar el comportamiento de esta ronda (r9) frente a la ronda operativa `r20-shrink25` para estudiar la evolución del programa de ajuste.
- Base para reentrenamiento: partir de este adaptador como inicialización en experimentos de ajuste adicional sobre Qwen3.5-9B.
- Docencia y demos de PEFT: ilustrar el ciclo carga-adaptador-generación en entornos con CPU, dado que la verificación documentada se ejecutó en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; depende del modelo base Qwen3.5-9B. En `bfloat16`, un modelo de 9B requiere aproximadamente 18 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo base, cabría esperar A100/H100/L40S para `bfloat16` completo, y GPUs consumer de 24 GB (RTX 3090/4090) con cuantización del base.
- Cabe en consumer GPU: no confirmado; el adaptador en sí ocupa 0,2 GB, pero el modelo base debe residir en memoria.
- Opciones de despliegue: carga vía `transformers` + `peft` (procedimiento documentado). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles. La verificación documentada se ejecutó en CPU, sin métricas de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r9 | Adaptador PEFT sobre Qwen3.5-9B | Adaptador 0,2 GB; base 9B | No disponible | Apache 2.0 | Histórico/superado |
| salad-chaski-frontier-9b-op1-r20-shrink25 | Adaptador PEFT sobre Qwen3.5-9B | No disponible | No disponible | No disponible | Operativo en la auditoría |
| Qwen/Qwen3.5-9B | Modelo base completo | 9B | No disponible | No disponible | Base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto marcado explícitamente como histórico y superado; no debe usarse como modelo operativo.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria.
- No es un modelo autónomo: requiere cargar `Qwen/Qwen3.5-9B` como base; sin él, el adaptador es inutilizable.
- Sin datos de benchmarks, idiomas ni evaluación de sesgos.
- Riesgo de alucinación: no evaluado en la información disponible; hereda el comportamiento del modelo base y del ajuste LoRA.
- Restricciones de licencia: Apache 2.0 en el adaptador; las condiciones del modelo base Qwen3.5-9B deben verificarse por separado antes de uso comercial.
- La model card incluye referencias a gobernanza interna ("measured truth doctrine", "estate asset") que no constituyen garantías técnicas verificables externamente.
- El modo de razonamiento sugerido por la generación de ejemplo no está documentado formalmente; su comportamiento puede variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r9
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Índice del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organización en GitHub: https://github.com/szl-holdings
- Repositorio de recibos de auditoría: SZLHOLDINGS/wave-logs (referenciado en la model card; no se proporciona URL directa)
