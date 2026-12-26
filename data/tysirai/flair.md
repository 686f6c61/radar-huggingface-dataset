# tysirai/FLAIR

## Resumen

FLAIR v2 (`tysirai/FLAIR`) es un modelo de extraccion de caracteristicas (embedding) para imagenes de fondo de ojo (retina), publicado por TysirAI como reconstruccion reproducible del encoder visual del modelo FLAIR original (Silva-Rodriguez et al., *Medical Image Analysis* 99, 103357, 2025). No es un modelo generativo de texto: su unica tarea es convertir una imagen de retina en un vector de 512 dimensiones L2-normalizado, listo para tareas de recuperacion, clasificacion o agrupamiento.

Tecnicamente se trata del encoder visual aislado: una ResNet-50 sin su cabecera de clasificacion, con normalizacion L2 de la salida, una proyeccion lineal a 512 dimensiones sin sesgo y una segunda normalizacion L2. El encoder de texto del FLAIR original (Bio_ClinicalBERT) se omite, de modo que el modelo no acepta prompts en lenguaje natural ni produce descripciones textuales.

Su relevancia es doble: por un lado, ofrece los pesos del encoder FLAIR bajo licencia Apache-2.0 con verificacion de fidelidad (diferencias de 0.0e+00 frente al modelo original en un conjunto sintetico de 8 imagenes de 256 x 320); por otro, el repo pesa solo 0.1 GB porque la version v2 elimina la copia de pesos y descarga el fichero original de Hugging Face al cargarse. La adopcion actual es muy baja (26 descargas, 0 likes) y el modelo es de investigacion, no apto para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (encoder visual) sin cabecera de clasificacion + proyeccion lineal a 512 dimensiones sin sesgo; normalizacion L2 tras el encoder y tras la proyeccion |
| Parametros totales | no disponible (no se proporciona el recuento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen; lado mayor redimensionado a 512 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; no hay componentes de texto) |
| Licencia | Apache-2.0 (codigo, pesos); datos de entrenamiento de licencias varias (datasets publicos del paper FLAIR) |
| Formato de pesos | safetensors (`model.safetensors`, SHA-256 identico al original de v1) |

Interfaz: entrada `images` de tipo `image`; salida `features` de tipo `Tensor(B, F)`.

Preprocesado requerido (equivalente a `FLAIRModel.preprocess_image`): intensidades en el rango [0, 1], redimensionado bilineal con antialiasing del lado mayor a 512 px y relleno de ceros a la derecha y abajo.

## Arquitectura y entrenamiento

La arquitectura es una CNN clasica: ResNet-50 trunca, cuyo clasificador se elimina y se sustituye por una normalizacion L2, una capa lineal a 512 dimensiones sin termino de sesgo y otra normalizacion L2. No hay componentes de atencion ni transformer en el encoder visual, de modo que la profundidad efectiva es la estandar de ResNet-50 (50 capas con bloques bottleneck) y el coste por imagen es el de una ResNet-50 estandar.

El entrenamiento no se realizo en esta reconstruccion: se heredan los pesos del FLAIR original, entrenado con los datasets publicos de fondo de ojo del paper (imagenes de fondo de ojo etiquetadas y datos publicos de retina) siguiendo la formulacion de "supervision en texto" que codifica conocimiento experto en descripciones textuales, alineando imagenes con texto. En esta publicacion se omite el encoder de texto (Bio_ClinicalBERT), por lo que solo se conserva la rama visual entrenada. No se dispone de informacion sobre numero total de tokens, composicion exacta del dataset, uso de RLHF/DPO ni hiperparametros de entrenamiento.

Innovacion destacable de la reconstruccion: la version v2 no almacena los pesos, sino que los descarga en el primer `load()` desde `jusiro2/FLAIR` (commit `5f6bdd0a...`) y regenera un `model.safetensors` con el mismo SHA-256. Requiere una release de TysirAI posterior a v0.1.6; las versiones anteriores cargan v1. La fidelidad se valida con atol = 0.001 y rtol = 0 frente al `VisionModel` y `FLAIRModel.preprocess_image` originales.

## Capacidades

- Extraccion de embeddings de imagenes de fondo de ojo: salida de 512 dimensiones L2-normalizada por imagen.
- Normalizacion L2 de salida, que permite usar similitud coseno directamente como metrica de recuperacion.
- Procesamiento por lotes (dimension B en la salida).
- No incluye generacion de texto, razonamiento, matematicas ni codigo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multimodal: no acepta texto como entrada (el encoder de texto Bio_ClinicalBERT esta excluido).
- No dispone de modo de pensamiento ni capacidades de audio.
- Salida sin cabecera de clasificacion: no emite etiquetas ni probabilidades, solo el vector de caracteristicas.

## Casos de uso

