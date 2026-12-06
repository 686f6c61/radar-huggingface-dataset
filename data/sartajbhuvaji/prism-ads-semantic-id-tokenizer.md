# sartajbhuvaji/prism-ads-semantic-id-tokenizer

## Resumen

Prism ads semantic-id tokenizer es un tokenizador de identificadores semanticos (semantic IDs) disenado para recuperacion generativa de anuncios y productos. Lo desarrolla sartajbhuvaji dentro del proyecto Prism y no es un modelo generativo, sino un componente que convierte el texto de un articulo (titulo, marca, categoria y descripcion) en una tupla corta de codigos discretos, de modo que un modelo de secuencia pueda generar articulos codigo a codigo en lugar de buscar en un indice vectorial.

La version 0.2 se ajusto una sola vez sobre el texto de 27.436.639 productos de Amazon y esta pensada para aplicarse a cualquier catalogo sin reentrenamiento. Se apoya en el encoder BAAI/bge-base-en-v1.5 (sin fine-tuning), una proyeccion PCA a 64 componentes y un residual k-means de 4 niveles con 256 centroides por nivel, siguiendo el enfoque TIGER con la variante de GRID.

Su relevancia actual reside en que permite asignar un ID estable a productos nuevos usando solo su texto, sin historial de interacciones, lo que simplifica la incorporacion de articulos al catalogo y habilita la recuperacion generativa en sistemas de recomendacion y publicidad. El repositorio es muy pequeno (0,0 GB) y acumula 72 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador de semantic IDs: encoder BGE-base + PCA (64 componentes) + residual k-means (4 niveles x 256 centroides) |
| Parametros totales | No disponible (el tokenizador en si no es una red neuronal entrenada de extremo a extremo; reutiliza BAAI/bge-base-en-v1.5) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens maximos en el encoder de texto |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el encoder base es en ingles) |
| Licencia | No disponible |
| Formato de pesos | safetensors (tokenizer.safetensors) + config.json |

## Arquitectura y entrenamiento

El pipeline tiene cinco etapas. Primero se concatena el texto del articulo como `Title: ...; Brand: ...; Category: ...; Description: ...`, omitiendo campos ausentes y excluyendo el precio para que un mismo articulo a distinto precio reciba los mismos codigos. Despues se calcula el vector [CLS] L2-normalizado con BAAI/bge-base-en-v1.5 en la revision a5beb1e3e68b9ab74eb54cfd186867f64f240e1a, truncado a 512 tokens, sin fine-tuning del encoder.

Ese embedding se centra y se proyecta sobre 64 componentes principales que explican el 53,0% de la varianza. Sobre la representacion proyectada se aplica residual k-means con 4 niveles de 256 codewords: el primer nivel agrupa los embeddings proyectados y cada nivel posterior agrupa el residuo que dejan los anteriores. Finalmente, al tokenizar un catalogo completo se anade un quinto codigo de unicidad (0, 1, 2, ...) a los articulos que comparten los 4 codigos, garantizando IDs unicos. El ajuste se hizo sobre embeddings calculados en media precision en GPU; la codificacion en precision completa en CPU produce los mismos codigos salvo en articulos casi equidistantes entre dos codewords.

El diseno sigue a TIGER (arXiv:2305.05065) sustituyendo el RQ-VAE por residual k-means, como en GRID (arXiv:2507.22224). El tokenizador se ajusto una unica vez sobre texto de productos de Amazon Reviews 2023 y no utiliza historial de interacciones de usuarios.

## Capacidades

- Conversion de texto de articulo (titulo, marca, categoria, descripcion) a una tupla de 4 codigos semanticos, mas un codigo de unicidad opcional.
- Asignacion de IDs a articulos nuevos usando solo su texto, sin historial de interacciones.
- Preservacion de similitud: articulos parecidos comparten los codigos iniciales.
- Independencia del precio: el mismo articulo a distinto precio recibe los mismos codigos.
- Aplicacion directa a cualquier catalogo sin reentrenamiento.
- Integracion con modelos de secuencia para recuperacion generativa codigo a codigo.
- Ejecucion con librerias estandar (numpy, torch, transformers, safetensors, huggingface_hub).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; es un componente de tokenizacion, no un modelo de lenguaje.

## Casos de uso

- Recuperacion generativa de anuncios: un modelo de secuencia entrenado con los IDs de este tokenizador genera el codigo del articulo relevante en lugar de consultar un indice vectorial, reduciendo la infraestructura de busqueda.
- Incorporacion de productos nuevos al catalogo: al asignar el ID a partir del texto, un articulo recien listado obtiene su codigo sin esperar a acumular interacciones, lo que acelera su entrada en el sistema de recomendacion.
- Recomendacion en frio: al no depender del historial de usuarios, el tokenizador permite construir recomendaciones para articulos sin datos de comportamiento.
- Deduplicacion y agrupacion de catalogo: los articulos que comparten los 4 codigos pueden agruparse para detectar duplicados o variantes del mismo producto.
- Busqueda semantica aproximada: los codigos sirven como clave de particionado para recuperar candidatos similares sin comparar embeddings completos.
- Estandarizacion de IDs entre catalogos: al aplicarse a cualquier catalogo con el mismo ajuste, facilita un espacio de identificadores comun para sistemas que agregan fuentes distintas.
- Analisis de solapamiento de surtido: comparar los codigos de dos catalogos permite medir que categorias y productos se solapan.

