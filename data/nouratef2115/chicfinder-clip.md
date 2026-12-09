# NourAtef2115/chicfinder-clip

## Resumen

ChicFinder CLIP es un codificador de imágenes derivado de FashionCLIP (ViT-B/32, aproximadamente 151 millones de parámetros) afinado para búsqueda visual de producto, es decir, para recuperar distintas fotografías del mismo artículo de moda a partir de una imagen de consulta. Lo desarrolla NourAtef2115 en el contexto del proyecto ChicFinder, una aplicación de "shop the look" centrada en marcas locales de Egipto. El modelo transforma una foto de una prenda en un embedding de 512 dimensiones donde las imágenes del mismo producto quedan próximas en el espacio vectorial.

El problema que aborda es concreto: los embeddings genéricos de moda tienden a fusionar artículos de catálogo casi idénticos (el mismo corte en otro color, estampados parecidos de marcas distintas). El ajuste fino, entrenado con una pérdida Triplet InfoNCE sobre pares de imágenes del mismo producto, mejora la precisión Top-1 en recuperación del 55,44 % al 74,11 % sobre un conjunto de validación de 1.066 productos retenidos. Es relevante ahora porque demuestra que un ajuste fino ligero del tower visual, ejecutado en una única GPU de portátil de 6 GB, basta para obtener ganancias sustanciales en un dominio vertical.

Arquitectura CLIP ViT-B/32 con proyección de 512 dimensiones, entrada RGB de 224×224, licencia MIT y pesos en safetensors float32 de unos 605 MB. Solo se ha reentrenado el tower visual; el tower de texto y las cabezas de proyección son idénticos a FashionCLIP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (`CLIPModel`), proyección de 512 dimensiones |
| Parametros totales | 151.277.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224×224) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, ~605 MB) |

## Arquitectura y entrenamiento

El modelo es un CLIP estándar con vision tower ViT-B/32 y text tower Transformer; la salida de imagen se obtiene como `visual_projection(vision_model(x).pooler_output)`. El ajuste fino afecta únicamente al `vision_model`: el text tower y las cabezas de proyección permanecen congelados respecto a FashionCLIP. La entrada es una imagen RGB de 224×224 procesada con el preprocesador CLIP estándar incluido en el repositorio, y la salida es un vector de 512 dimensiones que debe normalizarse L2 antes de calcular similitud coseno.

El entrenamiento usa tripletas: ancla y positivo son dos fotos distintas del mismo producto, y el negativo es una foto de otro producto elegido al azar. La pérdida es InfoNCE con temperatura 0,07, que puntúa el positivo frente a todos los negativos del lote. Los datos proceden de las tiendas públicas de 15 marcas egipcias de moda (OR, Solang, Carrot Kids, Concrete, Mobaco, Ravin, In Your Shoe, Boheme, Tomato Store, Town Team, Psych, Asili y otras), con 6.014 productos de entrenamiento (unas 21.000 imágenes) y 1.066 productos de validación (unas 3.800 imágenes), divididos a nivel de producto y estratificados por marca y género. Se eliminaron unas 1.100 imágenes truncadas o corruptas. Hiperparámetros: AdamW con lr 1e-5 y weight decay 0,01, batch de 8 tripletas, 15 épocas con precisión mixta, seleccionando el checkpoint de menor pérdida de validación (época 6, pérdida 0,051). Todo el entrenamiento se ejecutó en una NVIDIA RTX 4050 Laptop GPU de 6 GB en aproximadamente 7,5 horas.

## Capacidades

- Extracción de embeddings de imagen de 512 dimensiones para búsqueda por similitud y recuperación de producto.
- Recuperación de imágenes del mismo producto (same-product retrieval) con precisión Top-1 del 74,11 % y Top-5 del 91,74 % en el split de validación del autor.
- Clasificación zero-shot imagen-texto mediante el tower de texto heredado de FashionCLIP, aunque el alineamiento texto-imagen puede ser algo más débil que en el modelo base al no haberse ajustado ese lado.
- Extracción de características de imagen (`image-feature-extraction`) como pipeline declarado.
- Integración con índices vectoriales tipo FAISS (`IndexFlatIP` sobre vectores normalizados) para búsqueda a escala de catálogo.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión general, audio o modo thinking: no disponible (no es un modelo generativo de lenguaje).

## Casos de uso

