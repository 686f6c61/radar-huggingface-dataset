# Serkan007/Kokoro-82M-PyTorch

## Resumen

Kokoro-82M-PyTorch es una implementación en PyTorch del modelo de síntesis de voz Kokoro-82M, un modelo TTS (text-to-speech) de pesos abiertos con 82 millones de parámetros desarrollado por hexgrad y arquitectado por Yinghao Aaron Li (autor de StyleTTS 2). El repositorio publicado por Serkan007 es un fine-tune derivado de yl4579/StyleTTS2-LJSpeech que empaqueta los pesos de Kokoro en formato PyTorch para su uso con la librería `kokoro` y el pipeline de G2P `misaki`.

El modelo resuelve el problema de la síntesis de voz de calidad en entornos con recursos limitados: con solo 82M de parámetros ofrece una calidad comparable a modelos mucho más grandes, con un coste de entrenamiento de aproximadamente 1000 dólares en horas de A100 80GB. Su licencia Apache 2.0 permite despliegue comercial sin restricciones, lo que lo ha convertido en una de las opciones TTS abiertas más populares desde su publicación en enero de 2025.

La versión v1.0 soporta 8 idiomas y 54 voces, y genera audio a 24 kHz mediante un decodificador ISTFTNet sin difusión. El repositorio concreto de Serkan007 ocupa 0,4 GB y está etiquetado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 con decodificador ISTFTNet (decoder-only, sin difusión) |
| Parametros totales | 82 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun la model card del repo); la model card original de Kokoro v1.0 indica 8 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repositorio de 0,4 GB) |
| Frecuencia de muestreo de salida | 24 kHz |
| Modelo base | yl4579/StyleTTS2-LJSpeech (fine-tune) |

## Arquitectura y entrenamiento

Kokoro emplea la arquitectura StyleTTS 2 (arXiv:2306.07691) combinada con el decodificador ISTFTNet (arXiv:2203.02395). Se trata de un modelo decoder-only: no utiliza difusión ni libera el encoder, lo que reduce la huella computacional y la latencia en inferencia. La entrada de texto se convierte a fonemas IPA mediante la librería `misaki` (G2P) antes de pasar por el modelo.

