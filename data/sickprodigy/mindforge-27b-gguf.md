# sickprodigy/MindForge-27B-GGUF

## Resumen

MindForge-27B-GGUF es una conversión a formato GGUF del checkpoint original centre-for-swe/MindForge-27B, publicada por el usuario sickprodigy. El modelo subyacente es un transformer denso de aproximadamente 26.900 millones de parámetros (26.895.998.464 según los safetensors del modelo base), orientado a generación de texto y, de forma destacada, a tareas de programación. La relevancia de esta release concreta radica en que empaqueta el modelo en una cuantización IQ3_S de 12,6 GB, lo que permite ejecutarlo en GPUs de consumo y en aceleradores con 16 GiB de VRAM, como la Tesla P100 empleada en la evaluación del autor.

El modelo base declara una ventana de contexto embebida de 262.144 tokens, aunque la evaluación de codificación publicada se realizó con 65.536 tokens. La conversión se hizo con llama.cpp en el commit abca69200 usando un intermedio BF16, y el artefacto distribuido es un único fichero GGUF con hash SHA-256 verificado.

La licencia del release es MIT, y la model card indica que la distribución subyacente Qwen3.6-27B incluye componentes Apache-2.0. El modelo está pensado para inferencia local con llama.cpp y llama-server, con soporte de plantillas Jinja y modo de razonamiento configurable mediante un presupuesto de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo de texto, base Qwen3.6-27B) |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens embebidos; 65.536 tokens usados en la evaluación local |
| Tipos de cuantizacion | IQ3_S (GGUF); intermedio BF16 en la conversión |
| Idiomas soportados | No disponible |
| Licencia | MIT (release); Apache-2.0 en la distribución subyacente Qwen3.6-27B |
| Formato de pesos | GGUF (fichero único MindForge-27B-IQ3_S.gguf, 12.619.862.304 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 27.000 millones de parámetros, derivado de la familia Qwen3.6-27B según la model card. No se especifica en la información disponible la composición exacta del dataset de entrenamiento, el número de tokens vistos, ni si se aplicaron fases de RLHF o DPO. La model card del release GGUF únicamente documenta el proceso de conversión: se partió del checkpoint original de centre-for-swe/MindForge-27B (revisión 7b071d483456d72714be2fca732da7356fb18ffa) y se convirtió a GGUF con llama.cpp en el commit abca69200, usando un intermedio BF16.

La innovación técnica destacable de esta release es la cuantización IQ3_S, que reduce el peso a 12,6 GB manteniendo un formato compatible con llama.cpp y llama-server. El modelo soporta plantillas Jinja y un parámetro de presupuesto de razonamiento (reasoning-budget), lo que sugiere la presencia de un modo de razonamiento con etiquetas think. La decodificación puede acelerarse con flash-attn y cuantización del KV cache (q4_0 en claves y valores).

## Capacidades

- Generación de texto conversacional multi-turno.
- Programación: la model card documenta la resolución de un fallo en un plugin de Nicotine+ y la actualización de un pull request con seguimiento.
- Razonamiento con presupuesto configurable mediante etiquetas think y el parámetro reasoning-budget.
- Soporte de plantillas Jinja, lo que facilita la integración con servidores compatibles con la API de endpoints.
- Compatibilidad con llama.cpp y llama-server para inferencia local.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la model card).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible de forma explícita, aunque la evaluación documentada incluye iteraciones sobre un pull request.

## Casos de uso

- Reparación de fallos en código existente: el modelo demostró resolver un fallo en un plugin de Nicotine+ y actualizar el pull request correspondiente, un escenario típico de mantenimiento de proyectos open source.
- Revisión y actualización de pull requests: la evaluación documentada incluye el seguimiento de un PR con comprobaciones posteriores, lo que encaja en flujos de integración continua asistidos por IA.
- Asistencia de programación en local: con 12,6 GB en IQ3_S cabe en GPUs de 16 GiB, lo que permite desplegar un asistente de código sin depender de servicios en la nube.
- Generación de pruebas: la evaluación final pasó 90 pruebas del proyecto y nueve comprobaciones independientes, lo que sugiere utilidad para generar y validar tests.
- Procesamiento de contexto largo: con 65.536 tokens en la evaluación y hasta 262.144 embebidos, es adecuado para analizar repositorios o ficheros de gran tamaño en una sola pasada.
- Despliegue en servidores con llama-server: la configuración documentada (ctx-size 65536, flash-attn, KV cache q4_0) permite montar un endpoint compatible con la API de endpoints en hardware modesto.
- Automatización de tareas de razonamiento con presupuesto controlado: el parámetro reasoning-budget permite acotar el coste de cómputo en tareas de razonamiento multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo documenta una evaluación cualitativa de codificación:

