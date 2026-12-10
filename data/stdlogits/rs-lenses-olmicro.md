# stdlogits/rs-lenses-olmicro

## Resumen

R-lens y S-lens para Olmicro es un conjunto de lentes lineales de interpretabilidad publicadas por el usuario stdlogits para la familia de modelos Olmicro de AI2 (Allen Institute for AI), que abarca cinco tamanos: 275M, 450M, 810M, 1.4B y 2.7B parametros. No se trata de un modelo generativo, sino de un artefacto de analisis: un conjunto de matrices que permiten traducir un vector interno del modelo (en el flujo residual, en la entrada o salida de una capa) en un ranking de tokens del vocabulario, o bien en las entradas que producen ese vector.

El paquete implementa dos lentes complementarias. La R-lens lee lo que un vector del flujo residual en la capa L hace decir al modelo una vez que las capas posteriores han actuado sobre el, usando la normalizacion final y la matriz de unembedding. La S-lens lee que entradas del vocabulario colocan un vector en la capa L, usando la matriz de embeddings. Ambas se ajustan con un mismo estimador sobre los mismos 1.000 documentos web, lo que permite comparar lecturas entre modelos y capas.

La relevancia actual es metodologica: Olmicro es una familia hibrida que intercala cuatro capas de Gated DeltaNet con una de atencion softmax, y estas lentes estan adaptadas a esa arquitectura concreta, incluyendo el tratamiento de las capas DeltaNet como atencion mediante su matriz de mezcla. El trabajo se asocia al preprint arXiv:2508.21258 y se complementa con el dataset de neuronas y el repositorio de codigo del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales (R-lens y S-lens) sobre modelos hibridos Gated DeltaNet + atencion softmax |
| Parametros totales | 275M, 450M, 810M, 1.4B y 2.7B (cinco modelos cubiertos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (matrices en fp32) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | `.pt` (diccionarios de matrices fp32 por capa) |

Detalle por modelo cubierto:

| Modelo base | Capas, d | R-lens (desde salidas, desde entradas MLP) | S-lens (hacia entradas MLP, hacia salidas) | Escala |
|---|---|---|---|---|
| olmicro-275m-base | 10, 640 | 0.01-0.03, 0.01-0.03 | 0.00-0.03, 0.01-0.03 | 0.01-0.02 |
| olmicro-450m-base | 15, 768 | 0.01-0.04, 0.00-0.04 | 0.00-0.04, 0.00-0.04 | 0.01-0.02 |
| olmicro-810m-base | 15, 1.024 | 0.01-0.05, 0.01-0.05 | 0.00-0.05, 0.00-0.05 | 0.01-0.01 |
| olmicro-1.4b-base | 20, 1.280 | 0.01-0.05, 0.00-0.05 | 0.00-0.06, 0.00-0.06 | 0.01-0.02 |
| olmicro-2.7b-base | 30, 1.536 | 0.00-0.06, 0.00-0.06 | 0.00-0.06, 0.00-0.06 | 0.01-0.01 |

## Arquitectura y entrenamiento

El objeto de analisis es la familia Olmicro, que intercala cuatro capas de Gated DeltaNet (procedentes de Olmo Hybrid) con una capa de atencion softmax. Una capa DeltaNet se lee como atencion: por cada cabeza de valor su salida es `o = A v`, donde `A` es la matriz de mezcla de la regla delta (a traves de queries, keys, la fuerza de escritura beta y el decaimiento), que no depende de `v`, de modo que las lentes empujan las tangentes a traves de ella igual que a traves del patron de una atencion softmax. Sus cabezas de valor son las cabezas del catalogo de neuronas.

El bloque incorpora varias particularidades que las lentes respetan: normalizacion peri-norm (cada subcapa se normaliza en su entrada y en su salida), una normalizacion del embedding de modo que el residual arranca en `embed_norm(E · embed_scale)` y ambas lentes parten de la salida de esa normalizacion, atencion con puerta sin codificacion posicional (la puerta de salida tiene su propia proyeccion y las normas de q/k operan por cabeza) y neuronas de atencion en ambos mezcladores. Las lentes se ajustan unicamente sobre los modelos base, sin token BOS, y no cubren los checkpoints de entrenamiento de AI2.

Cada fichero es un diccionario de matrices fp32 indexadas por capa, de forma `[d, d]` para un modelo de ancho `d` y `n` capas (9 MB por capa en el 2.7B, 0.3 GB por fichero). La R-lens (`lens.pt`) mapea la salida de la capa L a la salida de la penultima capa, con `J[n-2]` y `J[n-1]` como identidad; `mid.pt` mapea la entrada del MLP de la capa L a la salida de la penultima capa. La S-lens (`s-lens/mid.pt` y `s-lens/out.pt`) mapea embeddings de token a la entrada del MLP o a la salida de la capa L. El fichero `scale.pt` guarda la desviacion tipica por coordenada en la entrada de cada normalizacion. El diseno de `lens.pt` sigue el formato de `camilablank/workspace-lenses` (campos `J`, `n_prompts`, `source_layers`, `d_model`, `provenance`), y la procedencia registra el corpus, las reglas y la diferencia entre mitades por capa.

## Capacidades

- Lectura de vectores del flujo residual: convierte un vector interno en un ranking sobre el vocabulario mediante la R-lens, usando la normalizacion final y `W_U`.
- Lectura inversa de entradas: la S-lens identifica que embeddings de token producen un vector dado en una capa, usando `W_E`.
- Cobertura por capa: matrices por capa para las 10, 15, 15, 20 y 30 capas de los cinco modelos, segun corresponda.
- Lectura de neuronas MLP: permite leer la escritura de una neurona MLP (su salida en la capa L) y su direccion de lectura (filas de gate y up).
- Lectura de neuronas de atencion y cabezas de atencion: incluye las neuronas de ambos mezcladores y las cabezas de valor de DeltaNet.
- Adaptacion a arquitecturas hibridas: trata las capas DeltaNet como atencion mediante su matriz de mezcla, algo que las lentes convencionales de atencion softmax no cubren.
- Estimacion de fiabilidad: cada fichero incluye la diferencia entre mitades por capa, lo que permite acotar la incertidumbre de la lectura.
- Integracion con el ecosistema del autor: el dataset `stdlogits/neuron-lens-olmicro` contiene las lecturas de todas las neuronas, y el repositorio de GitHub aporta codigo y metodos.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues propias.

## Casos de uso

- Analisis de circuitos en modelos hibridos: usar la R-lens para seguir como un vector en la capa L se traduce en predicciones de token tras las capas posteriores, lo que permite localizar que capas contribuyen a una decision concreta en Olmicro.
- Interpretacion de neuronas MLP: con `r-lens/lens.pt` y `s-lens/out.pt` se lee la escritura de una neurona MLP en la salida de su capa, y con las filas de gate y up se obtiene su direccion de lectura; util para catalogar neuronas y buscar unidades interpretables.
- Analisis de cabezas de atencion en DeltaNet: al tratar las capas DeltaNet como atencion mediante su matriz de mezcla, se pueden leer las cabezas de valor y comparar su comportamiento con las cabezas de la capa softmax intercalada.
- Estudio de la dinamica residual: el fichero `scale.pt` da la escala por coordenada en la entrada de cada normalizacion, lo que permite normalizar activaciones antes de compararlas entre capas y modelos.
- Comparacion entre tamanos: las mismas lentes ajustadas sobre los mismos 1.000 documentos permiten comparar, por ejemplo, como cambia la legibilidad de una capa entre el 275M y el 2.7B, o si la representacion se vuelve mas o menos lineal con la escala.
- Validacion de metodos de interpretabilidad: las diferencias entre mitades por capa sirven como metrica de fiabilidad para evaluar si una lectura concreta es estable o ruido, antes de publicar un hallazgo.
- Docencia e investigacion reproducible: el paquete y el dataset asociado permiten reproducir el analisis de neuronas de Olmicro sin reajustar las lentes, partiendo de los ficheros publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta las diferencias entre mitades por capa (valores entre 0.00 y 0.06 segun modelo y lente), que son una medida de fiabilidad interna de la lente, no un benchmark de capacidad del modelo subyacente.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica como modelo generativo; el uso consiste en cargar matrices fp32 de `[d, d]` por capa. Para el 2.7B son 9 MB por capa y unos 0.3 GB por fichero; para el 275M, matrices de 640x640.
- GPU recomendadas: cualquier GPU con suficiente memoria para el fichero correspondiente (una RTX 4090 o superior es mas que suficiente para todos los tamanos); el 2.7B completo cabe holgadamente en 24 GB.
- Cabe en GPU de consumo: si, en todas las tarjetas con al menos unos pocos GB de VRAM libres, dado el tamano de los ficheros.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre los `.pt`); no aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput estimados: no disponibles; el coste dominante es el producto matriz-vector `[d, d]` por capa, despreciable frente a la inferencia del modelo base.

