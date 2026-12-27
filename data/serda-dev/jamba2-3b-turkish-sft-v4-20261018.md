# serda-dev/Jamba2-3B-Turkish-SFT-v4-20261018

## Resumen

Jamba2-3B-Turkish-SFT-v4-20261018 es un candidato privado de ajuste fino supervisado (SFT, *supervised fine-tuning*) sobre una base derivada de Jamba 2 de 3B de parámetros, publicado por el usuario serda-dev en Hugging Face. Su propósito declarado en la model card es mejorar el rendimiento en turco respecto al modelo de producción v2 (serda-dev/Jamba2-3B-Turkish-SFT-v2-20261015), del que deriva por linaje directo (`base_revision` `c8ee3888c486fa49d8d9e798a632c9f7ce664d7a`).

El estado del artefacto es explícitamente experimental: la model card marca `accepted: false`, `training_complete: false`, `stopped: false` y `production_model_replaced: false`, con seis *gates* de calidad evaluados y todos ellos en falso (pilot, training_complete, full_benchmark, skill_floors, stopping, language_retention). El entrenamiento se detuvo en el paso 100 de 771 esperados (`expected_steps: 771`), seleccionado como `best_step`. Un *pilot gate* parcial reporta 37 aciertos frente a 2 del baseline en el set nuevo, con controles de matemáticas (55 frente a 19) y lectura (64 frente a 64), aunque el propio gate se marca como no superado por fallos en *stopping* y *language_retention*.

Su relevancia es limitada y acotada al desarrollo: sirve como snapshot intermedio reproducible para evaluar la estrategia de SFT en turco, con linaje completo (SHA-256 del manifiesto, revisión base) y protocolo público. No es un modelo apto para producción ni para evaluación comparativa como si fuera un release estable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Jamba 2 (asumida por el nombre del repo; la model card no detalla la arquitectura interna) |
| Parámetros totales | 3B (según el identificador del repo; no confirmado en la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos se almacenan en safetensors; el entrenamiento usó BF16 con masters FP32) |
| Idiomas soportados | turco (objetivo declarado del SFT); cobertura completa no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base: no se documentan número de capas, ratio MoE, tamaño de capa, mecanismo de atención ni dimensiones. Por el nombre del repositorio se infiere que parte de Jamba 2 (familia híbrida Transformer-Mamba), pero esto no está confirmado en los materiales publicados y debería verificarse contra el repo base `serda-dev/Jamba2-3B-Turkish-SFT-v2-20261015`.

El proceso de entrenamiento sí está documentado en detalle. Se realizó SFT de pesos completos con el método `Full-weight BF16 working model with FP32 optimizer masters; AdamW8bit; assistant-only loss`: pesos de trabajo en BF16, estados del optimizador en FP32, AdamW de 8 bits y pérdida calculada únicamente sobre las respuestas del asistente. Estaba previsto un total de 771 pasos, pero el entrenamiento se detuvo o cortó en el paso 100, que se registró como `best_step`. La pérdida media de los primeros 10 registros es 0,2746 y la de los últimos 10 es 0,1644.

El *pilot gate* documenta mejoras marcadas en el set nuevo (2 aciertos del baseline frente a 37 del piloto) y en los controles de matemáticas (19 frente a 55), sin degradación en lectura (64 en ambos). Sin embargo, tanto *stopping* como *language_retention* quedan en falso, lo que indica que la candidata no supera la validación completa: el `full_benchmark` está vacío (`"benchmark": {}`) y ningún skill floor está aprobado.

## Capacidades

- Generación de texto en turco: es el objetivo explícito del SFT, orientado a mejorar el rendimiento del modelo de producción v2.
- Ajuste con pérdida de asistente: el entrenamiento penaliza solo los tokens generados por el asistente, lo que encaja con formatos conversacionales de un turno o multi-turno.
- Mejora medida en tareas de matemáticas y de lectura durante el *pilot gate* (55 frente a 19 en el control de matemáticas; 64 frente a 64 en lectura).
- Capacidad de razonamiento, código, tool calling o agentes: no disponible; no se documenta ni se evalúa nada de esto.
- Capacidad multimodal (visión, audio): no disponible.
- Modo de pensamiento explícito o etiquetas *think*: no disponible.
- Multilingüismo: no disponible; el SFT apunta al turco y la retención de idioma falla el gate.

## Casos de uso

Dado que el artefacto está marcado como candidato privado y no aceptado, los casos de uso realistas son internos de desarrollo y validación, no de producto:

