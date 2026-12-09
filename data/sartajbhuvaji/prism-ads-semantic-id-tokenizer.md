# sartajbhuvaji/prism-ads-semantic-id-tokenizer

## Resumen

`prism-ads-semantic-id-tokenizer` es un tokenizador de identificadores semanticos (semantic IDs, SID) disenado para recuperacion generativa de anuncios y productos, desarrollado por sartajbhuvaji dentro del proyecto Prism. No es un modelo generativo de lenguaje, sino un componente de tokenizacion que transforma el texto de un item (titulo, marca, categoria y descripcion) en una tupla corta de cuatro codigos enteros, de modo que un modelo de secuencia puede generar items codigo a codigo en lugar de recurrir a la busqueda aproximada sobre un indice vectorial.

La version 0.2 se ajusto una sola vez sobre el texto de 27.436.639 productos de Amazon y esta pensada para aplicarse a cualquier catalogo sin reentrenamiento. El pipeline combina el encoder `BAAI/bge-base-en-v1.5` (usado tal cual, sin fine-tuning), una proyeccion PCA a 64 componentes y un residual k-means de cuatro niveles con 256 centroides cada uno, siguiendo el enfoque TIGER con la variante de residual k-means de GRID en lugar de RQ-VAE.

Su relevancia actual reside en que permite construir sistemas de recomendacion generativos que asignan IDs a items nuevos unicamente a partir de su texto, sin historial de interacciones, lo que simplifica el arranque en frio y la incorporacion de catalogo nuevo. El modelo acompanante que consume estos codigos es `sartajbhuvaji/prism-ads-semantic-id-generative-retrieval-100m`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador de IDs semanticos: encoder transformer (bge-base-en-v1.5) + PCA + residual k-means de 4 niveles |
| Parametros totales | No disponible como modelo unico; el encoder base tiene 109M de parametros y el generador asociado ~4,9M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada al encoder |
| Tipos de cuantizacion | No disponible (los arrays se guardan en `tokenizer.safetensors`, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | No disponible (el encoder base es de dominio ingles) |
| Licencia | No disponible |
| Formato de pesos | `tokenizer.safetensors` (arrays NumPy) + `config.json` |

## Arquitectura y entrenamiento

El tokenizador no entrena un transformer propio: reutiliza `BAAI/bge-base-en-v1.5` en la revision `a5beb1e3e68b9ab74eb54cfd186867f64f240e1a` como extractor de embeddings, tomando el vector `[CLS]` L2-normalizado y truncando a 512 tokens. Sobre esos embeddings se centra la distribucion y se proyecta a 64 componentes principales, que retienen el 53,0% de la varianza. A continuacion se aplica un residual k-means de cuatro niveles con 256 codewords por nivel: el primer nivel agrupa los embeddings proyectados y cada nivel posterior agrupa el residuo que dejan los anteriores. El resultado son cuatro codigos enteros por item.

El ajuste se realizo una unica vez sobre texto de 27.436.639 productos de Amazon (dataset `McAuley-Lab/Amazon-Reviews-2023`), usando solo texto de item, nunca interacciones de usuario. El precio se excluye deliberadamente del texto de entrada para que un mismo item a distinto precio reciba los mismos codigos. La innovacion principal es la sustitucion del RQ-VAE de TIGER por residual k-means determinista, siguiendo a GRID, lo que elimina la necesidad de entrenar un modelo de cuantizacion y permite aplicar el tokenizador a catalogos nuevos sin reentrenamiento. La construccion del texto sigue el formato `Title: ...; Brand: ...; Category: ...; Description: ...`, omitiendo campos ausentes.

## Capacidades

- Mapeo de texto de item a un ID semantico de cuatro codigos enteros (256 codewords por nivel).
- Asignacion de IDs a items nuevos usando solo su texto, sin historial de interacciones.
- Agrupacion semantica: items similares comparten los codigos iniciales.
- Generacion de un quinto codigo de unicidad cuando varios items comparten los cuatro codigos base, garantizando IDs unicos por catalogo.
- Integracion directa con modelos de secuencia para recuperacion generativa (generacion de IDs codigo a codigo).
- Independencia del precio: el mismo item a distinto precio conserva sus codigos.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un componente de tokenizacion, no un LLM.

## Casos de uso

- Recuperacion generativa de anuncios: el tokenizador convierte cada anuncio en un ID de cuatro codigos que un modelo de secuencia genera de forma autorregresiva, sustituyendo la busqueda ANN sobre un indice vectorial por decodificacion directa.
- Arranque en frio de catalogo: al asignar IDs solo desde texto, un producto nuevo sin impresiones ni clics obtiene su ID inmediatamente y puede ser recomendado desde el primer dia.
- Unificacion de catalogos multi-fuente: al aplicarse sin reentrenamiento, permite tokenizar catalogos de distintos dominios con un mismo espacio de codigos, facilitando la comparacion y el mezclado de inventario.
- Sistemas de recomendacion de productos en e-commerce: el generador asociado de 100M puede predecir el siguiente item a partir del historial de compras expresado como secuencia de IDs.
- Indexacion y deduplicacion semantica: los codigos compartidos revelan items similares; la tasa de colision y el tamano de grupo permiten detectar duplicados o variantes de un mismo producto.
- Investigacion en recuperacion generativa: sirve como baseline reproducible para comparar residual k-means frente a RQ-VAE en pipelines tipo TIGER/GRID sobre benchmarks de Amazon.
- Filtrado y clustering de surtido: agrupar items por prefijo de codigos para analisis de surtido, segmentacion de catalogo o generacion de listas relacionadas.

## Benchmarks y rendimiento

Resultados de recuperacion con un generador estilo TIGER de ~4,9M de parametros, sobre benchmarks Amazon 2014, conjunto de test, leave-one-out, beam search con 20 beams y una semilla. La columna "por catalogo" usa IDs de un tokenizador ajustado solo a ese catalogo (3 niveles mas codigo de unicidad).

| Catalogo | Pasos | Recall@10 por catalogo | Recall@10 v0.1 | Recall@10 este tokenizador | Cambio | NDCG@10 por catalogo | NDCG@10 este tokenizador |
|---|---|---|---|---|---|---|---|
| Beauty | 50k | 0,0541 | 0,0428 | 0,0513 | -5% | 0,0280 | 0,0274 |
| Sports | 120k | 0,0321 | 0,0216 | 0,0267 | -17% | 0,0158 | 0,0137 |
| Toys | 50k | 0,0482 | 0,0336 | 0,0409 | -15% | 0,0238 | 0,0218 |

Tasas de colision (porcentaje de items cuyos cuatro codigos se comparten con otro item, antes del codigo de unicidad):

| Catalogo | En datos de entrenamiento | Items | Tasa de colision | Grupo mayor | Codigos usados por nivel |
|---|---|---|---|---|---|
| Contenido de entrenamiento | si | 27.436.639 | 0,4909 | 4289 | 256 / 256 / 256 / 256 |

## Requisitos de hardware

- VRAM estimada: el encoder bge-base (109M de parametros) ocupa aproximadamente 0,4 GB en fp32 y unos 0,2 GB en fp16; los arrays del tokenizador (PCA, media, escala y cuatro codebooks de 256x64) son de pocos MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) basta para tokenizar lotes; para catalogos de decenas de millones de items conviene una A100 o H100 para procesar en paralelo.
- Cabe en GPU consumer: si, con amplio margen; tambien puede ejecutarse en CPU, aunque mas lento.
- Opciones de despliegue: inferencia directa con `transformers` + `safetensors` + NumPy, tal como muestra la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte que el ajuste se hizo con embeddings en media precision en GPU y que codificar en fp32 en CPU produce los mismos codigos para casi todos los items, salvo casos limite entre dos codewords.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| prism-ads-semantic-id-tokenizer (este) | Tokenizador SID | Encoder 109M + codebooks | 512 tokens | Residual k-means, 4x256 | No disponible | Hugging Face |
| Tokenizador TIGER (referencia, arXiv:2305.05065) | Tokenizador SID | RQ-VAE entrenado por catalogo | No disponible | RQ-VAE | No disponible | Implementaciones de investigacion |
| Tokenizador GRID (arXiv:2507.22224) | Tokenizador SID | Residual k-means | No disponible | Residual k-means | No disponible | Implementaciones de investigacion |

