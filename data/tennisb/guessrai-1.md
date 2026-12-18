# tennisb/guessrAI-1

## Resumen

guessrAI-1 es un modelo de geolocalización de imágenes (image → coordenadas) publicado por el usuario tennisb bajo licencia Apache 2.0. Combina tres codificadores visuales congelados (DINOv3-ViT-L/16, SigLIP2-SO400M y StreetCLIP) con un conjunto de proyección geográfica y un módulo de flow matching sobre la esfera S² para generar hipótesis continuas de latitud y longitud. El modelo se entrenó en una única GPU RTX 2080 Ti con 22 GB de VRAM, lo que lo convierte en un caso poco habitual de modelo open-weight con resultados competitivos frente a sistemas cerrados.

La propuesta incluye tanto los pesos como el índice de recuperación FAISS de 14,82 millones de localizaciones, lo que permite reproducir el pipeline completo en local. Según la model card, supera a PIGEOTTO en todos los benchmarks estándar de fotos y queda cerca de Pinpoint en OSV-5M. El repositorio ocupa 6,4 GB y el pipeline declarado en Hugging Face es `image-feature-extraction`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 3 vision encoders congelados + proyeccion geografica + spherical flow matching (S²) + retrieval FAISS + reranker GBDT/SetTransformer |
| Parametros totales | ~1,41B (incluyendo tres encoders congelados); ~371M entrenados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 6,4 GB; el quickstart menciona pesos de ~600 MB en modo standalone) |

## Arquitectura y entrenamiento

El modelo combina tres encoders visuales congelados: DINOv3-ViT-L/16, SigLIP2-SO400M y StreetCLIP. Sobre sus características se aplica un ensemble de proyección geográfica formado por tres encoders de 66M de parámetros cada uno que mapean las features a un espacio de embedding geográfico compartido. A continuación, un módulo de spherical flow (2 × 82M) realiza Riemannian flow matching sobre la esfera S² para generar hipótesis continuas de (lat, lon). Finalmente, un sistema de recuperación multicanal sobre un índice FAISS de 14,82M localizaciones se combina con las hipótesis del flow y se reordena mediante un ensemble GBDT + SetTransformer de 2,2M de parámetros.

El entrenamiento se realizó en una única RTX 2080 Ti con 22 GB de VRAM. La model card menciona datasets de evaluación como OSV-5M, IM2GPS3K y YFCC4K, con filtrado de fugas (eliminación de solapamientos exactos de Flickr IDs en IM2GPS3K/YFCC4K y buffer espacial de 1 km en OSV-5M `04.zip`). No se detalla el número de tokens ni la composición exacta del dataset de entrenamiento, ni si hubo RLHF/DPO (no aplicable en un modelo de visión). En modo standalone (solo spherical flow, sin galería) obtiene 3756 GS en OSV-5M, 3628 en IM2GPS3K y 3175 en YFCC4K.

## Capacidades

- Geolocalización de imágenes: predicción de coordenadas (lat, lon) a partir de una fotografía.
- Extracción de features de imagen (pipeline `image-feature-extraction`).
- Modo full con recuperación sobre un índice FAISS de 14,82M localizaciones.
- Modo standalone sin índice (solo spherical flow), con pesos de ~600 MB.
- Soporte de `--5crop` / `five_crop=True` para aumentar la precisión mediante multi-crop.
- Interfaz CLI (`guessrai predict`) y API Python (`GuessRAI.from_pretrained`).
- No se documentan capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Geolocalización automatizada de fotos en archivos personales o plataformas de contenido: el modelo predice coordenadas directamente desde la imagen, útil para organizar colecciones por ubicación sin metadatos EXIF.
- Verificación de ubicación en estudios de campo o periodismo: permite estimar dónde se tomó una foto cuando los metadatos se han eliminado, usando el modo full con el índice de 14,82M localizaciones para mayor precisión.
- Análisis de imágenes de redes sociales para investigación geográfica: procesar lotes de imágenes y agregar predicciones de coordenadas para estudios de distribución espacial.
- Detección de fraude o inconsistencia en reclamaciones con foto: comprobar si la ubicación declarada coincide con la predicción del modelo.
- Sistemas de recomendación basados en ubicación: usar las predicciones para etiquetar imágenes y alimentar recomendadores de viajes o contenido local.
- Investigación en visión por computador: reutilizar los encoders congelados o el índice FAISS como base para experimentos de geolocalización, dado que los pesos y el índice son públicos.
- Demo interactiva en Colab: el repositorio incluye un notebook para probar el modelo sin instalación local.

