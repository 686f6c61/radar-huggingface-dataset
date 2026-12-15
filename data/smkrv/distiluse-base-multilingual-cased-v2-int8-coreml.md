# smkrv/distiluse-base-multilingual-cased-v2-int8-coreml

## Resumen

`smkrv/distiluse-base-multilingual-cased-v2-int8-coreml` es un paquete Core ML precompilado del modelo de embeddings de frases `sentence-transformers/distiluse-base-multilingual-cased-v2`, convertido a precision mixta INT8/LUT8 y empaquetado para inferencia en dispositivo en Apple Silicon (iOS 17 / macOS 14 o superior). Lo publica el usuario `smkrv` como artefacto de soporte para la aplicacion Letopis, y su proposito es generar embeddings de frase de 512 dimensiones normalizados a norma L2 unitaria a partir de ventanas WordPiece de 128 tokens.

El grafo incluye la pipeline completa del modelo original: DistilBERT, masked mean pooling sobre la ventana de 128 tokens, una capa Dense de 768 a 512 con activacion Tanh y normalizacion L2. La cuantizacion emplea pesos lineales INT8 simetricos por canal de salida y una tabla de embeddings de 8 bits con k-means sobre valores normalizados por fila, con una escala Float16 por fila que preserva la fidelidad en idiomas de baja frecuencia. El resultado es un bundle de aproximadamente 135 MB que mantiene una similitud coseno superior a 0,9996 frente a la referencia PyTorch en fp32.

