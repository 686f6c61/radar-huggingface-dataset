# unl-reset/muse-ratio-news-reglu-lr1e-4-s42

## Resumen

`unl-reset/muse-ratio-news-reglu-lr1e-4-s42` es un checkpoint experimental de la familia Llama, con 6.738.415.616 parámetros, publicado por el usuario `unl-reset` y derivado mediante fine-tuning del modelo base `muse-bench/MUSE-news_target`. Forma parte de los experimentos del benchmark MUSE (Machine Unlearning Six-way Evaluation) sobre el subconjunto MUSE-News, orientados a evaluar técnicas de desaprendizaje (unlearning) de conocimiento en modelos de lenguaje.

El modelo se entrenó con un learning rate de 1e-4 durante 1 época usando el conjunto de datos `muse-bench/MUSE-News`, y se distribuye como un checkpoint fusionado ("standalone merged checkpoint") en formato safetensors compatible con `transformers`. La model card indica que cumple el umbral de retención ("Retain threshold satisfied: True") y que fue seleccionado retrospectivamente sobre el propio benchmark, sin partición de validación independiente.

Su relevancia es metodológica más que de producto: sirve como referencia reproducible para investigar hasta qué punto el fine-tuning selectivo elimina información concreta de un modelo sin degradar su capacidad general, un problema activo en gobernanza de IA, cumplimiento normativo y protección de datos. El propio autor advierte de que no garantiza el borrado de ningún dato específico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia Llama 2, según la licencia y los tags) |
| Parámetros totales | 6.738.415.616 (aproximadamente 6,7 mil millones) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información proporcionada (los pesos safetensors son compatibles con cuantización posterior mediante herramientas estándar) |
| Idiomas soportados | No disponible |
| Licencia | Llama 2 (`license: llama2`) |
| Formato de pesos | Safetensors (repo de 13,5 GB, pesos completos) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Llama, con aproximadamente 6,7 mil millones de parámetros en precisión completa (el tamaño del repositorio, 13,5 GB, es coherente con pesos en fp16/bf16). El checkpoint se obtiene por fine-tuning del modelo base `muse-bench/MUSE-news_target` sobre el dataset `muse-bench/MUSE-News`, con una configuración concreta indicada en el nombre del repositorio: variante "reglu", learning rate 1e-4 y semilla 42 (`s42`).

El entrenamiento se realizó durante 1 época. La model card señala que se satisface el umbral de retención del benchmark y que la selección del checkpoint fue retrospectiva sobre el propio conjunto de evaluación, sin split de validación independiente. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se describe ninguna innovación arquitectónica adicional respecto al modelo base; el interés técnico reside en el procedimiento de desaprendizaje aplicado.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Llama de 6,7B.
- Razonamiento y respuesta a instrucciones en la medida en que lo soporte el modelo base `MUSE-news_target` (no se detalla en la información disponible).
- Generación de código y matemáticas: no documentado específicamente para este checkpoint.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (idiomas no disponibles en los metadatos).
- Capacidad especial: el modelo está diseñado como artefacto de evaluación de desaprendizaje, no como modelo de propósito general; su comportamiento esperado es el de un modelo de noticias con conocimiento parcialmente eliminado.

## Casos de uso

- Investigación en machine unlearning: utilizar el checkpoint como punto de comparación en experimentos que midan cuánta información del corpus MUSE-News se ha olvidado frente a checkpoints con otras hiperparámetros (learning rate, semilla, variante reglu), gracias a que el nombre del repositorio codifica la configuración exacta.
- Reproducibilidad de benchmarks: servir como referencia fija para replicar los resultados del benchmark MUSE-News en un entorno controlado con `transformers`, dado que los pesos están en safetensors y el repo es autocontenido.
- Auditoría de retención de conocimiento: evaluar con preguntas específicas sobre noticias si el modelo conserva o no hechos concretos, comparando sus respuestas con las del modelo base `MUSE-news_target` para cuantificar la tasa de olvido.
- Estudio de degradación de capacidad general: medir con benchmarks estándar (por ejemplo, perplejidad en corpus genérico) cuánto rendimiento general se pierde tras el fine-tuning de desaprendizaje con lr 1e-4 y 1 época.
- Docencia y formación en privacidad de modelos: usar este checkpoint como ejemplo práctico de un pipeline de unlearning con umbral de retención explícito, útil en cursos sobre gobernanza de IA.
- Base para experimentos de cuantización: al ser un modelo de 6,7B en safetensors, permite probar cuantizaciones (GGUF, AWQ, GPTQ) y estudiar si el olvido aprendido se preserva tras comprimir los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que se cumple el umbral de retención del benchmark MUSE-News ("Retain threshold satisfied: True") y que la selección fue retrospectiva sobre el propio benchmark, sin validación independiente; no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni de las métricas propias de MUSE.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 16-24 GB de VRAM.
- VRAM estimada con cuantización de 8 bits: alrededor de 7-8 GB; con 4 bits: alrededor de 4-5 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servir en producción; RTX 4090 (24 GB) para inferencia en fp16; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer: sí, en tarjetas de 24 GB en fp16 y en tarjetas de 8-12 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unl-reset/muse-ratio-news-reglu-lr1e-4-s42` | 6,74B | No disponible | Checkpoint de desaprendizaje sobre MUSE-News | Llama 2 | Hugging Face (repo público) |
| `muse-bench/MUSE-news_target` | No disponible (modelo base del anterior) | No disponible | Modelo objetivo del benchmark MUSE-News | No disponible | Hugging Face |
| Llama 2 7B (modelo de referencia de la familia) | 6,74B | 4096 tokens (estándar de Llama 2) | Modelo generalista de texto | Llama 2 | Hugging Face, ampliamente distribuido |

La comparación con Llama 2 7B es pertinente por tamaño y licencia, pero el checkpoint aquí descrito no está pensado para uso generalista sino como artefacto de investigación en desaprendizaje. No se dispone de datos de rendimiento comparativos publicados para este checkpoint.

## Limitaciones y advertencias

- La model card advierte explícitamente de que este modelo experimental no garantiza el borrado de ningún dato específico; no debe tratarse como una solución de cumplimiento de privacidad por sí sola.
- La selección del checkpoint se hizo retrospectivamente sobre el propio benchmark y sin split de validación independiente, lo que introduce riesgo de sobreajuste a la métrica de evaluación y limita la validez de las conclusiones.
- Sesgos conocidos: no documentados específicamente; al derivar de un modelo Llama, es previsible que herede los sesgos del modelo base y del corpus de noticias empleado, pero no hay análisis publicado.
- Riesgo de alucinación: no evaluado en la información disponible; el fine-tuning sobre noticias puede alterar la calibración del modelo.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la ventana de contexto ni los idiomas cubiertos.
- Restricciones de licencia: licencia Llama 2, que impone condiciones de uso (incluida la política de uso aceptable de Meta y requisitos de atribución) y restricciones para determinados usos comerciales; conviene revisar los términos antes de cualquier despliegue.
- Caveat para producción: es un checkpoint de investigación con 0 descargas y 0 likes en el momento de la consulta, sin documentación de robustez, seguridad ni evaluación independiente; no se recomienda su uso en producción.
- El repositorio ocupa 13,5 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga y réplica.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-reglu-lr1e-4-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- Organización del benchmark: https://huggingface.co/muse-bench
