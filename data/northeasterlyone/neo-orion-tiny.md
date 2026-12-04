# northeasterlyone/neo-orion-tiny

## Resumen

Neo Orion Tiny es un modelo de lenguaje de tipo decoder-only, estilo Llama, entrenado desde cero por Northeasterly One para el turco. Con solo 5,51 millones de parametros, es el miembro mas pequeno de la familia Neo (que incluye modelos de sintesis de voz, reconocimiento de voz y generacion de imagen) y esta pensado como base linguistica, no como asistente conversacional. Su tokenizador tambien se entreno desde cero sobre datos propios, sin reutilizar pesos ni vocabulario de otros modelos.

El modelo emplea una arquitectura compacta y de perfil "profundo y estrecho": 10 capas con anchura 192, atencion con 6 cabezas y 2 cabezas clave-valor (GQA), RoPE, RMSNorm, SwiGLU y embeddings atados. Su ventana de contexto es de 1024 tokens y el vocabulario es un BPE a nivel de byte de 8192 tokens. En fp32 ocupa 21 MB y en bf16 unos 11 MB, lo que permite ejecutarlo en CPU, en un navegador o en una Raspberry Pi sin GPU.

Es relevante ahora como pieza educativa y de prototipado: es un modelo base que completa texto en turco, no sigue instrucciones ni mantiene conversacion. Sirve para demostrar el ciclo completo de entrenamiento de un LLM (tokenizador, filtrado de datos, WSD, cuantizacion) con un coste de calculo minimo, y como punto de partida para fine-tuning en tareas muy estrechas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RoPE, RMSNorm, SwiGLU, GQA, embeddings atados) |
| Parametros totales | 5.509.056 (5,51 M; 1,57 M en embeddings) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | fp32 (21 MB), bf16 (~11 MB); el autor menciona experimentos int8/int4 pero no publica pesos cuantizados |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Capas x anchura | 10 x 192 |
| Cabezas de atencion | 6 cabezas, 2 cabezas clave-valor (GQA) |
| Vocabulario | 8192 tokens (BPE a nivel de byte, digitos individuales) |
| Tamano del repo | 0.0 GB (segun Hugging Face; el autor indica 21 MB en fp32) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Llama con atencion causal, RoPE para codificacion posicional, RMSNorm en pre-normalizacion, activacion SwiGLU en la MLP y atencion con query grouping (GQA) de 6 cabezas de consulta y 2 de clave-valor. El diseno es deliberadamente profundo y estrecho (10 capas de anchura 192) y ata los embeddings de entrada y salida, lo que reduce el recuento de parametros. El tokenizador es un BPE a nivel de byte entrenado por el autor con 8192 tokens, que separa los digitos uno a uno.

El entrenamiento se realizo desde cero en una unica NVIDIA L4 (24 GB) en Google Colab durante aproximadamente 2,8 horas, con AdamW, precision bf16 y un schedule de learning rate WSD (warmup, fase constante y decaimiento en el ultimo 20 %). Vio 1,78 mil millones de tokens en una sola epoca, procedentes de unos 8,08 mil millones de caracteres de texto turco limpio: 940 M de epfml/FineWeb2-HQ (tur_Latn), 600 M de HuggingFaceFW/fineweb-2 (tur_Latn) y 242 M de HuggingFaceFW/finepdfs (tur_Latn), todas con licencia ODC-By 1.0. El pipeline de limpieza elimino Wikipedia y derivados (por URL y firma de texto), contenido de apuestas, adulto y spam, documentos muy cortos, no turcos, con codigo o muy repetitivos, deduplico documentos y enmascaro correos, telefonos e IPs. El conjunto de validacion se mantuvo disjunto del de entrenamiento. No se menciona RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion y continuacion de texto en turco: completa frases y parrafos a partir de un prompt, sin dialogo ni seguimiento de instrucciones.
- Modelado del lenguaje a nivel formal: gramatica, sufijos aglutinantes, puntuacion y estructura oracional turca.
- Puntuacion de fluidez mediante perplejidad: util para ordenar o filtrar candidatos de OCR, ASR o traduccion automatica.
- Base para fine-tuning en tareas estrechas: clasificacion, plantillas cortas, autocompletado o sugerencia ortografica.
- Inferencia en CPU y entornos sin GPU: tamano de 11-21 MB que permite ejecucion en navegador (ONNX, WebGPU, WASM), Raspberry Pi o movil.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue practicamente nula: solo turco.

