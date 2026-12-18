# radagon213/flatlay-brand-encoder

## Resumen

`radagon213/flatlay-brand-encoder` es un codificador de imagenes basado en SigLIP2 orientado a fotografia de prendas en plano (flat-lay) para dos tareas concretas: generar un vector por articulo a partir de foto, nombre de marca y descripcion (pensado como entrada de un modelo de precios) y realizar brand matching entre una foto de prenda y una marca codificada a partir de 1-5 fotos de ejemplo mas su nombre. Lo desarrolla el usuario radagon213 y se distribuye como fine-tune de `Marqo/marqo-fashionSigLIP`, que a su vez parte de `google/siglip2-so400m-patch14-378`.

El modelo resuelve un problema especifico del comercio de moda: identificar la marca de una prenda a partir de una imagen cuando solo se dispone de unos pocos ejemplos por marca, incluyendo marcas nunca vistas en entrenamiento. La innovacion principal es la combinacion de embeddings visuales afinados con embeddings de texto del nombre de marca procedentes de los towers congelados de SigLIP2, lo que aporta la mayor parte de la mejora en las pruebas de precios y de matching.

El repositorio ocupa 1,1 GB, la inferencia requiere aproximadamente 7 GB de memoria en GPU y la latencia declarada es de unos 0,1 s por articulo en una TITAN RTX para el item encoder y unos 140 ms por foto en el matching con nombre de marca. La licencia es `research-only`, por lo que no esta autorizado el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2 (vision-language encoder con towers de imagen y texto) afinado sobre `Marqo/marqo-fashionSigLIP`, base `google/siglip2-so400m-patch14-378` |
| Parametros totales | no disponible (pesos afinados de 0,9 GB; base SigLIP2-SO400M de aproximadamente 4,5 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de embedding de imagen y texto, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el texto se usa para nombres de marca y descripciones de producto) |
| Licencia | other / research-only |
| Formato de pesos | safetensors (libreria `open_clip`) |
| Dimension del embedding | 3968 en `embed_item` (4 bloques L2-normalizados de 512 + 1152 + 1152 + 1152); 1664 en `embed_query` / `embed_brand` |
| Pipeline | image-feature-extraction |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-so400m-patch14-378`, un encoder vision-language con towers separados de imagen y texto, y aplica un fine-tune sobre `Marqo/marqo-fashionSigLIP`, un modelo especializado en moda. El resultado es un encoder de imagen afinado para fotografia flat-lay de prendas (chaqueta, camisa, pantalon, pantalon corto, vestido) que se combina en inferencia con los towers congelados de SigLIP2 para producir representaciones multimodales.

El item encoder (`embed_item`) construye un vector de 3968 dimensiones concatenando cuatro bloques L2-normalizados: el embedding visual afinado (512), el embedding visual del SigLIP2 congelado (1152), el embedding de texto del nombre de marca (1152) y el embedding de texto de la descripcion (1152). Un nombre o descripcion ausente se representa como bloque de ceros. El brand matcher (`embed_brand`, 1664 dimensiones) combina la media de los embeddings afinados de las fotos de ejemplo con una mezcla normalizada de 0,25 veces la media de embeddings visuales congelados y 0,75 veces el embedding de texto del nombre de marca; sin nombre, la marca se codifica solo con las fotos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que las descripciones de producto (titulos) no aportaron mejora en matching una vez incluido el nombre de marca (peso 0 en validacion; +0,1 puntos sin nombres), por lo que no se usan en esa tarea.

## Capacidades

- Extraccion de features de imagen para prendas en flat-lay sobre fondo plano, con recorte automatico de la prenda.
- Generacion de un vector unico por articulo a partir de foto, nombre de marca y descripcion (`embed_item`), con bloques opcionales que se anulan si faltan.
- Brand matching few-shot: codificacion de una marca a partir de 1-5 fotos de ejemplo mas su nombre (`embed_brand`) y consulta con una foto nueva (`embed_query`) mediante producto escalar.
- Generalizacion a marcas nunca vistas en entrenamiento (evaluado con 128 marcas no vistas y clasificacion 128-way).
- Capacidad de operar sin nombre de marca (`name=None`), codificando la marca solo a partir de fotos.
- No es un modelo generativo: no produce texto, codigo, razonamiento ni tool calling.
- No dispone de modo thinking, vision generativa, audio ni capacidades de agente.

## Casos de uso

- Clasificacion de marca en catalogos de moda: codificar cada marca candidata una vez con `embed_brand` a partir de 1-5 fotos y su nombre, almacenar los vectores en un indice de producto interno (FAISS `IndexFlatIP`, pgvector `<#>`) y resolver cada nueva foto con una llamada a `embed_query`. El modelo esta disenado exactamente para este flujo y mantiene 48,4 puntos en 5-shot sin logos sobre 128 marcas no vistas.
- Estimacion de precios de articulos: usar `embed_item` para generar el vector de 3968 dimensiones y entrenar encima una regresion ridge sobre el logaritmo del precio de lista. En la prueba del autor, el vector completo reduce el error tipico (MdSA) del 47,5% al 36,8% en marcas no vistas y del 39,0% al 22,3% en marcas conocidas con productos nuevos.
- Deteccion de marcas no autorizadas o falsificaciones: comparar la foto de una prenda sospechosa contra el indice de marcas codificadas y revisar el top-5 de puntuaciones para marcar casos que requieran inspeccion manual.
- Enriquecimiento de inventario procedente de proveedores: cuando un proveedor entrega fotos sin metadatos de marca, el matcher asigna una marca probable y el item encoder genera el vector para el modelo de precios o de recomendacion.
- Sistemas de recomendacion visual de moda: reutilizar los embeddings de 1664 o 3968 dimensiones como features en un buscador de similitud o en un ranker de recomendaciones por estilo y categoria.
- Agrupacion y deduplicacion de articulos: agrupar fotos de prendas similares mediante similitud coseno sobre los vectores de `embed_item` o `embed_query` para consolidar fichas de producto duplicadas entre comercios.
- Analisis de surtido y posicionamiento de precio por marca: combinar el embedding de nombre de marca con las predicciones del modelo de precios para estudiar como se situa cada marca en el mercado, aprovechando que el texto del nombre aporta la mayor parte de la senal de precio en marcas no vistas.

