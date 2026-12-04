# NourAtef2115/chicfinder-clip

## Resumen

ChicFinder CLIP es un codificador de imágenes CLIP ViT-B/32 afinado a partir de FashionCLIP, desarrollado por NourAtef2115 para búsqueda visual de productos de moda ("shop the look"). El modelo transforma una fotografía de una prenda en un embedding de 512 dimensiones, de forma que imágenes distintas del mismo producto quedan próximas en ese espacio vectorial. Resuelve un problema concreto del comercio electrónico: distinguir artículos de catálogo casi idénticos (el mismo corte en otro color, estampados similares de marcas distintas), donde los embeddings genéricos de moda tienden a fusionar resultados.

El modelo se entrenó con fotografías de producto de 15 minoristas de moda egipcios (hombre, mujer y niño) y alimenta la búsqueda por similitud de la aplicación ChicFinder. Solo se ha reentrenado la torre de visión; la torre de texto y las cabezas de proyección son idénticas a las de FashionCLIP. Cuenta con unos 151 millones de parámetros y los pesos se distribuyen en safetensors en float32 (unos 605 MB).

Es relevante ahora porque demuestra que un ajuste fino ligero (una sola GPU de portátil de 6 GB, unas 7,5 horas) sobre un modelo base de código abierto puede mejorar de forma sustancial la recuperación de productos casi idénticos: +18,7 puntos de Top-1 y +13,2 puntos de Top-5 frente a FashionCLIP sin ajustar en su conjunto de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (CLIPModel), proyección de 512 dimensiones |
| Parametros totales | 151.277.312 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224×224) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, ~605 MB) |

## Arquitectura y entrenamiento

La arquitectura es un CLIP estándar con visión ViT-B/32: la imagen de entrada (RGB, 224×224, preprocesado CLIP estándar con el processor incluido) pasa por la torre de visión y el `pooler_output` se proyecta mediante `visual_projection` a un vector de 512 dimensiones. El texto se codifica con la torre de texto original de FashionCLIP, que permanece congelada. En el ajuste fino solo se entrenaron los parámetros de `vision_model`; la torre de texto y las proyecciones no se modificaron.

El entrenamiento usó tripletas con objetivo InfoNCE (temperatura 0,07): el ancla y el positivo son dos fotos distintas del mismo producto y el negativo es una foto de otro producto elegido al azar. Los datos proceden de las tiendas públicas de 15 marcas egipcias (OR, Solang, Carrot Kids, Concrete, Mobaco, Ravin, In Your Shoe, Boheme, Tomato Store, Town Team, Psych, Asili y otras): 6.014 productos con al menos dos imágenes cada uno (~21.000 imágenes) para entrenamiento y 1.066 productos retenidos (~3.800 imágenes) para validación, con partición a nivel de producto estratificada por marca y género. Se eliminaron unas 1.100 imágenes truncadas o corruptas y se equilibraron aproximadamente las categorías hombre, mujer y niño. Hiperparámetros: AdamW con lr 1e-5 y weight decay 0,01, lotes de 8 tripletas, 15 épocas (mejor checkpoint en la época 6, con pérdida de validación de 0,051), precisión mixta con torch AMP y una única RTX 4050 de portátil (6 GB) durante unas 7,5 horas. El conjunto de datos no se publica porque las imágenes pertenecen a sus marcas.

## Capacidades

- Extracción de embeddings de imagen: genera un vector de 512 dimensiones por imagen, listo para similitud coseno tras normalización L2.
- Recuperación de imágenes del mismo producto: capacidad principal, entrenada explícitamente para que distintas fotos del mismo artículo queden próximas.
- Búsqueda visual con índice vectorial: compatible con FAISS (IndexFlatIP sobre vectores unitarios) y otros motores de similitud.
- Clasificación zero-shot imagen-texto: la torre de texto se mantiene, por lo que las consultas textuales siguen funcionando, aunque el alineamiento texto-imagen puede ser algo más débil que en el modelo base.
- Extracción de características de imagen como pipeline de transformers (`image-feature-extraction`).
- Integración con el ecosistema transformers y endpoints compatibles.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni generación de texto: es un codificador, no un modelo generativo.

## Casos de uso