## Benchmarks y rendimiento

Los resultados se obtuvieron con un generador estilo TIGER de aproximadamente 4,9M de parametros, entrenado en cada benchmark de Amazon 2014 con los IDs de este tokenizador frente a IDs ajustados en el propio catalogo (3 niveles mas codigo de unicidad, forma de TIGER). Test set, leave-one-out, todos los usuarios, beam search con 20 haces, una semilla. Los datos de entrenamiento del tokenizador incluyen las categorias de estos catalogos y entre el 51% y el 60% de sus articulos (por ASIN).

| Catalogo | Pasos de entrenamiento | Recall@10, IDs por catalogo | Recall@10, v0.1 | Recall@10, este tokenizador | Cambio | NDCG@10, IDs por catalogo | NDCG@10, este tokenizador |
|---|---|---|---|---|---|---|---|
| Beauty | 50k | 0,0541 | 0,0428 | 0,0513 | -5% | 0,0280 | 0,0274 |
| Sports | 120k | 0,0321 | 0,0216 | 0,0267 | -17% | 0,0158 | 0,0137 |
| Toys | 50k | 0,0482 | 0,0336 | 0,0409 | -15% | 0,0238 | 0,0218 |

Tasas de colision (porcentaje de articulos cuyos 4 codigos se comparten con otro articulo, antes del codigo de unicidad):

| Catalogo | En datos de entrenamiento | Articulos | Tasa de colision | Grupo mayor | Codigos usados por nivel |
|---|---|---|---|---|---|
| Contenido de entrenamiento | si | 27.436.639 | 0,4909 | 4289 | 256 / 256 / 256 / 256 |
| Amazon 2014 beauty | su categoria | 12.101 | 0,0867 | 13 | 121 / 250 / 251 / 252 |
| Amazon 2014 sports | su categoria | 18.357 | 0,1117 | 14 | 201 / 254 / 253 / 254 |
| Amazon 2014 toys | su categoria | 11.924 | 0,0609 | 13 | 155 / 254 / 253 / 253 |

En estos catalogos, los IDs de este tokenizador dan entre un 5% y un 17% menos Recall@10 que los IDs ajustados por catalogo, y entre un 20% y un 24% mas Recall@10 que la version v0.1. Una tasa de colision baja no implica por si sola buena recuperacion, como muestra la primera tabla.

## Requisitos de hardware

- VRAM estimada: el tokenizador en si ocupa muy poco (repo de 0,0 GB); el coste principal es el encoder BGE-base, que en fp32 ronda los 0,4 GB de pesos y en fp16 unos 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve para el encoder; para tokenizar catalogos grandes conviene una GPU de gama media o alta (RTX 3060, RTX 4090, A100, H100) por throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: el codigo de ejemplo usa transformers, safetensors, numpy y huggingface_hub; el tokenizador no depende de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponible. El autor senala que la codificacion en precision completa en CPU produce los mismos codigos salvo en articulos casi equidistantes entre dos codewords.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prism-ads-semantic-id-tokenizer (v0.2) | BGE-base + PCA + residual k-means, 4 niveles | Reutiliza BGE-base | 512 tokens | No disponible | Hugging Face |
| Tokenizador TIGER (RQ-VAE) | RQ-VAE sobre embeddings de articulo | Depende del catalogo | No disponible | No disponible | Referencia en arXiv:2305.05065 |
| Tokenizador GRID | Residual k-means sobre embeddings | Depende del catalogo | No disponible | No disponible | Referencia en arXiv:2507.22224 |
| v0.1 del mismo proyecto | Version anterior del tokenizador | Reutiliza BGE-base | 512 tokens | No disponible | Hugging Face |

No se dispone de datos publicos de parametros, contexto ni licencia de las alternativas TIGER y GRID en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior a IDs ajustados por catalogo: entre un 5% y un 17% menos Recall@10 en los benchmarks evaluados.
- Tasa de colision del 49,09% en los datos de entrenamiento antes del codigo de unicidad, con un grupo mayor de 4289 articulos.
- Dependencia del encoder BGE-base, orientado a ingles; el soporte multilingue no esta documentado.
- El encoder no se fine-tunea, por lo que la calidad depende de la representacion generica de BGE-base.
- Posible discrepancia de codigos entre inferencia en CPU fp32 y el ajuste original en GPU fp16 en articulos casi equidistantes entre dos codewords.
- Licencia no disponible: conviene verificar las condiciones de uso comercial antes de desplegarlo en produccion.
- El modelo base BAAI/bge-base-en-v1.5 tiene sus propias condiciones de licencia que deben respetarse.
- No es un modelo generativo: no genera texto ni responde a instrucciones; solo produce codigos.
- Los benchmarks se limitan a tres catalogos de Amazon 2014 y a una sola semilla, por lo que la generalizacion a otros dominios no esta validada.

## Enlaces

- Hugging Face: https://huggingface.co/sartajbhuvaji/prism-ads-semantic-id-tokenizer
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Dataset: https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023
- TIGER (paper): https://arxiv.org/abs/2305.05065
- GRID (paper): https://arxiv.org/abs/2507.22224
- Paper adicional referenciado en los tags: https://arxiv.org/abs/2403.03952