## Benchmarks y rendimiento

La model card incluye una imagen de benchmarks (`assets/benchmarks.png`) y cifras en modo standalone, pero no una tabla numérica completa en el texto extraído. Los datos disponibles son:

| Benchmark | Modo standalone (GS) | Modo full |
|---|---|---|
| OSV-5M | 3756 | no disponible en el texto |
| IM2GPS3K | 3628 | no disponible en el texto |
| YFCC4K | 3175 | no disponible en el texto |

La model card afirma que supera a PIGEOTTO en todos los benchmarks estándar de fotos y que queda cerca de Pinpoint en OSV-5M, pero no se proporcionan las cifras concretas de esos modelos en la información disponible.

## Requisitos de hardware

- Modo standalone: ~600 MB de pesos, ejecutable en GPU de 8–12 GB de VRAM según la model card.
- Modo full: requiere descargar pesos e índice FAISS de 14,82M localizaciones; el repositorio completo ocupa 6,4 GB, por lo que se necesita espacio en disco y VRAM adicional para el índice.
- GPU recomendadas: no se especifican modelos concretos; el entrenamiento se hizo en una RTX 2080 Ti de 22 GB.
- Cabe en GPU consumer: sí, al menos en modo standalone (8–12 GB).
- Opciones de despliegue: instalación vía `pip install git+https://github.com/TennisBowling/guessrAI-1.git`; CLI y API Python propias. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| guessrAI-1 | ~371M entrenados (~1,41B total) | no aplica | Supera a PIGEOTTO según la model card; cerca de Pinpoint en OSV-5M | Apache 2.0 | Pesos e índice públicos en Hugging Face |
| PIGEOTTO | no disponible | no aplica | Inferior a guessrAI-1 según la model card | no disponible | Cerrado según la model card |
| Pinpoint | no disponible | no aplica | Ligeramente superior en OSV-5M según la model card | no disponible | no disponible |

No se dispone de más datos numéricos de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación geográfica: el modelo puede predecir coordenadas plausibles pero incorrectas, especialmente en imágenes sin señales visuales distintivas.
- Precisión dependiente del modo: el modo standalone (sin índice) es menos preciso que el modo full; la model card reporta diferencias notables en GS entre ambos.
- Sesgos de los datos de entrenamiento: al entrenarse con datasets como OSV-5M, IM2GPS3K y YFCC4K, puede estar sesgado hacia regiones sobrerrepresentadas en Flickr y Street View.
- No se documentan idiomas soportados ni capacidades multilingües (no aplica directamente, pero afecta a metadatos o texto en imágenes).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los encoders congelados (DINOv3, SigLIP2, StreetCLIP) que pueden tener términos propios.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un modelo muy reciente y poco validado por la comunidad.
- No se han publicado resultados de benchmarks en formato tabular completo en la información disponible; las cifras provienen de la model card y de una imagen no legible en el texto extraído.

## Enlaces

- Hugging Face: https://huggingface.co/tennisb/guessrAI-1
- Repositorio GitHub: https://github.com/TennisBowling/guessrAI-1
- Notebook Colab: https://colab.research.google.com/github/TennisBowling/guessrAI-1/blob/main/demo.ipynb
- Benchmarks (imagen): assets/benchmarks.png (referenciada en la model card)
- Arquitectura (imagen): assets/architecture.png (referenciada en la model card)
