# tysirai/QuiltNet-B-32-ZeroShot-NCT-CRC

## Resumen

QuiltNet-B-32-ZeroShot-NCT-CRC v2 es un modelo de clasificación de imágenes histopatológicas en modo zero-shot, publicado por TysirAI (usuario tysirai) como "rebuild" de QuiltNet-B-32, un CLIP ViT-B/32 entrenado sobre Quilt-1M. El modelo recibe una imagen (parche histológico) y devuelve logits, probabilidades y etiqueta para nueve clases del conjunto NCT-CRC-HE: tejido adiposo, fondo, restos, linfocitos, moco, músculo liso, mucosa de colon normal, estroma asociado a cáncer y epitelio de adenocarcinoma colorrectal.

El modelo no fue entrenado específicamente sobre NCT-CRC-HE: clasifica cada parche confrontando su embedding de imagen con uno o varios embeddings de texto precalculados por clase, lo que permite evaluar el protocolo `histo/crc@v1` sin reentrenamiento. Su relevancia radica en que es una alternativa ligera (repo de 0,4 GB, sin copia de pesos originales: el primer `load` descarga el `pytorch_model.bin` de wisdomik/QuiltNet-B-32) y reproducible, con comprobaciones de fidelidad frente al modelo original de transformers (diferencias por debajo de 1,5e-06 en probabilidades).

