# rafiulbiswas/arabic-gender-marbertv2-multitask

## Resumen

Arabic gender MARBERTv2 multitask es un modelo de clasificación de texto en árabe desarrollado por el usuario rafiulbiswas (investigador independiente en Hugging Face) mediante fine-tuning de MARBERTv2, el encoder BERT preentrenado específicamente para árabe del grupo UBC-NLP. El modelo resuelve una tarea doble: identificación de género del autor (author profiling) y clasificación de género gramatical del texto, planteadas como un problema multitarea sobre una única cabeza de clasificación.

Con 162.841.344 parámetros, se trata de un encoder BERT-base de tamaño estándar, no de un modelo generativo. Su relevancia es acotada y muy específica: sirve como componente de análisis lingüístico y de perfilado de autor en pipelines de procesamiento de lengua árabe, no como modelo de propósito general. El acceso está restringido en Hugging Face (gated), requiere aceptar condiciones, y el número de descargas es muy bajo (6), lo que indica un modelo de nicho y escasa validación comunitaria.

No se dispone de información publicada sobre el dataset de entrenamiento, los hiperparámetros del fine-tuning ni los resultados de evaluación. La ficha siguiente refleja únicamente lo que consta en la información disponible del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), fine-tuning de UBC-NLP/MARBERTv2 |
| Parametros totales | 162.841.344 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (MARBERTv2 base usa 512 tokens, no confirmado para este fine-tuning) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas estándar) |
| Idiomas soportados | arabe (ar) |
| Licencia | other (licencia no estándar, requiere revisión del repositorio) |
| Formato de pesos | safetensors |
| Tarea | text-classification (multitarea: genero de autor y genero gramatical) |
| Tamano del repositorio | 0.7 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT, heredada de MARBERTv2, el modelo de UBC-NLP preentrenado sobre grandes volúmenes de texto árabe que incluye tanto árabe estándar moderno como dialectos. Sobre esa base, rafiulbiswas ha aplicado un fine-tuning multitarea con una cabeza de clasificación orientada a dos objetivos: identificar el género del autor del texto y clasificar el género gramatical presente en el contenido.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de ajuste fino supervisado, el esquema exacto de la multitarea (si comparte representación con dos cabezas o con una única salida combinada) ni sobre posibles innovaciones técnicas. Tampoco consta si se aplicó validación cruzada o un split específico de evaluación.

## Capacidades

- Clasificación de texto en árabe: asignación de etiquetas de género a fragmentos de texto.
- Perfilado de autor (author profiling): inferencia del género del autor a partir del texto.
- Identificación de género gramatical: clasificación de la forma gramatical de género en el contenido.
- Procesamiento de texto en árabe estándar y, presumiblemente, dialectal, dado el preentrenamiento de MARBERTv2 (no confirmado explícitamente para este fine-tuning).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al árabe; no se documentan otros idiomas.

## Casos de uso

- Análisis sociolingüístico de corpus árabes: el modelo permite etiquetar automáticamente el género del autor en grandes colecciones de textos (redes sociales, foros, prensa) para estudios de variación lingüística y sociolingüística.
- Moderación y análisis de contenido en plataformas: clasificación de género gramatical para tareas de normalización, etiquetado morfológico o preprocesamiento en pipelines de NLP árabe.
- Investigación en perfilado de autor: componente para experimentos de atribución de autoría y detección de estilo en árabe, donde el género es una variable de interés.
- Enriquecimiento de datasets: anotación automática de metadatos de género en corpus no etiquetados, reduciendo el coste de anotación manual.
- Sistemas de recomendación o personalización sensibles al género: uso como señal auxiliar en aplicaciones que adaptan contenido según el perfil inferido del autor.
- Preprocesamiento para tareas downstream: como extractor de características o clasificador auxiliar en pipelines de análisis de sentimiento, detección de discurso de odio o estudios de género en medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,65 GB en fp32 (162,8 M de parámetros × 4 bytes); unos 0,33 GB en fp16 y alrededor de 0,17 GB en int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada con suficiente memoria puede ejecutar el modelo. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, TorchScript, y servidores de inferencia como TGI o vLLM (aunque vLLM está orientado a generación; para clasificación es más habitual transformers o un servidor HTTP ligero).
- Latencia y throughput estimados: no disponibles; al ser un encoder de 162 M de parámetros, la latencia por secuencia es del orden de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rafiulbiswas/arabic-gender-marbertv2-multitask | 162,8 M | no disponible | Clasificación multitarea (género) | other | Gated en HF |
| UBC-NLP/MARBERTv2 | ~163 M | 512 tokens | Encoder base árabe | no disponible | Público en HF |
| UBC-NLP/MARBERT | ~163 M | 512 tokens | Encoder base árabe | no disponible | Público en HF |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | 512 tokens | Encoder base árabe | no disponible | Público en HF |

La comparación directa con alternativas de la misma tarea (clasificación de género en árabe) no está disponible, ya que no se han publicado métricas de rendimiento para este modelo ni se conocen fine-tunings equivalentes con resultados públicos en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, lo que impide evaluar sesgos y representatividad.
- Riesgo de sesgo de género: el modelo infiere género a partir de texto, tarea intrínsecamente sensible y propensa a errores y estereotipos; no debe usarse para decisiones que afecten a personas sin supervisión humana.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas o sobreconfiadas en textos ambiguos, dialectales o de género no binario.
- Limitación de idioma: solo árabe; no se documenta soporte para otros idiomas ni para code-switching.
- Longitud de contexto no confirmada; si se hereda de MARBERTv2, se limita a 512 tokens, insuficiente para documentos largos.
- Licencia "other": es imprescindible revisar los términos exactos antes de cualquier uso comercial; no se garantiza permiso de uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción para despliegues automatizados.
- Modelo de nicho con muy pocas descargas (6) y sin validación comunitaria; no se recomienda para producción sin una evaluación propia exhaustiva.
- No es un modelo generativo: no debe emplearse para tareas de generación, razonamiento o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rafiulbiswas/arabic-gender-marbertv2-multitask
- Modelo base MARBERTv2: https://huggingface.co/UBC-NLP/MARBERTv2
- Repositorio UBC-NLP (GitHub): no disponible en la información proporcionada
- Paper de MARBERTv2: no disponible en la información proporcionada
- Demo: no disponible
