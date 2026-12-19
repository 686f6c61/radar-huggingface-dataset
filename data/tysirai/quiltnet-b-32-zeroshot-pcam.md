# tysirai/QuiltNet-B-32-ZeroShot-PCam

## Resumen

QuiltNet-B-32-ZeroShot-PCam es un modelo de clasificación de imágenes histopatológicas en modo zero-shot, publicado por el usuario tysirai en Hugging Face como modelo alojado (hosted) bajo el runtime propio de TysirAI. Se construye a partir de QuiltNet-B-32, un CLIP ViT-B/32 entrenado sobre el conjunto Quilt-1M (un millón de pares imagen-texto de histopatología), y está especializado en el protocolo de evaluación histo/pcam@v1, que distingue entre tejido de ganglio linfático sano y ganglio linfático con tejido tumoral metastásico.

El modelo no entrena un clasificador supervisado sobre los datos del protocolo: aprovecha los embeddings de texto de las clases y la escala logit del CLIP original para puntuar cada parche de imagen contra dos embeddings de clase, promediando los embeddings de cuatro plantillas de prompt del artículo de Quilt-1M. Los pesos publicados contienen únicamente el codificador de imagen, los embeddings de texto de las clases y la escala logit, por lo que no se necesita el codificador de texto en inferencia.

Con 87.850.240 parámetros y un repositorio de 0,4 GB en formato safetensors, es un modelo ligero orientado a investigación en patología computacional. Su relevancia radica en que ofrece una implementación reproducible y verificada (fidelidad frente al QuiltNet-B-32 original dentro de 1,4e-06) de un clasificador zero-shot para un protocolo concreto, sin necesidad de reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (codificador de imagen ViT-B/32 con parche de 32x32; embeddings de texto precomputados por clase) |
| Parametros totales | 87.850.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (las etiquetas de clase están en inglés) |
| Licencia | MIT (pesos); Apache-2.0 (código); datos de entrenamiento: unknown |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es CLIP ViT-B/32, un transformer de visión con parches de 32x32 y un codificador de texto emparejado, entrenado por el equipo de Quilt-1M sobre el conjunto Quilt-1M (aproximadamente un millón de pares imagen-texto de histopatología, descrito en Ikezogwo et al., NeurIPS 2023 Datasets and Benchmarks, arXiv:2306.11207). El modelo publicado por tysirai no incluye el codificador de texto: conserva el codificador de imagen, los embeddings de texto de las dos clases del protocolo y la escala logit.

La clasificación zero-shot sigue el protocolo histo/pcam@v1: cada parche se puntúa contra un embedding de texto por clase, construido promediando los embeddings de cuatro plantillas de prompt del artículo (Tabla 10): "a histopathology slide showing {c}", "histopathology image of {c}", "pathology tissue showing {c}" y "presence of {c} tissue on image", con los nombres de clase lymph node y lymph node containing metastatic tumor tissue. El preprocesado de entrada replica el del procesador CLIP: redimensionado bicúbico y recorte central a 224, normalización con media y desviación estándar de CLIP. La fidelidad frente al QuiltNet-B-32 original (transformers CLIPModel, wisdomik/QuiltNet-B-32 en el commit 8ce77289, con su codificador de texto) se verifica dentro de 1,4e-06 sobre el conjunto de fidelidad.

## Capacidades

- Clasificación de imágenes histopatológicas en modo zero-shot para dos clases (ganglio linfático sano y ganglio linfático con tejido tumoral metastásico).
- Salida de logits por clase (`cls:logits`), probabilidades opcionales (`cls:probs`) y etiqueta predicha opcional (`cls:label`).
- Inferencia por lotes: la interfaz declara tensores de forma `Tensor(B, C)` para logits y probabilidades y `Tensor(B)` para etiquetas.
- No requiere codificador de texto en inferencia: los embeddings de clase están precomputados en los pesos.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo.
- No dispone de modo de razonamiento (thinking) ni de entrada de audio.
- Integración mediante el runtime `tysirai` con carga `hf://tysirai/QuiltNet-B-32-ZeroShot-PCam@v1`.

## Casos de uso

