# nphearum/PsarAI-Transcribe-2B-4bit

## Resumen

PsarAI-Transcribe-2B-4bit es la version cuantizada a 4 bits del reconocedor automatico de voz PsarAI-Transcribe-2B, un modelo de 2.147 millones de parametros desarrollado por el usuario independiente nphearum. Su especialidad es el jemer (khmer), incluyendo el habla con code-switching jemer-ingles y jemer-frances, y ademas hereda el soporte para los 14 idiomas del modelo Cohere transcribe 2.0 en el que se basa. Se trata de un fine-tune independiente, no oficial de Cohere, distribuido bajo licencia Apache-2.0.

La relevancia de esta version concreta esta en el ahorro de recursos: pasa de 4,34 GB de pesos en bf16 a 1,53 GB, y reduce el pico de memoria en GPU de 6,15 GB a 3,38 GB para un lote de 16, manteniendo practicamente la misma precision. Esto permite desplegar un ASR multilingue de calidad en GPUs de consumo medio y en entornos con VRAM limitada, sin renunciar al reconocimiento de un idioma de bajos recursos como el jemer.

La cuantizacion se realiza con bitsandbytes en formato NF4 con doble cuantizacion sobre las capas del encoder y del decoder (computo en bf16), mientras que la proyeccion de salida, el proyector encoder-decoder y la cabeza de alineamiento se mantienen en bf16. Requiere GPU NVIDIA; para CPU o runtimes en C++ el autor publica una variante GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer (cohere_asr_v2), cuantizado NF4 |
| Parametros totales | 2.147.348.855 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits NF4 con doble cuantizacion (bitsandbytes); pesos bf16 en capas de salida y alineamiento; existe variante GGUF |
| Idiomas soportados | km, en, fr, de, es, it, pt, nl, pl, el, vi, ar, ko, ja, zh (15 en total, incluyendo jemer) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,6 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder para reconocimiento de voz derivado de la arquitectura cohere_asr_v2, con capas de encoder y decoder cuantizadas a NF4 y doble cuantizacion, mientras que el proyector encoder-decoder, la proyeccion de salida y la cabeza de alineamiento permanecen en bf16 para preservar la precision en las partes mas sensibles. El computo se ejecuta en bf16, de modo que la cuantizacion afecta al almacenamiento de pesos y a las operaciones de las capas internas, no a la precision de calculo global.

El modelo base PsarAI-Transcribe-2B es un fine-tune de cohere-transcribe-2.0 orientado al jemer y al habla mixta jemer-ingles y jemer-frances, e incorpora los 14 idiomas adicionales del modelo original. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion se remite a la ficha del modelo base. La innovacion principal de esta version es la cuantizacion 4 bits con perdida de precision marginal en la mayoria de idiomas.

## Capacidades

- Reconocimiento automatico de voz (transcripcion) en jemer y en habla mixta jemer-ingles y jemer-frances.
- Transcripcion en 14 idiomas adicionales: ingles, frances, aleman, espanol, italiano, portugues, neerlandes, polaco, griego, vietnamita, arabe, coreano, japones y chino.
- Deteccion automatica de idioma cuando se pasa `language=None`.
- Procesamiento de audio por fragmentos con indices de chunk (`audio_chunk_index`) para audios largos.
- Decodificacion greedy optimizada para transcripcion de contenido (letras y marcas, ignorando espacios, puntuacion y mayusculas en la evaluacion).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Subtitulado y transcripcion de contenido en jemer: el modelo transcribe audio jemer y mixto con tasas de error de contenido en torno al 11-16 % en conjuntos de noticias y FLEURS, adecuado para generar subtitulos que luego se revisan.
- Atencion al cliente en Camboya: permite transcribir llamadas o mensajes de voz en jemer y en jemer mezclado con ingles para alimentar sistemas de analisis o agentes conversacionales.
- Investigacion linguistica y preservacion del jemer: facilita la creacion de corpus transcritos de habla coloquial y de code-switching, un recurso escaso para este idioma.
- Transcripcion multilingue en centros de contacto: al cubrir 15 idiomas, un unico modelo puede gestionar audios de clientes en espanol, frances, vietnamita o chino sin cambiar de pipeline.
- Despliegue en GPUs de consumo: con 3,38 GB de pico de memoria para lotes de 16, cabe en tarjetas de gama media y permite transcripcion por lotes en estaciones de trabajo sin GPU de datacenter.
- Procesamiento por lotes de archivos de audio a gran escala: la velocidad de aproximadamente 79x tiempo real en una RTX 3090 permite transcribir horas de audio en minutos.
- Integracion en pipelines de datos: la salida estructurada y el soporte de transformers facilitan incorporar la transcripcion a flujos de analitica, indexacion o busqueda sobre audio.

## Benchmarks y rendimiento

La model card reporta CER de contenido (solo letras y marcas; se ignoran espacios, puntuacion y mayusculas), decodificacion greedy, sobre los mismos clips retenidos para ambos modelos.

