# Plaguewerks/radiance-ming3-tts-i8a8h-sidecar

## Resumen

Radiance Ming3 TTS i8a8h sidecar es un fichero de pesos cuantizados de 8 bits para el modelo de texto a voz inclusionAI/Ming-3.0-tts-0.5B, empaquetado como sidecar para el motor de inferencia radiance. Lo desarrolla Plaguewerks y se publica con licencia MIT en Hugging Face. El sidecar no es un modelo autonomo: se carga junto al contenedor base en BF16 mediante la directiva `weight-sidecar:` y sustituye las capas lineales del Talker, el cabezal de flujo DiT y el agregador por codigos i8 simetricos en base Walsh-Hadamard de 128 elementos.

La relevancia practica es el ahorro de memoria y la aceleracion en hardware AMD. El fichero ocupa 544 MiB (541,58 MiB) frente a 1,04 GiB del contenedor BF16 para los mismos 160 tensores, con un ahorro de aproximadamente 510 MiB de VRAM y un total de 2,51 GiB en tarjeta. Segun la model card, el autor reporta hasta 13,3 veces tiempo real en una Radeon AI PRO R9700 (gfx1201) con ROCm, frente a 9,37 ms por frame en BF16.

El modelo base es un sistema de sintesis de voz de 0,5B parametros con clonacion de voz zero-shot, que genera audio mono a 44,1 kHz y 16 bits a 12,5 Hz de tasa de frames (3.528 muestras por frame). El sidecar mantiene intactos en BF16 el decodificador y codificador AudioVAE, el cabezal ISTFT, los embeddings, las normalizaciones, el cabezal de parada y el CAM++.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Ming-3.0-tts-0.5B: Talker de 24 capas, cabezal de flujo DiT de 8 bloques y agregador de 8 bloques; el sidecar cuantiza las lineales de esas tres componentes |
| Parametros totales | 0,5B (modelo base); el sidecar contiene 160 tensores lineales cuantizados |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i8 simetrico, group=128, escalas BF16 por (fila, 128-K), transformada Walsh-Hadamard fwht128, regla de busqueda con clamp simetrico |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato del motor radiance); el sidecar requiere el contenedor base `ming3-tts-bf16.rad` |
| Tamano del fichero | 544 MiB (541,58 MiB) en lugar de 1,04 GiB en 160 tensores |
| Audio de salida | 44,1 kHz mono, 16 bits, 12,5 Hz de tasa de frames, 3.528 muestras por frame |
| Error relativo maximo | 7,982e-3, cero tensores rechazados |
| SHA-256 | 0ee4d87ac124ae55abc70cf861cbba10fbc73e1617111264408f4a86ad60e927 |

## Arquitectura y entrenamiento

El modelo base Ming-3.0-tts-0.5B de Inclusion AI (Ant Group) combina un Talker de 24 capas con un cabezal de flujo DiT de 8 bloques y un agregador de 8 bloques, junto a un audio VAE (AudioVAE) que opera a 44,1 kHz. El sidecar cuantiza las lineales `qkv`, `o`, `gate_up`, `down` del Talker, y `qkv`, `o`, `ff0`, `ff2` del DiT y del agregador, todas con dimensiones multiplos exactos de 128. La cuantizacion emplea cuantizacion round-to-nearest sobre codigos i8 simetricos en una base Walsh-Hadamard de 128 elementos, con escalas BF16 por fila y bloque de 128, y una regla de busqueda para minimizar el error.

No hay informacion disponible sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion del corpus ni sobre tecnicas de RLHF o DPO. La innovacion destacable del sidecar es su integracion en radiance como fichero auxiliar: el motor carga los pesos BF16 de las componentes sensibles (AudioVAE, ISTFT, CAM++, embeddings y normas) y los i8 para las lineales, lo que permite ejecutar con un cuello de botella de memoria reducido en RDNA4 manteniendo la calidad del codec de audio. El autor reporta determinismo bit-exacto en PCM entre una y dos lineas concurrentes y transcripcion verbatim 100% identica a BF16 al pasar la salida por `qwen3-asr`.

## Capacidades

- Sintesis de texto a voz a 44,1 kHz mono y 16 bits.
- Clonacion de voz zero-shot a partir de una referencia (el autor reporta pruebas con una referencia de 6,5 s en cache).
- Decodificacion de audio mediante AudioVAE e ISTFT head integrada en el modelo base.
- Ejecucion en AMD RDNA4 con ROCm (gfx1201, Radeon AI PRO R9700) mediante el motor radiance.
- Carga como sidecar de pesos junto a un contenedor BF16, sin reentrenamiento.
- Inferencia por lotes concurrentes con `max-num-seqs: 4` y troceado del vocoder configurable (`voc-chunk: 4`, `voc-chunk-first: 2`).
- No soporta vision, audio de entrada, tool calling ni agentes: es exclusivamente un modelo de TTS.

## Casos de uso

