# seanlab007/Kokoro-82M

## Resumen

Kokoro-82M es un modelo de texto a voz (TTS, text-to-speech) de pesos abiertos con 82 millones de parámetros, publicado por el usuario seanlab007 en Hugging Face y basado en el modelo original Kokoro-82M de hexgrad, que a su vez se apoya en la arquitectura StyleTTS 2 de Li et al. y en el vocoder ISTFTNet. El modelo resuelve la síntesis de voz en inglés con una calidad declarada comparable a la de modelos de mayor tamaño, pero con un coste computacional y de despliegue muy inferior.

Su relevancia radica en la combinación de un tamaño reducido (82M, con un repositorio de en torno a 0,4 GB), una licencia Apache 2.0 permisiva para uso comercial y un coste de entrenamiento declarado de unos 1000 dólares en horas de GPU A100 de 80 GB. Esto lo convierte en una opción viable para despliegue en producción y en entornos con recursos limitados. El pipeline declarado es text-to-speech y el único idioma indicado en los metadatos es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 con vocoder ISTFTNet; decoder only, sin difusion y sin release de encoder |
| Parametros totales | 82 millones |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el texto se procesa por segmentos; no se declara ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en); la model card menciona "Multiple" en el campo Languages, con 8 idiomas y 54 voces en la release v1.0 segun la tabla de releases |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio ocupa 0,4 GB; no se especifica el formato en la informacion proporcionada) |

## Arquitectura y entrenamiento

Kokoro se construye sobre StyleTTS 2 (arXiv:2306.07691), un sistema de síntesis de voz basado en estilo que combina un modelo acústico con un vocoder ISTFTNet (arXiv:2203.02395). La model card indica que el modelo es "decoder only": no emplea difusión y no se ha publicado el encoder. El tamaño total es de 82 millones de parámetros, lo que sitúa el modelo en la categoría de TTS muy ligero.

El entrenamiento se realizó exclusivamente con audio de licencia permisiva o no sujeto a derechos de autor, junto con etiquetas de fonemas en IPA. El conjunto de datos comprende unos cientos de horas de audio en la versión v1.0. La model card desglosa el coste: 500 horas de GPU A100 80GB para v0.19 y 500 horas para v1.0, con un total aproximado de 1000 horas de GPU y unos 1000 dólares de coste. Se mencionan contribuciones de audio bajo CC BY 3.0 (Koniwa `tnc`, menos de 1 hora) y CC BY 4.0 (SIWIS, menos de 11 horas). No se declara el uso de RLHF ni de DPO en la información disponible.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto, con salida de audio a 24 kHz según el ejemplo de uso de la model card.
- Selección de voz mediante identificadores como `af_heart`; la release v1.0 declara 8 idiomas y 54 voces en el archivo VOICES.md.
- Conversión de grafema a fonema (G2P) mediante la librería `misaki`, que el pipeline `kokoro` utiliza internamente.
- Generación por segmentos: el ejemplo de uso itera sobre un generador que devuelve grafemas, fonemas y audio por fragmento.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales de visión o audio de entrada.
- No se declara modo de razonamiento ni etiquetas think.

## Casos de uso

