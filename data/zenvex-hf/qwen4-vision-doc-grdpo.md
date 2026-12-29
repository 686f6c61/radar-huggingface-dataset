# zenvex-hf/qwen4-vision-doc-grdpo

## Resumen

`qwen4-vision-doc-grdpo` es un adaptador ligero de grounding de documentos con visión y puntuación de preferencias, publicado por el usuario `zenvex-hf` y alineado con el modelo multimodal `Qwen/Qwen4-35B-A3B`. No se trata de un modelo base entrenado desde cero, sino de un complemento (adapter) pensado para flujos de comprensión de documentos en los que se requiere localizar regiones en la imagen y puntuar respuestas según preferencias (GRDPO).

El repositorio se creó y actualizó el 29 de diciembre de 2026, cuenta con 0 descargas y 0 likes, y su tamaño de artefacto es de 0,0 GB. La model card es mínima: no detalla arquitectura interna propia, número de parámetros del adaptador, datos de entrenamiento, composición del corpus ni cancelas de evaluación. Todo lo relativo al backbone procede del modelo base `Qwen/Qwen4-35B-A3B`, cuyas especificaciones no figuran en la información proporcionada.

Su relevancia reside en el nicho: la combinación de document AI, grounding visual y un objetivo de optimización de preferencias (GRDPO) sobre un backbone Qwen4 multimodal de tipo MoE 35B-A3B. Con todo, la ausencia de pesos publicados en el repositorio y de métricas verificables obliga a tratar esta ficha como una referencia descriptiva preliminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de vision-document grounding y preference scoring sobre Qwen/Qwen4-35B-A3B (arquitectura del backbone: no disponible) |
| Parametros totales | No disponible (el adaptador no declara cifra; el backbone se identifica como 35B-A3B) |
| Parametros activos | No disponible (el sufijo A3B del backbone sugiere 3B activos en un MoE, sin confirmación en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio declara `library_name: pytorch`; tamaño del repo: 0.0 GB) |

## Arquitectura y entrenamiento

La información disponible describe el artefacto como un adaptador ligero de grounding de documentos con visión y puntuación de preferencias, alineado con `Qwen/Qwen4-35B-A3B`. No se publican detalles sobre la arquitectura interna del adaptador (si es LoRA, un módulo de cabeza, un scorer de recompensas o una combinación), ni sobre el número de capas, dimensiones o parámetros entrenables. El backbone `Qwen4-35B-A3B` es un modelo multimodal de tipo MoE por la nomenclatura, pero sus especificaciones exactas no aparecen en la información suministrada.

Respecto al entrenamiento, la única señal técnica es la etiqueta `grdpo`, que apunta a un procedimiento de optimización de preferencias aplicado a grounding (GRDPO). No se indica el número de tokens, la composición del dataset, el uso de RLHF, DPO u otras fases de alineamiento, ni la existencia de técnicas como decodificación especulativa o atención lineal. La model card únicamente incluye instrucciones de descarga y ejecución de scripts `train.py` y `test.py`, sin detallar hiperparámetros ni datos.

## Capacidades

- Grounding de documentos: localización de elementos sobre páginas e imágenes, según la descripción del autor ("vision-document grounding").
- Puntuación de preferencias: el módulo incluye un componente de "preference-scoring" para ordenar o evaluar candidatos.
- Comprensión de documentos multimodal: heredada del backbone Qwen4, cuya lista concreta de capacidades no se detalla en la información.
- Generación de texto, razonamiento, código, matemáticas o visión: no disponible como capacidades verificadas en esta model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está publicado).
- Capacidades especiales (modo de razonamiento con etiquetas think, audio, vídeo): no disponible.

## Casos de uso

- Extracción con localización en facturas y recibos: el adaptador puede recibir la imagen de un documento y devolver la región asociada a cada campo extraído, reduciendo errores en downstream contable frente a extracción sin grounding.
- Procesamiento de formularios administrativos: identificación de casillas, firmas y campos rellenados en escaneos, útil en pipelines de digitalización documental.
- Puntuación de respuestas en RAG documental: el componente de preference scoring permite ordenar respuestas candidatas generadas sobre documentos antes de mostrarlas al usuario.
- Verificación de citas en imágenes técnicas: localizar el fragmento visual que respalda una afirmación extraída de un informe o paper para auditoría humana.
- Control de calidad de OCR: comprobar que el texto transcrito se alinea con la región correspondiente de la página y marcar discrepancias para revisión.
- Evaluación interna de modelos de document AI: usar el adaptador como scorer de preferencias al comparar varias hipótesis de extracción durante el desarrollo.
- Preprocesado en pipelines de compliance: señalar visualmente áreas sensibles (sellos, firmas, datos personales) en documentos antes de aplicar redacción.

Todas estas aplicaciones son hipótesis de uso basadas en la descripción funcional del repositorio; no hay validaciones publicadas que las respalden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K, DocVQA, ChartQA ni métricas específicas de grounding (por ejemplo, IoU o precisión a umbral). No se dispone tampoco de comparativas con el modelo base ni con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio declara 0.0 GB y no publica pesos ni pesos cuantizados, por lo que no se puede calcular el requisito del adaptador. El requisito dominante dependerá del backbone Qwen4-35B-A3B.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la model card propone `hf download` y la ejecución de scripts `train.py` y `test.py` con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede contrastar únicamente con su modelo base declarado:

| Aspecto | qwen4-vision-doc-grdpo | Qwen/Qwen4-35B-A3B |
|---|---|---|
| Tipo | Adaptador de grounding y preference scoring | Modelo base multimodal (indicado en la task) |
| Parámetros | No disponible | 35B totales, A3B según nomenclatura (no confirmado) |
| Longitud de contexto | No disponible | No disponible |
| Licencia | Apache 2.0 (declarada) | No disponible en la información |
| Peso del artefacto | 0.0 GB en el repositorio | No disponible |
| Métricas | No publicadas | No disponibles |

No se identifican alternativas concretas (otros adaptadores de document AI o reward models para grounding) en la información suministrada.

## Limitaciones y advertencias

- Repositorio vacío: el tamaño de 0.0 GB sugiere que no se han subido pesos del adaptador, por lo que no es posible cargarlo ni reproducir los resultados.
- Sin métricas: no hay benchmarks ni validación documentada de las capacidades de grounding o preference scoring.
- Sin datos de entrenamiento: se desconoce la composición del dataset, el dominio de documentos cubiertos y la posible contaminación con rutas de evaluación comunes.
- Licencia: se declara Apache 2.0 para el adaptador; sin embargo, el modelo base puede tener condiciones de uso propias que deben verificarse antes de explotación comercial.
- Idiomas: no publicados, por lo que no puede asumirse multilingüismo.
- Riesgo de alucinación: no evaluado. En tareas de grounding, la salida son cajas o puntos que podrían ser plausibles pero incorrectos, con impacto directo en pipelines automatizados.
- Sesgos: no documentados.
- Uso en producción: descaconsejado sin pesos publicados, sin métricas y sin guía de integración verificada.
- Al estar orientado a Qwen4-35B-A3B, su coste de inferencia y requisitos de VRAM vienen determinados por el backbone, del que no hay cifras aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenvex-hf/qwen4-vision-doc-grdpo
- Modelo base declarado: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, demo o repo adicional: no disponible en la información proporcionada.