## Casos de uso

- Educacion y talleres: mostrar en una laptop, en segundos, como un LLM completa texto y como afectan el tokenizador, la temperatura y el contexto, sin necesidad de GPU ni de descargar pesos grandes.
- Dispositivos embebidos y offline: completar texto en turco en una Raspberry Pi o en el navegador mediante ONNX/WebGPU/WASM, en entornos sin conexion y con 11-21 MB de peso.
- Puntuacion de fluidez para pipelines de datos: calcular perplejidad sobre candidatos de OCR o ASR y descartar los que no suenan a turco natural, o detectar texto de traduccion automatica deficiente.
- Generacion de contenido para juegos: producir replicas de NPC, nombres y arranques de historia en turco con coste de calculo despreciable y latencia de milisegundos en CPU.
- Fine-tuning de tareas estrechas: ajustar el modelo con pocos datos para clasificacion de textos cortos, autocompletado de formularios o correccion ortografica basica, aprovechando que cabe en cualquier equipo.
- Investigacion en tokenizacion y cuantizacion: banco de pruebas barato para comparar vocabularios BPE, tecnicas de filtrado de datos o esquemas int8/int4 antes de escalar a modelos mayores.
- Prototipado rapido de pipelines: validar la infraestructura de entrenamiento e inferencia (transformers, TGI, endpoints) antes de migrar a un modelo de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta metricas de validacion sobre un conjunto disjunto:

| Metrica | Valor |
|---|---|
| Perdida de validacion | 3,2647 |
| Perplejidad | 26,2 |
| Bits por byte | 1,188 |

## Requisitos de hardware

- VRAM para inferencia: practicamente nula; el modelo cabe en CPU. En fp32 ocupa 21 MB y en bf16 unos 11 MB, mas el overhead del runtime.
- GPU recomendadas: ninguna imprescindible; cualquier GPU con al menos 1 GB de memoria libre es suficiente. El entrenamiento se realizo en una NVIDIA L4 (24 GB).
- GPU de consumo: cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en iGPU y en CPU.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (TGI, etiqueta presente en el repo), llama.cpp/Ollama si se convierte a GGUF, y exportacion a ONNX para WebGPU/WASM.
- Latencia y throughput: no disponibles de forma medida; por tamano, la generacion en CPU deberia ser de milisegundos por token, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (modelos muy pequenos de proposito general o centrados en turco), marcando como "no disponible" lo que no se puede verificar:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Neo Orion Tiny | 5,51 M | 1024 | tr | Apache 2.0 | Entrenado desde cero; base, sin instrucciones |
| Modelos tipo TinyStories / nanoGPT | 1-15 M (variable) | variable | en mayoritariamente | variable | No disponibles datos concretos para comparar |
| Modelos turcos de tamano pequeno de terceros | no disponible | no disponible | tr | no disponible | No disponibles datos verificables |

No se han identificado en la informacion disponible alternativas turcas de tamano comparable con metricas publicadas que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un modelo base: no mantiene conversacion, no sigue instrucciones y no responde a preguntas; solo continua texto.
- Conocimiento del mundo muy limitado: los ejemplos de la model card muestran derivas factuales claras (por ejemplo, respuestas incoherentes sobre la capital de Turquia), por lo que no es apto para contenido que requiera veracidad.
- Riesgo alto de alucinacion y de texto gramaticalmente plausible pero sin sentido.
- Ventana de contexto de solo 1024 tokens, insuficiente para documentos largos.
- Solo turco; no se ha entrenado para otros idiomas.
- No debe usarse en decisiones de salud, legal o financieras, ni como asistente de atencion al cliente.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y el modelo no incluye clausulas de seguridad ni filtros.
- No se han publicado evaluaciones de sesgos; al entrenarse sobre web turca filtrada, puede heredar sesgos del corpus.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado por Hugging Face (0.0 GB) no coincide con el indicado por el autor (21 MB), lo que conviene verificar antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/northeasterlyone/neo-orion-tiny
- Organizacion del autor: https://huggingface.co/northeasterlyone
- Dataset epfml/FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset HuggingFaceFW/fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset HuggingFaceFW/finepdfs: https://huggingface.co/datasets/HuggingFaceFW/finepdfs
