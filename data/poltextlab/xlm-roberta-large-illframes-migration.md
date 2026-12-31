# poltextlab/xlm-roberta-large-illframes-migration

## Resumen

`poltextlab/xlm-roberta-large-illframes-migration` es un modelo de clasificación de texto basado en XLM-RoBERTa-large, publicado por PolTextLab (grupo de investigación en análisis político y de medios) en enero de 2025. El sufijo `illframes-migration` indica que está ajustado para la detección de marcos discursivos (frames) relacionados con la migración, presumiblemente dentro del proyecto IllFrames de análisis de encuadres en textos políticos y mediáticos.

El modelo cuenta con 559.901.707 parámetros, coherente con el tamaño `large` de la familia XLM-RoBERTa (aproximadamente 560 millones). Al estar basado en XLM-RoBERTa, su uso esperado es el de un encoder multilingüe para tareas de comprensión (clasificación de secuencias), no un modelo generativo. El acceso al repositorio está restringido (gated) y debe aceptarse en Hugging Face antes de descargarlo.

La información pública disponible en la ficha de Hugging Face es muy escasa: no se especifican licencia, idiomas, pipeline ni métricas. Esta ficha recoge únicamente los datos verificables del repositorio y marca explícitamente como «no disponible» todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa-large (transformer encoder) |
| Parametros totales | 559.901.707 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (arquitectura XLM-RoBERTa: hasta 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (XLM-RoBERTa es multilingüe por diseño, no confirmado en la ficha) |
| Licencia | no disponible |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura XLM-RoBERTa-large, un transformer encoder con atención bidireccional preentrenado de forma multilingüe (el backbone original se entrenó con 100 idiomas y unos 2,5 billones de tokens). Sobre ese backbone se ha realizado un ajuste fino supervisado para la tarea de clasificación de marcos discursivos sobre migración, según se deduce del nombre del repositorio.

No se ha publicado información sobre el conjunto de datos de ajuste, el número de épocas, la función de pérdida, si hubo entrenamiento con datos sintéticos o aumentación, ni sobre las etiquetas concretas del clasificador. Tampoco se detalla si el ajuste se realizó con congelación de capas o fine-tuning completo. Todos estos datos deben considerarse «no disponibles».

## Capacidades

- Clasificación de texto (pipeline de sequence classification) orientada a la detección de marcos discursivos sobre migración.
- Codificación de textos multilingües, heredada del backbone XLM-RoBERTa (no confirmado explícitamente en la ficha).
- Extracción de representaciones contextuales (embeddings) de frases y documentos, útil para tareas downstream.
- No es un modelo generativo: no produce texto libre.
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidad de visión o audio: no disponible.

## Casos de uso

- Análisis de encuadres en prensa: clasificar automáticamente artículos periodísticos según el marco discursivo que emplean al hablar de migración, para estudios de comunicación política a gran escala.
- Monitorización de discurso político en redes sociales: procesar publicaciones de partidos y líderes para medir la prevalencia de marcos migratorios concretos a lo largo del tiempo.
- Investigación académica comparada: aplicar el clasificador a corpus multilingües (aprovechando el backbone XLM-RoBERTa) para comparar encuadres entre países.
- Análisis de propaganda y desinformación: detectar marcos discursivos asociados a narrativas hostiles hacia la migración en medios alternativos.
- Etiquetado asistido de corpus: preanotar grandes volúmenes de texto para que investigadores humanos revisen y corrijan, acelerando la creación de datasets anotados.
- Sistemas de alerta temprana en moderación de contenidos: como señal auxiliar para priorizar la revisión humana de contenidos con marcos potencialmente discriminatorios, siempre con supervisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 2,2 GB solo para los pesos (560 M de parámetros), más memoria para activaciones según la longitud de secuencia.
- VRAM estimada en FP16/BF16: aproximadamente 1,1 GB para pesos; en int8, en torno a 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en FP16 con secuencias moderadas; NVIDIA T4, RTX 3060 o superiores son suficientes. Para entrenamiento o fine-tuning completo se recomienda A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con 4-8 GB de VRAM (RTX 3050, RTX 3060, RTX 4060, etc.) para inferencia.
- Opciones de despliegue: Hugging Face Transformers, Text Embeddings Inference (TEI), ONNX Runtime, TorchScript. No se ha confirmado compatibilidad con llama.cpp ni Ollama, al no ser un modelo GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poltextlab/xlm-roberta-large-illframes-migration | 559,9 M | no disponible | Clasificación de marcos sobre migración | no disponible | Gated en HF |
| xlm-roberta-large (Facebook AI) | 559,9 M | 512 tokens | Backbone multilingüe | MIT | Abierto en HF |
| xlm-roberta-base (Facebook AI) | 278 M | 512 tokens | Backbone multilingüe | MIT | Abierto en HF |
| mDeBERTa-v3-base | 278 M | 512 tokens | Backbone multilingüe | MIT | Abierto en HF |

La comparativa se limita al backbone base, ya que no se conocen modelos públicos equivalentes específicamente ajustados para detección de marcos sobre migración con los que contrastar rendimiento. No hay métricas publicadas para este modelo.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue en producción.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face y contar con un token de acceso para descargar los pesos.
- Sesgos conocidos: no disponibles en la ficha; al tratarse de un clasificador de encuadres sobre migración, es previsible que refleje los sesgos de los corpus de entrenamiento (medios y discurso político de determinados países).
- Riesgo de alucinación: bajo en sentido generativo (no genera texto), pero el clasificador puede asignar etiquetas erróneas con alta confianza en textos ambiguos o fuera de dominio.
- Limitaciones de contexto e idioma: no confirmadas en la ficha; el backbone XLM-RoBERTa está limitado a 512 tokens por secuencia, lo que puede truncar documentos largos.
- Caveat para producción: no se han publicado métricas de evaluación, umbrales de confianza ni documentación de etiquetas; es imprescindible validar el modelo en el dominio objetivo antes de usarlo en decisiones automatizadas.
- El tamaño del repositorio (27,1 GB) es inusualmente grande para 560 M de parámetros, lo que sugiere la inclusión de múltiples checkpoints o artefactos adicionales; conviene revisar los archivos antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/poltextlab/xlm-roberta-large-illframes-migration
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información disponible.
