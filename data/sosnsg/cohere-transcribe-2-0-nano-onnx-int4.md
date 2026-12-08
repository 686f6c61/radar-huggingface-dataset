# sosnsg/cohere-transcribe-2.0-nano-onnx-int4

## Resumen

Cohere Transcribe 2.0 Nano ONNX INT4 es una version cuantizada a 4 bits mixtos del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano (456M parametros, licencia Apache-2.0), publicada por el usuario sosnsg. El objetivo es reducir el peso del modelo para inferencia en CPU y dispositivos moviles manteniendo la precision del original. El resultado ocupa 345 MB frente a los 723 MB de la variante int8 de referencia, con una perdida de precision marginal en coreano (CER del 5,20 % frente al 5,13 % del int8).

La arquitectura subyacente es un modelo encoder-decoder (transformer) para transcripcion de voz, exportado a ONNX Runtime y cuantizado una sola vez desde los pesos bf16 originales. La cuantizacion es simetrica, en bloques de 32, usando los operadores `MatMulNBits` y `GatherBlockQuantized` de ONNX Runtime. El modelo soporta 14 idiomas y esta pensado para despliegues de baja latencia y bajo consumo de memoria en entornos sin GPU.

La relevancia actual radica en que permite ejecutar un sistema ASR multilingue de calidad razonable en hardware modesto (CPU de portatil, moviles), con un consumo maximo de memoria de 835 MB. Es una opcion practica para aplicaciones de transcripcion en el borde (edge) donde no se dispone de aceleradores dedicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (ASR), exportado a ONNX |
| Parametros totales | 456M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 35 segundos de audio por inferencia; 512 tokens incluyendo prompt |
| Tipos de cuantizacion | INT4 mixto (simetrico, bloques de 32) con capas en INT8 y FP32 |
| Idiomas soportados | ko, en, ja, zh, de, fr, es, it, pt, nl, pl, el, vi, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`preprocessor.onnx`, `encoder.int4.onnx`, `decoder.int4.onnx`, `vocab.txt`) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR encoder-decoder de 456M parametros. La version ONNX separa el pipeline en tres grafos: un preprocesador que convierte la forma de onda de 16 kHz mono a caracteristicas, un encoder que produce las claves y valores de atencion cruzada (`cross_k`, `cross_v`) y las marcas de inicio de palabra (`word_starts`), y un decoder autorregresivo que genera tokens con cache KV (`past_k`, `past_v`, `present_k`, `present_v`).

La cuantizacion se aplico una unica vez desde los pesos bf16 originales. Se cuantizaron a 4 bits la mayoria de las capas lineales del encoder y decoder, las convoluciones pointwise del encoder y los embeddings de tokens del decoder. Se mantuvieron en 8 bits las capas lineales de subsampling, las capas 0, 1, 22 y 23 del encoder y las capas 0 y 1 del decoder, porque cuantizarlas a 4 bits provocaba fallos que hacian perder frases completas. Permanecen en FP32 las convoluciones pequenas (subsampling 1x1, head de limites de palabra), las normalizaciones y los sesgos. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Transcripcion automatica del habla (ASR) en 14 idiomas: coreano, ingles, japones, chino, aleman, frances, espanol, italiano, portugues, neerlandes, polaco, griego, vietnamita y arabe.
- Generacion de transcripciones con puntuacion y mayusculas (token de prompt `<|pnc|>`).
- Modo verbatim (token `<|verbatim|>`) para transcripcion literal.
- Segmentacion por VAD externa (el autor uso silero VAD) para procesar audio largo en fragmentos de hasta 35 segundos.
- Inferencia en CPU mediante ONNX Runtime 1.28.
- No se menciona soporte de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion en dispositivos moviles: el modelo ocupa 345 MB y requiere 835 MB de memoria maxima, por lo que puede ejecutarse en telefonos de gama media sin GPU dedicada.
- Subtitulado offline de reuniones y entrevistas: procesando el audio en fragmentos de hasta 35 segundos con VAD, se obtienen transcripciones multilingues en un portatil convencional.
- Atencion al cliente con voz: integracion en pipelines de IVR o asistentes telefonicos que necesitan transcribir la intervencion del usuario en tiempo real en CPU.
- Herramientas de accesibilidad: generacion de subtitulos en directo para personas con discapacidad auditiva en aplicaciones de escritorio sin acelerador.
- Procesamiento por lotes en servidores sin GPU: transcripcion de archivos de audio en cola usando ONNX Runtime en contenedores ligeros.
- Investigacion en ASR multilingue de bajo coste: punto de partida para experimentos de cuantizacion o ajuste fino en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados de caracter de error (CER) en coreano segun la model card, sobre FLEURS ko_kr (382 frases) y Zeroth Korean (457 frases), 839 frases en total, con normalizacion NFKC, eliminacion de simbolos no alfanumericos, minusculas en latin y sin contar espacios:

