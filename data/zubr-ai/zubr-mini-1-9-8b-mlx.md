# Zubr-AI/zubr-mini-1.9-8b-mlx

## Resumen

Zubr Mini 1.9 8B (MLX) es la version en formato Apple MLX de un modelo de lenguaje multimodal con vision de 8 mil millones de parametros, desarrollado por Zubr-AI (autor alekringtonnn-ai) como un fine-tuning de Mistral AI Ministral-3-8B-Instruct-2512. El modelo resuelve el problema de disponer de un asistente conversacional y de vision que funcione de forma nativa y eficiente en Macs con Apple Silicon, aprovechando la memoria unificada de estos equipos para cargar los pesos sin cuellos de botella de CPU.

La innovacion principal declarada por el autor es el llamado "fast thinking": el modelo fue entrenado con ejemplos que incluian contexto, pregunta y el inicio de pequenos pasos de razonamiento, de modo que el proceso de pensamiento se intercala directamente en la respuesta en lugar de generar largas cadenas de pensamiento ocultas. Ademas, incorpora un motor de vision ampliado de 1B a 2B parametros, integrado en una arquitectura unificada mistral3 en lugar de un modulo independiente.

El repositorio se distribuye unicamente en cuantizacion de 8 bits (MLX, safetensors, group size 64) con un tamano total de aproximadamente 8,9 GB repartido en dos shards. Soporta decenas de idiomas (entre ellos castellano, catalan y gallego) y se publica bajo licencia Apache 2.0. Es relevante ahora para desarrolladores que necesitan ejecutar localmente un modelo multimodal de 8B en hardware de consumo Apple sin renunciar a la calidad de una cuantizacion de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal mistral3 (vision + lenguaje unificados) |
| Parametros totales | 8 mil millones (incluye motor de vision de 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX (group size 64); solo esta build en este repositorio |
| Idiomas soportados | ru, be, en, es, fr, de, nl, ja, it, pl, da, ro, el, uk, br, ar, fa, tr, bn, id, hi, ne, pa, ta, te, zh, pt, ga, uz, tg, tk, lt, sr, bg, sv, fi, ca, gl, is, mr, kn, kk, bs, he, ur, cy, rm, mn |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 shards (~5,34 GB + ~3,60 GB) |

## Arquitectura y entrenamiento

El modelo parte de Mistral Ministral-3-8B-Instruct-2512 (a su vez derivado de Ministral-3-8B-Base-2512) y ha sido afinado por Zubr-AI. La arquitectura es un transformer multimodal unificado de tipo mistral3, en el que el componente de vision (ampliado de 1B a 2B parametros respecto a la version anterior) esta integrado en el propio modelo en lugar de ser un modulo externo acoplado. El tokenizer emplea un vocabulario de 131 072 tokens.

El entrenamiento se realizo con un formato especifico en el que cada ejemplo contenia contexto, una pregunta y el comienzo de pequenos pasos de razonamiento (cadenas de pensamiento cortas). Esto produce el comportamiento de "fast thinking": el razonamiento se intercala en el texto de respuesta en lugar de generar una fase de pensamiento separada y extensa, lo que reduce el numero de tokens consumidos y acelera la respuesta. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con pasos cortos intercalados en la respuesta ("fast thinking"), sin fase de pensamiento oculta prolongada.
- Comprension de imagenes: tareas image-text-to-text, incluyendo detalles, OCR dentro de imagenes, diagramas y tablas.
- Dialogo multimodal: imagen mas pregunta textual produce respuesta textual.
- Multilingue: decenas de idiomas, con presencia explicita de castellano, catalan, gallego, euskera (no listado), ruso, bielorruso, ingles, aleman, frances, japones, chino, arabe, hindi, entre otros.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales: vision integrada, cuantizacion de alta fidelidad (8 bits) y ejecucion nativa en GPU de Apple Silicon mediante MLX.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con mlx-lm sobre memoria unificada de Apple Silicon, lo que permite tener un asistente privado sin conexion a servicios en la nube, adecuado para entornos con requisitos de confidencialidad.
- Procesamiento de documentos escaneados con OCR: gracias al motor de vision de 2B y a la comprension de tablas y diagramas, se puede enviar una imagen de un documento y obtener texto estructurado o respuestas sobre su contenido.
- Extraccion de informacion de capturas y diagramas: util para tareas de soporte tecnico en las que el usuario adjunta una captura de pantalla y pregunta por el error mostrado, con el modelo interpretando la imagen y respondiendo en castellano.
- Atencion al cliente multilingue: el soporte de decenas de idiomas permite atender consultas en castellano, catalan, gallego, ingles o ruso desde una unica instancia local, sin depender de APIs externas.
- Prototipado rapido en equipos de desarrollo con Mac: al cargarse con mlx-lm y mlx-vlm en pocos pasos, sirve para validar flujos multimodales antes de migrar a despliegues en servidor con la version GGUF.
- Educacion y tutoria: el razonamiento intercalado en pasos cortos facilita respuestas explicativas sin generar cadenas de pensamiento largas, lo que resulta util en entornos de aprendizaje con recursos limitados.
- Analisis de imagenes en investigacion: para experimentos que requieren un VLM de 8B ejecutable en hardware de consumo, permitiendo iterar sin acceso a GPU de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria: aproximadamente 9 GB para los pesos en 8 bits; se recomienda un minimo de 12 GB de memoria unificada para dejar margen al sistema y al contexto.
- Hardware: Apple Silicon obligatorio (M1, M2, M3, M4 o superior). Los Macs con Intel no estan soportados por MLX.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables a este repositorio MLX; para esas plataformas el autor remite a la version GGUF del modelo.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 12 GB de memoria unificada.
- Sistema operativo: macOS 13.5 o superior, Python 3.9 o superior.
- Espacio en disco: aproximadamente 9 GB.
- Opciones de despliegue: mlx-lm para texto y mlx-vlm para vision; descarga mediante git-lfs o huggingface-cli. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Formato / plataforma | Licencia |
|---|---|---|---|---|---|
| Zubr Mini 1.9 8B (MLX) | 8B (vision 2B) | no disponible | Si | MLX, safetensors 8 bits, Apple Silicon | Apache 2.0 |
| Zubr Mini 1.9 8B (GGUF) | 8B (vision 2B) | no disponible | Si | GGUF, IQ2_M a Q5_K_S, CPU/GPU | Apache 2.0 |
| Ministral-3-8B-Instruct-2512 (base) | 8B | no disponible | Si (mistral3) | safetensors / GGUF | Apache 2.0 |
| Zubr Mini 1.9 3B | 3B | no disponible | no disponible | GGUF y MLX | no disponible |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon; no es utilizable en Windows, Linux ni Macs Intel en este formato.
- La cuantizacion de 8 bits, aunque de alta fidelidad, puede introducir degradaciones menores frente a los pesos completos.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas concretas no esta verificado de forma independiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el razonamiento intercalado no elimina este riesgo.
- No hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos.
- La longitud de contexto no esta documentada, lo que limita la planificacion de cargas con documentos largos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base Ministral-3-8B-Instruct-2512 de Mistral AI.
- El soporte de tool calling y de agentes no esta confirmado; no debe asumirse en produccion sin validacion previa.
- El proyecto tiene un volumen bajo de descargas (164) y un solo like, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face (MLX): https://huggingface.co/Zubr-AI/zubr-mini-1.9-8b-mlx
- Repositorio GGUF principal: https://huggingface.co/Zubr-AI/zubr-mini-1.9-8b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-GGUF