| Conjunto de test jemer (clips) | bf16 | 4 bits |
|---|---:|---:|
| FLEURS Khmer test (100) | 11,93 % | 11,54 % |
| Mixto jemer+ingles/frances (300) | 0,45 % | 0,52 % |
| Noticias jemer, grkpp (348) | 16,36 % | 16,33 % |
| khmer10 (10) | 0,65 % | 0,75 % |
| Validacion DDD (300) | 1,87 % | 1,94 % |

| FLEURS test, 100 clips | bf16 | 4 bits |
|---|---:|---:|
| Ingles | 3,32 % | 3,44 % |
| Frances | 1,91 % | 2,06 % |
| Aleman | 1,62 % | 1,63 % |
| Espanol | 1,51 % | 1,48 % |
| Italiano | 3,09 % | 4,58 % |
| Portugues | 3,23 % | 3,31 % |
| Neerlandes | 2,21 % | 2,33 % |
| Polaco | 2,82 % | 2,82 % |
| Griego | 5,41 % | 5,47 % |
| Vietnamita | 4,01 % | 4,76 % |
| Arabe | 2,37 % | 2,44 % |
| Coreano | 5,89 % | 5,87 % |
| Japones | 6,66 % | 6,87 % |
| Chino | 11,74 % | 12,01 % |

La cuantizacion 4 bits se mantiene dentro del ruido respecto a bf16 en casi todos los casos, con la excepcion notable del italiano (3,09 % a 4,58 %) y perdidas menores en vietnamita y japones. En rendimiento, el modelo original alcanza 81x tiempo real en una RTX 3090 y la version 4 bits 79x tiempo real, con un pico de memoria de 3,38 GB frente a 6,15 GB para lotes de 16.

## Requisitos de hardware

- VRAM estimada: 3,38 GB de pico para un lote de 16; los pesos ocupan 1,53 GB.
- GPU recomendadas: NVIDIA RTX 3090 (referencia medida por el autor), RTX 4090, A100, H100; cualquier GPU NVIDIA con al menos 4 GB de VRAM libre.
- Cabe en GPU de consumo: si, incluidas tarjetas de gama media con 6-8 GB de VRAM.
- Requiere GPU NVIDIA para esta variante 4 bits (bitsandbytes); para CPU o runtime C++ usar los GGUF de PsarAI-Transcribe-2B-GGUF con audio.cpp.
- Opciones de despliegue: transformers con bitsandbytes; el autor no documenta vLLM, TGI ni Ollama para esta variante.
- Latencia y throughput: aproximadamente 79x tiempo real en una RTX 3090, practicamente identico al modelo bf16 (81x).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PsarAI-Transcribe-2B-4bit | 2,15 B | 15 (incluye jemer) | Apache-2.0 | safetensors 4 bits | Version cuantizada, 1,53 GB de pesos |
| PsarAI-Transcribe-2B (bf16) | 2,15 B | 15 (incluye jemer) | Apache-2.0 | safetensors bf16 | Modelo base, 4,34 GB de pesos |
| cohere-transcribe-2.0 | no disponible | 14 | Apache-2.0 | no disponible | Modelo original de Cohere en el que se basa el fine-tune |
| Whisper (variantes de ~2 B) | no disponible | multilingue | no disponible | no disponible | Alternativa ASR ampliamente usada; no se dispone de comparacion directa en la informacion |

No se dispone de datos de benchmarks comparativos con Whisper u otros ASR en la informacion proporcionada; la comparacion cuantitativa disponible es unicamente entre la version bf16 y la 4 bits del mismo modelo.

## Limitaciones y advertencias

- La cuantizacion 4 bits degrada la precision en italiano (3,09 % a 4,58 % de CER) y en menor medida en vietnamita y japones; conviene validar en esos idiomas antes de produccion.
- El modelo esta especializado en jemer y code-switching; su rendimiento en idiomas no cubiertos no esta documentado.
- Es un fine-tune independiente, no oficial de Cohere, y no esta afiliado ni respaldado por Cohere.
- Requiere GPU NVIDIA para esta variante; en CPU hay que recurrir a los GGUF.
- La carga puede fallar con el error "Kernels are not available"; en ese caso hay que pasar `use_kernels=False`.
- transformers solo lista los 14 idiomas base, por lo que es necesario anadir "km" manualmente al conjunto de idiomas del procesador.
- No se documentan sesgos especificos ni tasas de alucinacion; como todo ASR, puede producir transcripciones erroneas en audio ruidoso o con acentos no representados.
- La licencia Apache-2.0 permite uso comercial, pero al contener pesos modificados de cohere-transcribe-2.0 conviene revisar las condiciones del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nphearum/PsarAI-Transcribe-2B-4bit
- Modelo base: https://huggingface.co/nphearum/PsarAI-Transcribe-2B
- Variante GGUF: https://huggingface.co/nphearum/PsarAI-Transcribe-2B-GGUF
- Modelo original de Cohere: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio de transformers: https://github.com/huggingface/transformers