La diferencia clave frente a TIGER es que este tokenizador se ajusta una vez de forma global y se aplica a catalogos nuevos sin reentrenamiento, a costa de un Recall@10 entre un 5% y un 17% inferior al de IDs ajustados por catalogo.

## Limitaciones y advertencias

- Rendimiento inferior a IDs por catalogo: entre un 5% y un 17% menos Recall@10 en los benchmarks evaluados; no es la opcion optima si se dispone de datos e infraestructura para ajustar un tokenizador especifico.
- Alta tasa de colision: el 49,09% de los items de entrenamiento comparten sus cuatro codigos con otro item antes del codigo de unicidad, con un grupo mayor de 4289 items; el quinto codigo resuelve la unicidad pero no anade senal semantica.
- Sesgo de dominio: ajustado sobre productos de Amazon en ingles; su comportamiento en otros idiomas o dominios (por ejemplo, anuncios no de producto) no esta documentado.
- Dependencia del encoder: hereda los sesgos y limitaciones de `bge-base-en-v1.5`, incluido el truncamiento a 512 tokens, que puede perder informacion de descripciones largas.
- Sensibilidad numerica: items casi equidistantes entre dos codewords pueden recibir codigos distintos segun la precision (fp16 en GPU frente a fp32 en CPU).
- Licencia no especificada: no se indica licencia, por lo que el uso comercial requiere contactar con el autor.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling; cualquier expectativa de ese tipo es un error de uso.
- Fechas de publicacion futuras en los metadatos (creado 2026-11-28), lo que sugiere que el repositorio puede estar en fase temprana o con metadatos inconsistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sartajbhuvaji/prism-ads-semantic-id-tokenizer
- Generador asociado: https://huggingface.co/sartajbhuvaji/prism-ads-semantic-id-generative-retrieval-100m
- Encoder base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Dataset: https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023
- Paper TIGER: https://arxiv.org/abs/2305.05065
- Paper GRID: https://arxiv.org/abs/2507.22224
- Paper adicional referenciado (arXiv:2403.03952): https://arxiv.org/abs/2403.03952
