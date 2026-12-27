# Tomd7/whisper-small-phonema-hnf2-qat

## Resumen

Whisper Small 2.5-bit Walsh-Hadamard QAT (`phonema` `.phnz`) es una version fuertemente comprimida de `openai/whisper-small` desarrollada por Tomd7, orientada a reconocimiento automatico del habla (ASR) en dispositivos locales, especialmente Android. El modelo mantiene la arquitectura completa de 12 capas de encoder y 12 de decoder de Whisper Small y conserva las 99 lenguas originales del modelo base, pero reduce el tamano de los pesos de 465,01 MiB en FP16 a 86,65 MiB (una reduccion del 81,4 %; del 52,2 % frente a `ggml-small-q5_1`) mediante cuantizacion consciente del entrenamiento (QAT) a 2,5 bits por peso.

La tecnica clave es `HNF2_32`, que aplica una transformada rapida de Walsh-Hadamard ortonormal de 32 puntos seguida de una proyeccion de escala optima sobre un codebook gaussiano de Lloyd-Max de 2 bits en las 192 capas lineales 2D del modelo, combinada con destilacion de caracteristicas del profesor y perdida KL. El embedding del tokenizer del decoder se mantiene en `Q4_0` congelado durante el QAT para preservar los 51.865 tokens y las 99 lenguas.

