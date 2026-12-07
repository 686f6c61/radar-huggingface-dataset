# WattsIshaan/OLMo-60m-192B-adamw-cosine-lr1e-3

## Resumen

OLMo-60M-192B-adamw-cosine-lr1e-3 es un checkpoint de investigación publicado por Ishaan Watts (con coautoría de Catherine Li, Sachin Goyal, Jacob Mitchell Springer y Aditi Raghunathan) como parte del paper "Sharpness-Aware Pretraining Mitigates Catastrophic Forgetting" (ICML 2026). Se trata de un modelo OLMo de 60 millones de parámetros, preentrenado sobre 192.000 millones de tokens del corpus DCLM, utilizando el optimizador AdamW con un schedule de learning rate coseno y un pico de 1e-3.

El modelo no está pensado como un producto listo para uso general, sino como un artefacto experimental para estudiar dinámicas de olvido catastrófico durante el preentrenamiento y la relación entre la nitidez del mínimo (sharpness) y la retención de capacidades. La nomenclatura del repositorio codifica la configuración exacta del entrenamiento (tamaño, tokens, optimizador, schedule y LR), lo que lo convierte en una referencia reproducible dentro de la familia OLMo.

Su relevancia actual es metodológica: permite a investigadores comparar checkpoints entrenados con distintas estrategias de preentrenamiento (por ejemplo, variantes sharpness-aware) sobre una base común de datos y arquitectura, aislando el efecto del optimizador. El tamaño reducido (60M parámetros, repo de 1,6 GB) facilita la experimentación en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo) |
| Parametros totales | 60 millones (aproximado, segun nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repo de 1,6 GB, presumiblemente safetensors) |

## Arquitectura y entrenamiento

El checkpoint sigue la arquitectura OLMo de tipo transformer decoder-only, en su variante de 60 millones de parámetros. El entrenamiento se realizó sobre 192.000 millones de tokens procedentes de DCLM (DataComp-LM), un corpus web filtrado y curado de forma abierta. La configuración de optimización es explícita: AdamW con schedule coseno y learning rate máximo de 1e-3, sin que la model card detalle el tamaño de batch, la longitud de secuencia ni el resto de hiperparámetros.

La innovación técnica no reside en el modelo en sí, sino en su papel dentro del paper asociado: sirve como línea base de preentrenamiento estándar frente a variantes con sharpness-aware minimization (SAM), cuyo objetivo es mitigar el olvido catastrófico. No se documentan en la información disponible detalles sobre RLHF, DPO, decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto autoregresiva básica, propia de un modelo de lenguaje preentrenado.
- Razonamiento y conocimiento factual limitados por su tamaño (60M parámetros).
- Capacidad de código y matemáticas: no documentada; previsiblemente muy limitada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre olvido catastrófico: utilizar el checkpoint como línea base AdamW frente a variantes sharpness-aware del mismo paper para medir retención de capacidades tras preentrenamiento.
- Reproducibilidad de experimentos: reentrenar o comparar configuraciones de optimizador (AdamW, SAM) manteniendo datos (DCLM) y arquitectura constantes.
- Estudio de schedules de learning rate: analizar el efecto del schedule coseno con pico 1e-3 sobre la convergencia y la nitidez del mínimo en modelos pequeños.
- Aprendizaje académico: servir como modelo didáctico para cursos sobre preentrenamiento de LLM por su tamaño manejable y licencia abierta.
- Fine-tuning de bajo coste: ajustar el modelo para tareas concretas de clasificación o generación corta en entornos con recursos limitados.
- Evaluación de métricas de sharpness: emplear el checkpoint para calibrar métricas de nitidez (Hessiano, perturbaciones) y su correlación con el olvido.
- Prototipado de pipelines de evaluación: usar el modelo como sujeto de pruebas en herramientas de evaluación de LLM antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 120 MB de pesos (60M parámetros × 2 bytes), más overhead de activaciones y KV cache; en FP32, unos 240 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); también CPU para inferencia.
- Cabe en consumer GPU: sí, en todas las GPU consumer modernas e incluso en hardware integrado.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son viables si el checkpoint se convierte al formato adecuado; la información disponible no confirma que existan pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OLMo-60M-192B-adamw-cosine-lr1e-3 | ~60M | no disponible | CC-BY-4.0 | Hugging Face |
| OLMo-1B (AllenAI) | ~1B | 2048 | Apache 2.0 | Hugging Face |
| Pythia-70M (EleutherAI) | ~70M | 2048 | Apache 2.0 | Hugging Face |
| GPT-2 small (OpenAI) | ~124M | 1024 | MIT | Hugging Face |

La comparación con OLMo-1B, Pythia-70M y GPT-2 small es orientativa por tamaño y categoría; no se dispone de datos de rendimiento del checkpoint evaluado para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo de investigación: no está alineado (sin RLHF/DPO documentado) y no debe usarse en producción orientada a usuarios.
- Riesgo elevado de alucinación y de generar contenido incoherente por su tamaño reducido.
- Sesgos conocidos: no documentados, pero previsiblemente hereda sesgos del corpus DCLM.
- Limitaciones de contexto e idioma: no documentadas en la model card.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está diseñado para ello.
- Sin garantías de calidad ni mantenimiento; repositorio con 0 descargas y 0 likes en el momento de la consulta.
- No se confirma el formato exacto de los pesos ni la disponibilidad de tokenizer o configuración de generación.

## Enlaces

- Hugging Face: https://huggingface.co/WattsIshaan/OLMo-60m-192B-adamw-cosine-lr1e-3
- Paper (arXiv): https://arxiv.org/abs/2605.02105
- DCLM (DataComp-LM): no disponible en la información proporcionada
- Repositorio OLMo de AllenAI: no disponible en la información proporcionada