- Búsqueda visual "shop the look": el usuario sube una foto de un outfit y el sistema recupera los artículos más parecidos del catálogo; el modelo es adecuado porque su espacio de embeddings agrupa distintas fotos del mismo producto, que es exactamente la operación de recuperación evaluada.
- Deduplicación de catálogo: indexar todas las imágenes de producto en FAISS y detectar pares con similitud coseno muy alta para fusionar fichas duplicadas entre marcas o temporadas, aprovechando que el ajuste separa artículos casi idénticos.
- Recomendación por similitud visual: dado un artículo que el usuario está viendo, recuperar los k vecinos más cercanos del catálogo para mostrar alternativas de estilo, color o corte.
- Búsqueda inversa en marketplaces multimarca: permitir consultar por imagen en un agregador de 15 marcas egipcias sin depender de metadatos textuales, ya que el modelo opera directamente sobre píxeles.
- Moderación y control de calidad de fichas: verificar que las imágenes subidas por vendedores corresponden al producto declarado comparando el embedding de la nueva foto con el de referencia del catálogo.
- Etiquetado zero-shot asistido: usar el tower de texto heredado para asignar categorías aproximadas ("vestido floral rojo", "vaqueros negros") y precargar metadatos, con revisión humana dado el posible debilitamiento del alineamiento texto-imagen.
- Organización de colecciones por similitud: agrupar automáticamente imágenes de un catálogo en clústeres visuales para informes de tendencias o curación de escaparates.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de validación ChicFinder de 1.066 productos retenidos. Cada imagen de consulta debe recuperar otra foto del mismo producto de la galería de validación.

| Métrica | FashionCLIP (base) | ChicFinder CLIP | Mejora |
|---|---:|---:|---:|
| Top-1 accuracy (%) | 55,44 | 74,11 | +18,7 pts |
| Top-5 accuracy (%) | 78,52 | 91,74 | +13,2 pts |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de recuperación de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en float32 (151 M de parámetros más activaciones de un batch pequeño); en float16 o bfloat16 baja a unos 0,6-0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor entrenó en una RTX 4050 Laptop de 6 GB. Para servir a escala, A100, H100, L4 o T4 son adecuadas.
- Cabe en GPU de consumo: sí, en RTX 3050/3060/4050/4060/4090 y en muchas iGPU modernas para inferencia puntual.
- Opciones de despliegue: transformers (referencia del autor), exportación a ONNX Runtime, TorchScript, o servicios de embeddings con FAISS como índice; no se documenta soporte nativo en vLLM, llama.cpp u Ollama, que están orientados a modelos generativos de texto.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChicFinder CLIP | 151,3 M | imagen 224×224, embedding 512 | Top-1 74,11 % / Top-5 91,74 % en validación ChicFinder | MIT | Hugging Face (34 descargas) |
| patrickjohncyh/fashion-clip | ~151 M (ViT-B/32) | imagen 224×224, embedding 512 | Top-1 55,44 % / Top-5 78,52 % en el mismo split (según el autor) | MIT | Hugging Face, ampliamente usado |
| CLIP ViT-B/32 original (OpenAI) | ~151 M | imagen 224×224, embedding 512 | no disponible en este split; referencia general de CLIP | MIT | Hugging Face, muy extendido |

La comparación directa con CLIP original en el split ChicFinder no está publicada. Frente a FashionCLIP, la mejora reportada es de +18,7 puntos en Top-1 y +13,2 en Top-5, a costa de un posible debilitamiento del alineamiento texto-imagen al haberse congelado el text tower.

## Limitaciones y advertencias

- Sesgos de dominio: entrenado exclusivamente con 15 marcas egipcias de moda (hombre, mujer e infantil); el rendimiento puede degradarse en otras geografías, estilos o categorías no representadas.
- Riesgo de sobreajuste al catálogo: la pérdida de validación toca fondo en la época 6 y el autor indica que después el modelo empieza a sobreajustar; el checkpoint publicado es el de esa época, pero la generalización fuera de distribución no está medida.
- Alineamiento texto-imagen potencialmente más débil que FashionCLIP: solo se ajustó el vision tower, por lo que las búsquedas basadas en texto pueden rendir peor que el modelo base; el autor recomienda comparar con `patrickjohncyh/fashion-clip` para ese uso.
- Conjunto de datos no publicado: las imágenes pertenecen a las marcas, por lo que no es posible reproducir el entrenamiento ni auditar la composición exacta.
- Benchmarks no verificados: los resultados del model-index están marcados como `verified: false`; proceden del propio autor y no de una evaluación independiente.
- Idioma: solo inglés declarado; no hay soporte documentado para consultas en árabe u otros idiomas, relevante dado el origen egipcio del proyecto.
- Licencia MIT: permite uso comercial, pero no exime de las obligaciones sobre las imágenes de las marcas utilizadas en el entrenamiento ni de las condiciones de uso de FashionCLIP como modelo base.
- Alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en recuperación (productos distintos con embedding próximo), especialmente en artículos visualmente similares entre marcas.
- Madurez: 34 descargas y 0 likes en el momento de la consulta; proyecto de nicho sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NourAtef2115/chicfinder-clip
- Modelo base FashionCLIP: https://huggingface.co/patrickjohncyh/fashion-clip
- Repositorio del proyecto ChicFinder: https://github.com/yassinalamelden/ChicFinder