El entrenamiento de Kokoro v1.0 se realizó exclusivamente sobre audio permisivo o no sujeto a derechos de autor y etiquetas de fonemas IPA: audio de dominio público, audio con licencias Apache/MIT y audio sintético generado por modelos TTS cerrados de grandes proveedores (no por modelos TTS abiertos ni clones de voz). El dataset total comprende unos cientos de horas de audio. El coste de entrenamiento fue de aproximadamente 1000 horas de GPU A100 80GB (unas 500 horas para v0.19 y 500 para v1.0), con un coste total estimado de 1000 dólares. El modelo base de este repositorio concreto es yl4579/StyleTTS2-LJSpeech, sobre el que se ha realizado un fine-tune.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a 24 kHz a partir de texto plano.
- Conversión grafema-fonema (G2P) a fonemas IPA mediante `misaki`.
- Selección de voz entre las voces disponibles (la model card original de Kokoro v1.0 lista 54 voces en 8 idiomas; este repo está etiquetado solo para inglés).
- Generación de audio por streaming por segmentos (el pipeline `KPipeline` devuelve tuplas `(gs, ps, audio)` iterables).
- No soporta tool calling, agentes, razonamiento multi-paso ni visión: es un modelo puramente TTS.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Audiolibros y narración de contenido largo: el pipeline por segmentos permite sintetizar textos extensos de forma incremental, escribiendo cada fragmento a WAV a 24 kHz sin cargar todo el audio en memoria.
- Asistentes de voz en aplicaciones locales: con 82M de parámetros el modelo cabe en CPU y en GPUs de gama baja, por lo que puede integrarse en aplicaciones de escritorio o móviles para leer respuestas en voz alta sin depender de APIs externas.
- Generación de audio para vídeos y podcasts: la licencia Apache 2.0 permite usar el audio generado en contenido comercial sin restricciones de atribución.
- Accesibilidad: lectura de texto en voz alta para personas con discapacidad visual, integrada en pipelines de OCR o de lectura de documentos.
- Prototipado de interfaces conversacionales: servir como capa TTS de un chatbot o agente en fase de desarrollo, sustituyendo APIs de pago (la model card cita tarifas de mercado por debajo de 1 dólar por millón de caracteres).
- Fine-tuning de voces específicas: al ser un modelo pequeño y con pesos abiertos, es viable reentrenar o adaptar sobre datasets propios de audio para dominios concretos (este repositorio es en sí mismo un fine-tune de StyleTTS2-LJSpeech).
- Sistemas embebidos y edge computing: el tamaño reducido (0,4 GB de repo) permite desplegarlo en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original de Kokoro enlaza a un archivo EVAL.md con evaluaciones, pero no se incluyen cifras concretas en la información proporcionada para este repositorio. La model card sí afirma que, pese a su arquitectura ligera, ofrece calidad comparable a modelos más grandes y es significativamente más rápida y económica, pero sin datos numéricos verificables en el material disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 82M de parámetros y pesos en PyTorch (repo de 0,4 GB), la inferencia cabe holgadamente en menos de 2 GB de VRAM en fp32 y menos de 1 GB en fp16.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento original usó A100 80GB, pero la inferencia es viable en GPUs de consumo como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: librería `kokoro` (PyTorch) con `misaki` para G2P; también existen implementaciones en llama.cpp/ONNX de la comunidad, aunque no se detallan en la información proporcionada. Se requiere `espeak-ng` instalado en el sistema para el pipeline de G2P.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card indica que el modelo es "significativamente más rápido" que modelos mayores, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kokoro-82M (este repo) | 82M | inglés (repo); 8 idiomas (v1.0 original) | Apache 2.0 | PyTorch | Fine-tune de StyleTTS2-LJSpeech |
| StyleTTS2-LJSpeech (base) | no disponible | inglés (LJSpeech) | no disponible | PyTorch | Modelo base del que deriva este fine-tune |
| Kokoro-82M original (hexgrad) | 82M | 8 idiomas, 54 voces | Apache 2.0 | PyTorch | Versión canónica v1.0 |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento entre estas variantes.

## Limitaciones y advertencias

- El repositorio está etiquetado únicamente para inglés; aunque la model card original de Kokoro v1.0 menciona 8 idiomas, este fine-tune concreto no declara soporte multilingüe.
- Riesgo de alucinación y errores de pronunciación: como todo modelo TTS basado en G2P, puede producir pronunciaciones incorrectas en nombres propios, siglas o palabras fuera del vocabulario fonético.
- Sesgos: el dataset de entrenamiento se compone de audio permisivo y sintético; puede heredar sesgos de las voces y acentos presentes en esos datos.
- La model card advierte de sitios web falsos (kokorottsai_com, kokorotts_net) que se hacen pasar por el proyecto oficial; no están afiliados al autor.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero conviene verificar la procedencia de los datos de entrenamiento si se redistribuye el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una publicación reciente o poco validada por la comunidad; para producción conviene contrastar con el repositorio canónico hexgrad/Kokoro-82M.
- No se libera el encoder del modelo (decoder-only), lo que limita su uso para tareas distintas de la síntesis.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Serkan007/Kokoro-82M-PyTorch
- Repositorio canónico Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- GitHub de Kokoro: https://github.com/hexgrad/kokoro
- Demo en Hugging Face Spaces: https://hf.co/spaces/hexgrad/Kokoro-TTS
- Librería misaki (G2P): https://github.com/hexgrad/misaki
- Paper StyleTTS 2: https://arxiv.org/abs/2306.07691
- Paper ISTFTNet: https://arxiv.org/abs/2203.02395
- Modelo base StyleTTS2-LJSpeech: https://huggingface.co/yl4579/StyleTTS2-LJSpeech
- Repositorio StyleTTS2: https://github.com/yl4579/StyleTTS2
- EVAL.md: https://huggingface.co/hexgrad/Kokoro-82M/blob/main/EVAL.md
- SAMPLES.md: https://huggingface.co/hexgrad/Kokoro-82M/blob/main/SAMPLES.md
- VOICES.md: https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md
- Servidor de Discord: https://discord.gg/QuGxSWBfQy
