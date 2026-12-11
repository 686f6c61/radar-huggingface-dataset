# OpenASR/cohere-transcribe-2.0

## Resumen

Cohere Transcribe 2 es un modelo de reconocimiento automatico del habla (ASR) de 2.000 millones de parametros desarrollado por Cohere y Cohere Labs, publicado como pesos abiertos bajo licencia Apache-2.0. El repositorio OpenASR/cohere-transcribe-2.0 no es el modelo original, sino una reconversion del checkpoint oficial CohereLabs/cohere-transcribe-2.0 al formato propietario `.oasr` del runtime OpenASR, con el objetivo de permitir inferencia local nativa sin Python, tanto en CPU como en Apple Silicon.

El modelo cubre 14 idiomas (arabe, chino, ingles, japones, coreano, vietnamita y las principales lenguas europeas) y emplea una arquitectura FastConformer encoder-decoder con rotary position embeddings, normalizacion QK, SwiGLU, RMSNorm y grouped-query attention en el decodificador. OpenASR distribuye tres builds cuantizados (fp16, q8_0 y q4_k) con tamanos de 4,25 GB, 2,49 GB y 1,20 GB respectivamente.

Su relevancia actual radica en que ofrece transcripcion multilingue de calidad cercana al estado del arte en un paquete de 2B que cabe en hardware de consumo, con un factor de tiempo real (RTF) de 0,06x en GPU M1 y sin dependencia de Python en tiempo de inferencia, lo que simplifica el despliegue en produccion y en entornos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder-decoder (Transformer), con rotary position embeddings, QK normalization, SwiGLU, RMSNorm y grouped-query attention |
| Parametros totales | 2.000 millones (2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8_0, q4_k |
| Idiomas soportados | 14 idiomas: arabe, chino, ingles, japones, coreano, vietnamita y principales lenguas europeas |
| Licencia | Apache-2.0 |
| Formato de pesos | `.oasr` (contenedor respaldado por GGUF); checkpoint upstream en safetensors |
| Tamano del repositorio | 18,3 GB |
| Libreria / runtime | openasr (OpenASR Core 0.2.1 o superior) |
| Tarea | automatic-speech-recognition (speech-to-text) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura FastConformer encoder-decoder. El encoder es un Transformer convolucional con rotary position embeddings, normalizacion QK, activaciones SwiGLU y RMSNorm; el decodificador es un Transformer ligero que emplea grouped-query attention para generar la transcripcion. El modelo completo suma 2.000 millones de parametros.

Los detalles sobre el dataset de entrenamiento (numero de horas de audio, composicion por idioma, uso de RLHF o ajuste fino supervisado) no estan disponibles en la informacion proporcionada. El repositorio OpenASR no entrena el modelo: convierte el checkpoint oficial fijado en la revision `48365bd792a8542f8a833ee468c261106a9dc80d` mediante la herramienta `openasr model-pack import`, aplicando unicamente conversion de formato y cuantizacion. Los packs `.oasr` usan un contenedor respaldado por GGUF con enlace de pesos por mmap de copia cero y reutilizacion de buffers de grafo para minimizar el pico de memoria.

## Capacidades

- Transcripcion de voz a texto multilingue en 14 idiomas, incluyendo arabe, chino, ingles, japones, coreano, vietnamita y las principales lenguas europeas.
- Deteccion automatica de idioma durante la transcripcion (usada en las mediciones sobre FLEURS).
- Inferencia nativa en CPU y Apple Silicon (Metal) sin Python en tiempo de ejecucion.
- Ejecucion local con el runtime OpenASR mediante CLI (`openasr transcribe`).
- Tres niveles de cuantizacion para ajustar memoria y calidad: fp16, q8_0 (recomendado) y q4_k.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio mas alla de ASR, ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo procesa audio en CPU o Apple Silicon sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad; el build q8_0 ocupa 2,67 GB de RAM en pico.
- Subtitulado multilingue de contenido audiovisual: con 14 idiomas y deteccion automatica de lengua, permite generar subtitulos en un pipeline que corre en un portatil M1 con RTF de 0,06x en GPU.
- Actas de entrevistas y periodismo: transcripcion de grabaciones largas en estaciones de trabajo sin GPU dedicada, usando el build q4_k de 1,20 GB para equipos con poca memoria.
- Sistemas de atencion al cliente con transcripcion en tiempo real: el RTF inferior a 1 permite procesar audio por debajo del tiempo real en hardware de consumo, habilitando transcripcion en vivo en aplicaciones de escritorio.
- Investigacion en ASR y evaluacion de cuantizaciones: el repositorio incluye mediciones reproducibles (FLEURS, JFK) que sirven de base para comparar fp16 frente a q8_0 y q4_k en distintos hardware.
- Despliegue en dispositivos con recursos limitados: al no requerir Python en inferencia y caber en menos de 1,3 GB con q4_k, es viable en portatiles modestos y entornos de escritorio sin entorno Python.
- Preprocesado de audio para pipelines de NLP: transcripcion por lotes de archivos de audio antes de alimentar sistemas de busqueda, resumen o analisis de sentimiento.

## Benchmarks y rendimiento

Mediciones publicadas por OpenASR sobre el clip fijo JFK de 11 segundos y sobre 28 grabaciones FLEURS en 14 idiomas:

| Metrica | fp16 | q8_0 | q4_k |
|---|---:|---:|---:|
| RAM pico | 4,45 GB | 2,67 GB | no disponible |
| RTF · CPU M1 | 0,19x | 0,17x | no disponible |
| RTF · GPU M1 | 0,06x | 0,06x | no disponible |
| Delta WER JFK vs fp16 | 0,0% | 0,0% | no disponible |
| Coincidencia exacta con FP16 oficial (28 clips FLEURS) | 28/28 | 28/28 | 17/28 |
| CER normalizado vs referencias humanas (FLEURS) | 6,56% | no disponible | 6,41% |

El CER de q4_k (6,41%, 266/4.147 ediciones de caracteres) resulta ligeramente inferior al de fp16 oficial (6,56%) en esta muestra, aunque con menor coincidencia exacta respecto a la salida oficial. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros de ASR como LibriSpeech WER) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 4,45 GB en pico para fp16, 2,67 GB para q8_0 y aproximadamente 1,3 GB para q4_k (tamano de archivo de 1,20 GB).
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas de VRAM para fp16 y 4 GB o mas para q8_0; q4_k es viable en equipos con 2 GB.
- Hardware validado: CPU Apple M1 y GPU Apple M1 (Metal) con RTF de 0,17x-0,19x y 0,06x respectivamente.
- GPU dedicadas (A100, H100, RTX 4090): no se documentan mediciones en la informacion disponible, aunque por tamano el modelo es holgadamente desplegable en cualquiera de ellas.
- Opciones de despliegue: runtime OpenASR (CLI `openasr pull` y `openasr transcribe`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTF de 0,06x en GPU M1 implica procesar aproximadamente 16,7 segundos de audio por segundo de computo; en CPU M1, unos 5,3-5,9 segundos de audio por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato / runtime | Notas |
|---|---|---:|---|---|---|
| Cohere Transcribe 2 (OpenASR) | 2B | 14 | Apache-2.0 | `.oasr` / OpenASR | Sin Python en inferencia; CPU y Apple Silicon |
| Cohere Transcribe 2 (upstream) | 2B | 14 | Apache-2.0 | safetensors / transformers | Checkpoint oficial CohereLabs |
| Whisper large-v3 | 1,55B | ~99 | MIT | safetensors, GGUF, etc. | Referencia ASR multilingue; datos de rendimiento no disponibles en esta ficha |
| Otros modelos ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, idiomas y licencia.

## Limitaciones y advertencias

- El repositorio es una reconversion de formato y cuantizacion, no el modelo original; para referencia canonica debe consultarse CohereLabs/cohere-transcribe-2.0.
- La cuantizacion q4_k reduce la fidelidad: solo coincidio exactamente con la salida FP16 oficial en 17 de 28 clips FLEURS, frente a 28/28 de q8_0 y fp16.
- No se documentan sesgos conocidos, tasas de alucinacion ni comportamiento en audio con ruido, acentos o dominios especificos en la informacion disponible.
- Cobertura limitada a 14 idiomas; no se especifica el rendimiento por idioma ni si todos tienen la misma calidad.
- Requiere el runtime OpenASR Core 0.2.1 o superior; no es compatible con ecosistemas estandar como transformers, vLLM o llama.cpp segun la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el copyright y el NOTICE del modelo upstream.
- El repositorio tiene 18,3 GB por incluir los tres builds; conviene descargar solo la cuantizacion necesaria (`openasr pull`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenASR/cohere-transcribe-2.0
- Modelo upstream: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio OpenASR: https://github.com/QuintinShaw/openasr
- Sitio web de OpenASR: https://openasr.org
- Licencia upstream (README fijado): https://huggingface.co/CohereLabs/cohere-transcribe-2.0/blob/48365bd792a8542f8a833ee468c261106a9dc80d/README.md
