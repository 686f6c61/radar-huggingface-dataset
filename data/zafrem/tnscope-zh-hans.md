# zafrem/tnscope-zh-hans

## Resumen
tnscope-zh-hans es un clasificador de texto en chino simplificado desarrollado por zafrem, entrenado mediante ajuste fino del modelo base `hfl/chinese-roberta-wwm-ext`. Forma parte del proyecto tnscope como clasificador de segunda etapa (Stage 2) orientado a la moderación de contenido, con etiquetas de odio, toxicidad y, de forma más amplia, lenguaje ofensivo.

El modelo se plantea como un filtro barato de primera pasada que señala texto para revisión humana; no toma decisiones de bloqueo por sí mismo. Su arquitectura es BERT (encoder transformer) con 102.269.186 parámetros completos y pesos distribuidos en formatos safetensors y ONNX, con un tamaño de repositorio de 0,5 GB.

Su relevancia actual radica en que ofrece una alternativa ligera y de licencia permisiva (Apache-2.0) para pipelines de moderación en chino, aunque el propio autor advierte de que las etiquetas del conjunto de entrenamiento público son más amplias que el objetivo declarado (difamación y odio), por lo que también marca groserías simples y comete errores en ambos sentidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) |
| Parametros totales | 102.269.186 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | chino (zh, zh-hans) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
El modelo es un encoder transformer de tipo BERT ajustado a partir de `hfl/chinese-roberta-wwm-ext`, un modelo base chino. Se utiliza para clasificación de texto (text-classification) mediante una cabeza de clasificación sobre representaciones contextuales del encoder. Cuenta con 102.269.186 parámetros, coherentes con el tamaño típico de la familia BERT-base en versión china.

El ajuste fino se realizó sobre el conjunto de datos COLD (Apache-2.0). El autor indica que los conjuntos de prueba nunca se utilizaron ni para el entrenamiento ni para elegir hiperparámetros o configuración. No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF/DPO, algo esperable en un clasificador supervisado. Tampoco se describe ninguna innovación técnica adicional más allá del pipeline tnscope de dos etapas.

## Capacidades
- Clasificación de texto en chino simplificado para moderación de contenido (odio, toxicidad).
- Detección de lenguaje ofensivo más amplio que el objetivo estricto, incluyendo groserías simples, según advierte el autor.
- Funciona como filtro de primera pasada para señalar texto a revisión humana.
- Integración con el ecosistema transformers y con Text Embeddings Inference (TEI) y endpoints compatibles.
- Distribución como Stage 2 dentro del proyecto tnscope, instalable mediante `pip install "tnscope[hf]"` y `tnscope install zh-hans`.
- No disponible: tool calling, function calling, agentes, razonamiento multi-paso, visión, audio, modo de pensamiento o capacidades multilingües más allá del chino.

## Casos de uso
- Moderación de comentarios en plataformas chinas: el clasificador actúa como filtro barato de primera pasada que marca publicaciones sospechosas para revisión humana antes de cualquier acción.
- Prefiltrado en pipelines de user-generated content: reduce el volumen que llega a revisiones manuales o a modelos más caros, procesando grandes lotes con un modelo BERT-base de 102 M de parámetros.
- Detección de abuso en foros y comunidades: señala lenguaje tóxico u odioso en chino simplificado para priorizar la cola de revisión de moderadores.
- Integración en backend con transformers o TEI: el modelo se sirve mediante Text Embeddings Inference o endpoints compatibles, facilitando su despliegue en servicios de moderación existentes.
- Señalización previa a sistemas de bloqueo: se usa como entrada de un pipeline donde la decisión final la toma un humano o una política posterior, nunca el modelo en solitario.
- Monitorización de contenido en chino generado por usuarios en tiempo casi real: por su tamaño reducido, permite inferencia de baja latencia en CPU o GPU consumer dentro de flujos de moderación continua.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se guardaron resultados con este modelo y que las cifras, cuando existen, provienen de una única ejecución; también menciona un `gold_test` pequeño escrito por IA y sin revisión de hablantes nativos, sin valores asociados en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de 102 M de parámetros en safetensors y repo de 0,5 GB, la inferencia en precisión completa se sitúa en torno a menos de 1 GB, aunque este dato no lo confirma la información proporcionada.
- GPU recomendadas: no disponible en la información. Un modelo de este tamaño es compatible con GPUs consumer, pero el autor no publica recomendaciones concretas.
- Cabe en consumer GPU: sí, por tamaño (102 M de parámetros), aunque no se especifican modelos concretos en la documentación.
- Opciones de despliegue: transformers y Text Embeddings Inference (TEI), con soporte de endpoints compatibles; también se distribuyen pesos ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables ni sus métricas, de modo que no es posible establecer una comparativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias
- Las etiquetas del conjunto de entrenamiento público (COLD) son más amplias que el objetivo declarado (difamación y odio), por lo que el modelo también marca groserías simples.
- Comete errores en ambos sentidos, especialmente en textos cortos o ambiguos.
- Los resultados, cuando existen, provienen de una única ejecución; el `gold_test` es un conjunto pequeño escrito por IA y sin revisión de hablantes nativos.
- No debe usarse como única base para tomar acciones contra una persona.
- Su uso previsto es como filtro de primera pasada que señala contenido para revisión humana; no decide bloquear.
- Solo soporta chino (zh); no hay evidencia de rendimiento multilingüe.
- Licencia Apache-2.0, permisiva para uso comercial, pero con las advertencias anteriores sobre precisión y sesgos no cuantificados.
- No se documentan sesgos específicos ni longitud de contexto máxima; ambas cuestiones quedan como no disponibles.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zafrem/tnscope-zh-hans
- Repositorio del proyecto tnscope: https://github.com/zafrem/tnscope
- Modelo base: https://huggingface.co/hfl/chinese-roberta-wwm-ext
