# yosefw/mBERT-base-16-v2-4k

## Resumen

mBERT-base-16-v2-4k es un modelo de tipo encoder afinado (fine-tune) a partir de rasyosef/AfriModernBERT-small, publicado por el usuario yosefw en Hugging Face. Se distribuye bajo la tarea de pipeline fill-mask, es decir, está pensado para enmascarado y relleno de tokens (masked language modeling), no para generación autoregresiva de texto. Su arquitectura declarada en las etiquetas es modernbert, una familia de encoders basada en transformer con atención bidireccional y mejoras de eficiencia respecto a BERT clásico.

El modelo cuenta con 55.914.880 parámetros reales según los pesos en safetensors y un repositorio de apenas 0,2 GB, lo que lo sitúa en la gama de encoders pequeños, adecuados para tareas de representación, clasificación y relleno de huecos con requisitos de hardware modestos. La model card es automática (generada por el Trainer) y no documenta el conjunto de datos de entrenamiento ni los usos previstos, por lo que gran parte de la información técnica debe considerarse no disponible.

Su relevancia es limitada y experimental: se trata de un fine-tune con muy poca difusión (0 descargas y 0 likes en el momento de la consulta), sin benchmarks publicados y con documentación mínima. Resulta útil como ejemplo de adaptación de un encoder ModernBERT pequeño, pero no debe tomarse como un modelo listo para producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional) |
| Parametros totales | 55.914.880 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de rasyosef/AfriModernBERT-small, un encoder de la familia ModernBERT, que sustituye la atención clásica por mecanismos de atención más eficientes y emplea codificaciones posicionales rotatorias, lo que permite contextos más largos que BERT con menor coste computacional. Al ser un modelo fill-mask, su objetivo de entrenamiento es el enmascarado de tokens (masked language modeling), no la generación de texto.

El fine-tune se realizó con el Trainer de transformers (versión 5.24.1) sobre un dataset no especificado. Los hiperparámetros documentados son: learning rate 0,00012, batch size de entrenamiento y evaluación de 160, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 500 pasos de warmup, una época y precisión mixta nativa (AMP). El estado reportado corresponde al paso 34153 y a la época 0,1517, con una eval_loss de 1,7764. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un encoder de este tipo).

## Capacidades

- Relleno de tokens enmascarados (fill-mask): predice el token adecuado en posiciones ocultas de una secuencia.
- Generación de representaciones contextuales bidireccionales, aprovechables para clasificación, extracción de embeddings y tareas de comprensión.
- Ajuste posterior (fine-tuning) para clasificación de texto, NER, análisis de sentimiento u otras tareas de encoder.
- No soporta generación autoregresiva de texto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el nombre sugiere herencia de mBERT, pero el autor no lo confirma).
- No se documentan capacidades especiales como modo thinking, visión o audio.

## Casos de uso

- Relleno de huecos en textos: dado un fragmento con un token enmascarado, el modelo devuelve las candidatas más probables; es su tarea nativa y la única directamente soportada por el pipeline.
- Preentrenamiento de clasificadores de texto: usar el encoder como extractor de características y añadir una cabeza de clasificación para detección de spam, categorización de tickets o moderación, aprovechando su tamaño reducido.
- Extracción de embeddings para búsqueda semántica: generar representaciones de frases y documentos para un motor de recuperación ligero, dado que el modelo cabe en 0,2 GB y puede ejecutarse en CPU.
- Etiquetado de secuencias (NER): afinar el encoder para reconocimiento de entidades en dominios concretos con datasets pequeños.
- Prototipado e investigación: servir como base para experimentos de adaptación de ModernBERT pequeño, comparando variantes de fine-tune con bajo coste de cómputo.
- Filtrado y deduplicación de corpus: emplear las representaciones para detectar similitud entre documentos en pipelines de limpieza de datos.
- Evaluación de sesgos lingüísticos: analizar las predicciones de fill-mask para estudiar asociaciones estereotipadas en el vocabulario, con las cautelas propias de un modelo no evaluado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara una lista de resultados vacía. El único dato de evaluación reportado por el autor es la eval_loss de 1,7764 sobre un conjunto de evaluación no especificado, que no es comparable con métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,22 GB de pesos; en fp16, unos 0,11 GB; en int8, alrededor de 0,06 GB. Con activaciones y overhead, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU con 2 GB o más (GTX 1650, RTX 3060, RTX 4090, A100, H100) es sobrada.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en entornos sin GPU.
- Opciones de despliegue: transformers con pipeline fill-mask, TorchServe, ONNX Runtime, o servidores de inferencia tipo TGI para encoders. No se documenta soporte específico para llama.cpp u Ollama, orientados a modelos generativos.
- Latencia y throughput: no disponibles. El autor reporta 2499,28 muestras por segundo en evaluación con batch 160, dato de referencia del entrenamiento, no de producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mBERT-base-16-v2-4k | 55,9 M | no disponible | fill-mask | Apache 2.0 | Hugging Face |
| rasyosef/AfriModernBERT-small (base) | no disponible | no disponible | encoder | no disponible | Hugging Face |
| BERT-base multilingüe | 178 M | 512 | fill-mask / encoder | Apache 2.0 | Hugging Face |
| ModernBERT-base | 149 M | 8192 | encoder | Apache 2.0 | Hugging Face |

La comparación se limita a parámetros y licencia, ya que no hay benchmarks publicados de este fine-tune. Frente a BERT-base multilingüe, este modelo tiene aproximadamente un tercio de los parámetros, lo que reduce el coste de inferencia a cambio de una capacidad de representación presumiblemente menor, aunque no evaluada. Frente a ModernBERT-base, es más pequeño y hereda la arquitectura eficiente de la familia.

## Limitaciones y advertencias

- Documentación mínima: la model card es automática y no describe dataset, usos previstos ni limitaciones; el autor no ha completado la información.
- Sin benchmarks: no hay evidencia pública de calidad en ninguna tarea; cualquier uso en producción requiere evaluación propia.
- Riesgo de alucinación y sesgos: al ser un modelo fill-mask, puede producir predicciones estereotipadas o incorrectas; no se han realizado auditorías de sesgo.
- Idiomas no confirmados: el nombre sugiere herencia multilingüe, pero no está verificado; el rendimiento fuera del dominio de entrenamiento es incierto.
- Contexto no documentado: se desconoce la longitud máxima de secuencia soportada.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base y el dataset de fine-tune podrían imponer condiciones adicionales no documentadas.
- Madurez: 0 descargas y 0 likes; es un artefacto experimental sin comunidad ni mantenimiento conocido.
- Fecha de creación anómala (2026-12-11): conviene verificar la procedencia y la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yosefw/mBERT-base-16-v2-4k
- Modelo base: https://huggingface.co/rasyosef/AfriModernBERT-small
