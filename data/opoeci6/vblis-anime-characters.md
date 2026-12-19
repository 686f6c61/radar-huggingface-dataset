# opoeci6/vblis-anime-characters

## Resumen

`opoeci6/vblis-anime-characters` es un paquete de pesos derivado de `SmilingWolf/wd-vit-tagger-v3` (ViT, 448x448 de entrada, embeddings de 768 dimensiones) preparado como componente de reconocimiento de personajes de anime para la aplicación local de busqueda de imagenes VBLIS. No es un modelo generativo: es un extractor de caracteristicas visuales (pipeline `image-feature-extraction`) acompanado de una cabeza clasificadora de 24.524 filas, una por personaje, con sus identificadores de etiqueta de Danbooru.

El autor descompone el tagger original en un backbone ViT (safetensors en media precision para PyTorch/timm y ONNX Runtime) y una cabeza logistica separada en formato NumPy (`.npz`). Las primeras 2.751 filas de la cabeza son las del propio modelo base, sin modificar; las 21.773 restantes se entrenaron especificamente para VBLIS sobre descripciones congeladas del backbone de 975.949 imagenes de Danbooru (clasificacion logistica con entropia cruzada binaria, peso positivo 4, 20 epocas).

Su relevancia es practica: permite reconocer unos 24.500 personajes de anime en local, sin enviar imagenes a la nube, con un paquete de unos 218 MB (repo de 0,4 GB). El modelo base cubre personajes hasta febrero de 2024; las filas anadidas llegan hasta mediados de 2026. Se distribuye bajo licencia Apache-2.0, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) de `SmilingWolf/wd-vit-tagger-v3` sin su ultima capa, mas cabeza logistica lineal por personaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 448 x 448 x 3) |
| Tipos de cuantizacion | no se documentan cuantizaciones formales; el backbone se entrega en media precision (`vit.safetensors`) y en ONNX (`vit.onnx`) |
| Idiomas soportados | no aplica a la entrada visual; los nombres de personaje incluyen ingles, chino simplificado (unos 10.200 personajes) y otros nombres de busqueda |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch/timm), ONNX (ONNX Runtime), NumPy `.npz` (cabeza y negativos) y JSON (nombres) |

## Arquitectura y entrenamiento

El backbone es un ViT de `SmilingWolf/wd-vit-tagger-v3` al que se le ha retirado la capa final. Convierte una imagen de 448 x 448 en un vector de 768 numeros; en ONNX la salida se corta tras el global average pool, con entrada `input` (N x 448 x 448 x 3, BGR, rango 0-255) y salida `description` (N x 768). La cabeza (`head.npz`) contiene 24.524 filas con los ids de etiqueta de Danbooru; la puntuacion de un personaje se calcula como `sigmoid(weight @ description + bias)`. El campo `origin` distingue las filas originales (0) de las entrenadas para VBLIS (1).

Las 21.773 filas anadidas corresponden a personajes ausentes de la lista original que aparecen solos en al menos 10 imagenes de Danbooru. Se entrenaron como clasificadores logisticos sobre las descripciones congeladas del backbone de 975.949 imagenes con clasificacion general o sensible del dataset `nyanko-devs/danbooru2026`, mas las previsualizaciones propias de Danbooru de los posts que faltan en el dataset. Cada fila se entreno con entropia cruzada binaria, peso positivo 4 y 20 epocas, de modo que el backbone y sus filas originales permanecen intactos. El paquete incluye tambien `negatives.npz` con 2.617 descripciones de imagenes de Danbooru usadas como contraejemplos cuando VBLIS aprende un personaje nuevo a partir de imagenes del usuario.

## Capacidades

- Extraccion de caracteristicas visuales: genera embeddings de 768 dimensiones a partir de imagenes de 448 x 448.
- Reconocimiento de personajes de anime: clasificacion multi-etiqueta sobre 24.524 personajes mediante una cabeza logistica independiente.
- Umbral operativo documentado: VBLIS considera encontrado un personaje con puntuacion >= 0.85. Sobre 826 imagenes no vistas en entrenamiento, ese umbral recupero el 82 % de los personajes propios del modelo con una precision del 97 %.
- Aprendizaje de personajes nuevos en local: la aplicacion permite anadir personajes mostrandole unas pocas imagenes, usando `negatives.npz` como contraejemplos.
- Ejecucion local en PyTorch (timm) o en ONNX Runtime.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, agentes ni entrada de audio.
- Multilingue solo en metadatos de nombres (ingles, chino simplificado y alias de busqueda), no en la inferencia.

## Casos de uso

