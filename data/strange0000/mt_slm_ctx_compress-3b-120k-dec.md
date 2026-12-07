# strange0000/mt_slm_ctx_compress-3b-120k-dec

## Resumen

`mt_slm_ctx_compress-3b-120k-dec` es un ajuste fino supervisado del modelo `ibm-granite/granite-4.0-h-micro` de IBM, desarrollado por el usuario `strange0000` para la arena `ctx_compress-3b-120k-dec` de Microtensor (Bittensor SN129). La tarea es la compactación de sesiones de agentes de programación: el modelo recibe una sesión de hasta aproximadamente 120.000 tokens y genera un resumen estructurado con nueve encabezados fijos. Con 3.191.396.096 parámetros totales, se posiciona como un modelo pequeno especializado en una única tarea de compresión de contexto.

El modelo parte de la arquitectura híbrida `granitemoehybrid` del base (combinación de atención y capas Mamba), y se ha entrenado mediante LoRA de rango 64 y alpha 128 fusionado en los pesos base (`merge_and_unload`), guardado en safetensors bf16. El entrenamiento se realizó en diez etapas secuenciales con AdamW, sumando 8.149 ejemplos y 8.149 actualizaciones, sin ningún ejemplo saltado.

Su relevancia es acotada pero clara: cubre una necesidad concreta de los pipelines de agentes (reducir sesiones largas a resúmenes manejables) y demuestra cómo un modelo de 3B puede especializarse en una tarea de contexto largo mediante SFT por etapas. La licencia es `microtensor-submission`, restringida por los términos de Microtensor, lo que limita su uso comercial genérico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `granitemoehybrid` (híbrida atención + Mamba), base `ibm-granite/granite-4.0-h-micro` |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta ~120.000 tokens de entrada (sesión de agente) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | `microtensor-submission` (license: other; enlace a términos de Microtensor) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `granitemoehybrid` de `ibm-granite/granite-4.0-h-micro` en la revisión `d5f01a3ea75f088947be3aae039f4ad52837dfde`, que combina capas de atención con capas Mamba. El ajuste se aplicó mediante LoRA de rango 64, alpha 128 y dropout 0, con módulos objetivo en atención y Mamba: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj` y `out_proj` (88 módulos en total). El adaptador se fusionó en los pesos base con `merge_and_unload` de `peft` y se guardó en bf16 safetensors. El tokenizador y la plantilla de chat no se modificaron respecto al base.

El entrenamiento consistió en diez etapas secuenciales de SFT con AdamW, una muestra por actualización, sin recorte de gradiente y semilla 0. La etapa 0 partió del base con lr 1e-4 y 1.600 ejemplos; las etapas 1 a 9 se reiniciaron desde los pesos del adaptador de la etapa anterior con estado del optimizador nuevo, con lr entre 1,5e-5 y 6e-5 y entre 240 y 1.917 ejemplos por etapa. En total se entrenaron 8.149 filas del dataset `microtensor-io/ctx-compress-3b-120k` (revisión `2d574cba39a1ca4ac0c5c29174dde94e047bbd24`), equivalentes a 3.867.474 tokens supervisados. Los ejemplos siguen el formato de la arena: instrucción de compactación como mensaje de sistema y la sesión dentro de etiquetas `session` como mensaje de usuario; la completación es el resumen de nueve encabezados.

## Capacidades

- Compresión de contexto de sesiones de agentes de programación de hasta ~120.000 tokens en un resumen estructurado de nueve encabezados.
- Generación de resúmenes jerárquicos y concisos orientados a la continuidad de sesiones de agente.
- Procesamiento de entradas de contexto largo gracias a la ventana de ~120k tokens del base.
- Formato de salida fijo y predecible (nueve encabezados), adecuado para consumo automático por otros agentes.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso más allá de la tarea de compactación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking, visión ni audio).

## Casos de uso

- Compactación de sesiones de agentes de código: el modelo recibe una sesión larga de un agente de programación y devuelve un resumen de nueve encabezados que permite continuar la sesión sin arrastrar los 120k tokens originales, reduciendo coste y latencia en llamadas posteriores.
- Memoria a largo plazo en pipelines de agentes: integrar el modelo como paso de "resumen y descarte" entre turnos de un agente, de modo que el estado persistente sea el resumen compacto y no el histórico completo.
- Traspaso de contexto entre agentes: un agente planificador puede delegar en un agente ejecutor pasando el resumen generado por este modelo en lugar de la sesión completa, con un formato estable de nueve secciones.
- Registro y auditoría de sesiones: generar resúmenes normalizados de sesiones de desarrollo para almacenarlos en un sistema de trazas, facilitando búsquedas y revisiones posteriores.
- Preprocesado para fine-tuning: usar los resúmenes como entradas compactas de otros modelos en un pipeline de datos, reduciendo la longitud efectiva de las muestras.
- Evaluación en la arena Microtensor: el modelo está entrenado específicamente para el formato de la arena `ctx_compress-3b-120k-dec`, por lo que sirve como candidato directo en esa competición y como referencia para comparar variantes de compactación.
- Prototipado local de compactadores: al ser un modelo de 3B en bf16, permite experimentar con la tarea en entornos con recursos moderados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de entrenamiento (8.149 ejemplos, 8.149 actualizaciones, 0 saltados, 3.867.474 tokens supervisados) y hashes de los manifiestos, sin cifras de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3,19B parámetros × 2 bytes), más memoria para el contexto; con 120k tokens de entrada el coste de activaciones y caché KV es significativo y puede requerir 20-40 GB según implementación y longitud efectiva.
- Cuantización: no se publican versiones GGUF ni cuantizadas; habría que generarlas a partir de los safetensors bf16.
- GPU recomendadas: A100 40/80 GB o H100 para aprovechar la ventana completa de ~120k tokens; en RTX 4090 (24 GB) cabe en bf16 para contextos moderados, pero probablemente no para los 120k tokens completos sin técnicas de atención eficiente o cuantización.
- Cabe en GPU de consumo: sí en bf16 para contextos cortos; para contextos largos conviene cuantizar o usar atención con memoria eficiente.
- Opciones de despliegue: vLLM o TGI para servir el modelo en bf16; llama.cpp u Ollama requerirían convertir los pesos a GGUF, conversión no publicada por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mt_slm_ctx_compress-3b-120k-dec` | 3,19B | ~120k tokens | Compactación de sesiones de agente | `microtensor-submission` | Hugging Face (0 descargas) |
| `ibm-granite/granite-4.0-h-micro` (base) | ~3B (micro) | no disponible en la información | Propósito general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en compactación | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en una única tarea (compactación de sesiones de agente); su rendimiento fuera de ese formato no está documentado y probablemente sea pobre.
- Licencia `microtensor-submission` con términos propios en `https://www.microtensor.cloud/terms`: revisar antes de cualquier uso comercial; no es una licencia de código abierto estándar.
- Riesgo de alucinación: al ser un modelo de resumen generativo, puede inventar detalles no presentes en la sesión original; conviene validar los resúmenes en producción.
- Idiomas soportados no documentados; el entrenamiento se realizó sobre un dataset específico de Microtensor, lo que puede limitar el rendimiento en idiomas distintos del inglés.
- Ventana de ~120k tokens: entradas más largas requerirán truncado o división, con pérdida de información.
- Sin benchmarks publicados ni descargas ni likes en Hugging Face; madurez y validación externa muy limitadas.
- El entrenamiento usó una muestra por actualización y sin recorte de gradiente; no se documentan curvas de pérdida ni evaluación de retención de capacidades del base.
- El tokenizador y la plantilla de chat deben usarse exactamente como en el base; desviaciones pueden degradar la calidad del resumen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strange0000/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Términos de licencia de Microtensor: https://www.microtensor.cloud/terms