## Benchmarks y rendimiento

Prueba de precios: ridge sobre log del precio de lista, evaluado en 18,7k articulos de 213 marcas; metrica MdSA (error tipico, menor es mejor).

| Vector de item | Marcas no vistas | Marcas conocidas, productos nuevos |
|---|---:|---:|
| Solo foto (SigLIP2 congelado) | 47,5% | 39,0% |
| + foto afinada | 47,0% | 38,7% |
| + descripcion | 46,1% | 38,2% |
| + nombre de marca | 36,8% | 22,3% |
| Foto + nombre de marca + descripcion (`embed_item`) | 36,8% | 22,4% |

Prueba de brand matching: 128 marcas no vistas, clasificacion 128-way.

| Configuracion | 5-shot, sin logos | 5-shot, con logos | 1-shot | Latencia por foto |
|---|---:|---:|---:|---:|
| Foto + nombre de marca | 48,4 | 58,1 | 33,0 | ~140 ms |
| Solo foto (sin nombre de marca) | 44,0 | 50,5 | 24,5 | ~130 ms |
| Encoder afinado solo (`siglip2-so400m-ft12`) | 43,0 | 49,0 | 24,9 | 26 ms |

Notas del autor: en marcas no vistas, el embedding de texto del nombre de marca reduce el error tipico en 10,7 puntos; en marcas conocidas, una ridge simple sobre estos vectores no supera a una appraiser dedicada que use el historial de precios de cada marca. La mayor parte de la ganancia procede del texto del nombre de marca, no del embedding visual afinado.

## Requisitos de hardware

- Memoria: aproximadamente 7 GB de memoria en GPU para cargar el encoder afinado (0,9 GB) y la base SigLIP2-SO400M (unos 4,5 GB).
- GPU recomendadas: el autor reporta latencias sobre una TITAN RTX; no se especifican otras GPU. Por requisito de memoria, encajan tarjetas con 8 GB o mas de VRAM.
- GPU de consumo: si cabe en tarjetas consumer con al menos 8 GB de VRAM; no se detallan modelos concretos.
- Despliegue: la model card proporciona un script propio `flatlay_matcher.py` que se descarga desde el Hub y se carga con `importlib`, usando `torch`, `torchvision`, `open_clip_torch`, `safetensors`, `huggingface_hub`, `pillow` y `numpy`. Para busqueda a escala, sugiere indices de producto interno como FAISS `IndexFlatIP` o pgvector.
- Latencia: aproximadamente 0,1 s por articulo en `embed_item` y unos 140 ms por foto en matching con nombre de marca (130 ms sin nombre) sobre TITAN RTX. Se recomienda procesar muchas fotos por llamada.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `radagon213/flatlay-brand-encoder` | base SigLIP2-SO400M; pesos afinados de 0,9 GB | no aplica (embedding) | 48,4 en 5-shot sin logos, 128-way, marcas no vistas | research-only | Hugging Face, 0 descargas, 0 likes |
| `Marqo/marqo-fashionSigLIP` | no disponible | no aplica (embedding) | no disponible en la informacion proporcionada | no disponible | Hugging Face (modelo base) |
| `google/siglip2-so400m-patch14-378` | no disponible | no aplica (embedding) | no disponible en la informacion proporcionada | no disponible | Hugging Face (modelo base) |
| Encoder afinado solo (`siglip2-so400m-ft12`) | no disponible | no aplica (embedding) | 43,0 en 5-shot sin logos, 128-way | no disponible | referenciado en la model card |

## Limitaciones y advertencias

- Licencia `research-only`: no esta permitido el uso comercial sin autorizacion expresa del autor.
- Entrada restringida: el modelo espera fotos flat-lay frontales sobre fondo plano, similares a fotos de producto de minorista; no se ha evaluado con fotos en modelo, fondos complejos ni angulos distintos.
- Categorias cubiertas: chaqueta, camisa, pantalon, pantalon corto y vestido; el comportamiento fuera de estas categorias no esta documentado.
- En marcas conocidas, una ridge simple sobre estos vectores no supera a un modelo dedicado con historial de precios de la marca; el item encoder no sustituye a un appraiser especifico.
- La mayor parte de la mejora en precios y matching proviene del embedding de texto del nombre de marca; si el nombre es generico, desconocido o incorrecto, el rendimiento cae al nivel de solo foto (44,0 frente a 48,4 en 5-shot sin logos).
- Riesgo de confusion entre marcas con estetica similar: el matching devuelve un ranking por producto escalar, no una probabilidad calibrada; conviene revisar el top-5 en produccion.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluacion multilingue de los nombres de marca.
- El modelo no es generativo y no admite instrucciones en lenguaje natural; su uso requiere integrarlo en un pipeline propio.
- Repositorio con 0 descargas y 0 likes: no hay validacion externa de la comunidad ni soporte documentado mas alla de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/radagon213/flatlay-brand-encoder
- Modelo base: https://huggingface.co/Marqo/marqo-fashionSigLIP
- Modelo base original: https://huggingface.co/google/siglip2-so400m-patch14-378
- Script de carga referenciado en la model card: `flatlay_matcher.py` dentro del repositorio de Hugging Face del modelo
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
