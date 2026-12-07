# ZTE-AIM/NebulaTele

## Resumen

NebulaTele es un modelo de lenguaje especializado en el dominio de las telecomunicaciones, desarrollado por ZTE Corporation y publicado bajo el identificador ZTE-AIM/NebulaTele. Se trata de un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.8-27B, orientado a tareas de ingeniería de redes: comprensión de estándares, análisis de logs de red, razonamiento sobre configuración y matemáticas cuantitativas de telecomunicaciones. Su evaluación se realiza sobre la suite de referencia GSMA Open Telco.

El modelo emplea la arquitectura Qwen3.5 (`qwen3_5`), un transformer híbrido que alterna capas de atención lineal y atención completa (3 capas lineales por cada capa completa), con 64 capas en total, un tamaño oculto de 5.120 y 27.781.427.952 parámetros reales según los pesos en safetensors. Soporta una longitud de contexto de hasta 262.144 tokens, aunque la evaluación publicada se realizó a 32.768 tokens.

Su relevancia radica en que cubre un nicho vertical (telecomunicaciones) con resultados medidos de forma reproducible sobre un arnés oficial, con una media del 80,11 % en el split completo de 16.866 muestras. Es un modelo de razonamiento que genera contenido de pensamiento antes de la respuesta final, lo que exige gestionar adecuadamente el parser de razonamiento en despliegues compatibles con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer híbrido: 3 capas de atención lineal + 1 de atención completa, repetido) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens máximos; evaluado a 32.768 |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (13 shards, bfloat16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de la familia Qwen3.5 con 64 capas, de las cuales 16 son de atención completa y 48 de atención lineal, distribuidas en un patrón repetido de 3 capas lineales por cada capa completa. El tamaño oculto es de 5.120, con 24 cabezas de atención y 4 cabezas KV de dimensión 256, tamaño intermedio de 17.408 y un vocabulario de 248.320 tokens. El codificado posicional es RoPE con theta 1e7 y secciones mRoPE [11, 11, 10], con posición máxima de 262.144. El checkpoint conserva además una torre de visión heredada de la arquitectura base, aunque esta release se evalúa únicamente en tareas de texto.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset de ajuste fino ni si se aplicaron técnicas de RLHF o DPO. El modelo base es Qwen/Qwen3.8-27B y el ajuste se orienta a tareas de telecomunicaciones. Una innovación operativa destacable es su modo de razonamiento previo a la respuesta, que requiere un plugin de parser de razonamiento (`nebula_reasoning_parser.py`) para separar el contenido de pensamiento (`reasoning_content`) de la respuesta final (`content`) en endpoints compatibles con OpenAI.

## Capacidades

- Generación de texto y razonamiento especializado en el dominio de telecomunicaciones.
- Comprensión de estándares y especificaciones (evaluado en la tarea `three_gpp`).
- Análisis y triaje de logs de red (evaluado en `telelogs`).
- Razonamiento cuantitativo y matemáticas de telecomunicaciones (evaluado en `telemath`).
- Interpretación de tablas técnicas (evaluado en `teletables`).
- Razonamiento sobre configuración de red y entornos O-RAN y srsRAN (evaluado en `oranbench` y `srsranbench`).
- Modo de razonamiento previo a la respuesta (etiquetas think), con salida separada en contenido de razonamiento y respuesta final.
- Capacidades multilingües limitadas a chino e inglés según los metadatos del modelo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el modo de razonamiento interno sugiere capacidad de cadena de pensamiento, pero no se documenta uso agéntico.
- Capacidades de visión: la arquitectura base incluye torre de visión, pero esta release se evalúa solo en texto.

## Casos de uso

- Asistente de ingeniería de redes: responder consultas técnicas sobre configuración, protocolos y procedimientos apoyándose en su conocimiento del dominio y en una ventana de contexto amplia (hasta 262.144 tokens) para incorporar documentación extensa.
- Consulta de estándares 3GPP: localizar y resumir cláusulas de especificaciones, con la cautela de que la tarea `three_gpp` obtiene un 72,10 % y conviene verificar la respuesta contra el texto original.
- Triaje de logs de red: clasificar y explicar incidencias a partir de trazas, un escenario donde el modelo rinde muy alto (`telelogs` al 99,07 %), aunque esta tarea está saturada y no discrimina bien entre modelos.
- Soporte a operaciones O-RAN y srsRAN: ayudar a interpretar configuraciones y diagnosticar despliegues en entornos de acceso radio, con resultados superiores al 91 % en ambos benchmarks.
- Cálculos cuantitativos de telecomunicaciones: apoyar estimaciones de capacidad, cobertura o presupuesto de enlace, dado su rendimiento del 83,40 % en `telemath`.
- Extracción de datos de tablas técnicas: interpretar tablas de parámetros y especificaciones, si bien el rendimiento en `teletables` es bajo (34,20 %) y requiere revisión humana.
- Generación de documentación técnica interna: redactar resúmenes y guías de configuración a partir de material aportado en el contexto, siempre con validación por parte de un ingeniero.

## Benchmarks y rendimiento

Evaluación sobre la suite GSMA Open Telco, split completo (16.866 muestras), arnés oficial `gsma-labs/evals` en el commit `6f87bde`, Inspect AI 0.3.290, sin modificaciones en tareas, datasets, solvers ni prompts.

| Benchmark | Puntuacion (%) | stderr (%) | n |
|---|---:|---:|---:|
| teleqna | 88,00 | 0,32 | 10.000 |
| teletables | 34,20 | 2,12 | 500 |
| oranbench | 91,93 | 0,70 | 1.500 |
| srsranbench | 92,08 | 0,70 | 1.502 |
| telemath | 83,40 | 1,67 | 500 |
| telelogs | 99,07 | 0,33 | 864 |
| three_gpp | 72,10 | 1,00 | 2.000 |
| **Media** | **80,11** | | **16.866** |

En el split reducido `ot-lite` (1.700 muestras) la media es del 78,16 %. La model card advierte que la diferencia se debe al ruido de muestreo en los benchmarks de 100 a 150 muestras, no a un modelo distinto. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55,6 GB solo para pesos, más memoria para caché KV y overhead; en la práctica se recomienda un nodo multi-GPU.
- Configuración de referencia del autor: 8× A800-80GB con vLLM 0.33.0 y `--tensor-parallel-size 8`, con `--max-model-len 32768`.
- GPU recomendadas: A800-80GB, A100-80GB, H100-80GB en configuraciones multi-GPU. No se documenta despliegue en una sola GPU de 80 GB.
- ¿Cabe en GPU de consumo? No con los pesos en bfloat16; se requeriría cuantización, cuyos formatos no están documentados en la información disponible.
- Opciones de despliegue: vLLM (probado por el autor) con plugin de parser de razonamiento; otros motores como llama.cpp, Ollama o TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base es Qwen/Qwen3.8-27B, del que NebulaTele es un ajuste fino especializado; no se aportan métricas del base ni de otros modelos de telecomunicaciones para comparar parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NebulaTele | 27,78 B | 262.144 | Apache-2.0 | Ajuste fino de dominio telecom |
| Qwen/Qwen3.8-27B | no disponible | no disponible | no disponible | Modelo base del que deriva NebulaTele |
| Otros modelos de telecomunicaciones | no disponible | no disponible | no disponible | Sin datos en la información disponible |

## Limitaciones y advertencias

- Modelo especializado en telecomunicaciones; su capacidad en dominio general no está evaluada y no se recomienda como chat de propósito general.
- El benchmark `telelogs` está saturado (~99 %) y no discrimina bien entre modelos; no debe usarse como señal comparativa fiable.
- Los benchmarks del split `ot-lite` de 100 muestras tienen un error estándar de ±4 a 8 puntos porcentuales; deben preferirse los números del split completo.
- El rendimiento en `teletables` (34,20 %) es bajo y desaconseja su uso autónomo para extracción de datos tabulares sin revisión humana.
- El modo de razonamiento genera salidas largas; es necesario presupuestar contexto suficiente (la evaluación usó 32k) y configurar correctamente el parser para separar razonamiento y respuesta final.
- Riesgo de alucinación en consultas de estándares: el 72,10 % en `three_gpp` implica que una parte relevante de respuestas puede ser incorrecta o incompleta.
- No debe emplearse para cambios autónomos de configuración en redes en producción ni para decisiones críticas de seguridad, según la propia model card.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas limitados a chino e inglés según los metadatos; no se documenta soporte de castellano.
- Licencia Apache-2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso; conviene revisar los términos del modelo base Qwen subyacente.

## Enlaces

- Hugging Face: https://huggingface.co/ZTE-AIM/NebulaTele
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Arnés de evaluación GSMA: `gsma-labs/evals` (commit `6f87bde`), referenciado en la model card; no se proporciona URL directa en la información disponible.
- Paper, blog o demo: no disponibles en la información proporcionada.