| Evaluación | Resultado documentado |
|---|---|
| Tarea | Corrección de un plugin de Nicotine+ y actualización del pull request |
| Hardware | Tesla P100 de 16 GiB dedicada |
| Pruebas del proyecto superadas | 90 |
| Comprobaciones independientes superadas | 9 de 9 |
| Comparación | Qwen3.6-27B estándar también superó la tarea y entregó el primer PR antes |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,6 GB para los pesos en IQ3_S, más el KV cache. Con contexto de 65.536 tokens y KV cache en q4_0, la huella total supera los 13-14 GB.
- GPU recomendadas: Tesla P100 de 16 GiB (validada en la evaluación), así como GPUs consumer con 16 GiB o más (RTX 4080, RTX 4090, RTX 5080/5090) y aceleradores de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: sí, en modelos con 16 GiB o más, siempre que se ajuste el contexto y el KV cache.
- Opciones de despliegue: llama.cpp y llama-server (documentados); Ollama y otras herramientas compatibles con GGUF son opciones plausibles aunque no se citan explícitamente.
- Configuración de referencia: `--ctx-size 65536 --parallel 1 --jinja -ngl auto --fit on --fit-target 768 --fit-ctx 65536 --flash-attn on -ctk q4_0 -ctv q4_0 -t 6 --seed 4271 --reasoning-budget 512`.
- Latencia y throughput: no disponible (no se publican cifras de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MindForge-27B-GGUF (IQ3_S) | 26,9 mil millones | 262.144 (embebido) | MIT | GGUF en Hugging Face | Evaluación de código documentada en P100 |
| Qwen3.6-27B (estándar) | No disponible | No disponible | Apache-2.0 | Pesos originales | Superó la misma tarea y entregó el primer PR antes según la model card |
| MindForge-27B (original) | 26,9 mil millones | 262.144 (embebido) | MIT | Safetensors en Hugging Face | Checkpoint base del que deriva esta conversión |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo generativo de texto, es susceptible de producir contenido incorrecto, especialmente en dominios no cubiertos por su entrenamiento.
- Limitaciones de contexto: aunque la ventana embebida es de 262.144 tokens, la evaluación se hizo con 65.536; usar el máximo requiere VRAM adicional considerable y puede degradar la calidad.
- Idiomas: no declarados; no se puede garantizar un rendimiento multilingüe uniforme.
- Restricciones de licencia: el release es MIT, pero la distribución subyacente Qwen3.6-27B incluye Apache-2.0; conviene revisar los ficheros de licencia incluidos antes de un uso comercial.
- Cuantización IQ3_S: la pérdida de precisión frente a BF16 puede afectar a tareas de razonamiento complejo o código sensible a detalles.
- Producción: la model card no documenta pruebas de robustez, seguridad ni evaluación a gran escala; el uso en producción debería acompañarse de validación propia.
- El autor del release no es el autor original de los pesos; la responsabilidad del entrenamiento recae en centre-for-swe.

## Enlaces

- Hugging Face (release GGUF): https://huggingface.co/sickprodigy/MindForge-27B-GGUF
- Modelo base: https://huggingface.co/centre-for-swe/MindForge-27B
- Revisión del checkpoint base: https://huggingface.co/centre-for-swe/MindForge-27B/tree/7b071d483456d72714be2fca732da7356fb18ffa
- Evaluación de codificación: https://github.com/SickProdigy/llama.cpp/blob/a7bb212/evaluations/2026-12-03-hermes-models/wolfram-plugin.md
- llama.cpp (commit de conversión): https://github.com/ggml-org/llama.cpp/tree/abca6920035ed77c1d80eaf23d066e9d3a7c5b23
- Publicación MindForge (arXiv): https://arxiv.org/abs/2607.27146
