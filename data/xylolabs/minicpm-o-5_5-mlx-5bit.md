# Xylolabs/MiniCPM-o-5_5-MLX-5bit

## Resumen

MiniCPM-o-5_5-MLX-5bit es una cuantización en 5 bits, en formato MLX, del modelo multimodal MiniCPM-o 5.5 de OpenBMB, publicada por Xylolabs. El modelo base es un agente ómnimodal de doble sentido completo (full-duplex) construido sobre una arquitectura MoE de 35B parámetros totales y 3B activos (35B-A3B), capaz de aceptar texto, imágenes y audio grabado y generar texto. Esta variante concreta está pensada para ejecutarse en Apple silicon mediante la librería MLX y `mlx-vlm`.

El interés de esta publicación radica en que permite desplegar localmente, con un peso de 26,501 GB en disco, un modelo conversacional multimodal que en su versión original está orientado a interacción en tiempo real con llamadas a herramientas. Xylolabs mantiene además una familia completa de cuantizaciones (4, 5, 6 y 8 bits) con métricas de degradación medidas frente a la conversión BF16 sin cuantizar del modelo original, lo que facilita decidir el compromiso entre tamaño y fidelidad.

La ficha se basa en la información disponible en la página de Hugging Face y en la model card del propio autor de la cuantización, que reproduce el contenido del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (35B-A3B) según el modelo base; cuantización MLX de 5 bits con pesos de enrutamiento en BF16 |
| Parametros totales | 35B en el modelo base (35B-A3B) |
| Parametros activos | 3B (arquitectura MoE del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (esta variante); la familia Xylolabs incluye además 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint MLX) |

Datos adicionales sobre la cuantización: tamaño del repo de 26,5 GB (26,501 GB de pesos descargados en la primera ejecución). La librería indicada es `mlx` y el pipeline es `image-text-to-text`.

## Arquitectura y entrenamiento

El modelo base, OpenBMB MiniCPM-o 5.5, emplea una arquitectura MoE de 35B parámetros totales con 3B activos. Se presenta como un agente ómnimodal nativo de doble sentido completo: integra percepción de vídeo, audio, voz, razonamiento y llamada a herramientas sobre una misma línea temporal mediante multiplexación por división de tiempo (Omni-Flow extendido a OmniAgent-Flow). Incluye una innovación denominada Lookahead Expert Scheduling 2.0 (LES 2.0), que extiende la programación anticipada de expertos desde la decodificación hasta el prefill, y optimizaciones on-device que reducen la huella de memoria un 82 % (de 42,4 a 7,58 GiB) y la latencia P95 a nivel de fotograma de 2,28 s a 0,88 s en un iPad con M4.

En cuanto a esta cuantización, Xylolabs genera pesos MLX de 5 bits y conserva los pesos de enrutamiento en BF16. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del adaptador no proporciona detalles adicionales sobre el proceso de cuantización más allá de las métricas de fidelidad frente a BF16.

## Capacidades

- Generación de texto a partir de entradas de texto, imagen y audio grabado; el adaptador acepta las tres modalidades y genera solo texto.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), heredada de la línea MiniCPM-V del modelo base.
- Llamada a herramientas ómnimodal nativa en el modelo base, orientada a colaboración en tiempo real entre humano y agente.
- Razonamiento multimodal y capacidad de pensamiento configurable mediante la etiqueta think (el ejemplo de la model card usa `enable_thinking=False`).
- Interacción de doble sentido (full-duplex) en el modelo base: escuchar, ver, hablar, pensar y actuar simultáneamente.
- Definición personalizable del comportamiento del agente mediante DuFlex: qué observa, cuándo habla o actúa en silencio, qué herramientas usa y cómo muestra los resultados.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales multimodales en local: el modelo acepta imagen y audio grabado además de texto, por lo que puede dar respuesta a consultas que combinan una captura y una pregunta hablada, ejecutándose enteramente en un Mac con Apple silicon mediante MLX.
- Análisis de documentos y capturas: con la comprensión imagen-texto del modelo base, puede extraer información estructurada de capturas de pantalla o fotografías de documentos e integrarla en un flujo de texto.
- Prototipado de agentes con herramientas sobre macOS: el modelo base incorpora llamada a herramientas y la model card de OpenBMB menciona CPM-o Desktop con Codex y Claude Code para tareas en segundo plano durante la interacción en vivo.
- Investigación en interacción de doble sentido: DuFlex permite definir qué observa el agente y cuándo actúa, lo que resulta adecuado para experimentos de interacción humano-agente en tiempo real sin andamiaje frágil.
- Transcripción y comprensión de audio grabado: al aceptar audio como entrada y generar texto, sirve para resumir o responder sobre grabaciones sin salir del entorno local.
- Evaluación de cuantizaciones: las métricas de KL y coincidencia top-1 frente a BF16 permiten usar esta variante como referencia para estudios de degradación por cuantización en modelos MoE multimodales.
- Inferencia privada sin conexión en portátiles Apple: el tamaño de 26,5 GB cabe en un Mac con memoria unificada suficiente para cargar el checkpoint, evitando enviar datos a servicios externos.

## Benchmarks y rendimiento

### Fidelidad de la cuantización (Xylolabs, MLX CUDA sobre NVIDIA H200)

La comparación se realizó frente a la conversión MLX BF16 sin cuantizar de OpenBMB MiniCPM-o 5.5, evaluando WikiText-2, chat y texto reservado.

