# Zaixi/FoldMark-revision

## Resumen

FoldMark-revision es un modelo publicado en Hugging Face por el usuario Zaixi, etiquetado con `esmfold2` y orientado a la predicción de estructura de proteínas con marcado de agua (*watermarking*). El repositorio contiene pesos en formato safetensors con un total de 6.580.109.429 parámetros y ocupa 55,9 GB, lo que indica un modelo de gran tamaño basado en la arquitectura ESMFold2, seguida de cerca por la línea de modelos de plegamiento proteico de ESM.

El modelo se presenta como una revisión (*revision*) de un trabajo previo de FoldMark, una propuesta que combina predicción de estructura proteica con técnicas de watermarking sobre las salidas generadas. El problema que aborda es doble: por un lado, predecir la estructura tridimensional de secuencias de proteínas; por otro, incrustar una marca detectable en las estructuras predichas para poder rastrear su procedencia o verificar autoría en un contexto de creciente uso de modelos generativos en biología.

Su relevancia actual radica en la confluencia de dos tendencias: la expansión de los modelos de plegamiento proteico (ESMFold, AlphaFold, Boltz) como herramientas de uso común en investigación, y la necesidad de mecanismos de trazabilidad y atribución sobre las salidas de modelos generativos. No obstante, el repositorio tiene un acceso restringido (gated), no declara licencia ni pipeline, cuenta con 4 descargas y 1 like, y la información pública disponible es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESMFold2 (predicción de estructura de proteínas; detalles internos no disponibles) |
| Parametros totales | 6.580.109.429 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La única referencia arquitectónica disponible es la etiqueta `esmfold2`, que apunta a la familia de modelos ESMFold de predicción de estructura proteica de Meta AI. Se trata, por tanto, de un modelo de plegamiento proteico *end-to-end* basado en un modelo de lenguaje de proteínas y un módulo de plegamiento, aunque no se dispone de información pública sobre la configuración concreta, el número de capas, las dimensiones de los *embeddings* ni los detalles del módulo de estructura.

No hay datos públicos sobre el número de tokens de entrenamiento, la composición del conjunto de datos, si se emplearon técnicas de ajuste por refuerzo o preferencias, ni sobre el procedimiento de *watermarking* incrustado en las salidas. Tampoco se detalla la innovación técnica diferencial de esta revisión respecto a la versión original de FoldMark.

## Capacidades

- Predicción de estructura tridimensional de proteínas a partir de secuencias de aminoácidos (según la etiqueta `protein-structure-prediction`).
- Marcado de agua (*watermarking*) de las estructuras generadas, orientado a trazabilidad y atribución de las salidas.
- Ámbito de aplicación en biología computacional (etiqueta `biology`).
- Idioma declarado en los metadatos: inglés (`en`).
- Soporte de *tool calling*, agentes, razonamiento multi-paso, visión o audio: no disponible en la información pública.
- Modo de razonamiento (*thinking mode*): no disponible.

## Casos de uso

- Predicción de estructuras proteicas en *pipelines* de biología estructural: el modelo generaría coordenadas atómicas o representaciones estructurales a partir de secuencias aminoacídicas, integrándose en flujos de anotación funcional de proteínas.
- Trazabilidad de estructuras generadas por IA en publicaciones: el *watermark* permitiría detectar si una estructura depositada o presentada en un artículo proviene de este modelo y no de datos experimentales, algo relevante para comités editoriales y repositorios de estructuras.
- Auditoría de repositorios de estructuras: las bases de datos de estructuras proteicas podrían usar el marcado para identificar estructuras generadas sintéticamente y evitar confundirlas con resultados experimentales (cristalografía, crio-EM).
- Diseño de proteínas y filtrado previo: en pipelines de diseño generativo, el modelo puede servir para plegar candidatos y verificar su coherencia estructural antes de validaciones experimentales más costosas.
- Docencia y formación: uso en entornos académicos para ilustrar la relación secuencia-estructura y, en paralelo, discutir sobre atribución de contenido generado por IA.
- Verificación de autoría en estudios metodológicos: investigadores que desarrollan técnicas de *watermarking* pueden usar esta revisión como referencia o línea base al comparar esquemas de marcado en modelos estructurales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de TM-score, RMSD, pLDDT ni de métricas de detección del *watermark* en los metadatos del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP32): aproximadamente 26,3 GB solo para los pesos (6.580.109.429 parámetros × 4 bytes), sin contar activaciones ni el módulo de plegamiento.
- VRAM estimada en BF16/FP16: aproximadamente 13,2 GB solo para pesos; con activaciones y memoria intermedia se recomienda al menos 24 GB.
- GPU recomendadas para FP16/BF16: NVIDIA A100 40 GB, H100 80 GB o RTX 4090 (24 GB), esta última con margen ajustado.
- GPU para FP32: A100 40 GB en adelante.
- Inferencia en GPU de consumo: posible en RTX 4090 (24 GB) en FP16/BF16; en tarjetas de 16 GB no caben los pesos en BF16 completo sin cuantización.
- Opciones de despliegue: no disponible; el formato safetensors permite cargarlo con PyTorch, pero no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no necesariamente aplicables a ESMFold).
- Latencia y throughput: no disponible.
- Tamaño del repositorio en disco: 55,9 GB, lo que sugiere que puede incluir además de los pesos otros artefactos (código, checkpoints intermedios u optimizador); no se detalla su contenido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoldMark-revision (Zaixi) | 6.580.109.429 | no disponible | Plegamiento proteico + watermarking | no disponible | Gated, 4 descargas |
| ESMFold (Meta) | no disponible en esta ficha | no disponible | Plegamiento proteico | disponible (MIT, según información pública de Meta) | Pública en Hugging Face |
| AlphaFold2 (DeepMind) | no disponible en esta ficha | no disponible | Plegamiento proteico | disponible (CC BY 4.0) | Pesos públicos |
| Boltz-1 / Boltz-2 | no disponible en esta ficha | no disponible | Plegamiento y estructura de complejos | disponible (MIT) | Pública |

Nota: los datos de los modelos comparables no provienen de la información proporcionada en esta búsqueda, por lo que se indica su disponibilidad y licencia conocidas de forma general; no se dispone de comparativa de rendimiento numérica para FoldMark-revision.

## Limitaciones y advertencias

- La información pública es muy escasa: no hay licencia declarada, no hay *pipeline* definido en el Hub, no hay *model card* descriptiva con detalles de entrenamiento ni de evaluación.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos, lo que puede limitar el uso comercial o la redistribución.
- Sin licencia declarada, no se puede asumir permiso de uso comercial ni de redistribución derivada; conviene contactar con el autor antes de cualquier uso en producción.
- El *watermarking* en estructuras proteicas es un área experimental: no hay datos públicos sobre la tasa de detección, falsos positivos o robustez frente a modificaciones de las estructuras.
- Riesgo de alucinación estructural: como todo modelo de plegamiento, puede generar coordenadas plausibles pero incorrectas para secuencias fuera de su distribución de entrenamiento; no se dispone de métricas de fiabilidad (pLDDT, TM-score) en la información disponible.
- Idioma declarado únicamente en inglés; no se documenta soporte multilingüe.
- No se dispone de información sobre sesgos ni sobre el conjunto de datos de entrenamiento, por lo que no es posible evaluar sesgos de composición del corpus.
- El tamaño del repositorio (55,9 GB) frente al tamaño de los pesos en BF16 (unos 13 GB) sugiere artefactos adicionales no documentados; conviene inspeccionar el repositorio antes de su descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Zaixi/FoldMark-revision
- Paper, blog, demo o repositorio asociados: no disponible en la información proporcionada.