- Evaluación de estrategia de SFT en turco: reproducir el experimento con el protocolo público (`sft_v4/PLAN_TR.md`) para comparar variantes de datos y configuración frente al modelo de producción v2.
- Auditoría de linaje de modelos: el repo incluye `base_repo`, `base_revision` y `manifest_sha256`, lo que permite verificar la cadena de procedencia y reproducibilidad interna.
- Diagnóstico de regresiones de idioma: el fallo del gate `language_retention` lo convierte en una referencia para estudiar cómo el SFT sobre turco degrada la cobertura multilingüe del modelo base.
- Estudio de detención temprana: el entrenamiento paró en el paso 100 de 771; el snapshot sirve para analizar si la parábola de pérdida justificaba continuar o no.
- Benchmarking interno de matemáticas: los controles de matemáticas (55 aciertos frente a 19 del baseline) lo hacen útil como pieza de comparación en baterías internas de tareas de razonamiento numérico.
- Pruebas de formatos conversacionales: por la pérdida *assistant-only*, permite validar plantillas de chat y normalización de turnos en un modelo derivado de Jamba 2 de 3B antes de aplicar el pipeline al release oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible: el campo `"benchmark"` del manifiesto está vacío y el gate `full_benchmark` figura como falso. Los únicos datos numéricos publicados corresponden al *pilot gate*, que se reproducen a continuación tal cual aparecen, sin ampliar ni reinterpretar:

| Métrica del pilot gate | Baseline | Piloto | Estado del gate |
|---|---|---|---|
| Set nuevo (correct) | 2 | 37 | `new_dev_improvement: true` |
| Control de matemáticas | 19 | 55 | `math_reading_retention: true` |
| Control de lectura | 64 | 64 | `math_reading_retention: true` |
| Retención de idioma | no disponible | no disponible | `language_retention: false` |
| Stopping | no disponible | no disponible | `stopping: false` |
| `accepted` global | — | — | `false` |

Comparación con modelos similares: no disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con datos oficiales. Como referencia aproximada para un modelo de 3B en safetensors BF16: en torno a 6-8 GB solo del peso, más KV cache y overhead del runtime; cuantizado a 4 bits el peso bajaría a unos 1,5-2 GB. Estas cifras son estimaciones generales para un modelo de 3B, no medidas sobre este artefacto.
- GPU recomendadas: no disponible; no se documenta ninguna configuración de referencia.
- Cabida en GPU de consumo: por tamaño de parámetros, un modelo de 3B es compatible con GPUs de consumo de 8-12 GB o superiores en cuantización de 4-8 bits, pero esto no está verificado para esta checkpoints en concreto.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros runtimes.
- Latencia y throughput: no disponible.
- Tamaño del repo: 6,1 GB, lo que confirma un checkpoint en BF16/FP16 sin cuantizar publicado en safetensors.

## Comparativa con modelos similares

No se han documentado modelos comparables en la información proporcionada. El propio linaje citado en el repo —Jamba2-3B-Turkish-SFT-v2-20261015, base del candidato— sería el único punto de comparación natural, y está referenciado por SHA de revisión y manifiesto pero no por métricas públicas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jamba2-3B-Turkish-SFT-v4-20261018 | 3B (según ID) | no disponible | pilot gate no superado | no disponible | privado, no aceptado |
| Jamba2-3B-Turkish-SFT-v2-20261015 | no disponible | no disponible | no disponible | no disponible | referenciado como base |
| Otros comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está marcado explícitamente como candidato privado y no aceptado (`accepted: false`); no está activo en producción y el modelo v2 sigue siendo el de referencia.
- Entrenamiento incompleto: 100 de 771 pasos, con `training_complete: false` y `stopped: false`. El snapshot refleja un estado intermedio, no un modelo convergido.
- Gates de calidad fallidos en `pilot`, `training_complete`, `full_benchmark`, `skill_floors`, `stopping` y `language_retention`; ningún documento público acredita su rendimiento más allá de la batería piloto.
- Retención de idioma no validada: no hay garantía de que conserve capacidades fuera del turco, y el gate correspondiente falla.
- No existe benchmark completo publicado; cualquier uso comparativo contra otros modelos sería injustificado.
- Licencia no declarada: no se indica permiso de uso comercial, redistribución ni condiciones de atribución. Debe tratarse como uso interno hasta aclararlo con el autor.
- Riesgo de alucinación, sesgos y comportamiento multilingüe: no evaluados.
- No se documenta plantilla de chat, formato de contexto, tokenizador ni longitud máxima; cualquier integración requeriría inspeccionar los ficheros del repo y la configuración del modelo base.
- El tamaño del repo (6,1 GB) sugiere checkpoint en precisión completa o BF16 sin cuantizar, sin versiones GGUF ni cuantizaciones oficiales publicadas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/serda-dev/Jamba2-3B-Turkish-SFT-v4-20261018
- Modelo base declarado en el linaje: https://huggingface.co/serda-dev/Jamba2-3B-Turkish-SFT-v2-20261015
- Protocolo de SFT v4 (plan en turco): https://github.com/serda-dev/jamba-sft-turkish/blob/main/sft_v4/PLAN_TR.md
- Otros enlaces (papers, blogs, demos): no disponible.
