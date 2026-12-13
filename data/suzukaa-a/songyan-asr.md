# Suzukaa-a/songyan-asr

## Resumen

SongyanASR v4.1 es una familia de modelos de reconocimiento automático de voz (ASR) disenada para funcionar en dispositivo (on-device) en las aplicaciones Songyan Keyboard para Android e iOS. La desarrolla el usuario Suzukaa-a y cubre tres idiomas: mandarin (zh), cantonés (yue) y inglés (en), incluyendo acentos regionales del chino y cantonés hablado natural. Se distribuye en tres niveles de tamano (L, M y S) bajo un formato propietario `.syasr`, acompanados de un post-procesador compartido `.sypost` orientado a eliminar alucinaciones en la salida.

La familia emplea una arquitectura descrita por el autor como "Dual-Mode AuT acoustic frontend" con un vocabulario sin perdida de 95.265 tokens compartido entre los tres idiomas. El modelo estrella (tier L) ocupa 1.312 MiB en cuantizacion Q4 y alcanza un 4,55 % de tasa de error de palabra (WER) promedio en FLEURS sobre los tres idiomas; el tier M, recomendado, baja a 567 MiB con un 5,30 % de WER promedio y un RTF de 0,078 sobre 8 hilos.

Su relevancia actual radica en el enfoque de despliegue en movil: modelos por debajo de 1,5 GiB, sin dependencia de la nube, con soporte de streaming, hotwords dinamicas y un post-procesador de 22,3 MiB que el autor presenta como de "cero alucinacion" y con conmutacion instantanea entre modo suavizado y literal. La licencia es GPL-3.0-only, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-Mode AuT acoustic frontend (transformer acustico); post-procesador de 6 capas BiDir RoPE+SwiGLU |
| Parametros totales | no disponible (el autor solo publica tamanos de fichero) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_G32+H_32+ParetoQ (tier L y M); Q3_G32+enc-Q4+emb-Q4 (tier S) |
| Idiomas soportados | chino mandarin (zh), cantonés (yue), ingles (en) |
| Licencia | GPL-3.0-only |
| Formato de pesos | `.syasr` (ASR) y `.sypost` (post-procesador), formatos propietarios |

## Arquitectura y entrenamiento

El autor describe un frontend acustico "Dual-Mode AuT" comun a los tres niveles, con un vocabulario sin perdida de 95.265 tokens compartido entre chino, cantonés e ingles. Los tiers se diferencian en profundidad y anchura: el tier L usa 24+28 capas con FFN de 5120; los tiers M y S usan 18+28 capas con FFN de 3072 y 1792 respectivamente. Todos comparten el post-procesador `songyan_postproc_v1.sypost`, un modelo bidireccional de 6 capas con RoPE y SwiGLU que aplica una decision binaria {KEEP, DELETE} mas normalizacion inversa de texto (L1 ITN).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que todos los modelos base, teachers y corpus de entrenamiento emplean licencias permisivas compatibles con uso comercial (Apache-2.0, MIT, CC-BY, CC0), aunque el modelo resultante se distribuye bajo GPL-3.0-only. Se menciona soporte de streaming y modo on-device como caracteristicas de diseno, asi como hotwords dinamicas con contexto.

## Capacidades

- Reconocimiento de voz en streaming para mandarin, cantonés hablado natural e ingles.
- Cobertura de acentos regionales del chino segun la model card.
- Vocabulario sin perdida compartido de 95.265 tokens entre los tres idiomas.
- Post-procesador `.sypost` con decision {KEEP, DELETE} y normalizacion inversa de texto (ITN).
- Conmutacion instantanea (`0,00 ms`) entre modo suavizado (`<smooth>`) y literal (`<verbatim>`).
- Soporte de hotwords dinamicas con contexto (`<ctx>`), con mejora de acierto del 77,1 % al 89,6 % en el tier L sobre el conjunto de 2026 hotwords.
- Ejecucion on-device en Android e iOS.
- Integracion con el teclado Songyan (IME) y con Rime segun las etiquetas del repositorio.

## Casos de uso

