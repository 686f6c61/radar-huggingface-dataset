# tysirai/MedSigLIP-448

## Resumen

MedSigLIP-448 es un codificador de imágenes médicas derivado de SigLIP, publicado por TysirAI como modelo alojado (hosted) bajo la tarea `medical/brain/embedding`. Se trata de un nodo de inferencia que no redistribuye los pesos: carga el checkpoint original de Google (`google/medsiglip-448`, commit `9cea28a1a1195f665105faa6e8544c112fd960a4`) y verifica su SHA-256 antes de ejecutarlo. El modelo resuelve la extracción de características visuales en el dominio médico, devolviendo un embedding de 1152 dimensiones (pooler_output, sin normalizar) listo para alimentar clasificadores lineales o sistemas de recuperación.

Su relevancia radica en tres puntos: procede de la familia MedGemma de Google (informe técnico en arXiv:2507.05201), está entrenado con pares imagen-texto médicos desidentificados y ofrece un pipeline reproducible con control de fidelidad numérica respecto a la implementación de referencia en `transformers`. El uso declarado es exclusivamente de investigación: el propio autor advierte de que la salida no constituye un diagnóstico.

La entrada esperada es una imagen RGB a la que se aplica resize bicúbico del lado corto a 448 píxeles, recorte central de 448 x 448 y escalado `(x - 127.5) / 127.5`. El tamaño del repositorio es de 0.0 GB porque los pesos viven en el repositorio de Google.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de visión SigLIP (encoder imagen-texto), etiquetado como `hosted` en la librería `tysirai` |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de extracción de características, no generativo); entrada 448 x 448 píxeles |
| Tipos de cuantización | No disponible (checkpoint en safetensors; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | No disponible (tarea de visión; no se documenta cobertura lingüística) |
| Licencia | Code: Apache-2.0 (transformers); Weights: Health AI Developer Foundations terms of use; Training data: no publicada |
| Formato de pesos | safetensors (`model.safetensors`, servido desde `google/medsiglip-448`; verificación SHA-256) |
| Dimensión del embedding | 1152 valores (pooler_output sin normalizar) |
| Pipeline | `image-feature-extraction` |
| Descargas / likes | 33 descargas, 0 likes (a fecha de 2026-12-29) |

## Arquitectura y entrenamiento

El modelo es un codificador SigLIP aplicado al dominio médico: produce un vector de características por imagen (1152 dimensiones, sin normalizar) en lugar de texto. TysirAI no redefine la arquitectura; construye un grafo de inferencia que delega en los pesos originales de `google/medsiglip-448` en un commit fijo, con comprobación de integridad SHA-256. El preprocesado implementado replica el `SiglipImageProcessor` del repositorio de referencia para imágenes cuadradas (resize bicúbico del lado corto a 448, recorte central 448 x 448 y normalización `(x - 127.5) / 127.5`); para imágenes no cuadradas el procesador de referencia redimensiona toda la imagen a un cuadrado sin recorte, por lo que el comportamiento puede diferir.

Los datos de entrenamiento son pares imagen-texto médicos desidentificados, con cortes de volúmenes de TC y RM entre ellos, combinados con pares de imagen y texto naturales; la composición exacta no está publicada. No se documenta uso de RLHF ni de DPO, ni el número de tokens o muestras empleados. La fidelidad declarada respecto a `SiglipModel.get_image_features` de `transformers` en los píxeles del conjunto de fidelidad es de `atol` 0.0001 y `rtol` 0.

## Capacidades

- Extracción de embeddings de imágenes médicas (por ejemplo, cortes de RM de cerebro), con salida `features` de forma `(B, F)` y F = 1152.
- La tarea declarada es `medical/brain/embedding`, orientada a representaciones clasificables mediante sondas lineales (receta `probe/1` incluida en la documentación del autor).
- Procesamiento por lotes: el tensor de entrada tiene eje de batch `(1, 3, H, W)` en el ejemplo oficial.
- No es un modelo generativo: no produce texto, no razona, no ejecuta tool calling ni soporte de agentes.
- No ofrece modo de razonamiento ni capacidades de audio.
- No se documentan capacidades multilingües (la tarea es puramente visual).

## Casos de uso

- Clasificación binaria o multiclase de cortes de RM cerebral mediante sonda lineal: extraer el embedding de cada corte con el modelo y entrenar un clasificador lineal encima (precisamente la receta `probe/1`). Es el flujo pensado por el autor y evita tener que ajustar el encoder completo.
- Recuperación de casos por similitud visual: indexar los embeddings de un archivo de estudios y usar búsqueda vectorial para devolver estudios morfológicamente similares; la dimensionalidad de 1152 permite usar índices ANN estándar.
- Clustering no supervisado de cohortes: agrupar cortes de un conjunto de estudio por similitud de embedding para descubrir subgrupos antes de una revisión por especialistas.
- Filtrado y deduplicación de datasets: detectar imágenes casi duplicadas o mal etiquetadas comparando embeddings de cortes, útil en la curación de corpus intrahospitalarios.
- Prototipado de investigación sobre representaciones médicas: comparar la calidad de las representaciones del encoder frente a modelos de visión generalistas en tareas concretas del servicio de radiología.
- Pipeline de preprocesado como servicio: exponer la extracción de características por API dentro de un flujo interno de investigación, con validación reproductible gracias a la fijación de commit y a la verificación SHA-256 de los pesos.
- Evaluación de modelos: usar el embedding como punto de referencia (baseline) para medir la ganancia de codificadores ajustados específicamente a una tarea nueva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento documentado es la fidelidad numérica frente a la implementación de referencia en `transformers`: `atol` 0.0001 y `rtol` 0 sobre el conjunto de fidelidad, y concordancia de píxeles dentro de 2 niveles de gris en 8 imágenes cuadradas sintéticas (0.3 % de los valores difieren en 1 o 2 niveles).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se publican parámetros totales ni tamaño del checkpoint. Con un SigLIP-base típico el requisito sería de unos pocos GB en fp32 y aproximadamente la mitad en fp16, pero TysirAI no confirma el tamaño.
- GPU recomendadas: no especificadas por el autor. Al ser un encoder de imagen de 448 x 448 con salida de 1152 dimensiones, es razonable esperar que quepa en GPUs de consumo (por ejemplo, RTX 4090 o RTX 3090), aunque no hay confirmación en la documentación.
- Opciones de despliegue: el modelo se ejecuta mediante la librería `tysirai` (`tysirai.load("hf://tysirai/MedSigLIP-448@v1")`). Como los pesos son los de `google/medsiglip-448`, también puede cargarse con el pipeline de `transformers` (`SiglipModel.get_image_features`), que es la referencia de fidelidad. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables de forma nativa a un encoder de visión).
- Requisito de acceso: el repositorio `google/medsiglip-448` está restringido (gated) en Hugging Face; cada usuario debe aceptar los Health AI Developer Foundations terms of use.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones de embedding | Licencia de pesos | Disponibilidad | Relación con MedSigLIP-448 |
|---|---|---|---|---|---|
| google/medsiglip-448 | Encoder imagen-texto médico | 1152 por imagen | Health AI Developer Foundations terms of use | Gated en Hugging Face | Es el modelo de origen; los pesos son los mismos y se sirven desde ese repositorio |
| tysirai/MedSigLIP-448 | Encoder de imagen médica (hosted) | 1152 (pooler_output) | Health AI Developer Foundations terms of use (pesos) / Apache-2.0 (código) | Público en Hugging Face con pesos remotos | Modelo descrito; añade grafo fijado a commit y verificación SHA-256 |
| Otros encoders médicos (por ejemplo, variantes de CLIP biomédicas) | No disponible | No disponible | No disponible | No disponible | No se documentan comparativas en la información disponible |