## Comparativa con modelos similares

| Paquete | Modelos cubiertos | Tipo de lente | Licencia | Disponibilidad |
|---|---|---|---|---|
| stdlogits/rs-lenses-olmicro | Olmicro 275M-2.7B (5 tamanos) | R-lens y S-lens | cc-by-4.0 | Hugging Face |
| stdlogits/rs-lenses-qwen3 | Qwen3 | R-lens y S-lens | no disponible | Hugging Face |
| stdlogits/rs-lenses-pythia | Pythia | R-lens y S-lens | no disponible | Hugging Face |
| camilablank/workspace-lenses | no disponible | lentes de espacio de trabajo (formato de referencia) | no disponible | Hugging Face |

La comparativa se limita a otros paquetes del mismo autor y al formato de referencia citado, ya que no se dispone de datos de rendimiento ni de alternativas equivalentes para arquitecturas hibridas DeltaNet en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; usarlo como modelo en un pipeline de inferencia es un error de categoria.
- Solo cubre los modelos base de Olmicro, sin token BOS, y no los checkpoints de entrenamiento de AI2; las lecturas no son validas para versiones ajustadas.
- Las lentes son aproximaciones lineales: la diferencia entre mitades llega hasta 0.06 en algunos modelos y capas, lo que indica lecturas potencialmente inestables que conviene tratar con cautela.
- La R-lens y la S-lens se ajustaron sobre 1.000 documentos web; su comportamiento fuera de esa distribucion (codigo, idiomas distintos del ingles, dominios especializados) no esta caracterizado.
- Los idiomas soportados no estan declarados; el corpus de ajuste sugiere predominio del ingles, pero no se confirma.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero no se detallan restricciones adicionales ni la licencia de los modelos base de AI2, que debe verificarse por separado.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de validacion externa.
- No se han publicado benchmarks de capacidad ni comparaciones con lentes alternativas para arquitecturas hibridas, por lo que no es posible cuantificar su ventaja frente a metodos como el logit lens o el J-lens clasico en este contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/rs-lenses-olmicro
- Dataset de neuronas: https://huggingface.co/datasets/stdlogits/neuron-lens-olmicro
- Codigo y metodos: https://github.com/stdlogits/neuron-lens
- Preprint: https://arxiv.org/abs/2508.21258
- Lentes para Qwen3: https://huggingface.co/stdlogits/rs-lenses-qwen3
- Lentes para Qwen3.5: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Lentes para Gemma 4 12B: https://huggingface.co/stdlogits/rs-lenses-gemma-4
- Lentes para OLMo 3 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Lentes para Pythia: https://huggingface.co/stdlogits/rs-lenses-pythia
- Formato de referencia: https://huggingface.co/camilablank/workspace-lenses
- Modelo base olmicro-275m-base: https://huggingface.co/allenai/olmicro-275m-base
- Modelo base olmicro-450m-base: https://huggingface.co/allenai/olmicro-450m-base
- Modelo base olmicro-810m-base: https://huggingface.co/allenai/olmicro-810m-base
- Modelo base olmicro-1.4b-base: https://huggingface.co/allenai/olmicro-1.4b-base
- Modelo base olmicro-2.7b-base: https://huggingface.co/allenai/olmicro-2.7b-base