- Búsqueda visual "shop the look": el usuario sube una foto de un conjunto y el sistema devuelve los artículos más parecidos del catálogo de marcas locales; el modelo es adecuado porque su espacio de embeddings separa artículos casi idénticos que los modelos genéricos confunden.
- Deduplicación de catálogo: agrupar fichas de producto que corresponden al mismo artículo fotografiado desde ángulos o con fondos distintos, usando similitud coseno sobre los embeddings y un umbral de recuperación alto (Top-1 del 74,11 % en validación).
- Recomendación de productos similares en la ficha de producto: calcular los vecinos más cercanos de un artículo con FAISS y mostrar alternativas de la misma categoría y estilo.
- Búsqueda inversa en aplicaciones móviles de moda: el embedding de 512 dimensiones es compacto y permite índices de catálogo ligeros, con recuperación Top-5 del 91,74 % en el conjunto de validación.
- Moderación y control de calidad de catálogo: detectar imágenes duplicadas o mal etiquetadas comparando la similitud entre la foto y la categoría declarada.
- Búsqueda multimodal de apoyo: combinar consultas de texto con la torre de texto heredada de FashionCLIP para filtrar por descripción ("vestido floral rojo") y refinar después con similitud visual, teniendo en cuenta que el alineamiento texto-imagen puede ser algo más débil que en el modelo base.
- Organización de inventario por similitud visual: agrupar prendas por estilo, color o patrón a partir de los embeddings para construir colecciones o informes de surtido.

## Benchmarks y rendimiento

Recuperación en una partición de validación retenida de 1.066 productos que no aparecen en entrenamiento; cada imagen de consulta debe recuperar otra foto del mismo producto de la galería de validación. Datos declarados por el autor del modelo, no verificados de forma independiente.

| Modelo | Top-1 | Top-5 |
|---|---|---|
| FashionCLIP (base, sin ajustar) | 55,44 % | 78,52 % |
| ChicFinder CLIP (este modelo) | 74,11 % | 91,74 % |
| Diferencia | +18,7 pts | +13,2 pts |

La model card incluye además matrices de confusión por categoría (vecino más cercano, top 20 categorías, normalizadas por fila) para el modelo afinado y para FashionCLIP base.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, los ~151 millones de parámetros ocupan alrededor de 0,6 GB de pesos; con activaciones y el processor, la inferencia cabe holgadamente en GPUs de 4-6 GB. En float16 el peso se reduce a unos 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el propio autor entrenó con una RTX 4050 de portátil de 6 GB. Para servir a escala, A100 o H100 aportan más margen de lote y throughput.
- Cabe en GPU consumer: sí, en tarjetas de 4 GB o más (RTX 3050, RTX 4050, RTX 4090, etc.), e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (CLIPModel y CLIPProcessor), exportación a ONNX, TorchScript o TensorRT para producción; FAISS para el índice de similitud. No se documentan recetas específicas para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo requirió unas 7,5 horas en una RTX 4050 de 6 GB, lo que da una idea del coste de ajuste, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento en recuperación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChicFinder CLIP | 151 M | imagen 224×224, embedding 512-d | Top-1 74,11 %, Top-5 91,74 % (validación propia) | MIT | Hugging Face |
| FashionCLIP (patrickjohncyh/fashion-clip) | ~151 M | imagen 224×224, embedding 512-d | Top-1 55,44 %, Top-5 78,52 % (misma validación) | no disponible en la información proporcionada | Hugging Face |
| CLIP ViT-B/32 original (OpenAI) | ~151 M | imagen 224×224, embedding 512-d | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face |

La comparación directa solo es posible frente a FashionCLIP, el modelo base, sobre el mismo conjunto de validación. Frente a CLIP genérico no hay resultados publicados en la información disponible; cabe esperar que el ajuste específico de moda y de catálogo egipcio favorezca a ChicFinder CLIP en este dominio concreto.

## Limitaciones y advertencias

- Los resultados de recuperación proceden de una validación propia del autor, con 1.066 productos y sin verificación independiente; no deben extrapolarse sin más a otros catálogos.
- El dominio de entrenamiento son 15 marcas egipcias de moda; el rendimiento puede degradarse en otros mercados, estilos o tipos de producto no representados.
- Solo se ha ajustado la torre de visión: el alineamiento texto-imagen puede ser algo más débil que en FashionCLIP, por lo que para búsquedas basadas en texto conviene comparar con el modelo base.
- El idioma declarado es inglés; no hay evidencia de soporte multilingüe en consultas de texto.
- Riesgo de falsos positivos entre artículos visualmente parecidos (mismo corte en distinto color, estampados similares): la propia model card señala que el ajuste busca precisamente separar esos casos, pero la recuperación no es perfecta (Top-1 del 74,11 %).
- El conjunto de datos de entrenamiento no se publica por derechos de imagen de las marcas, lo que limita la reproducibilidad exacta.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base FashionCLIP y de los datos originales de CLIP.
- Modelo de extracción de características: no genera texto, no razona y no soporta tool calling ni agentes; cualquier flujo de este tipo debe construirse alrededor del modelo.
- Al ser un modelo de visión, no aplican limitaciones de longitud de contexto textual; la entrada se limita al preprocesado estándar de 224×224.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NourAtef2115/chicfinder-clip
- Modelo base FashionCLIP: https://huggingface.co/patrickjohncyh/fashion-clip
- Repositorio del proyecto ChicFinder: https://github.com/yassinalamelden/ChicFinder