No se dispone de datos de rendimiento de terceros para construir una comparativa cuantitativa fiable; la tabla anterior solo recoge la línea genealógica documentada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la documentación advierte explícitamente de que la salida no es un diagnóstico y no debe emplearse en decisiones clínicas.
- Licencia restrictiva: los pesos se rigen por los Health AI Developer Foundations terms of use, no por una licencia permisiva. El uso comercial requiere revisar esos términos y, en la práctica, aceptar el acceso restringido en el Hub.
- Dependencia del repositorio externo: el grafo no aloja los pesos; si el repositorio de Google cambia de licencia o se restringe, la ejecución puede fallar. El autor mitiga el riesgo fijando commit y verificando SHA-256, pero el acceso sigue siendo gated.
- Preprocesado no idéntico en imágenes no cuadradas: el modelo aplica resize del lado corto más recorte central; el procesador de referencia redimensiona la imagen completa a un cuadrado sin recorte, y el README original usa `tf.image.resize` bilineal sin antialiasing. Para imágenes no cuadradas los resultados pueden diferir de otras implementaciones.
- Riesgo de alucinación y sesgos: no se documenta ningún análisis de sesgo ni de subgrupos de población. Los pares de entrenamiento son desidentificados, pero la composición del dataset no se publica, y el autor no puede confirmar si las imágenes de su propio conjunto de prueba forman parte del corpus de entrenamiento.
- No es generativo: no admite instrucciones en lenguaje natural, no produce explicaciones ni justificaciones, y requiere un clasificador adicional (sonda lineal) para etiquetar.
- Cobertura limitada documentada: la tarea declarada es `medical/brain/embedding`; el ejemplo suministrado es un meningioma. No hay evidencia aportada sobre otras modalidades o regiones anatómicas.
- Repositorio con 0.0 GB y 33 descargas: los artefactos y el ecosistema alrededor del modelo son incipientes (0 likes, librería propietaria `tysirai`), por lo que la madurez de la librería de ejecución no está contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/MedSigLIP-448
- Repositorio de pesos original: https://huggingface.co/google/medsiglip-448
- Commit de los pesos: https://huggingface.co/google/medsiglip-448/tree/9cea28a1a1195f665105faa6e8544c112fd960a4
- Artículo: Sellergren et al., "MedGemma Technical Report", arXiv:2507.05201, 2025 — https://arxiv.org/abs/2507.05201
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
- Notas de fuente y licencia del ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
