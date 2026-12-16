# yesheytenzin/ZorigClassify

## Resumen

ZorigClassify es un clasificador de imágenes basado en Vision Transformer (ViT) desarrollado por el usuario yesheytenzin, afinado a partir de google/vit-base-patch16-224-in21k. Su propósito es identificar las trece artes y oficios tradicionales de Bután (Zorig Chusum) a partir de fotografías, además de una clase de rechazo (`other`) para imágenes que no corresponden a ninguno de esos oficios.

El modelo resuelve un problema de clasificación de dominio muy específico: reconocer visualmente técnicas artesanales butanesas como la fabricación de papel (dezo), la albañilería (dozo), la herrería (garzo), la escultura (jinzo), la pintura (lhazo), la fundición de bronce (lugzo), la talla (parzo), el torneado de madera (shagzo), la carpintería (shingzo), el tejido (thagzo), la ornamentación (troeko), el tejido de bambú (tsharzo) y la sastrería y bordado (tshemzo). Con 85,8 millones de parámetros y un contexto de imagen fijo de 224×224 píxeles, es un modelo ligero orientado a inferencia rápida.

Su relevancia radica en que documenta de forma abierta todo el pipeline de construcción (recolección, deduplicación por hash perceptual, revisión manual, partición estratificada y entrenamiento con pérdida balanceada por clase), lo que lo convierte en un ejemplo reproducible de afinado de ViT para dominios culturales poco representados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolución 224) |
| Parámetros totales | 85.809.422 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen, entrada 224×224 píxeles) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Clases | 14 (13 oficios Zorig Chusum + `other`) |
| Modelo base | google/vit-base-patch16-224-in21k |
| Tamaño del repositorio | 0,7 GB |
| Librería | transformers |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ViT-Base con parches de 16×16 píxeles sobre entradas de 224×224, es decir, 196 tokens de parche más el token de clase. Se parte de los pesos preentrenados de google/vit-base-patch16-224-in21k (preentrenamiento en ImageNet-21k) y se afina la cabeza de clasificación para las 14 categorías del dominio Zorig Chusum.

El pipeline de construcción, incluido en el propio repositorio, comprende: recolección de imágenes candidatas desde Wikimedia Commons y búsqueda web abierta por clase; verificación, deduplicación mediante hash perceptual y revisión manual; partición estratificada 70/15/15; y afinado con pérdida balanceada por clase, label smoothing y aumento de datos "craft-safe". El conjunto de test retenido tiene 167 muestras. No se documenta el número total de tokens ni el tamaño exacto del conjunto de entrenamiento, ni si se empleó RLHF/DPO (no aplica en un clasificador de imagen).

## Capacidades

- Clasificación de imágenes en 14 categorías: las 13 artes y oficios tradicionales de Bután más la clase `other`.
- Detección de rechazo: la clase `other` cubre negativos acotados (paisajes, personas, comida, edificios, etc.).
- Inferencia mediante pipeline de transformers (`pipeline("image-classification", ...)`).
- Salida con probabilidades por clase y opción `top_k` para devolver las k mejores predicciones.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Catalogación de patrimonio cultural: clasificar automáticamente fotografías de archivo de artesanos butaneses para etiquetarlas por oficio y facilitar la búsqueda en colecciones museísticas o bases de datos etnográficas.
- Moderación y filtrado en plataformas de artesanía: usar la clase `other` para descartar imágenes que no corresponden a ningún oficio Zorig Chusum antes de publicarlas en un catálogo especializado.
- Aplicaciones educativas: construir un asistente que, dada una foto de un taller o de un producto, indique a qué oficio tradicional corresponde y sirva de apoyo en materiales didácticos sobre el Zorig Chusum.
- Investigación etnográfica asistida: procesar grandes lotes de fotografías de campo para cuantificar la presencia relativa de cada oficio en una región o periodo, con la advertencia de que las predicciones son sugerencias y no verdad de referencia.
- Control de calidad en talleres y cooperativas: verificación preliminar de que las imágenes subidas a un inventario corresponden a la categoría declarada, reduciendo el trabajo manual de revisión.
- Punto de partida para afinado adicional: al incluir el pipeline completo (recolección, dedupe, revisión, split, entrenamiento y evaluación), sirve como plantilla reproducible para adaptar ViT a otras taxonomías culturales o regionales.
- Demo interactiva ligera: por su tamaño (85,8 M de parámetros) puede desplegarse en un endpoint de inferencia sencillo o en una Space para demostraciones públicas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test retenido (167 muestras):

