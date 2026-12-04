# TreeLoys/microRL-20M-ru-en

## Resumen

microRL-20M-ru-en es un modelo de lenguaje decoder-only bilingüe (ruso e inglés) de 19,58 millones de parámetros, desarrollado por TreeLoys y entrenado desde cero sobre una única GPU de consumo. Se trata del segundo checkpoint del proyecto microRL y continúa el modelo base microRL-20M-TinyStories, que era exclusivamente angloparlante y obtenía una pérdida de aproximadamente 12 nats/token sobre texto ruso, es decir, era incapaz de leer ruso. Esta versión reduce esa cifra a 2,20 nats/token sobre texto web no visto, manteniendo casi intacto el rendimiento en inglés (1,70 frente a 1,62 nats/token en el conjunto de validación de TinyStories).

El modelo emplea una arquitectura Transformer estilo Llama con 18 capas, tamaño oculto de 256, atención causal con RoPE (theta 10 000) de 8 cabezas por 32 dimensiones, FFN SwiGLU con dimensión intermedia 704 y normalización RMSNorm pre-norm. El contexto es de 512 tokens y el vocabulario es un BPE byte-level de 20 000 entradas entrenado desde cero, con embeddings de entrada y salida atados.

Su relevancia es fundamentalmente metodológica: demuestra que es posible entrenar un modelo bilingüe funcional desde cero en hardware de 2017 (una NVIDIA P106-100 de 6 GB, variante minera de la GTX 1060) en unas 14 horas, usando un bucle simple de PyTorch sin frameworks de entrenamiento distribuido. Está pensado como artefacto de investigación y banco de pruebas para experimentos de RL, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 19.580.160 (14,46 M sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (el autor no publica variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | mixed-data-research-only (licencia personalizada, "other") |
| Formato de pesos | safetensors (nativo LlamaForCausalLM) |

## Arquitectura y entrenamiento

La arquitectura es idéntica a la del modelo base: Transformer decoder-only estilo Llama con 18 capas, hidden size 256, atención causal con RoPE (theta 10 000) de 8 cabezas × 32 dimensiones, FFN SwiGLU con dimensión intermedia 704, RMSNorm (eps 1e-5) en configuración pre-norm y embeddings de entrada y salida atados. El vocabulario es un BPE byte-level de 20 000 tokens entrenado desde cero, con los tokens especiales `[BOS] [EOS] [UNK] [PAD] <|user|> <|bot|>`.

El corpus de entrenamiento suma 348 millones de tokens construidos localmente y tokenizados una sola vez; el modelo vio aproximadamente 442 millones de tokens (unas 1,3 épocas). La composición es: 190 M tokens del subconjunto `rus_Cyrl` de HuggingFaceFW/fineweb-2 (primer shard, texto web limpiado), 70 M de una colección privada de libros (textos técnicos, notas de ingeniería y ficción, con OCR), 60 M de TinyStories V2 curado con GPT-4 para preservar el inglés, 13 M de OpenAssistant/oasst1 (conversaciones multilingües) y 15 M de mensajes privados in-game entre personajes LLM de SteemNova (1,4 M de tokens únicos repetidos ×11). El entrenamiento se hizo sobre una NVIDIA P106-100 de 6 GB (Pascal, sm_61) con PyTorch 2.7.1 y CUDA 11.8, fp16 mixto con atención y softmax en fp32, batch de 32 secuencias × 512 tokens (8 por pasada × 4 de acumulación de gradiente), optimizador AdamW con lr 1.5e-3, betas (0.9, 0.95), weight decay 0.1, 200 pasos de warm-up y decaimiento coseno. Total: 27 000 pasos en 839 minutos (≈14 h), a unos 8 900 tokens/s y 1,85 s por paso, con un pico de 2,8 GB de VRAM. La innovación técnica destacable es el propio proceso: mezclar TinyStories de vuelta en el corpus evitó el olvido catastrófico del inglés que había sufrido el experimento previo solo con libros.

## Capacidades

- Generación de texto en ruso e inglés con coherencia gramatical y temática a corto plazo (unas pocas frases).
- Continuación de texto narrativo sencillo, especialmente en el dominio de historias infantiles (TinyStories).
- Generación de texto web genérico en ruso, con fluidez gramatical pero sin conocimiento factual.
- Conversación básica con formato de turnos mediante los tokens especiales `<|user|>` y `<|bot|>`.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada a ruso e inglés; no cubre otros idiomas.
- No tiene modo thinking, visión ni audio.

## Casos de uso

- Investigación en modelos de lenguaje a pequeña escala: sirve como banco de pruebas reproducible para estudiar dinámicas de entrenamiento, curvas de pérdida y olvido catastrófico en hardware de consumo, dado que todo el proceso cabe en 6 GB de VRAM.
- Experimentos de RL y ajuste fino: al ser un modelo diminuto y de inferencia rápida, permite iterar sobre algoritmos de refuerzo o DPO sin grandes recursos, tal y como declara el autor al describirlo como "RL testbed".
- Generación de cuentos e historias cortas: el modelo conserva buena parte de su entrenamiento en TinyStories (1,70 nats/token en validación) y puede producir microrrelatos infantiles en inglés y ruso, útil para prototipos de aplicaciones de narrativa.
- Pruebas de pipelines de inferencia: con 19,58 M de parámetros y pesos safetensors nativos, es adecuado para validar integraciones con transformers y text-generation-inference antes de escalar a modelos mayores.
- Docencia y demostraciones: permite ilustrar en clase cómo se entrena un modelo bilingüe desde cero, qué es la perplejidad en nats/token y cómo afecta la mezcla de datos al rendimiento por dominio.
- Investigación sobre tokenizadores bilingües: el vocabulario BPE de 20 000 tokens entrenado desde cero sobre ruso e inglés permite estudiar la eficiencia de tokenización cirílica frente a latina en modelos pequeños.

## Benchmarks y rendimiento

Pérdida en nats por token (menor es mejor). Los documentos se puntúan enteros, cada uno comenzando con `[BOS]`; el texto web se puntúa en fragmentos de 300 tokens sin contexto previo, por lo que sus cifras absolutas no son comparables con las filas de documentos. "Held-out" indica texto no visto durante el entrenamiento.

| Dominio | TinyStories base | microRL-20M-ru-en |
|---|---|---|
| Web rusa, held-out (final del shard de FineWeb-2) | 12,23 | 2,20 |
| WikiText-2 test, held-out (inglés) | 9,12 | 6,80 |
| TinyStories valid, held-out (inglés) | 1,62 | 1,70 |
| Mensajes SteemNova, vistos ×11 | 11,87 | 1,74 |

Comparación en bits por byte (menor es mejor) sobre TinyStories:

| Modelo | Params | TinyStories V1 | TinyStories V2 |
|---|---|---|---|
| microRL-20M-TinyStories | 19,6 M | 0,491 | 0,500 |
| microRL-20M-ru-en | 19,6 M | 0,508 | 0,524 |
| TinyStories-8M (oficial) | 19,7 M | 0,355 | 0,422 |

El coste de añadir ruso es una pérdida de aproximadamente el 5 % en inglés sobre historias infantiles (de 1,62 a 1,70 nats/token), compensada por una mejora muy grande en el resto de dominios.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (los pesos ocupan unos 78 MB); en fp16, alrededor de 40 MB más el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el propio autor entrenó el modelo en una NVIDIA P106-100 de 6 GB y el pico de memoria durante el entrenamiento fue de 2,8 GB.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1050, GTX 1060, RTX 2060, RTX 3060, RTX 4090, e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: transformers (ruta nativa, sin `trust_remote_code`), text-generation-inference (el modelo está etiquetado como compatible con endpoints) y cualquier runtime que cargue safetensors de Llama. No se publican pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión previa.
- Latencia y throughput: no se han publicado mediciones de inferencia; durante el entrenamiento se alcanzaron unos 8 900 tokens/s con batch de 32 × 512 en una P106-100.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Idiomas | Licencia | Rendimiento TinyStories V2 (bpb) |
|---|---|---|---|---|---|
| microRL-20M-ru-en | 19,6 M | 512 | ru, en | mixed-data-research-only | 0,524 |
| microRL-20M-TinyStories | 19,6 M | 512 | en | no disponible en la información | 0,500 |
| TinyStories-8M (oficial) | 19,7 M | no disponible | en | no disponible en la información | 0,422 |

Frente a los modelos oficiales de TinyStories, microRL-20M-ru-en es peor en inglés sobre historias infantiles, pero es el único de la comparativa que maneja ruso con una pérdida de 2,20 nats/token en texto web held-out. No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para ninguno de estos modelos.

## Limitaciones y advertencias

- Modelo muy pequeño y poco entrenado: produce texto gramatical y temáticamente coherente, pero pierde coherencia a lo largo de unas pocas frases.
- No tiene conocimiento factual: no debe usarse para responder preguntas de cultura general, datos actuales ni cálculos.
- Riesgo alto de alucinación: cualquier afirmación factual generada debe tratarse como no fiable.
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura lingüística restringida a ruso e inglés; no hay garantías fuera de esos dos idiomas.
- Sesgos potenciales heredados de FineWeb-2, TinyStories, OpenAssistant y la colección privada de libros, no evaluados por el autor.
- Licencia "mixed-data-research-only": restringe el uso a investigación y está condicionada por la mezcla de datos de origen; conviene revisar los términos antes de cualquier uso comercial.
- El corpus incluye 70 M de tokens de una colección privada de libros y 15 M de mensajes privados de SteemNova, lo que puede plantear dudas sobre la procedencia y los derechos de parte de los datos.
- No se publican pesos cuantizados ni versiones GGUF, lo que limita el despliegue en entornos sin transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TreeLoys/microRL-20M-ru-en
- Modelo base: https://huggingface.co/TreeLoys/microRL-20M-TinyStories
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Paper de referencia TinyStories: https://arxiv.org/abs/2305.07759
