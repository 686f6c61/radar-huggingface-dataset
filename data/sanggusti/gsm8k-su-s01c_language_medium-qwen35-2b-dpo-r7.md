# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen

El modelo `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r7` es un ajuste fino por DPO (Direct Preference Optimization) publicado en Hugging Face por el usuario sanggusti. Se construye sobre una base de la familia Qwen 3.5 (etiqueta `qwen3_5_text`), con aproximadamente 1.880 millones de parámetros según los pesos en safetensors. El nombre del repositorio sugiere un experimento de alineación sobre el conjunto de datos GSM8K, probablemente orientado a mejorar el razonamiento matemático y la calidad de las respuestas en ese dominio.

La relevancia de esta ficha es limitada: se trata de un checkpoint de investigación con cero descargas y cero likes en el momento de la consulta, creado y actualizado el 10 de diciembre de 2026. La model card está generada automáticamente por la plataforma y no contiene información sustantiva sobre datos de entrenamiento, hiperparámetros, evaluación ni uso previsto. Por tanto, muchos campos de esta ficha se marcan como "no disponible" y el lector debe tratarlos con cautela.

A pesar de la escasez de documentación, el modelo es técnicamente inspeccionable: los pesos están en formato safetensors, la librería declarada es transformers con soporte de TRL y DPO, y el pipeline es text-generation. Esto permite cargarlo y evaluarlo, pero no hay garantías sobre su calidad, sesgos o idoneidad para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, etiqueta `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 3,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Etiquetas | transformers, safetensors, qwen3_5_text, text-generation, trl, dpo, conversational, arxiv:1910.09700, endpoints_compatible, region:us |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a un transformer decoder-only de la familia Qwen 3.5, según la etiqueta `qwen3_5_text` del repositorio. No se dispone de información sobre el número de capas, dimensiones ocultas, mecanismos de atención (si usa atención lineal, decodificación especulativa u otras innovaciones) ni sobre la longitud de contexto nativa. El tamaño de 1,88 mil millones de parámetros sitúa al modelo en la gama media-baja, apto para inferencia en GPU de consumo con cuantización.

El entrenamiento declarado es un ajuste por DPO (Direct Preference Optimization), una técnica de alineación que optimiza directamente sobre pares de preferencias sin necesidad de un modelo de recompensa separado. La presencia de la etiqueta `trl` indica que se usó la librería TRL de Hugging Face. El nombre del repositorio (`gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r7`) sugiere que el conjunto de datos de preferencias está relacionado con GSM8K, un benchmark de problemas matemáticos de primaria, y que se trata de la ronda 7 de un barrido experimental. No se especifican el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF previo ni los hiperparámetros del DPO.

## Capacidades

- Generación de texto conversacional: el tag `conversational` indica que el modelo está preparado para diálogo multi-turno, aunque no se detalla el formato de plantilla de chat.
- Razonamiento matemático: el nombre del repositorio referencia GSM8K, lo que sugiere un ajuste orientado a problemas aritméticos y de razonamiento de varios pasos, sin que haya evaluación publicada que lo confirme.
- Ajuste por preferencias: el entrenamiento DPO puede mejorar la calidad percibida de las respuestas y la adherencia a instrucciones, pero no hay datos que cuantifiquen esta mejora.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades multilingües: no disponibles; no se listan idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; la etiqueta `qwen3_5_text` sugiere un modelo solo de texto.

## Casos de uso

- Evaluación de técnicas de alineación: el modelo sirve como checkpoint de referencia para estudiar el efecto de DPO sobre una base Qwen 3.5 de 2B en tareas de razonamiento matemático, comparando respuestas antes y después del ajuste.
- Investigación sobre GSM8K: dado el nombre del repositorio, puede usarse para reproducir o analizar experimentos de ajuste por preferencias en problemas aritméticos de primaria, siempre que se valide su rendimiento real.
- Prototipado de asistentes conversacionales ligeros: con 1,88 mil millones de parámetros, cabe en GPU de consumo y permite iterar rápidamente en entornos de desarrollo con presupuesto limitado.
- Generación de texto en local: al estar en safetensors y ser compatible con transformers, puede cargarse con `AutoModelForCausalLM` para tareas de generación sin conexión.
- Base para nuevos ajustes: al ser un checkpoint DPO, puede servir como punto de partida para fine-tuning adicional en dominios específicos, aunque la falta de licencia clara es un riesgo.
- Docencia y experimentación: útil en cursos o talleres sobre alineación de modelos, dado su tamaño manejable y su naturaleza de experimento abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 5 y 7 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1,2 GB, más overhead.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 3070); para cuantización 4/8 bits, GPU con 4-6 GB (GTX 1660, RTX 3050).
- Cabe en GPU de consumo: sí, en la mayoría de modelos recientes con 6 GB o más, especialmente con cuantización.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp y Ollama si se generan pesos GGUF (no publicados en el repo); al ser safetensors, la conversión es posible pero no está documentada.
- Latencia y throughput estimados: no disponibles; dependerán de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r7 | ~1,88 B | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint DPO experimental sobre Qwen 3.5 |
| Qwen2.5-1.5B-Instruct | ~1,5 B | 32k (típico) | Apache 2.0 (según versión) | Hugging Face, ampliamente usado | Base oficial con documentación completa |
| Qwen2.5-3B-Instruct | ~3 B | 32k (típico) | Apache 2.0 (según versión) | Hugging Face, ampliamente usado | Alternativa de mayor tamaño y soporte |
| SmolLM2-1.7B-Instruct | ~1,7 B | 8k (típico) | Apache 2.0 | Hugging Face | Modelo pequeño de Hugging Face con documentación detallada |

La comparación es aproximada: no se dispone de datos de rendimiento del modelo evaluado, y las cifras de contexto y licencia de los alternativos dependen de la versión concreta. La principal diferencia es la falta de documentación y licencia del checkpoint de sanggusti frente a la trazabilidad de los modelos oficiales.

## Limitaciones y advertencias

- Model card generada automáticamente: no hay información sobre datos de entrenamiento, sesgos, evaluación ni uso previsto, lo que impide auditar el modelo.
- Licencia no disponible: no se puede garantizar el uso comercial ni la redistribución; tratar como no apto para producción hasta aclarar la licencia.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin evaluación publicada, no se puede acotar su magnitud.
- Sesgos conocidos: no disponibles; al desconocer el dataset de preferencias, no se pueden identificar sesgos específicos.
- Limitaciones de contexto e idioma: no documentadas; la etiqueta `qwen3_5_text` sugiere solo texto y la ausencia de listado de idiomas impide confirmar cobertura multilingüe.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- Checkpoint experimental (ronda 7): puede contener artefactos de entrenamiento o un rendimiento inferior al de la base sin ajustar; se recomienda evaluar antes de cualquier uso.
- Fecha de creación futura (2026-12-10): inconsistente con la fecha actual; verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r7
- Paper de DPO (referenciado en la etiqueta arxiv:1910.09700): https://arxiv.org/abs/1910.09700
- Librería TRL: https://github.com/huggingface/trl
- Documentación de transformers: https://huggingface.co/docs/transformers
- Calculadora de impacto ambiental ML (mencionada en la model card): https://mlco2.github.io/impact
