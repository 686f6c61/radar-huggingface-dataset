# sergei23090/Mistral-5-Nano-95B-A7B-Unbound-Basalt-Russian-Fix

## Resumen

Este repositorio contiene una variante cuantizada en MXFP4 del modelo MoE Mistral-5-Nano-95B-A7B-Unbound, publicada por el usuario sergei23090. Se trata de un ajuste orientado a dos modificaciones concretas sobre el modelo base: la eliminación de filtros de censura ("uncensored") y una corrección del soporte del idioma ruso. El modelo base pertenece a la familia Mistral-5-Nano, con arquitectura Mixture-of-Experts de 95.000 millones de parámetros totales y unos 7.000 millones activos por token, lo que lo sitúa en la categoría de modelos grandes pero de coste de inferencia reducido.

La relevancia de esta publicación es limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, la licencia no está especificada en la información disponible y el autor es un particular, no el equipo de Mistral. Para un uso en producción conviene remitirse al modelo base original, ya que no hay documentación técnica, benchmarks ni garantías de calidad sobre esta variante concreta.

El pipeline declarado es image-text-to-text, lo que indica que el modelo acepta entrada de imagen y texto, aunque el repositorio no detalla la torre de visión empleada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts), etiquetado como mistral5 |
| Parametros totales | 95B |
| Parametros activos | 7B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (según tag mxfp4) |
| Idiomas soportados | ru, en (según tags) |
| Licencia | other (sin detalle en la información disponible) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token. Los tags del repositorio incluyen "mtp" (multi-token prediction, una técnica de predicción de varios tokens por paso típica de modelos tipo Mistral) y "nemochonk", que sugiere la incorporación de técnicas de ablación o poda selectiva derivadas de trabajos sobre modelos tipo Nemotron. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO.

El repositorio es un derivado cuantizado de `nokeepai/Mistral-5-Nano-95B-A7B-Unbound`, un modelo ya "uncensored". La variante añade una "Russian Fix" cuyo alcance técnico no está documentado en la información disponible. No hay detalles sobre metodología de cuantización MXFP4 (por ejemplo, qué capas se cuantizan o si se usan escalas microscaled), ni sobre el proceso de corrección del ruso.

## Capacidades

- Generación de texto multi-turno en ruso e inglés.
- Procesamiento de entradas multimodal imagen-texto (pipeline image-text-to-text declarado).
- Razonamiento y generación de código propias de la familia Mistral-5-Nano (sin datos de evaluación que las confirmen en esta variante).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modelo "uncensored" (sin filtros de rechazo), por diseño del modelo base.
- Corrección específica del rendimiento en idioma ruso, aunque sin métricas publicadas.

## Casos de uso

- Generación de texto en ruso con requisitos de naturalidad: la variante "Russian Fix" apunta a corregir el comportamiento del modelo base en ruso, por lo que sería el escenario principal de uso, aunque sin métricas que lo avalen.
- Aplicaciones de visión-lenguaje: el pipeline image-text-to-text permite describir imágenes, extraer información de capturas o realizar preguntas sobre imágenes en ruso o inglés.
- Prototipado de asistentes sin filtros de contenido: útil en entornos de investigación donde se quiere estudiar el comportamiento de modelos sin restricciones de seguridad.
- Generación de contenido creativo en ruso: narrativa, guiones o marketing, aprovechando el modelo "uncensored" y el ajuste de idioma.
- Evaluación de cuantización MXFP4: como referencia para estudiar la degradación de calidad al cuantizar un MoE de 95B a 7B activos.
- Investigación sobre alineación: comparar respuestas de esta variante con el modelo base o con la versión alineada oficial para analizar el efecto de la eliminación de filtros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en cuantización MXFP4 (aproximadamente 4 bits por peso), el modelo de 95B requiere del orden de 50-60 GB de VRAM para cargar los pesos completos, más los estados de activación; no hay cifras oficiales publicadas para esta variante.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para cargar los pesos en una sola GPU; con dos o más GPU pueden usarse A100 (40 GB) o H100 (40/80 GB) en paralelo.
- No cabe en GPUs consumer como RTX 4090 (24 GB) en una sola unidad; se requeriría repartir el modelo entre varias GPU o usar offload a CPU, con penalización de latencia.
- Opciones de despliegue: la librería declarada es "basalt", y el formato MXFP4 es compatible con vLLM y TGI en versiones recientes; llama.cpp/Ollama no están confirmados para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sergei23090/Mistral-5-Nano-95B-A7B-Unbound-Basalt-Russian-Fix | 95B | 7B | no disponible | other (sin detalle) | HF (0 descargas) |
| nokeepai/Mistral-5-Nano-95B-A7B-Unbound (base) | 95B | 7B | no disponible | no disponible | HF |
| Otros derivados de Mistral-5-Nano | no disponible | 7B | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la búsqueda realizada más allá del modelo base del cual deriva.

## Limitaciones y advertencias

- Repositorio sin validación: 0 descargas y 0 likes; no hay evidencia de que el ajuste en ruso funcione ni de que no introduzca regresiones.
- Licencia "other" sin detalle: no se puede confirmar si permite uso comercial; hay que consultar los términos del modelo base antes de cualquier despliegue.
- Modelo "uncensored": la eliminación de filtros aumenta el riesgo de generar contenido dañino, poco fiable o inapropiado; requiere salvaguardas en producción.
- Cuantización MXFP4: la reducción a 4 bits puede degradar la calidad de razonamiento y código respecto a los pesos originales, especialmente en un MoE con 7B activos.
- Riesgo de alucinación: inherente a los modelos generativos y agravado por la falta de benchmarks en esta variante.
- Contexto e idiomas: la longitud de contexto no está documentada; los idiomas declarados son solo ru y en.
- Sin documentación técnica: no hay model card que describa entrenamiento, datos o limitaciones conocidas.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/sergei23090/Mistral-5-Nano-95B-A7B-Unbound-Basalt-Russian-Fix)
- [Modelo base: nokeepai/Mistral-5-Nano-95B-A7B-Unbound](https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound)