- Atencion al cliente con voz sintetica: el modelo genera respuestas habladas a 44,1 kHz con latencia de primer audio de 36,1 ms en el ejemplo del autor, adecuado para dialogos en tiempo real.
- Clonacion de voz para locuciones personalizadas: con una referencia de 6,5 s el modelo reproduce una voz concreta para anuncios, audiolibros o avisos, sin ajuste fino.
- Avisos y alertas cortos en sistemas embebidos o de borde: un aviso de 2,06 s se genera en 163-170 ms (12,1 veces tiempo real), lo que permite respuestas inmediatas.
- Narracion de contenidos en aplicaciones de lectura: la tasa de frames de 12,5 Hz y la salida a 44,1 kHz permiten streaming por chunks del vocoder.
- Generacion de audio en infraestructura AMD: al estar optimizado para ROCm y RDNA4, encaja en granjas con GPU AMD sin depender de CUDA.
- Prototipado de interfaces de voz con memoria limitada: el sidecar reduce el consumo a 2,51 GiB en tarjeta, lo que permite desplegar en una sola GPU de gama profesional.
- Evaluacion de pipelines ASR/TTS: el autor valida transcripcion con `qwen3-asr` y determinismo bit-exacto, util para pruebas de regresion de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MOS, WER, etc.) en la informacion disponible. Los datos de rendimiento del autor, medidos en una Radeon AI PRO R9700 (gfx1201) con ROCm, son los siguientes:

| Escenario | Duracion/ frames | TTFA (SSE) | Tiempo total | ms/frame | Tiempo real | BF16 (ms/frame) |
|---|---|---|---|---|---|---|
| US_Emma clima | 6,20 s / 78 frames | 36,1 ms | 453,6-467,8 ms | 5,82-6,00 | 13,3x | 9,37 |
| US_Emma alerta corta | 2,06 s / 26 frames | 22,1 ms | 163,4-169,9 ms | 6,28-6,53 | 12,1x | no disponible |
| Clonacion zero-shot (ref. 6,5 s en cache) | no disponible | no disponible | no disponible | 6,21-6,28 | 12,9x | 10,03 |

El autor reporta ademas 100% de coincidencia bit-exacta en SHA-256 del PCM crudo entre una y dos lineas concurrentes, y transcripcion 100% verbatim con `qwen3-asr` frente a BF16. El error relativo maximo de cuantizacion es 7,982e-3 con cero tensores rechazados.

## Requisitos de hardware

- VRAM: el contenedor BF16 mas el sidecar ocupan 2,51 GiB en tarjeta; el sidecar ahorra unos 510 MiB frente a los 1,04 GiB de los mismos 160 tensores en BF16.
- GPU recomendada: Radeon AI PRO R9700 (gfx1201, RDNA4) con ROCm; es el hardware de referencia del autor.
- Compatibilidad: el sidecar esta especificamente adaptado a AMD RDNA4 y ROCm; no hay informacion de soporte en CUDA ni en otras arquitecturas.
- Despliegue: motor radiance con soporte `ming3tts` i8a8h (pull request StillDeadcode/radiance#1934); requiere el contenedor base `ming3-tts-bf16.rad` y la directiva `weight-sidecar:` en `radiance.yaml`.
- Configuracion de servicio: `tp: 1`, `max-num-seqs: 4`, `plugin-options: { ming3tts: { voc-chunk: 4, voc-chunk-first: 2 } }`.
- Latencia y throughput: TTFA de 22,1-36,1 ms y 5,82-6,53 ms por frame, equivalentes a 12,1-13,3 veces tiempo real en la R9700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Radiance Ming3 TTS i8a8h sidecar | 0,5B (base) | no disponible | 12,1-13,3x tiempo real en R9700 (datos del autor) | MIT | Hugging Face, formato `.rad` |
| inclusionAI/Ming-3.0-tts-0.5B (BF16) | 0,5B | no disponible | 9,37-10,03 ms/frame en R9700 | MIT | Hugging Face |
| Otros modelos TTS de 0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El sidecar no funciona de forma autonoma: necesita el contenedor base `ming3-tts-bf16.rad` y una version de radiance con soporte `i8a8h` para `ming3tts`.
- La cuantizacion introduce un error relativo maximo de 7,982e-3 en los pesos; el autor afirma equivalencia verbatim con `qwen3-asr`, pero no hay mediciones de calidad perceptual (MOS) publicadas.
- El soporte esta limitado a AMD RDNA4 y ROCm; no se documenta funcionamiento en NVIDIA, Apple u otras arquitecturas.
- No hay informacion sobre sesgos del modelo base, idiomas soportados ni riesgos de alucinacion en la sintesis de voz.
- La clonacion de voz plantea riesgos de uso indebido (suplantacion, deepfakes); la licencia MIT no impone restricciones de uso etico, por lo que la responsabilidad recae en el integrador.
- El numero de descargas y likes es 0 en el momento de la consulta y el repositorio se creo el 2026-12-29, por lo que no hay validacion externa de la comunidad.
- No se especifican limites de longitud de contexto ni de duracion maxima de audio generado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Plaguewerks/radiance-ming3-tts-i8a8h-sidecar
- Modelo base: https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Pull request con soporte i8a8h: https://codeberg.org/StillDeadcode/radiance/pulls/1934