Es relevante porque demuestra una via practica de llevar un sentence transformer multilingue a produccion en dispositivo sin depender de servidor, con latencias de milisegundos y paridad numerica verificada, algo poco habitual en bundles Core ML de embeddings multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) + masked mean pooling + Dense 768->512 con Tanh + normalizacion L2 |
| Parametros totales | no disponible (pesos lineales en INT8: 37 matrices; tabla de embeddings de 119547 x 768) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens WordPiece (ventana fija; el texto se trunca a 126 word pieces antes de `[SEP]`) |
| Tipos de cuantizacion | INT8 simetrico por canal de salida en pesos lineales; tabla de embeddings en 8 bits con LUT k-means y escala Float16 por fila; embeddings posicionales, biases y LayerNorm en Float16; computo en Float16 |
| Idiomas soportados | multilingue (etiqueta `multilingual`; el autor reporta pruebas con ruso, ingles, aleman, frances, bielorruso, kazajo, georgiano y armenio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML ML Program compilado (`DistilUSEMultilingual.mlmodelc`), mas `vocab.txt` y `config.json` |
| Tamano del repo | 0,1 GB (modelo compilado: 135 445 778 bytes) |
| Tensor de entrada | `input_ids` Int32 [1, 128] y `attention_mask` Int32 [1, 128] |
| Tensor de salida | `embedding` Float16 [1, 512], norma L2 = 1 |
| Vocabulario | WordPiece BERT cased, 119 547 tokens, `do_lower_case = false`, acentos conservados |
| Herramientas de conversion | torch 2.15.0 (`torch.export`), coremltools 9.0, ML Program, opset iOS 17 |
| Revision upstream fijada | `bfe45d0732ca50787611c0fe107ba278c7f3f889` |

## Arquitectura y entrenamiento

El modelo subyacente es `distiluse-base-multilingual-cased-v2`, un sentence transformer basado en DistilBERT multilingue cased que produce embeddings de 512 dimensiones. El paquete Core ML reproduce fielmente toda la pipeline upstream: tokenizacion WordPiece cased con separacion de caracteres CJK uno por token, ids especiales `[PAD]` 0, `[UNK]` 100, `[CLS]` 101 y `[SEP]` 102, masked mean pooling sobre las 128 posiciones de la ventana (incluyendo `[CLS]` y `[SEP]`), proyeccion Dense de 768 a 512 con Tanh y normalizacion L2 dentro del grafo. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el uso de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica principal del bundle es el esquema de cuantizacion de la tabla de embeddings. Una unica LUT de 8 bits sobre la tabla cruda degradaba idiomas poco frecuentes (coseno 0,988 en bielorruso y 0,89 en kazajo frente a PyTorch) porque las filas de tokens raros tienen normas mucho menores (0,015 en el primer percentil frente a 0,10 en la mediana). La solucion aplicada divide cada fila por su maximo valor absoluto antes de ajustar la paleta, almacena la escala por fila en Float16 (239 KB) y multiplica la fila recuperada por su escala en el grafo. Con ello el coseno en kazajo sube a 0,9996 y en bielorruso a 0,9998. Ademas, coremltools 9.0 requirio dos parches de grafo para torch 2.15: registrar `aten.new_ones` como constante booleana y redirigir `aten.__and__` a `aten.logical_and`.

## Capacidades

- Generacion de embeddings de frase de 512 dimensiones con norma L2 unitaria, de modo que la similitud coseno entre dos frases es el producto escalar de sus vectores.
- Similitud semantica y recuperacion de informacion multilingue sobre textos de hasta 128 tokens WordPiece.
- Tokenizacion cased con conservacion de acentos y separacion de caracteres CJK uno por token.
- Ejecucion en dispositivo en Apple Silicon con aceleracion parcial en Neural Engine (151 de 178 operaciones en `.cpuAndNeuralEngine`).
- Bundle precompilado: `MLModel(contentsOf:configuration:)` lo carga sin paso de compilacion en el dispositivo y mantiene una sola copia de los pesos.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un encoder de embeddings.

## Casos de uso

- Busqueda semantica local en aplicaciones iOS y macOS: el modelo indexa y consulta documentos en el dispositivo con embeddings de 512 dimensiones y latencia de 1,43 ms por frase en Neural Engine, sin enviar texto a un servidor.
- Deduplicacion y agrupamiento de contenidos multilingues: al producir vectores normalizados, basta un producto escalar para detectar noticias, tickets o entradas de base de datos repetidas entre idiomas distintos.
- Clasificacion zero-shot de textos cortos: comparar el embedding de un documento con embeddings de etiquetas candidatas permite clasificar sin entrenamiento adicional, util en apps de notas o correo.
- Moderacion y filtrado de contenido en el dispositivo: calcular la similitud de mensajes de usuario frente a una lista de patrones problematicos preservando la privacidad, ya que el texto no sale del dispositivo.
- Recomendacion de contenido y preguntas frecuentes: emparejar la consulta del usuario con una base de respuestas precalculada mediante similitud coseno, con soporte para consultas en varios idiomas.
- Enrutamiento de intenciones en asistentes offline: mapear la frase del usuario a la intencion mas cercana de un conjunto predefinido antes de invocar logica local, con coste de milisegundos por turno.
- Funciones de accesibilidad y estudio de idiomas: comparar la respuesta del usuario con una referencia para medir proximidad semantica en ejercicios de traduccion o escritura.

## Benchmarks y rendimiento

Paridad numerica frente a `SentenceTransformer.encode(normalize_embeddings=True)` en fp32 en la revision fijada, medida en el bundle compilado sobre Apple M4, macOS 27.2, con 28 frases sinteticas:

| Unidades de computo | Coseno minimo | Coseno medio | Diferencia absoluta maxima | Rango de norma L2 | NaN / Inf |
|---|---|---|---|---|---|
| `CPU_ONLY` | 0,99964 | 0,99985 | 0,0040 | 0,9996 - 1,0003 | 0 / 0 |
| `CPU_AND_NE` | 0,99964 | 0,99986 | 0,0038 | 0,9997 - 1,0005 | 0 / 0 |

Coseno minimo por grupo de idioma:

| Grupo | Frases | `CPU_ONLY` | `CPU_AND_NE` |
|---|---|---|---|
| Ruso | 3 | 0,99986 | 0,99987 |
| Ingles | 3 | 0,99988 | 0,99988 |
| Code-switching ruso-ingles | 3 | 0,99987 | 0,99987 |
| Bielorruso | 2 | 0,99980 | 0,99985 |
| Kazajo | 2 | 0,99964 | 0,99964 |
| Aleman | 2 | 0,99991 | 0,99991 |
| Frances | 2 | 0,99991 | 0,99991 |
| Georgiano | 2 | 0,99976 | 0,99976 |
| Armenio | 2 | 0,99984 | 0,99985 |
| Respuestas de dos palabras | 4 | 0,99991 | 0,99991 |
| Textos largos recortados a la ventana (135 - 175 word pieces) | 3 | 0,99972 | 0,99973 |

Rendimiento por unidades de computo:

| Unidades de computo | Mediana por frase | Primera carga | Operaciones en Neural Engine |
|---|---|---|---|
| `.cpuAndNeuralEngine` | 1,43 ms | 3,6 s | 151 de 178 |
| `.cpuOnly` | 6,53 ms | 0,2 s | 0 |

El coseno minimo entre ambas configuraciones de computo es 0,99988. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible.

## Requisitos de hardware

- Tamano en disco del bundle compilado: 135 445 778 bytes (aproximadamente 135 MB), mas el vocabulario y el `config.json`.
- Plataforma objetivo: Apple Silicon con iOS 17 o macOS 14 y posteriores; el ML Program usa el opset de iOS 17.
- Aceleracion: `.cpuAndNeuralEngine` ejecuta 151 de 178 operaciones en Neural Engine; los lookups de embeddings, la aritmetica de mascaras, el pooling, la capa Dense y la normalizacion corren en CPU.
- Latencia medida en Apple M4: 1,43 ms de mediana por frase con `.cpuAndNeuralEngine` y 6,53 ms con `.cpuOnly`. La primera carga con Neural Engine tarda 3,6 s (incluye la compilacion para el dispositivo); una carga repetida tarda 0,01 s; con `.cpuOnly` la primera carga es de 0,2 s.
- No se han medido `.all` ni `.cpuAndGPU`, ni ejecuciones en iPhone.
- Opciones de despliegue: carga directa con `MLModel(contentsOf:configuration:)` en aplicaciones Swift para iOS y macOS. No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es Core ML compilado y la tarea es de embeddings, no de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension del embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `smkrv/distiluse-base-multilingual-cased-v2-int8-coreml` | no disponible (DistilBERT + Dense 768->512, INT8) | 128 tokens | 512 | Apache 2.0 | Core ML compilado, Hugging Face |
| `sentence-transformers/distiluse-base-multilingual-cased-v2` | no disponible (modelo original en fp32) | 128 tokens | 512 | Apache 2.0 | PyTorch / sentence-transformers, Hugging Face |
| Alternativas multilingues de embeddings en Core ML | no disponible | no disponible | no disponible | no disponible | no disponible |

El bundle mantiene una paridad de coseno medio de 0,99985 frente al modelo original en fp32, a cambio de un tamano de aproximadamente 135 MB en precision mixta INT8/LUT8. No se dispone de datos sobre otros bundles Core ML comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana fija de 128 tokens WordPiece: los textos mas largos se recortan a 126 word pieces antes de `[SEP]`, por lo que la informacion posterior se pierde sin aviso.
- El pooling incluye `[CLS]` y `[SEP]` en la media, lo que introduce un sesgo leve respecto a esquemas de pooling que los excluyen.
- La fidelidad frente a PyTorch es menor en idiomas de baja frecuencia: el coseno minimo en kazajo es 0,99964, por debajo del de ruso o ingles (0,99987 - 0,99988).
- El autor advierte que el bielorruso y el kazajo no figuran en la lista de idiomas de la model card upstream; las cifras para esos idiomas solo miden la fidelidad del bundle al modelo PyTorch, no la calidad semantica del modelo.
- Las mediciones se realizaron sobre 28 frases sinteticas en un Apple M4 con macOS 27.2; no hay evaluacion en iPhone ni con `.all` o `.cpuAndGPU`.
- El modelo es un encoder de embeddings: no genera texto, no soporta tool calling ni agentes, y no debe usarse para tareas generativas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es un derivado de DistilBERT multilingue y conviene verificar las condiciones de los artefactos upstream antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de soporte de una aplicacion concreta, sin comunidad ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/smkrv/distiluse-base-multilingual-cased-v2-int8-coreml
- Modelo base: https://huggingface.co/sentence-transformers/distiluse-base-multilingual-cased-v2
- Aplicacion Letopis: https://letopisapp.com/
- Paper referenciado en los tags (arXiv:2004.09813): https://arxiv.org/abs/2004.09813