| Cuantizacion | Tamano (GB) | Mean KL (menor mejor) | Mean top-1 (mayor mejor) |
|---|---:|---:|---:|
| Xylolabs MLX 4-bit | 22,455 | 0,032283 | 93,82 % |
| Xylolabs MLX 5-bit | 26,501 | 0,013843 | 96,12 % |
| Xylolabs MLX 6-bit | 30,528 | 0,010693 | 96,85 % |
| Xylolabs MLX 8-bit | 38,581 | 0,008531 | 97,23 % |

### Resultados del modelo base (MiniCPM-o 5.5)

La model card de OpenBMB reporta, para el modelo base:

| Referencia | Puntuacion | Comparativa mencionada |
|---|---:|---|
| Omni-StreamingEval | 76,6 | estado del arte entre modelos ómnimodales por debajo de 100B |
| FDB v1.5 | 86,4 | GPT-Live-1, 80,11 |
| FDB v3 | 60,0 | Doubao-Seed-Realtime-1.0, 61,52; Gemini 4 Live, 59,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de visión específicos en la información disponible.

## Requisitos de hardware

- Almacenamiento: 26,501 GB de pesos descargados en la primera ejecución según la model card; el repositorio ocupa 26,5 GB.
- Entorno de ejecución: Apple silicon (macOS) con la librería MLX y `mlx-vlm`; se instala mediante un wheel Python 3.15 (`minicpmo55_mlx-0.1.0-py3-none-any.whl`).
- Memoria unificada: no se ha especificado un requisito mínimo. Por el tamaño del checkpoint, es esperable necesitar memoria unificada por encima de los 26,5 GB del peso, pero no se dispone de la cifra exacta.
- VRAM en GPU: las métricas de fidelidad se obtuvieron con MLX CUDA sobre NVIDIA H200, pero no se publican requisitos de VRAM ni recomendaciones de GPU concretas (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: MLX y `mlx-vlm`; no se indican soportes de vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput: no disponibles para esta cuantización. En el modelo base, la model card menciona latencia P95 a nivel de fotograma de 0,88 s en un iPad con M4 gracias a LES 2.0, cifra que no corresponde a este checkpoint.
- Otras variantes de tamaño: 4 bits (22,455 GB), 6 bits (30,528 GB) y 8 bits (38,581 GB) publicadas por el mismo autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MiniCPM-o-5_5-MLX-5bit | 35B totales / 3B activos (base) | no disponible | Mean KL 0,013843; Mean top-1 96,12 % frente a BF16 | Apache 2.0 | Hugging Face, MLX |
| Xylolabs MiniCPM-o-5_5-MLX-4bit | 35B / 3B activos (base) | no disponible | Mean KL 0,032283; Mean top-1 93,82 % | Apache 2.0 | Hugging Face, MLX |
| Xylolabs MiniCPM-o-5_5-MLX-8bit | 35B / 3B activos (base) | no disponible | Mean KL 0,008531; Mean top-1 97,23 % | Apache 2.0 | Hugging Face, MLX |
| OpenBMB MiniCPM-o 5.5 (base) | 35B / 3B activos | no disponible | Omni-StreamingEval 76,6; FDB v1.5 86,4; FDB v3 60,0 | Apache 2.0 | Hugging Face |

No se dispone de datos de contexto para ninguna de las variantes, por lo que la comparativa se limita a tamaño, fidelidad de cuantización y disponibilidad.

## Limitaciones y advertencias

- Esta variante es una cuantización de 5 bits: introduce degradación medible frente a BF16 (Mean KL 0,013843; Mean top-1 96,12 %), por lo que no debe esperarse una paridad exacta con el modelo original.
- El adaptador acepta texto, imagen y audio grabado, pero solo genera texto; las capacidades de voz del modelo base (habla en tiempo real) no están disponibles en este formato MLX.
- La librería es MLX y el quickstart requiere Apple silicon; no se documenta compatibilidad con otros backends de inferencia.
- La licencia Apache 2.0 permite uso comercial con atribución y conservación del NOTICE y la LICENSE. Conviene revisar estos ficheros antes de redistribuir.
- Riesgo de alucinación: no se documenta en la model card; es un riesgo inherente a los modelos de lenguaje multimodales y debe considerarse en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El número de descargas y likes del repositorio es 0 en el momento de la publicación de la ficha, y el modelo se creó el mismo día, lo que implica una madurez y validación comunitaria muy limitadas.
- No se dispone de información sobre los datos de entrenamiento del modelo base, lo que dificulta evaluar sesgos y licencias de los datos subyacentes.
- No hay datos de longitud de contexto, idiomas soportados ni benchmarks estándar en la información disponible; no deben asumirse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-5bit
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/minicpm-o-5_5-mlx-5bit/
- Modelo base en Hugging Face: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio GitHub de MiniCPM-o: https://github.com/OpenBMB/MiniCPM-o
- Documentación de DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Playground global: https://platform.modelbest.ai/playground/duplex
- Playground CN: https://platform.modelbest.cn/playground/duplex
- Guía de API global: https://platform.modelbest.ai/console/docs/api/o5_5
- Guía de API CN: https://platform.modelbest.cn/console/docs/api/o5_5
- Blog del modelo base: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Variante 4-bit: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-8bit
- Benchmarks detallados y CSV: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-5bit/blob/main/BENCHMARKS.md y https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-5bit/blob/main/accuracy-by-size.csv
- Papers referenciados por el repositorio: arXiv 2604.27393 y arXiv 2408.01800
