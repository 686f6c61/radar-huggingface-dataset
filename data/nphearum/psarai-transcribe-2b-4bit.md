# nphearum/PsarAI-Transcribe-2B-4bit

## Resumen

PsarAI-Transcribe-2B-4bit es una versión cuantizada a 4 bits (bitsandbytes NF4 con doble cuantización) del modelo PsarAI-Transcribe-2B, un reconocedor de voz automático (ASR) de 2.000 millones de parámetros desarrollado por el usuario nphearum. El modelo está especializado en jemer (khmer), incluyendo habla mixta jemer-inglés y jemer-francés, y conserva además las 14 lenguas del modelo base CohereLabs/cohere-transcribe-2.0 del que deriva. No es un modelo oficial de Cohere, sino un ajuste fino independiente.

La relevancia de esta versión radica en su eficiencia: reduce el tamaño de los pesos de 4,34 GB (bf16) a 1,53 GB, y la memoria GPU máxima con un lote de 16 audios pasa de 6,15 GB a 3,38 GB, manteniendo una precisión prácticamente idéntica (CER de 11,54 % frente a 11,93 % en FLEURS jemer) y una velocidad de 79x tiempo real en una RTX 3090. Esto permite desplegar transcripción multilingüe de calidad en GPUs de consumo.

Arquitectónicamente es un modelo encoder-decoder de tipo transformer (etiqueta `cohere_asr_v2`) con capas de encoder y decoder cuantizadas a NF4, mientras que la proyección de salida, el proyector encoder-decoder y la cabeza de alineamiento permanecen en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (cohere_asr_v2) |
| Parametros totales | 2B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes); capas de computo en bf16 |
| Idiomas soportados | km, en, fr, de, es, it, pt, nl, pl, el, vi, ar, ko, ja, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,6 GB); version GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura encoder-decoder de `cohere_asr_v2`, con capas de encoder y decoder cuantizadas a NF4 con doble cuantización y cómputo en bf16. La proyección de salida, el proyector encoder-decoder y la cabeza de alineamiento se mantienen en bf16 para preservar la precisión. El modelo base es un ajuste fino independiente de CohereLabs/cohere-transcribe-2.0, especializado en jemer y en habla con cambio de código (code-switching) jemer-inglés y jemer-francés.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; la model card remite a la ficha del modelo base PsarAI-Transcribe-2B para esa información. La cuantización se aplicó con bitsandbytes y requiere una GPU NVIDIA para su ejecución.

## Capacidades

- Reconocimiento automático de voz (ASR) en jemer, incluido habla mixta jemer-inglés y jemer-francés.
- Transcripción en 14 lenguas adicionales: inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, vietnamita, árabe, coreano, japonés y chino.
- Detección automática de idioma cuando se pasa `language=None`.
- Manejo de cambio de código dentro de una misma locución.
- Salida con puntuación y mayúsculas (aunque la evaluación CER las ignora).
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio generativo: es un modelo exclusivamente de transcripción.

## Casos de uso

- Transcripción de contenido en jemer para medios y noticias: el modelo alcanza un CER de 16,33 % en el conjunto de noticias jemer grkpp (348 clips), adecuado para indexación y búsqueda de archivo audiovisual.
- Subtitulado de vídeos con habla mixta jemer-inglés o jemer-francés: con un CER de 0,52 % en 300 clips mixtos, es apto para generar subtítulos en contenido bilingüe.
- Atención al cliente en jemer: transcripción de llamadas o mensajes de voz con memoria GPU de solo 3,38 GB para lotes de 16, desplegable en GPUs de consumo.
- Pipelines de transcripción multilingüe: cubre 15 idiomas con un único modelo, útil para plataformas que reciben audio en varias lenguas sin gestionar modelos separados.
- Procesamiento por lotes de alto rendimiento: a 79x tiempo real en una RTX 3090, permite transcribir horas de audio en minutos en un solo equipo.
- Integración en aplicaciones de accesibilidad: transcripción de voz a texto en tiempo casi real para usuarios de jemer, con requisitos de hardware modestos.
- Archivado y digitalización de grabaciones históricas: el modelo base y su versión 4-bit permiten procesar grandes volúmenes de audio con coste reducido.

