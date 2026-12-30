# turkishai/tyroberta

## Resumen

TyRoberta es un espejo del modelo Trendyol/tyroberta publicado por el usuario turkishai en Hugging Face. Se trata de un codificador RoBERTa en turco con 109.112.112 parámetros, preparado para tareas de representación de texto y relleno de máscaras. Los pesos son idénticos a los del modelo base original; turkishai no ha entrenado el modelo, sino que ha añadido a la model card un experimento de selección de palabras a partir del contexto.

El paquete se publica bajo licencia Apache 2.0 y está orientado a usos de feature extraction y fill-mask en turco. Es relevante como ejemplo de publicación de espejos con documentación de prueba reproducible: incluye archivos auxiliares con entradas, salidas crudas y versiones de software para repetir el experimento de enmascarado.

La model card documenta únicamente una prueba cualitativa de dos frases con máscara, por lo que no debe interpretarse como una evaluación de calidad del modelo. La fecha de publicación y actualización indicada en el Hub es del 30 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder) |
| Parámetros totales | 109.112.112 |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Trendyol/tyroberta |
| Pipeline | feature-extraction |
| Biblioteca | transformers |

## Arquitectura y entrenamiento

La arquitectura declarada es RoBERTa, un codificador transformer de tipo encoder-only con tarea de relleno de máscaras (fill-mask) y extracción de características. El repositorio contiene 109.112.112 parámetros y pesa aproximadamente 0,4 GB. La model card no documenta detalles del entrenamiento, composición del corpus, número de tokens, ni si hubo ajustes con aprendizaje por refuerzo o DPO.

El espejo reproduce exactamente los pesos de Trendyol/tyroberta y añade una model card en turco con un experimento pequeño: dos frases con `<mask>` y la presentación de las predicciones principales. El autor advierte explícitamente de que esta prueba no muestra una tasa general de acierto y de que sería necesario un test independiente para evaluar la corrección ortográfica.

## Capacidades

- Relleno de máscaras (fill-mask) en turco para una única posición enmascarada.
- Extracción de características y generación de embeddings contextuales para texto en turco.
- Aprendizaje de representaciones léxicas y del contexto inmediato.
- Uso como modelo base para ajuste fino en tareas clasificación, etiquetado de secuencias o reordenación.
- Integración con la biblioteca transformers y con text-embeddings-inference.
- No se documentan capacidades de generación libre, tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Limpieza y normalización ortográfica de textos en turco: uso del modelo para proponer sustituciones en fragmentos enmascarados o dudosos, con revisión humana o reglas adicionales.
- Clasificación de textos y análisis de sentimiento: extracción de representaciones de frases o documentos y entrenamiento de cabeceras ligeras sobre el codificador.
- Etiquetado de secuencias y reconocimiento de entidades: ajuste fino del modelo sobre datos anotados en turco para tareas NER.
- Búsqueda semántica en documentación turca: generación de embeddings de documentos y consultas para índice vectorial y recuperación por similitud.
- Detección de duplicados y agrupamiento de textos: comparación de embeddings de párrafos o frases para identificar contenido repetido.
- Sistemas de preguntas y respuestas extractivas: identificación de fragmentos de respuesta en textos turcos mediante ajuste fino.
- Rellenar huecos en formularios o plantillas turcas: selección de una palabra compatible con el contexto literal de una frase.
- Evaluación de experimentos de enmascarado y reproducción de pruebas: el paquete incluye entradas y salidas crudas para repetir el experimento documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye solo dos predicciones cualitativas para frases con `<mask>` ("teslim" y "oğluma"), sin métricas globales ni comparación cuantitativa.

## Requisitos de hardware

- El repositorio ocupa aproximadamente 0,4 GB en pesos safetensors, lo que corresponde a unos 109 millones de parámetros en precisión completa.
- Inferencia en CPU: viable para embeddings y fill-mask en lotes pequeños, sin datos de latitud ni throughput publicados.
- Inferencia en GPU consumer: cabe en GPU con 4 GB de VRAM o más (por ejemplo, RTX 3050/3060, RTX 4060 y superiores) usando fp32 o fp16.
- GPU de centro de datos: A100, H100 o L4 son compatibles, aunque el modelo no requiere hardware de alta gama.
- Opciones de despliegue: transformers, text-embeddings-inference y endpoints compatible mediante el Hub; no se documentan formatos GGUF ni despliegue en llama.cpp u Ollama.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| turkishai/tyroberta (espejo) | 109.112.112 | no disponible | Apache 2.0 | Hugging Face |
| Trendyol/tyroberta | no disponible en la información | no disponible | no disponible en la información | Hugging Face |
| Otros codificadores turcos de tamaño base | no disponible | no disponible | no disponible | no disponible |

El único punto de comparación directo es Trendyol/tyroberta, del que este modelo es una copia de pesos con documentación de prueba añadida. No se dispone de alternativas comparables evaluadas en la misma información.

## Limitaciones y advertencias

- Riesgo de alucinación léxica: en fill-mask puede seleccionar palabras plausibles pero incorrectas para el contexto, como muestran las dos únicas pruebas documentadas.
- La model card no ofrece métricas generales de precisión; las dos frases de ejemplo no permiten inferir rendimiento.
- Sesgos: no se documenta análisis de sesgos ni composición del corpus de entrenamiento.
- Idiomas: soporte declarado solo para turco (`tr`); no se garantiza comportamiento en otros idiomas.
- Contexto máximo: no disponible en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones y atribuciones del modelo base y de cualquier dataset utilizado en experimentos.
- El espejo no fue entrenado por turkishai; los pesos proceden de Trendyol/tyroberta y deben consultarse las limitaciones originales.
- Los archivos de prueba son un experimento mínimo y no un arnés de evaluación; no deben usarse como criterio de aceptación para producción.
- No hay datos de cuantización ni de despliegue optimizado para latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/tyroberta
- Modelo base original: https://huggingface.co/Trendyol/tyroberta
- Revisión citada del modelo base: https://huggingface.co/Trendyol/tyroberta/tree/9b10cf7ec82e5c8fc456bc4e9f91efe463fc61be
- README del modelo base: https://huggingface.co/Trendyol/tyroberta/blob/9b10cf7ec82e5c8fc456bc4e9f91efe463fc61be/README.md
- Licencia: https://huggingface.co/turkishai/tyroberta/blob/main/LICENSE
- Dataset sugerido para ampliar la prueba: https://huggingface.co/datasets/GGLab/GECTurk
- Tarjeta en navegador: https://turkishai-blog.static.hf.space/kartlar/tyroberta.html
- Publicación relacionada: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Listado de tarjetas: https://turkishai-blog.static.hf.space/modeller.html