- Busqueda local de imagenes por personaje: VBLIS descarga este paquete al activar "Find pictures by character" y puntua cada imagen de la biblioteca del usuario contra las 24.524 filas; con umbral 0.85 se obtiene una recuperacion del 82 % en personajes propios con 97 % de precision, sin salida de datos a la nube.
- Organizacion y etiquetado automatico de bibliotecas de fanart: aplicar la cabeza a los embeddings extraidos con `vit.onnx` y etiquetar cada archivo con los personajes que superen el umbral, util para colecciones de miles de imagenes.
- Filtrado y moderacion de contenido en plataformas de arte: la clasificacion multi-etiqueta permite detectar personajes concretos en subidas y aplicar politicas por serie o personaje.
- Indexacion offline en entornos sin conexion: al ser un paquete de unos 218 MB con verificacion SHA-256 por archivo, encaja en equipos aislados o con requisitos de privacidad estrictos.
- Ampliacion de taxonomia con personajes nuevos: para personajes posteriores a mediados de 2026 o con menos de 10 imagenes en Danbooru, el flujo de VBLIS permite entrenar una fila nueva a partir de unas pocas imagenes del usuario usando los negativos incluidos.
- Investigacion sobre clasificacion multi-etiqueta de dominio especifico: las 21.773 filas anadidas y sus metricas por tramos de datos (61 % de recuperacion con 15-29 imagenes de entrenamiento, 71 % con 30-49) sirven como referencia para estudiar el efecto del tamano de muestra en clasificadores lineales sobre embeddings congelados.
- Integracion en pipelines de curaduria de datasets: usar los embeddings de 768 dimensiones como caracteristica intermedia para agrupar o deduplicar imagenes de anime por similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas de la tarea de reconocimiento de personajes:

| Metrica | Valor |
|---|---|
| Umbral operativo | 0.85 |
| Recuperacion en personajes propios del modelo (826 imagenes no vistas) | 82 % |
| Precision en personajes propios del modelo (mismo conjunto) | 97 % |
| Recuperacion en personajes anadidos con 15-29 imagenes de entrenamiento | 61 % |
| Recuperacion en personajes anadidos con 30-49 imagenes de entrenamiento | 71 % |
| Falsos positivos de nombres anadidos en imagenes de un solo personaje | 0.4 % |
| Falsos positivos de nombres anadidos en posts aleatorios | 0.55 % |
| Falsos positivos de nombres anadidos en imagenes de personajes propios del modelo | 1.5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 0,4 GB y la descarga que realiza la aplicacion es de unos 218 MB; el backbone se entrega en media precision, por lo que la huella en memoria es pequena y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican. Por el tamano del paquete, cualquier GPU consumer reciente (por ejemplo, gama RTX 30/40) es suficiente; el autor no publica requisitos minimos ni modelos concretos.
- Cabe en GPU consumer: si, segun el tamano del paquete; no se detalla el modelo minimo.
- Opciones de despliegue: PyTorch con timm (`vit.safetensors`), ONNX Runtime (`vit.onnx`) y el flujo integrado de la aplicacion VBLIS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `opoeci6/vblis-anime-characters` | ViT + cabeza logistica de 24.524 personajes | no disponible | 448 x 448, embedding de 768 | 82 % recuperacion / 97 % precision en personajes propios; 61-71 % en anadidos | Apache-2.0 | Hugging Face (0 descargas, 1 like en el momento de la consulta) |
| `SmilingWolf/wd-vit-tagger-v3` | ViT tagger multi-etiqueta de Danbooru | no disponible | 448 x 448 | no disponible en esta ficha | Apache-2.0 (segun el paquete derivado) | Hugging Face |
| Otros modelos de la familia WD (v1, v2, v3) | ViT/ConvNeXt taggers de Danbooru | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base y su familia, ya que no se han proporcionado datos de otras alternativas de reconocimiento de personajes de anime.

## Limitaciones y advertencias

- La lista original de personajes termina en febrero de 2024; las filas anadidas llegan hasta mediados de 2026. Los personajes posteriores y los que aparecen solos en menos de 10 imagenes de Danbooru no estan incluidos.
- Los personajes anadidos se recuperan con menos frecuencia que los propios del modelo, especialmente los que tienen pocas imagenes de entrenamiento. Una imagen no detectada simplemente no recibe nombre; los nombres incorrectos son raros pero existen (0,4 % a 1,5 % segun el conjunto).
- Entrenado solo con dibujos: no se espera un comportamiento sensato en fotografias, incluido cosplay.
- Los nombres en chino simplificado son parciales (unos 10.200 personajes) y proceden en parte de Wikidata y Danbooru y en parte de transcripcion manual; el autor acepta correcciones.
- No es un modelo generativo ni de razonamiento: no admite prompts de texto, tool calling ni conversacion.
- Licencia Apache-2.0, igual que el modelo original; el archivo `NOTICE` documenta las fuentes y los cambios realizados. No se indican restricciones adicionales para uso comercial.
- Advertencia de produccion: el umbral de 0.85 esta calibrado para el flujo de VBLIS; otros usos deberian recalibrarlo sobre su propio dominio.
- El modelo tiene muy poca traccion en Hugging Face (0 descargas y 1 like en el momento de la consulta), por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/opoeci6/vblis-anime-characters
- Modelo base: https://huggingface.co/SmilingWolf/wd-vit-tagger-v3
- Aplicacion VBLIS: https://github.com/opoeci6/VBLIS-vlm-based-local-image-search
- Dataset de entrenamiento: https://huggingface.co/datasets/nyanko-devs/danbooru2026