## Benchmarks y rendimiento

Content CER (solo letras y marcas; espacios, puntuación y mayúsculas ignorados), decodificación greedy, mismos clips retenidos para ambos modelos.

| Conjunto de prueba jemer (clips) | bf16 | 4-bit |
|---|---:|---:|
| FLEURS Khmer test (100) | 11,93 % | 11,54 % |
| Mixto jemer+inglés/francés (300) | 0,45 % | 0,52 % |
| Noticias jemer, grkpp (348) | 16,36 % | 16,33 % |
| khmer10 (10) | 0,65 % | 0,75 % |
| DDD validation (300) | 1,87 % | 1,94 % |

| FLEURS test, 100 clips | bf16 | 4-bit |
|---|---:|---:|
| Inglés | 3,32 % | 3,44 % |
| Francés | 1,91 % | 2,06 % |
| Alemán | 1,62 % | 1,63 % |
| Español | 1,51 % | 1,48 % |
| Italiano | 3,09 % | 4,58 % |
| Portugués | 3,23 % | 3,31 % |
| Neerlandés | 2,21 % | 2,33 % |
| Polaco | 2,82 % | 2,82 % |
| Griego | 5,41 % | 5,47 % |
| Vietnamita | 4,01 % | 4,76 % |
| Árabe | 2,37 % | 2,44 % |
| Coreano | 5,89 % | 5,87 % |
| Japonés | 6,66 % | 6,87 % |
| Chino | 11,74 % | 12,01 % |

La cuantización a 4 bits queda dentro del ruido respecto a bf16 en casi todos los casos, salvo en italiano (3,1 % a 4,6 %) y pequeñas pérdidas en vietnamita y japonés.

## Requisitos de hardware

- Memoria GPU máxima: 3,38 GB con lote de 16 (frente a 6,15 GB en bf16).
- Tamaño de pesos: 1,53 GB en disco (frente a 4,34 GB en bf16).
- Requiere GPU NVIDIA (bitsandbytes); para CPU o runtime en C++ existen ficheros GGUF en el repositorio PsarAI-Transcribe-2B-GGUF (audio.cpp).
- Velocidad: 79x tiempo real en una RTX 3090 (81x en bf16).
- Cabe en GPUs de consumo con al menos 4 GB de VRAM efectiva para inferencia.
- Despliegue vía transformers con bitsandbytes; no se documentan opciones como vLLM, TGI u Ollama en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER jemer (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PsarAI-Transcribe-2B-4bit | 2B (cuantizado 4-bit) | No disponible | 11,54 % | Apache-2.0 | Hugging Face |
| PsarAI-Transcribe-2B (bf16) | 2B | No disponible | 11,93 % | Apache-2.0 | Hugging Face |
| cohere-transcribe-2.0 | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se han publicado comparativas con otros modelos ASR en la información disponible.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdidas notables en italiano (CER 4,58 % frente a 3,09 %) y ligeras en vietnamita y japonés.
- El modelo comete algún error adicional frente a bf16: en la muestra jemer escribe una `r` latina en lugar del carácter jemer correcto.
- Es un ajuste fino independiente, no un modelo oficial de Cohere; no está afiliado ni respaldado por Cohere.
- Requiere GPU NVIDIA para la versión bitsandbytes; para CPU hay que usar los GGUF del repositorio separado.
- Si la carga falla con "Kernels are not available", hay que pasar `use_kernels=False` a `from_pretrained`.
- Para usar jemer, transformers solo lista las 14 lenguas base, por lo que hay que añadir "km" manualmente a `processing_cohere_asr_v2.LANGUAGES`.
- Riesgo de alucinación en audio de baja calidad o ruidoso; no se documentan sesgos específicos.
- Licencia Apache-2.0, permisiva para uso comercial, pero los pesos derivan de cohere-transcribe-2.0 y se distribuyen como pesos cuantizados y modificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nphearum/PsarAI-Transcribe-2B-4bit
- Modelo base: https://huggingface.co/nphearum/PsarAI-Transcribe-2B
- Versión GGUF: https://huggingface.co/nphearum/PsarAI-Transcribe-2B-GGUF
- Modelo original de Cohere: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio de transformers: https://github.com/huggingface/transformers