- Narración de artículos y blogs: el modelo convierte texto en audio a 24 kHz con un coste computacional bajo (82M de parámetros), adecuado para generar versiones en audio de contenido escrito en inglés de forma masiva.
- Lectura de correos y notificaciones: al ser un modelo ligero y con licencia Apache 2.0, puede integrarse en aplicaciones de accesibilidad para leer en voz alta mensajes y avisos sin depender de APIs externas.
- Generación de audiolibros y pódcast sintéticos: la disponibilidad de 54 voces en v1.0 permite alternar voces y producir contenido narrado en lotes.
- Asistentes de voz en aplicaciones locales: el tamaño reducido permite ejecutar la síntesis en equipos de gama media o en el propio dispositivo, reduciendo la latencia de respuesta en asistentes conversacionales.
- Pruebas de voz en desarrollo de producto: los equipos pueden generar avisos y mensajes de interfaz en inglés para prototipos y pruebas de usabilidad sin contratar un servicio de TTS.
- Integración en pipelines de datos: la salida por segmentos del pipeline `KPipeline` facilita procesar textos largos y escribir archivos WAV por fragmento, útil para generar datasets de audio sintético o verificaciones automáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card hace referencia a archivos EVAL.md y SAMPLES.md y afirma que la calidad es comparable a la de modelos más grandes, pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas TTS como MOS en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 82M de parámetros y un repositorio de 0,4 GB, la huella de pesos es reducida, pero no se declara el consumo de VRAM.
- GPU recomendadas: no disponible; el entrenamiento se realizó en A100 de 80 GB, pero no se indican GPU de inferencia.
- Cabe en GPU de consumo: no disponible de forma explícita, aunque el tamaño de 82M parámetros sugiere que es desplegable en hardware de consumo; no se confirma en la información disponible.
- Opciones de despliegue: el paquete Python `kokoro` (versión >= 0.9.2) con `soundfile` y `espeak-ng`; el ejemplo de la model card está pensado para Google Colab. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card menciona un coste de API de mercado inferior a 1 dólar por millón de caracteres de entrada y menos de 0,06 dólares por hora de audio de salida, pero no cifras de latencia o throughput locales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kokoro-82M (esta ficha, seanlab007) | 82M | Audio a 24 kHz; contexto no disponible | Apache 2.0 | Hugging Face, repo de 0,4 GB |
| StyleTTS 2 (yl4579/StyleTTS2-LJSpeech) | no disponible | no disponible | no disponible en la informacion | Modelo base declarado en Hugging Face |
| Otros modelos TTS de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base `yl4579/StyleTTS2-LJSpeech`, del que Kokoro deriva como fine-tuning según los metadatos. No se dispone de datos de benchmarks ni de especificaciones de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Idioma: los metadatos indican únicamente inglés (`en`); aunque la model card menciona "Multiple" y la release v1.0 declara 8 idiomas, no se detallan qué idiomas ni su calidad.
- Riesgo de alucinación y errores de pronunciación: al ser un modelo TTS basado en G2P con `misaki` y etiquetas IPA, la precisión depende de la conversión grafema-fonema; no se documentan tasas de error.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card incluye atribuciones CC BY 3.0 (Koniwa) y CC BY 4.0 (SIWIS) sobre datos de entrenamiento que deben conservarse.
- Advertencia sobre sitios falsos: la model card señala que dominios con "kokoro" en la raíz (kokorottsai_com, kokorotts_net) no están afiliados al modelo ni a su autor y podrían ser estafas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: se trata de una copia o réplica de un modelo original (hexgrad/Kokoro-82M), por lo que conviene verificar la procedencia de los pesos antes de usarlos en producción.
- No se declara el formato de pesos ni los tipos de cuantización, lo que dificulta planificar el despliegue sin consultar el repositorio.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/seanlab007/Kokoro-82M
- Modelo original: https://huggingface.co/hexgrad/Kokoro-82M
- GitHub: https://github.com/hexgrad/kokoro
- Demo: https://hf.co/spaces/hexgrad/Kokoro-TTS
- Librería G2P misaki: https://pypi.org/project/misaki/ y https://github.com/hexgrad/misaki
- Paper StyleTTS 2: https://arxiv.org/abs/2306.07691
- Paper ISTFTNet: https://arxiv.org/abs/2203.02395
- Repositorio StyleTTS2: https://github.com/yl4579/StyleTTS2
- Modelo base: https://huggingface.co/yl4579/StyleTTS2-LJSpeech
- EVAL.md: https://huggingface.co/hexgrad/Kokoro-82M/blob/main/EVAL.md
- SAMPLES.md: https://huggingface.co/hexgrad/Kokoro-82M/blob/main/SAMPLES.md
- VOICES.md: https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md
- Precios de referencia: https://artificialanalysis.ai/text-to-speech/model-family/kokoro#price y https://deepinfra.com/hexgrad/Kokoro-82M
- Discord: https://discord.gg/QuGxSWBfQy
