# Xylolabs/DaisyRose-27B-MLX-4bit

## Resumen

DaisyRose-27B-MLX-4bit es una cuantización de 4 bits del modelo RadixArk/DaisyRose-27B, convertida al formato MLX por Xylolabs para su ejecución en hardware Apple Silicon. El modelo base es un transformer de tipo qwen3_5 con aproximadamente 26.900 millones de parámetros totales, y esta versión cuantizada ocupa 15,49 GB en disco. La conversión omite explícitamente la torre de visión del modelo original, por lo que se trata de un modelo exclusivamente de texto.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de ~27B en equipos Mac con memoria unificada de 36 GB o superior, manteniendo una ventana de contexto de hasta 128K o 256K tokens según el hardware. La cuantización MLX 4-bit de Xylolabs reporta una divergencia KL media de 0,0191 frente a BF16 en WikiText-2, con una concordancia top-1 del 93,52%, lo que la sitúa por delante de otras cuantizaciones 4-bit comparables en la propia model card.

La licencia Apache 2.0 permite uso comercial y modificación, lo que la convierte en una opción atractiva para despliegues en producción sobre infraestructura Apple. No obstante, la información pública disponible es limitada: no se detallan los datos de entrenamiento del modelo base, los idiomas soportados ni resultados de benchmarks estándar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5) |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 128K (36 GB unificados) / 256K (48 GB o más) |
| Tipos de cuantizacion | 4-bit (esta versión); existe también 8-bit de Xylolabs |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx-lm 0.32.2 |

## Arquitectura y entrenamiento

El modelo base RadixArk/DaisyRose-27B emplea una arquitectura transformer identificada en los tags como qwen3_5, con 26.895.993.856 parámetros totales según los pesos en safetensors. La model card de esta cuantización no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica específica del modelo base más allá de su familia arquitectónica.

La contribución técnica de esta ficha es la conversión y cuantización a MLX 4-bit realizada por Xylolabs. Según la model card, la conversión omite la torre de visión del modelo original, de modo que el resultado es un modelo de texto puro. La cuantización se evalúa mediante divergencia KL media frente a BF16 y concordancia top-1 en tres conjuntos: WikiText-2, datos de chat y texto reservado (held-out). Los pesos 4-bit fueron reemplazados el 2026-12-02, mejorando la KL en WikiText-2 de 0,0440 a 0,0191 y en held-out de 0,0700 a 0,0378.

## Capacidades

- Generación de texto conversacional y de propósito general, según el pipeline text-generation.
- Razonamiento y respuesta multi-turno, con ventana de contexto de hasta 128K o 256K tokens según la memoria disponible.
- Capacidades multilingües: no documentadas en la información disponible.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades de visión: ausentes en esta cuantización (la torre de visión se omite en la conversión).
- Modo thinking, audio u otras capacidades especiales: no documentadas en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con contexto largo (128K–256K tokens) ejecutándose íntegramente en un Mac Studio con 36 GB o más de memoria unificada, sin depender de la nube.
- Procesamiento de documentos extensos: con 256K tokens de contexto en configuraciones de 48 GB o superiores, es adecuado para resumir, extraer información o responder preguntas sobre contratos, informes o bases de código completas.
- Generación de texto y redacción asistida en flujos de trabajo de escritorio: integrable mediante `mlx_lm.generate` o `mlx_lm.chat` en scripts y herramientas locales para borradores, reescritura y resúmenes.
- Prototipado e investigación en Apple Silicon: sirve como banco de pruebas para experimentos de cuantización y evaluación de divergencia KL, dado que la model card publica métricas comparativas frente a otras cuantizaciones.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en hardware Apple, los datos no salen del dispositivo, lo que encaja en escenarios con datos sensibles donde no se permite el envío a APIs externas.
- Evaluación comparativa de cuantizaciones: útil para equipos que necesitan medir el impacto de 4-bit frente a 8-bit en tareas de chat y texto general antes de decidir qué variante desplegar.
- Chatbot de soporte interno sin conexión: con la licencia Apache 2.0 y ejecución local, puede integrarse en herramientas internas de empresa para atención a empleados o consultas sobre documentación.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (divergencia KL media y concordancia top-1 frente a BF16), no benchmarks de tareas estándar como MMLU o HumanEval.

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 28,58 GB | 0,001034 | 97,89% | 0,002293 | 98,62% | 0,001117 | 98,54% |
| MLX 4-bit (esta) | 15,49 GB | 0,019141 | 93,52% | 0,030330 | 94,82% | 0,037781 | 93,60% |
| netprojects 8-bit | 29,03 GB | 0,001034 | 97,89% | 0,002293 | 98,62% | 0,001117 | 98,54% |
| netprojects 4-bit | 15,37 GB | 0,047142 | 89,73% | 0,051893 | 93,01% | 0,073584 | 90,22% |
| mlx-community 4-bit | 15,13 GB | 0,047091 | 89,87% | 0,050570 | 92,92% | 0,072811 | 90,09% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,49 GB para los pesos 4-bit; se recomienda al menos 36 GB de memoria unificada para contexto de 128K y 48 GB o más para 256K.
- GPU recomendadas: Apple Silicon (Mac Studio M5 Max con GPU de 32 o 40 núcleos, Mac Studio M5 Ultra). No está pensado para GPU NVIDIA; la librería es MLX, específica de Apple.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple con memoria unificada suficiente; no aplica a GPU discretas de consumo tipo RTX 4090 por la dependencia de MLX.
- Opciones de despliegue: `mlx-lm` versión 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B MLX 4-bit (esta) | ~26,9B | 128K–256K | MLX safetensors | Apache 2.0 | KL WikiText-2 0,0191; top-1 93,52% |
| DaisyRose-27B MLX 8-bit | ~26,9B | 128K–256K | MLX safetensors | Apache 2.0 | KL WikiText-2 0,001034; top-1 97,89%; 28,58 GB |
| DaisyRose-27B netprojects 4-bit | ~26,9B | no disponible | no disponible | Apache 2.0 (heredada) | KL WikiText-2 0,047142; top-1 89,73% |
| DaisyRose-27B mlx-community 4-bit | ~26,9B | no disponible | MLX | Apache 2.0 (heredada) | KL WikiText-2 0,047091; top-1 89,87% |

La comparativa se limita a variantes del mismo modelo base, ya que la información disponible no incluye modelos de otros autores con los que contrastar parámetros, contexto y rendimiento de tareas.

## Limitaciones y advertencias

- Sin torre de visión: esta cuantización omite explícitamente el componente de visión del modelo original, por lo que no admite entradas de imagen.
- Idiomas no documentados: no se especifica qué lenguas soporta el modelo base, lo que impide garantizar calidad en castellano u otros idiomas.
- Sin benchmarks de tareas: no hay resultados de MMLU, HumanEval, GSM8K ni similares, por lo que el rendimiento real en tareas no está validado públicamente.
- Dependencia de Apple Silicon: la librería MLX solo funciona en hardware Apple; no es desplegable en GPU NVIDIA ni en entornos x86 convencionales.
- Pérdida de fidelidad por cuantización: la KL media de 0,0191 y la concordancia top-1 del 93,52% implican una degradación medible frente a BF16, especialmente en texto held-out (KL 0,0378).
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, requiere validación en producción.
- Sesgos: no documentados en la información proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE por la conversión de pesos realizada por Xylolabs.
- Contexto máximo condicionado al hardware: 256K solo es viable con 48 GB o más de memoria unificada; con 36 GB el límite práctico es 128K.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-4bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de conversión de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