- Recuperacion de imagenes de retina similares: usando similitud coseno sobre los embeddings de 512 dimensiones se puede construir un sistema de busqueda de casos anatomicos o patologicos en un archivo hospitalario; la normalizacion L2 hace el coseno directamente comparable.
- Agrupamiento no supervisado de cohortes: los embeddings pueden alimentar k-means o UMAP para descubrir subpoblaciones retinales en estudios observacionales sin necesitar etiquetas.
- Clasificacion downstream con pocas muestras: al ser un backbone congelado, se puede entrenar un clasificador lineal ligero (regresion logistica sobre los 512 features) para tareas como retinopatia diabetica o edema macular, con menos coste que entrenar una CNN desde cero.
- Extraccion de caracteristicas para modelos de riesgo: integrar los embeddings como entrada a un modelo tabular o de supervivencia para variables clinicas combinadas (por ejemplo, riesgo de progresion), manteniendo el encoders separado y reproducible.
- Analisis de similitud entre modalidades y vistas: comparar imagenes de fondo de ojo del mismo paciente o de distintos equipos mediante una metrica de distancia consistente y rapida.
- Generacion de representaciones paravalidar pipelines de investigacion: usar el modelo como referencia reproducible (mismo SHA-256 de pesos) para replicar resultados del paper FLAIR en experimentos de validacion cruzada.
- Deteccion de duplicados y control de calidad del dataset: filtrar imagenes casi identicas en un repositorio de fondo de ojo mediante umbrales de similitud coseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la fidelidad numerica frente al modelo original: diferencias de 0.0e+00 en 8 imagenes sinteticas de 256 x 320 con atol = 0.001 y rtol = 0 para el output `features`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parametros no se proporciona y el tamaño del repo de 0.1 GB no ha de inferirse como tamaño de pesos). Como referencia cualitativa, el encoder es una ResNet-50 sin clasificador, por lo que su huella es la de una ResNet-50.
- GPUs recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; una ResNet-50 suele caber en GPU de consumo, pero no se aportan mediciones en esta ficha.
- Opciones de despliegue: carga mediante la libreria `tysirai` (`tysirai.load("hf://tysirai/FLAIR@v2")`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son servidores orientados a modelos de lenguaje, no aplicables a este encoder).
- Latencia y throughput estimados: no disponible.
- Requisito de version: release de TysirAI posterior a v0.1.6 para cargar v2.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento de alternativas en la informacion proporcionada. A nivel conceptual, la comparacion mas cercana es con el propio FLAIR original de `jusiro2/FLAIR`, del que este modelo deriva:

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/FLAIR v2 | no disponible (encoder ResNet-50 + lineal a 512) | no aplica | `features` Tensor(B, F) L2 | Apache-2.0 (codigo y pesos) | Hugging Face, repo 0.1 GB (descarga pesos al uso) |
| jusiro2/FLAIR (original) | no disponible | no aplica | embeddings de imagen y texto | no disponible en esta ficha | Hugging Face, weights safetensors en commit `5f6bdd0a...` |
| Otros encoders de retina (p. ej. RETFound o modelos similares) | no disponible | no aplica | embeddings | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivo en investigacion: la propia model card indica "Research use only; not for diagnosis". No debe emplearse como dispositivo medico ni para decisiones clinicas.
- Sin cabecera de clasificacion: el modelo no predice enfermedades ni etiquetas, solo entrega un vector de 512 dimensiones; cualquier tarea supervisada requiere entrenar encima.
- Sin encoder de texto: no es posible consultar el modelo con prompts ni obtener descripciones textuales de la retina.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al haberse entrenado con datasets publicos de retina, pueden existir sesgos de poblacion, equipo y demografia de esos conjuntos.
- Riesgo de alucinacion: no aplica en el sentido habitual (no genera texto), pero los embeddings pueden no representar de forma fiable casos fuera de la distribucion de entrenamiento (patologias raras, imagenes de baja calidad).
- Limitaciones de idioma: no aplica (sin componente textual); las etiquetas de idioma estan declaradas como no disponibles.
- Restricciones de licencia: codigo y pesos son Apache-2.0, lo que permite uso comercial de los pesos; los datos de entrenamiento tienen licencias varias (los datasets publicos del paper FLAIR) y su uso comercial puede depender de los terminos de cada dataset original.
- Carga en v2: la primera llamada a `load()` descarga el fichero original desde `jusiro2/FLAIR`; en entornos sin acceso a red o con politicas de descarga restringidas puede fallar, y las versiones de TysirAI anteriores a v0.1.6 cargan la version v1.
- Reproducibilidad del preprocesado: si no se reproduce exactamente el esquema de FLAIRModel.preprocess_image (rango [0, 1], lado mayor a 512, relleno de ceros a derecha y abajo), las features pueden desviarse y la fidelidad declarada deja de ser valida.
- Adopcion minima: 26 descargas y 0 likes; no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/FLAIR
- Paper original: Silva-Rodriguez et al., A Foundation Language-Image Model of the Retina (FLAIR): encoding expert knowledge in text supervision, Medical Image Analysis 99, 103357, 2025
- Codigo original: https://github.com/jusiro/FLAIR
- Pesos originales: https://huggingface.co/jusiro2/FLAIR/resolve/5f6bdd0a068353dc41a896ba3abdd7c0f6d35938/model.safetensors