- Clasificación zero-shot de parches de ganglio linfático en investigación de patología computacional: el modelo puntúa cada parche contra los embeddings de las dos clases del protocolo histo/pcam@v1 sin reentrenamiento, lo que permite reproducir la evaluación del artículo de Quilt-1M.
- Línea base para comparar clasificadores supervisados: al ser un clasificador zero-shot verificado frente al original, sirve como referencia reproducible en experimentos de detección de metástasis en ganglio linfático.
- Prototipado rápido de pipelines de visión médica: la interfaz `images` a `cls:logits`/`cls:probs`/`cls:label` permite integrar el modelo en un script de evaluación por lotes con muy poco código.
- Auditoría de fidelidad de implementaciones: el conjunto de fidelidad y las tolerancias documentadas (atol 0,001 para logits y 0,0001 para probabilidades) permiten validar reimplementaciones del clasificador CLIP zero-shot.
- Filtrado previo en conjuntos de datos histopatológicos: como clasificador binario ligero (0,4 GB, 87,8 M de parámetros) puede usarse para separar parches candidatos antes de una revisión más costosa, siempre en contexto de investigación.
- Docencia y experimentación con CLIP en dominio médico: el modelo ilustra el uso de plantillas de prompt promediadas y embeddings de clase precomputados para adaptar un CLIP genérico a un dominio especializado sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la fidelidad numérica frente al QuiltNet-B-32 original: las probabilidades coinciden dentro de 1,4e-06 sobre el conjunto de fidelidad, con tolerancias de 0,001 (atol) para `cls:logits` y 0,0001 (atol) para `cls:probs`.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,4 GB en safetensors, por lo que la inferencia en precisión nativa requiere del orden de 0,4-1 GB de VRAM, dependiendo del tamaño de lote y del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: el modelo se publica para el runtime `tysirai` (`tysirai.load("hf://tysirai/QuiltNet-B-32-ZeroShot-PCam@v1")`). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de visión CLIP, esas herramientas no son aplicables directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/QuiltNet-B-32-ZeroShot-PCam | 87.850.240 | Imagen 224x224 | Clasificación zero-shot histo/pcam@v1 (2 clases) | MIT (pesos), Apache-2.0 (código) | Hugging Face, runtime tysirai |
| wisdomik/QuiltNet-B-32 | no disponible en la información proporcionada | Imagen 224x224 | CLIP imagen-texto en histopatología (Quilt-1M) | no disponible en la información proporcionada | Hugging Face (commit 8ce77289) |
| CLIP ViT-B/32 genérico (OpenAI) | no disponible en la información proporcionada | Imagen 224x224 | CLIP imagen-texto genérico | no disponible en la información proporcionada | Disponible públicamente |

La comparación directa con QuiltNet-B-32 original es la más relevante: el modelo de tysirai es una especialización para un protocolo concreto que elimina el codificador de texto y precomputa los embeddings de clase, con fidelidad verificada frente al original. Frente a un CLIP ViT-B/32 genérico, QuiltNet está entrenado sobre datos de histopatología (Quilt-1M), lo que lo hace más adecuado para el dominio médico, aunque la información disponible no incluye métricas comparativas.

## Limitaciones y advertencias

- La model card de los autores originales indica que el modelo es solo para investigación y que cualquier uso desplegado queda fuera de alcance. No es apto para diagnóstico clínico.
- El modelo está especializado en un único protocolo (histo/pcam@v1) con dos clases; no es un clasificador general de patología ni de otras modalidades médicas.
- Riesgo de alucinación: al ser un clasificador zero-shot basado en similitud de embeddings, puede asignar probabilidades altas a clases incorrectas en parches fuera de distribución o con artefactos de tinción.
- Sesgos conocidos: no se documentan análisis de sesgo; el entrenamiento con Quilt-1M puede heredar sesgos de procedencia de las muestras, tinciones y centros hospitalarios del conjunto.
- Limitaciones de idioma: las etiquetas de clase y las plantillas de prompt están en inglés; no se documenta soporte multilingüe.
- Restricciones de licencia: los pesos son MIT y el código Apache-2.0, pero la licencia de los datos de entrenamiento figura como "unknown", lo que introduce incertidumbre para uso comercial.
- Caveat de producción: el modelo requiere el runtime `tysirai`, que no es un estándar de la comunidad; la portabilidad a otros frameworks no está documentada.
- El preprocesado (redimensionado bicúbico, recorte central a 224, normalización CLIP) debe replicarse exactamente para mantener la fidelidad documentada.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/QuiltNet-B-32-ZeroShot-PCam
- Paper Quilt-1M (arXiv): https://arxiv.org/abs/2306.11207
- Código original: https://github.com/wisdomikezogwo/quilt1m
- Pesos originales QuiltNet-B-32: https://huggingface.co/wisdomik/QuiltNet-B-32/resolve/8ce77289ce35a90b2f1db1137dfa4bc2df175e33/pytorch_model.bin