| Métrica | Valor |
|---|---|
| Accuracy | 0,8982 |
| F1 macro | 0,8906 |
| F1 weighted | 0,8975 |
| Muestras de test | 167 |

Desglose por clase (precisión / recall / F1 / soporte):

| Clase | Precisión | Recall | F1 | Soporte |
|---|---|---|---|---|
| dezo_paper_making | 0,762 | 1,000 | 0,865 | 16 |
| dozo_masonry | 0,833 | 1,000 | 0,909 | 10 |
| garzo_blacksmith | 0,667 | 0,800 | 0,727 | 5 |
| jinzo_sculpting | 0,917 | 1,000 | 0,957 | 11 |
| lhazo_painting | 0,818 | 0,818 | 0,818 | 11 |
| lugzo_bronze_casting | 1,000 | 0,727 | 0,842 | 11 |
| other | 0,895 | 0,850 | 0,872 | 20 |
| parzo_carving | 1,000 | 1,000 | 1,000 | 11 |
| shagzo_woodturning | 1,000 | 0,929 | 0,963 | 14 |
| shingzo_carpentry | 1,000 | 0,833 | 0,909 | 6 |
| thagzo_weaving | 0,938 | 1,000 | 0,968 | 15 |
| troeko_ornament | 0,846 | 0,786 | 0,815 | 14 |
| tsharzo_bamboo_weaving | 1,000 | 1,000 | 1,000 | 13 |
| tshemzo_tailoring_embroidery | 1,000 | 0,700 | 0,824 | 10 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, los 85,8 M de parámetros ocupan aproximadamente 343 MB de pesos; en FP16/BF16, unos 172 MB. Con activaciones y overhead de inferencia, cabe holgadamente en GPUs con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; para lotes grandes se recomiendan A100, H100 o L4/A10. En consumer, funciona en RTX 3060, RTX 4090 o incluso GPUs de gama baja.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con `pipeline`; exportación a ONNX o TorchScript para servir con Triton u otros runtimes; no se documenta soporte específico en vLLM, llama.cpp, Ollama o TGI (no aplica a un clasificador ViT).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros clasificadores en la información proporcionada. Como referencia estructural, el modelo base google/vit-base-patch16-224-in21k tiene la misma arquitectura y tamaño (85,8 M de parámetros) pero está preentrenado en ImageNet-21k con 21.843 clases genéricas, mientras que ZorigClassify lo afina a 14 clases de dominio cultural butanés.

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZorigClassify | 85,8 M | 224×224 px | accuracy 0,8982 (test propio, 167 muestras) | no disponible | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8 M | 224×224 px | no comparable (preentrenamiento genérico) | no disponible | Hugging Face |
| Otros clasificadores de dominio cultural | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con un conjunto pequeño recolectado de la web; reconoce el oficio tal como aparece en fotografías (a menudo el artesano trabajando), no necesariamente productos acabados aislados.
- La clase `other` cubre un conjunto acotado de negativos (paisajes, personas, comida, edificios); imágenes fuera de distribución poco habituales pueden clasificarse erróneamente.
- No verificado con datos de despliegue reales; las predicciones deben tratarse como sugerencias, no como verdad de referencia.
- Clases con soporte muy bajo en test (por ejemplo, garzo_blacksmith con 5 muestras) tienen métricas menos fiables; el recall de tshemzo_tailoring_embroidery (0,700) y lugzo_bronze_casting (0,727) es notablemente inferior al del resto.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene contactar con el autor antes de un despliegue productivo.
- Riesgo de sesgo por la recolección web de imágenes y por la representación desigual de cada oficio en el conjunto de entrenamiento.
- Sin componente textual: no soporta consultas en lenguaje natural ni etiquetas multilingües más allá de los nombres de clase en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yesheytenzin/ZorigClassify
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