| Version | Tamano | Total | FLEURS | Zeroth | 650 frases sin numeros |
|---|---:|---:|---:|---:|---:|
| AugmentedHearing int8 | 723 MB | 5,13 % | 5,31 % | 4,96 % | 3,62 % |
| Esta version (INT4 mixto) | 345 MB | 5,20 % | 5,49 % | 4,95 % | 3,71 % |

Notas del autor: el ground truth de Zeroth escribe los numeros en hangul y el modelo los emite en cifras arabigas, lo que infla el error; la columna "sin numeros" filtra esas frases. Sin segmentar con VAD, ambos modelos mejoran alrededor de 0,3 puntos porcentuales (int8: 4,85 %; esta version: 4,94 %). La velocidad en CPU es igual a la del int8, y la memoria maxima baja de 1171 MB a 835 MB. No se han publicado resultados de benchmarks para otros idiomas ni para tareas distintas del coreano.

## Requisitos de hardware

- VRAM estimada: no aplica para GPU; el modelo esta pensado para CPU. Memoria maxima en CPU: 835 MB.
- GPU recomendadas: no se especifican; el autor valido en CPU con ONNX Runtime 1.28.
- Cabe en GPU de consumo: si, aunque no es el objetivo; cualquier GPU con mas de 1 GB de memoria podria ejecutarlo via ONNX Runtime con provider CUDA, aunque no se han publicado mediciones.
- Opciones de despliegue: ONNX Runtime (CPU), con los grafos `preprocessor.onnx`, `encoder.int4.onnx` y `decoder.int4.onnx`; requiere gestion manual del cache KV y del prompt.
- Latencia y throughput: no disponibles numericamente; el autor indica que la velocidad en CPU es igual a la del int8 de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tamano |
|---|---|---|---|---|---|
| sosnsg/cohere-transcribe-2.0-nano-onnx-int4 | 456M | 35 s / 512 tokens | 14 | Apache-2.0 | 345 MB |
| AugmentedHearing/cohere-transcribe-2.0-nano-onnx (int8) | 456M | 35 s / 512 tokens | 14 | Apache-2.0 | 723 MB |
| CohereLabs/cohere-transcribe-2.0-nano (bf16) | 456M | 35 s / 512 tokens | 14 | Apache-2.0 | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se han publicado mediciones de precision en coreano; el rendimiento en los otros 13 idiomas no esta documentado.
- La cuantizacion a 4 bits provoca fallos (perdida de frases completas) en determinadas capas, por lo que se mantuvieron en 8 bits; no se garantiza que otras combinaciones de audio no sufran degradaciones similares.
- El modelo esta limitado a fragmentos de audio de hasta 35 segundos y 512 tokens; es necesario segmentar con VAD para audio mas largo.
- La gestion del cache KV y del prompt es manual, lo que anade complejidad de integracion frente a frameworks de alto nivel.
- Riesgo de alucinacion en audio con ruido o habla solapada no cuantificado.
- Sesgos linguisticos y de dominio no documentados.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo cuantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sosnsg/cohere-transcribe-2.0-nano-onnx-int4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Version int8 de referencia: https://huggingface.co/AugmentedHearing/cohere-transcribe-2.0-nano-onnx