Es relevante porque permite ejecutar Whisper Small completo, con deteccion de idioma y multilingue real, en un contenedor Zstd `.phnz` de 86,65 MiB para el motor `phonema` (lenguaje Blood) y la aplicacion Android Chiaro, con un WER de 8,64 % y un CER de 3,35 % en un benchmark bloqueado de Google FLEURS `test` en EN, ES, FR e IT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small: 12 capas de encoder y 12 de decoder) con capas lineales 2D cuantizadas a `HNF2_32` |
| Parametros totales | No disponible de forma explicita; corresponde a los de `openai/whisper-small` (no indicado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `HNF2_32` (2,50 bpw) en las 192 capas lineales 2D; `GGML_TYPE_Q4_0` (4,50 bpw) en `decoder.token_embedding.weight`; `F16` en `positional_embedding`, `conv1`, `conv2`; `F32` en pesos y sesgos de LayerNorm 1D |
| Idiomas soportados | Multilingue: 99 lenguas segun la model card; tags declarados en, it, es, fr, de |
| Licencia | MIT (derivada de `openai/whisper-small`, MIT) |
| Formato de pesos | Contenedor `.phnz` (`"PHNZS01\0"` + longitud sin comprimir en 8 bytes little-endian + trama Zstd); ficheros `ggml` internos con tipos propios (`FTYPE_HNF2_32 = 101`) |
| Tamano | 88,62 MiB en bruto; 86,65 MiB dentro del `.phnz`; repo de 0,1 GB |
| SHA-256 de referencia | `a05eb8842c58bdca3a6f4da218f125b416ea994d469ded594b9182c5a310d25c` |

## Arquitectura y entrenamiento

El modelo conserva la topologia encoder-decoder de `openai/whisper-small` (12 capas de encoder y 12 de decoder) y actua sobre sus 192 capas lineales 2D aplicando `FTYPE_HNF2_32 = 101`, que ocupa 10 bytes por cada 32 pesos (2,50 bpw). Cada bloque de 32 pesos se transforma con una transformada rapida de Walsh-Hadamard ortonormal de 32 puntos y luego se proyecta, con tres iteraciones de escala optima, sobre un codebook gaussiano de Lloyd-Max de 2 bits con niveles `[-1.0, -0.3005, 0.3005, 1.0]`. El embedding del tokenizer del decoder permanece en `Q4_0` congelado durante el QAT para no degradar el vocabulario de 51.865 tokens; los embeddings posicionales y las convoluciones `conv1` y `conv2` se guardan en `F16`, y los pesos y sesgos de LayerNorm 1D en `F32`.

El proceso de entrenamiento se basa en QAT con destilacion de caracteristicas del profesor y perdida KL partiendo de `openai/whisper-small` en FP16. Sin QAT, el modelo a 2,5 bits arranca con un WER de desarrollo del 97,05 % y tras el QAT recupera hasta 8,64 % de WER y 3,35 % de CER en el conjunto de test bloqueado. El contenedor `.phnz` antepone la cabecera `"PHNZS01\0"` y una longitud sin comprimir en 8 bytes little-endian a una trama Zstd estandar que `phonema.load_model` descomprime de forma transparente.

## Capacidades

- Reconocimiento automatico del habla multilingue con 99 lenguas segun la model card, evaluado en EN, ES, FR e IT.
- Deteccion automatica de idioma con 100 % de acierto en el subconjunto de test bloqueado.
- Transcripcion completa con encoder y decoder de Whisper Small sin poda de capas.
- Inferencia en dispositivo (on-device) en Android mediante la aplicacion Chiaro, APK de aproximadamente 1,8 MiB.
- Integracion con el motor `phonema v0.2.0` (lenguaje Blood) mediante `phonema.load_model` y `phonema.transcribe_par`.
- Transparencia de descompresion: el modelo se carga desde el fichero `.phnz` sin paso manual de Zstd.
- Compatibilidad funcional con el pipeline `automatic-speech-recognition` de Hugging Face en cuanto a firma del modelo base.

## Casos de uso

- Transcripcion local en Android: la aplicacion Chiaro ejecuta el modelo de 86,65 MiB en el telefono sin conexion, lo que permite dictado y notas de voz con soporte de EN, ES, FR e IT sin enviar audio a la nube.
- Dictado multilingue en escritorio o movil: al conservar las 99 lenguas de Whisper Small y la deteccion de idioma, el modelo puede transcribir reuniones o audios mezclados sin configurar el idioma manualmente.
- Subtitulado de contenido audiovisual en varios idiomas: el CER de 3,35 % y el WER de 8,64 % en el subconjunto FLEURS hacen viable generar subtitulos con revision humana ligera.
- Integracion en aplicaciones de accesibilidad: el tamano reducido (86,65 MiB) permite preinstalar el modelo en APK o descargarlo bajo demanda en dispositivos con almacenamiento limitado.
- Procesamiento por lotes en entornos con poca memoria: al ocupar un 81,4 % menos que FP16 y un 52,2 % menos que `ggml-small-q5_1`, se pueden servir varias instancias concurrentes en una misma GPU o CPU.
- Prototipos en el ecosistema Blood: mediante `blood pkg add github:tedin7/phonema@v0.2.0 --caps Scheduler` y `phonema.transcribe_par`, se puede integrar ASR en aplicaciones escritas en Blood con planificacion de concurrencia.
- Transcripcion de voz en entornos sin red: la ausencia de dependencia de servicios externos y el contenedor unico `.phnz` simplifican despliegues air-gapped.

## Benchmarks y rendimiento

Evaluacion sobre un subconjunto estratificado bloqueado de 80 clips de Google FLEURS `test` (20 EN / 20 ES / 20 FR / 20 IT, 1.874 palabras habladas, sin solape entre train y test):

| Modelo | Cuantizacion | Tamano bruto | `.phnz` (Zstd) | Delta vs `small-q5_1` | WER | CER | EN | ES | FR | IT |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `openai/whisper-small` (ref GPU) | FP16 | 465,01 MiB | — | — | 5,71 % | 2,36 % | 6,54 % | 2,49 % | 9,15 % | 4,39 % |
| `ggml-small-q5_1` | `Q5_1` (5,5 bpw) | 181,28 MiB | 175,82 MiB | baseline | 7,10 % | 3,68 % | 7,48 % | 3,17 % | 12,33 % | 4,99 % |
| `ggml-small-q4` (zero-shot) | `Q4_0` (4,5 bpw) | 138,72 MiB | 132,41 MiB | -27,0 % | 7,74 % | 3,59 % | 8,18 % | 7,47 % | 8,75 % | 6,59 % |
| `ggml-small-qat-hnf2.phnz` (este modelo) | `HNF2_32` (2,5 bpw) + `Q4_0` emb (QAT) | 88,62 MiB | 86,65 MiB | -52,2 % (-81,4 % vs FP16) | 8,64 % | 3,35 % | 10,75 % | 3,85 % | 14,12 % | 5,59 % |
| `small-hnf3` (zero-shot) | `HNF3_32` (3,5 bpw, sin QAT) | 107,49 MiB | 104,18 MiB | -42,5 % | 14,89 % | 8,18 % | 15,19 % | 6,33 % | 26,24 % | 10,78 % |
| `ggml-base-q5_1` | `Q5_1` (5,5 bpw) | 56,94 MiB | — | -68,6 % | 15,15 % | 5,32 % | 10,75 % | 11,54 % | 21,67 % | 15,57 % |

Otros datos reportados: `HNF2_32` zero-shot arranca con 97,05 % de WER de desarrollo y tras QAT alcanza 8,64 % de WER de test y 3,35 % de CER, mejorando el CER de `small-q5_1` (3,68 %). La deteccion de idioma alcanza el 100 % de acierto en el subconjunto evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; el fichero de pesos ocupa 86,65 MiB en `.phnz` y 88,62 MiB descomprimido, por lo que el grueso del consumo sera de activaciones y buffer de audio.
- GPU recomendadas: no disponibles; el modelo esta orientado a on-device, con despliegue validado en Android.
- GPU de consumo: no se indica compatibilidad especifica con RTX 4090, A100 u H100; la referencia de evaluacion es "ref GPU" para FP16 y el modelo comprimido esta pensado para ejecucion local en movil.
- Opciones de despliegue: aplicacion Android Chiaro v1.1.0+ (APK de aproximadamente 1,8 MiB) y libreria `phonema v0.2.0` en Blood. No se menciona soporte con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.phnz` y el tipo `FTYPE_HNF2_32` son propietarios del ecosistema `phonema`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | WER | CER | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| `openai/whisper-small` (FP16) | FP16 | 465,01 MiB | 5,71 % | 2,36 % | MIT | Hugging Face, ampliamente soportado |
| `ggml-small-q5_1` | `Q5_1` (5,5 bpw) | 181,28 MiB | 7,10 % | 3,68 % | MIT | Hugging Face, ggml/llama.cpp |
| `ggml-small-q4` (zero-shot) | `Q4_0` (4,5 bpw) | 138,72 MiB | 7,74 % | 3,59 % | MIT | Hugging Face, ggml/llama.cpp |
| `small-hnf3` (zero-shot) | `HNF3_32` (3,5 bpw) | 107,49 MiB | 14,89 % | 8,18 % | No disponible | No disponible |
| `ggml-base-q5_1` | `Q5_1` (5,5 bpw) | 56,94 MiB | 15,15 % | 5,32 % | MIT | Hugging Face, ggml/llama.cpp |
| `whisper-small-phonema-hnf2-qat` (este modelo) | `HNF2_32` + `Q4_0` emb (QAT) | 86,65 MiB | 8,64 % | 3,35 % | MIT | Hugging Face y ecosistema `phonema`/Chiaro |

## Limitaciones y advertencias

- El modelo solo es compatible con el formato `.phnz` y el tipo `FTYPE_HNF2_32` de `phonema`; no es un fichero GGUF estandar y requiere `phonema v0.2.0` o Chiaro v1.1.0 para cargarse.
- El WER empeora respecto al FP16 en todos los idiomas, con un salto notable en EN (10,75 % frente a 6,54 %) y FR (14,12 % frente a 9,15 %).
- El benchmark se realizo sobre 80 clips de FLEURS (20 por idioma); el tamano de la muestra es pequeno y no cubre las 99 lenguas declaradas.
- No hay datos publicados sobre sesgos, alucinaciones o rendimiento en audio ruidoso; los riesgos tipicos de Whisper (repeticiones, alucinacion en silencio) no se han cuantificado.
- La medicion utiliza una referencia FP16 en GPU y un subconjunto "estratificado"; conviene revalidar en el dominio de produccion antes de adoptarlo.
- No se indica compatibilidad con los frameworks habituales (vLLM, llama.cpp, TGI) ni requisitos de VRAM; cualquier despliegue fuera de Android o Blood deberia considerarse no soportado.
- Licencia MIT, sin restriccion aparente para uso comercial derivada de la licencia, aunque el modelo base `openai/whisper-small` tambien es MIT.

## Enlaces

- Hugging Face: https://huggingface.co/Tomd7/whisper-small-phonema-hnf2-qat
- Repositorio `phonema` (motor en Blood v0.2.0): https://github.com/tedin7/phonema
- Repositorio Chiaro (APK Android v1.1.0): https://github.com/tedin7/chiaro
- Releases de Chiaro: https://github.com/tedin7/chiaro/releases/latest
- Modelo base: https://huggingface.co/openai/whisper-small