- Dictado por voz en teclados moviles: el tier S (315 MiB) o M (567 MiB) caben en el almacenamiento de un telefono y permiten dictado offline en mandarin, cantonés e ingles sin enviar audio a la nube.
- Transcripcion de reuniones en dispositivos de gama baja: el tier M con RTF de 0,078 sobre 8 hilos permite transcripcion casi en tiempo real en portatiles sin GPU dedicada.
- Subtitulado en streaming de contenido en cantonés: el soporte especifico de cantonés hablado natural y el modo streaming lo hacen adecuado para subtitulado en directo.
- Asistentes de voz con hotwords personalizadas: la mejora del 77,1 % al 89,6 % con contexto permite adaptar el reconocimiento a nombres propios, marcas o jerga de dominio.
- Post-procesado de transcripciones para publicacion: el `.sypost` aplica ITN y elimina alucinaciones, util para generar actas o articulos a partir de audio sin revisar manualmente cada frase.
- Aplicaciones de accesibilidad: reconocimiento de voz on-device para personas con movilidad reducida, sin dependencia de conectividad.
- Sistemas de atencion al cliente en cantonés e ingles: despliegue local para entornos con requisitos de privacidad que impiden enviar audio a servicios externos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (WER sobre FLEURS, 60 utterances por idioma; menores es mejor):

| Metrica | Tier L | Tier M | Tier S |
|---|---|---|---|
| FLEURS cmn (WER) | 3,60 % | 3,81 % | 6,36 % |
| FLEURS yue (WER) | 5,52 % | 6,87 % | 8,78 % |
| FLEURS en (WER) | 4,54 % | 5,22 % | 8,09 % |
| FLEURS promedio (WER) | 4,55 % | 5,30 % | 7,74 % |
| Rumble +5 dB (WER) | 4,40 % | 5,04 % | 8,01 % |
| Silencio (falsos positivos) | 0/30 | 0/30 | 0/30 |
| Hotwords 2026 (0-ctx → ctx) | 77,1 % → 89,6 % | 70,8 % → 83,3 % | 66,7 % → 75,0 % |
| 20 casos smooth + `.sypost` | 18/20 (90,0 %) | 15/20 (75,0 %) | 16/20 (80,0 %) |
| RTF en voz real (8 hilos) | 0,150 | 0,078 | 0,102 |

Post-procesador `.sypost` v1: 62/67 en suite de 67 casos (21/21 en hard-keep, 100 %), 0 % de corrupcion de hotwords, latencia de ~2,8 ms.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR; los datos anteriores son los unicos disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente el tamano del fichero mas overhead de runtime; tier L ~1,3 GiB, tier M ~567 MiB, tier S ~315 MiB, mas 22,3 MiB del `.sypost`.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer con 2 GB o mas de VRAM puede alojar el tier L.
- Cabe en GPU consumer: si, en todas las GPU consumer modernas (RTX 3060 en adelante) e incluso en GPUs integradas para los tiers M y S.
- Despliegue: runtime propietario del proyecto (repositorio GitHub Suzukaa-a/songyan-asr); no se menciona soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTF de 0,150 (L), 0,078 (M) y 0,102 (S) sobre 8 hilos; el `.sypost` anade ~2,8 ms por utterance.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos ASR (Whisper, Parakeet, etc.) ni datos de terceros que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia GPL-3.0-only: cualquier uso comercial o integracion en productos propietarios exige cumplir las obligaciones de copyleft de la GPL.
- Formatos de pesos propietarios (`.syasr`, `.sypost`) y runtime propio: no hay soporte conocido en ecosistemas estandar como Hugging Face Transformers, vLLM o llama.cpp.
- Cobertura limitada a tres idiomas (mandarin, cantonés e ingles); no se documenta soporte de otros idiomas.
- No se publican detalles de datos de entrenamiento, sesgos conocidos ni tasas de alucinacion fuera del post-procesador.
- El modelo tiene 0 descargas y 1 like en Hugging Face en el momento de la ficha, lo que implica ausencia de validacion independiente.
- Los benchmarks son autoinformados por el autor y no han sido replicados por terceros.
- El termino "cero alucinacion" del post-procesador es una afirmacion del autor no verificada de forma independiente.
- No se especifican requisitos minimos de sistema, versiones de Android/iOS soportadas ni latencias en dispositivos reales.

## Enlaces

- Hugging Face: https://huggingface.co/Suzukaa-a/songyan-asr
- Repositorio GitHub (codigo y runtime): https://github.com/Suzukaa-a/songyan-asr
- Checksums SHA-256: https://huggingface.co/Suzukaa-a/songyan-asr/blob/main/SHA256SUMS.txt
- Tier L: https://huggingface.co/Suzukaa-a/songyan-asr/resolve/main/models/songyan_asr_l_1312mb.syasr
- Tier M: https://huggingface.co/Suzukaa-a/songyan-asr/resolve/main/models/songyan_asr_m_567mb.syasr
- Tier S: https://huggingface.co/Suzukaa-a/songyan-asr/resolve/main/models/songyan_asr_s_315mb.syasr
- Post-procesador: https://huggingface.co/Suzukaa-a/songyan-asr/resolve/main/models/songyan_postproc_v1.sypost
