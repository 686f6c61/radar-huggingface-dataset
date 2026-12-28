# TeamIDE/Qwen3-ASR-1.7B-Moltra

## Resumen

TeamIDE/Qwen3-ASR-1.7B-Moltra es una build empaquetada del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B de Alibaba Cloud, orientada a ejecucion local en equipos modestos. No introduce cambios en los pesos: los 707 tensores del GGUF son byte a byte identicos a los safetensors originales, con el `lm_head` atado al embedding y almacenado una sola vez. El paquete se distribuye como un unico archivo sin perdida en formato Ingot (`.ingot`) que se decodifica exactamente al GGUF BF16 de 4.082.084.384 bytes.

El objetivo declarado es sencillo: disponer de ASR de codigo abierto ejecutable en una die de NVIDIA Tesla K80 o en la CPU de un Mac, sin GPU moderna. Moltra lee el `.ingot` directamente y ejecuta el decodificador en BF16 con el encoder en SGEMM a precision f32.

Es relevante como referencia practica de despliegue: el autor publica mediciones propias sobre subconjuntos de 500 enunciados de LibriSpeech test-clean y test-other, con WER de 1,60 / 3,60 y un factor de tiempo real de 0,40–0,50 en K80 y 0,43–0,68 en un Apple M4 de 4 hilos. Se trata, por tanto, de una ficha tecnica de reproduccion y verificacion de integridad (SHA-256 por archivo) mas que de un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR de Qwen3 (familia Qwen3-ASR); el autor no detalla la arquitectura interna en la model card |
| Parametros totales | 1,7B (denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 unicamente (el archivo `.ingot` contiene los pesos BF16 sin perdida; no se publican cuantizaciones GGUF inferiores) |
| Idiomas soportados | no disponible (la model card no enumera idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF BF16 empaquetado en Ingot (`.gguf.ingot`); original en safetensors (`model-00001-of-00002`, `model-00002-of-00002`) |

Datos de integridad aportados: `.ingot` de 2.691.515.352 bytes, SHA-256 `6a494690bfc6c5676408f2f076784f62a3d9c4b87ae6e61665e812858e330335`; GGUF decodificado de 4.082.084.384 bytes, SHA-256 `ce407a879f52635b4958e927576e180773fb1acf43150487c05c7feb2c0f105d`; revision del base `7278e1e70fe206f11671096ffdd38061171dd6e5`; 707 tensores.

## Arquitectura y entrenamiento

La conversion la realizo TeamIDE con `moltra-convert qwen3-asr` sobre la revision indicada del checkpoint Qwen/Qwen3-ASR-1.7B. El resultado es un unico GGUF BF16 con encabezado `lm_head` atado al embedding, empaquetado despues en el contenedor Ingot, que comprime sin perdida los bytes del GGUF. No hay cambios de pesos, reentrenamiento ni fine-tuning: la model card indica explicitamente que los pesos son los del modelo original y lista las rutas de checksum de los dos safetensors de origen para verificarlo.

En ejecucion, la ruta de inferencia del autor combina un decodificador en BF16 con un encoder calculado mediante SGEMM en f32, tanto sobre una die de Tesla K80 como sobre CPU (Apple M4, Accelerate, 4 hilos). La ruta de CPU se valido frente a llama.cpp clip a clip: 19 de 20 transcripciones fueron identicas y la unica diferencia se atribuye a un empate casi exacto entre tokens. La model card no detalla la composicion del dataset de entrenamiento del modelo base, el numero de tokens ni si se aplico RLHF o DPO, por lo que esos datos figuran como no disponibles.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de voz a texto) en ingle, segun las pruebas sobre LibriSpeech test-clean y test-other.
- Ejecucion local sin GPU moderna: una die de Tesla K80 o la CPU de un Mac con Accelerate.
- Preservacion exacta de los pesos del modelo base (verificable por SHA-256 de los safetensors, del GGUF y del `.ingot`).
- Almacenamiento sin perdida en un unico archivo Ingot de 2,7 GB frente a los 4,1 GB del GGUF BF16.
- El autor llama la atencion sobre una etiqueta de la model card no verificada en esta ficha.
- Soporte de tool calling, agentes, modo de razonamiento, vision y audio: no disponible en la informacion proporcionada. El modelo es exclusivamente ASR.

## Casos de uso

- Transcripcion de podcasts y grabaciones largas en servidores antiguos con GPU Tesla K80: el factor de tiempo real medido de 0,40–0,50 implica procesar audio mas rapido que en tiempo real en una sola die, sin necesidad de GPUs con tensor cores.
- Subtitulado en local en portatiles Mac con Apple Silicon: con un RTF de 0,43–0,68 en un M4 de 4 hilos, es viable transcribir entrevistas y reuniones directamente en el equipo sin enviar audio a la nube.
- Arquitectura de privacidad por diseno en sanidad o legal: al ejecutarse en local con un unico archivo BF16 verificable por hashes, evita la exfiltracion de grabaciones sensibles a servicios externos.
- Pipelines de investigacion reproducible en ASR: los checksums de `.ingot`, GGUF y safetensors permiten fijar la version exacta de los pesos y reproducir resultados de WER sobre LibriSpeech.
- Evaluacion de modelos de reconocimiento del habla sobre datasets academicos: el WER de 1,60 en test-clean y 3,60 en test-other con decodificacion greedy sirve como referencia comparativa frente a llama.cpp y al informe publicado por Qwen.
- Archivado de audio con almacenamiento limitado: el `.ingot` ocupa 2.691.515.352 bytes frente a 4.082.084.384 del GGUF, una reduccion aproximada del 34 % sin perdida.
- Prototipado de aplicaciones de voz en entornos con hardware restringido: usar la ruta CPU de Moltra como linea base antes de escalar a GPUs de datacenter.

## Benchmarks y rendimiento

Mediciones publicadas por el autor, sobre subconjuntos de 500 enunciados de LibriSpeech test-clean y test-other, decodificacion greedy (25-28 de diciembre de 2026):

| Plataforma | WER clean | WER other | RTF p50 / p95 (clean) | RTF p50 / p95 (other) |
|---|---|---|---|---|
| Una die de Tesla K80 (decoder BF16, encoder SGEMM f32) | 1,60 | 3,60 | 0,40 / 0,50 | 0,39 / 0,48 |
| Apple M4 CPU, 4 hilos, Accelerate | 1,60 | 3,60 | 0,43 / 0,68 | 0,49 / 0,89 (Mac con carga) |
| Referencia: llama.cpp BF16 (CPU) | 1,65 | 3,56 | no disponible | no disponible |
| Publicado por Qwen (test sets completos) | 1,63 | 3,38 | no disponible | no disponible |

## Requisitos de hardware

- Memoria: el GGUF BF16 ocupa 4,1 GB; el `.ingot` en disco, 2,7 GB. Con los pesos BF16 completos en memoria, se necesita del orden de 4 GB de VRAM o RAM mas el margen del encoder y el buffer de audio.
- GPU probada: NVIDIA Tesla K80 (una die), con el decodificador en BF16 y el encoder en SGEMM f32. No se publican mediciones en A100, H100 ni RTX 4090.
- CPU probada: Apple M4 con 4 hilos y la libreria Accelerate. No se indican otros procesadores.
- GPU de consumo: no hay datos; el modelo exige precision BF16 y no se publican cuantizaciones inferiores que permitan encajar en GPUs de gama media.
- Opciones de despliegue: Moltra, el runtime que lee el `.ingot` directamente (`https://github.com/dcherrera/Moltra`); el GGUF decodificado es compatible con llama.cpp, y la model card referencia su ruta BF16 en CPU como comparacion.
- Latencia y throughput: RTF mediano de 0,39–0,50 en K80 y de 0,43–0,68 en M4 bajo carga (p95 hasta 0,89). No se aportan cifras de throughput en tokens por segundo ni de latencia absoluta por enunciado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TeamIDE/Qwen3-ASR-1.7B-Moltra | 1,7B, BF16 | no disponible | WER 1,60 / 3,60 (LibriSpeech, 500 utt.) | Apache 2.0 | Hugging Face, Ingot + GGUF |
| Qwen/Qwen3-ASR-1.7B (original) | 1,7B | no disponible | WER publicado 1,63 / 3,38 (test completos) | Apache 2.0 | Hugging Face, safetensors |
| llama.cpp BF16 (referencia del autor) | 1,7B | no disponible | WER 1,65 / 3,56 (mismos subconjuntos) | Apache 2.0 | GGUF |

Fuera del propio modelo base y de la ruta de llama.cpp, la informacion proporcionada no incluye otros modelos comparables de ASR, por lo que no se dispone de comparativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ambito funcional: es un modelo de ASR, no un LLM conversacional. No hay evidencia en la informacion disponible sobre tool calling, agentes, razonamiento multi-paso, vision ni modo de razonamiento.
- Idiomas: el autor no enumera los idiomas soportados; las unicas evaluaciones publicadas son sobre LibriSpeech, en ingles.
- Sin cuantizaciones publicadas: solo existe la ruta BF16, lo que fija un minimo de aproximadamente 4 GB de memoria y descarta GPUs de consumo con poca VRAM.
- Licencia: Apache 2.0, la misma del modelo base; no se declaran restricciones adicionales para uso comercial. El autor indica que los pesos son los originales de Alibaba Cloud, con copyright del equipo Qwen.
- Datos de despliegue limitados: solo se han publicado mediciones en Tesla K80 y Apple M4; el rendimiento en GPUs modernas (A100, H100, RTX 4090) no esta documentado.
- Reputacion del paquete: el repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que la adopcion de terceros aun no esta contrastada pese a la publicacion de hashes.
- WER ligeramente superior al publicado por Qwen en test-other (3,60 frente a 3,38), atribuible a evaluar un subconjunto de 500 enunciados y a la decodificacion greedy.
- Riesgo de alucinacion en ASR: no se aportan datos sobre comportamiento en audio ruidoso, acentos no ingleses ni segmentos sin habla.
- Etiquetas de razonamiento: la informacion disponible no menciona etiquetas think ni modo de pensamiento para este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeamIDE/Qwen3-ASR-1.7B-Moltra
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Runtime Moltra: https://github.com/dcherrera/Moltra
- Formato Ingot: https://github.com/dcherrera/Ingot