Se publica bajo licencia MIT en los pesos, con código Apache-2.0 y datos de entrenamiento de licencia desconocida. La model card advierte que el modelo original es solo para investigación y que no debe usarse para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (parche de 32, resolución de entrada 224x224, encoder de imagen ViT-B/32) |
| Parametros totales | no disponible (el recuento no está verificado en la ficha de Hugging Face; no se infiere del tamaño del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin ventana de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (clasificación por embeddings de texto en inglés generados a partir de plantillas en inglés) |
| Licencia | MIT (pesos); código Apache-2.0; datos de entrenamiento: desconocida |
| Formato de pesos | safetensors (`model.safetensors` reconstruido con el mismo SHA-256; `head.safetensors` con tensores auxiliares) |
| Tarea | clasificación de imágenes multiclase (zero-shot) |
| Entrada | imagen RGB redimensionada por interpolación bicúbica y recortada al centro a 224x224, normalizada con media y desviación estándar de CLIP |
| Salidas | `cls:logits` (B, C), `cls:probs` (B, C, opcional), `cls:label` (B, int64, opcional) |
| Dataset de entrenamiento | Quilt-1M (split train) |
| Repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador/rebuild de QuiltNet-B-32, que a su vez es un CLIP ViT-B/32 (encoder de imagen ViT-B/32 con parches de 32 píxeles y resolución de 224) entrenado sobre Quilt-1M, el conjunto de aproximadamente un millón de pares imagen-texto histopatológicos de Ikezogwo et al. (NeurIPS 2023 Datasets and Benchmarks, arXiv:2306.11207). Para la inferencia, los pesos contienen el encoder de imagen, los embeddings de texto de las clases y la escala de logit; el encoder de texto no es necesario para puntuar.

La clasificación es zero-shot mediante plantillas: se usan las cuatro plantillas del artículo (Tabla 10), "a histopathology slide showing {c}", "histopathology image of {c}", "pathology tissue showing {c}" y "presence of {c} tissue on image", rellenadas con los nombres de clase adipose, background, debris, lymphocytes, mucus, smooth muscle, normal colon mucosa, cancer-associated stroma y colorectal adenocarcinoma epithelium. Los embeddings de las plantillas de cada clase se promedian, como en el clasificador zero-shot de CLIP_benchmark utilizado por los autores. La clase `background` la añade TysirAI, ya que los autores la omiten en eval/en_classnames.json de NCT-CRC-HE.

La fidelidad se comprueba contra el modelo original (transformers CLIPModel, wisdomik/QuiltNet-B-32 en el commit 8ce77289, con su encoder de texto): las probabilidades coinciden dentro de 1,5e-06 en el conjunto de fidelidad, con tolerancias `atol` de 0,001 para `cls:logits` y 0,0001 para `cls:probs`. La versión v2 elimina la copia de pesos originales: el primer `load` descarga el archivo de Hugging Face y genera el mismo `model.safetensors` (mismo SHA-256); requiere una versión de TysirAI posterior a v0.1.6 (las anteriores cargan v1).

## Capacidades

- Clasificación zero-shot de parches histopatológicos en nueve clases de NCT-CRC-HE.
- Salida con logits, probabilidades (opcional) y etiqueta predicha (opcional).
- No requiere ajuste fino: las clases se definen por texto en formato de plantilla.
- Funciona por lotes (`Tensor(B, C)`), lo que permite procesar mosaicos de parches.
- Inferencia con el encoder de imagen únicamente (el encoder de texto no se usa al puntuar).
- No incluye captioning, retrieval imagen-texto, segmentación, detección ni tool calling.
- Capacidades multilingües no documentadas; las plantillas de clase están en inglés.

## Casos de uso

- Evaluación reproducible del protocolo histo/crc@v1: el modelo permite obtener métricas zero-shot en NCT-CRC-HE sin entrenar sobre esos datos, replicando el baseline de QuiltNet-B-32.
- Triaje de parches en pipelines de investigación: el encoder de imagen clasifica cada parche de una biopsia de colon en una de las nueve clases para priorizar regiones con epitelio de adenocarcinoma colorrectal o estroma asociado a cáncer en revisión por patólogos.
- Selección de parches relevantes para anotación: filtrar parches de fondo, restos o moco antes de alimentar modelos de segmentación o detección entrenados aparte.
- Benchmarking de modelos de histopatología: servir como referencia zero-shot de CLIP ViT-B/32 sobre Quilt-1M frente a nuevos modelos de visión médica.
- Docencia y validación de metodologías CLIP: estudiar cómo varían las predicciones al cambiar plantillas de texto o al añadir la clase `background`, gracias a que los embeddings de clase son explícitos.
- Generación de etiquetas preliminares en conjuntos de parches sin anotar: aplicar el modelo en modo lote para obtener probabilidades por clase y usarlas como entrada de modelos de clasificación de diapositivas completas (WSL) en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica proporcionada es la fidelidad frente al modelo original: coincidencia de probabilidades dentro de 1,5e-06 (atol 0,001 en logits y 0,0001 en probabilidades) en el conjunto de fidelidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, pero no se publica el tamaño del `pytorch_model.bin` original ni se infiere a partir del recuento de parámetros.
- GPU recomendadas: no disponibles en la información proporcionada. Un CLIP ViT-B/32 con entrada de 224x224 suele ser un modelo pequeño, pero este dato no está documentado en la ficha.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: la librería `tysirai` (carga vía `hf://tysirai/QuiltNet-B-32-ZeroShot-NCT-CRC@v2`); no se documentan exportaciones a GGUF, vLLM, TGI ni compatibilidad con Ollama o llama.cpp.
- Latencia y throughput: no disponibles.
- Dependencia de red: el primer `load` descarga el `pytorch_model.bin` original desde Hugging Face y construye `model.safetensors`; hace falta TysirAI posterior a v0.1.6.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/QuiltNet-B-32-ZeroShot-NCT-CRC v2 | no disponible | imagen 224x224 (ViT-B/32) | fidelidad 1,5e-06 frente al original; sin benchmarks publicados | MIT (pesos), Apache-2.0 (código) | repo de 0,4 GB; carga vía tysirai |
| wisdomik/QuiltNet-B-32 | no disponible | imagen 224x224 (ViT-B/32) | referencia original; sin cifras en esta ficha | no disponible en la información proporcionada | Hugging Face (pytorch_model.bin) |
| Otros clasificadores zero-shot sobre NCT-CRC-HE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto: la model card de los autores indica que el modelo es solo para investigación y que cualquier uso desplegado queda fuera de alcance. No es un dispositivo médico ni sirve para diagnóstico.
- Riesgo de alucinación/misclasificación: al ser zero-shot con plantillas de texto, las predicciones dependen de la redacción de las plantillas y de los nombres de clase; la clase `background` la añade TysirAI y no coincide con el conjunto original de nombres de los autores.
- Dominio estrecho: está pensado para parches histopatológicos de colon/recto dentro del protocolo NCT-CRC-HE; no se documenta generalización a otras tinciones, órganos o resoluciones.
- Idiomas: no disponibles; las plantillas de texto están en inglés.
- Licencia de los datos de entrenamiento: desconocida, aunque los pesos se publican bajo MIT y el código bajo Apache-2.0.
- Dependencia de un archivo externo: v2 descarga los pesos originales de Hugging Face en el primer `load`, por lo que requiere acceso a red y la versión correcta de la librería tysirai (posterior a v0.1.6).
- Sin cuantizaciones documentadas ni guía de despliegue en servidores de inferencia estándar.
- El repositorio no almacena copia de los pesos originales; la reproducibilidad depende de que el archivo de wisdomik/QuiltNet-B-32 en el commit 8ce77289 siga disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/QuiltNet-B-32-ZeroShot-NCT-CRC
- Paper (Quilt-1M): https://arxiv.org/abs/2306.11207
- Código original: https://github.com/wisdomikezogwo/quilt1m
- Pesos originales: https://huggingface.co/wisdomik/QuiltNet-B-32/resolve/8ce77289ce35a90b2f1db1137dfa4bc2df175e33/pytorch_model.bin
- Ejemplo de entrada (histo/colon.png): https://github.com/tysirai/examples/blob/samples-v1/samples/histo/colon.png
- README de los ejemplos: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
