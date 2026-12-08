# theoyinbooke/cohere-transcribe-2.0-nano-coreml

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Cohere y Cohere Labs, con 455,9 millones de parametros y licencia Apache 2.0. Esta ficha concreta no es el modelo original, sino una conversion optimizada a Core ML realizada por el usuario theoyinbooke para el proyecto Orttaai, orientada a ejecutarse sobre el Apple Neural Engine (ANE) en macOS 15+ e iOS 18+.

La conversion aplica un esquema de "bucketing" multifuncion con pesos compartidos en INT8: el encoder se divide en tres variantes de duracion (8, 16 y 35 segundos) que comparten pesos, y el decoder emplea un estado persistente (`MLState`) que mantiene las caches K/V en el dispositivo sin copias por token. El resultado son dos artefactos `.mlmodelc`: un encoder de 367 MB y un decoder de 73 MB.

El modelo cubre 14 idiomas con deteccion automatica de lengua y genera marcas de tiempo a nivel de palabra mediante dos cabezas de alineamiento integradas (CTC a 80 ms y fronteras de palabra a 10 ms). Es relevante para desarrolladores que necesitan transcripcion local en el ecosistema Apple, sin dependencia de servidores ni de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR con cross-attention y cabezas de alineamiento CTC (no se detalla la configuracion interna completa) |
| Parametros totales | 455,9 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; el encoder opera en segmentos de audio de 8 s, 16 s y 35 s (T_mel 800, 1600 y 3504; T_enc 100, 200 y 438) |
| Tipos de cuantizacion | INT8 (pesos compartidos entre variantes de bucketing) |
| Idiomas soportados | 14: arabe, chino mandarin, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol y vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc`): encoder `CohereEncoder_int8.mlmodelc` (367 MB) y decoder `CohereDecoder_int8.mlmodelc` (73 MB); repositorio de 0,5 GB |

## Arquitectura y entrenamiento

La model card describe una arquitectura encoder-decoder con cross-attention. El encoder procesa la representacion mel y precalcula una sola vez las claves (con QK-norm) y los valores de las cuatro capas de cross-attention, lo que reduce el coste por paso de decodificacion. Incorpora normalizacion RMSNorm invariante a escala para evitar desbordamientos en FP16 en canales residuales de alta magnitud. El encoder incluye dos cabezas de alineamiento: una CTC de 80 ms con 14.965 clases para marcas de tiempo a nivel de palabra (capa 8) y una cabeza de fronteras de palabra a 10 ms (capa 18).

La optimizacion para Core ML usa un esquema multifuncion con pesos INT8 compartidos: `encode_8s`, `encode_16s` y `encode_35s` en el encoder, y `prefill_8s/16s/35s` mas `decode_8s/16s/35s` en el decoder. El decoder es stateful mediante `MLState`: tanto la cache de self-attention como la de cross-attention permanecen residentes en el dispositivo, con `argmax` codicioso ejecutado en local. El prefill es de un solo paso con un prompt de 6 tokens. No se proporcionan datos sobre el corpus de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en la informacion disponible.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas con deteccion automatica del idioma.
- Dos modos de transcripcion: `clean` y `verbatim`.
- Marcas de tiempo a nivel de palabra mediante cabeza CTC de 80 ms y cabeza de fronteras de palabra de 10 ms.
- Procesamiento por segmentos de audio de 8, 16 o 35 segundos con pesos compartidos.
- Inferencia completamente local sobre Apple Neural Engine, sin envio de audio a servidores.
- Decodificacion codiciosa en dispositivo con caches K/V persistentes.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion de reuniones en local: la variante de 35 segundos permite procesar intervenciones largas manteniendo las caches K/V en `MLState`, lo que evita reenviar contexto al servidor y protege la confidencialidad.
- Subtitulado con marcas de tiempo: las cabezas de alineamiento de 80 ms y 10 ms generan timestamps por palabra, utiles para generar ficheros de subtitulos sincronizados en apps de video.
- Dictado en aplicaciones iOS y macOS: al ejecutarse sobre ANE con un encoder de 367 MB y un decoder de 73 MB, cabe en dispositivos Apple sin GPU dedicada y con consumo energetico bajo.
- Actas de reuniones multilingues: la deteccion automatica de idioma y el soporte de 14 lenguas permiten transcribir conversaciones que alternan idiomas sin configuracion manual.
- Analisis de llamadas de atencion al cliente: el modo `verbatim` conserva muletillas y pausas, util para auditoria de calidad, mientras que `clean` sirve para resumenes.
- Investigacion en lingüistica computacional: la salida con marcas de tiempo y modo verbatim facilita estudios de fonetica y analisis de discurso sobre corpus de audio.
- Accesibilidad: transcripcion en tiempo real de audio para personas con discapacidad auditiva en aplicaciones nativas de Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma: macOS 15+ o iOS 18+ con Apple Neural Engine; el modelo esta compilado como `.mlmodelc` para Core ML.
- Memoria en disco: encoder 367 MB + decoder 73 MB (repositorio de 0,5 GB).
- VRAM: no aplica; el modelo usa memoria unificada y el Neural Engine en lugar de GPU dedicada.
- GPU recomendadas: no aplica; no se ejecuta sobre CUDA ni ROCm.
- Cabe en dispositivos consumer Apple con Neural Engine (iPhone, iPad y Mac con chip Apple Silicon); no se especifican modelos minimos.
- Opciones de despliegue: Core ML en apps nativas; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Core ML, esta ficha) | 455,9 M | 14 | Core ML INT8 | Apache 2.0 | Optimizado para ANE, stateful, marcas de tiempo |
| CohereLabs/cohere-transcribe-2.0-nano | 455,9 M | 14 | no disponible | Apache 2.0 | Modelo base original; formato y backend no detallados |
| Whisper large-v3 | no disponible en la informacion | no disponible | no disponible | no disponible | Alternativa ASR ampliamente usada; sin datos comparativos en esta ficha |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Esta ficha corresponde a una conversion de terceros, no al modelo oficial de Cohere; la calidad puede diferir del original.
- Solo funciona en el ecosistema Apple (Core ML, macOS 15+, iOS 18+); no es portable a Linux, Windows ni GPU NVIDIA.
- La cuantizacion INT8 y el esquema de pesos compartidos pueden introducir perdida de precision frente al modelo base en FP16.
- La ventana de audio esta acotada a segmentos de 8, 16 o 35 segundos; audios mas largos requieren troceado y gestion de fronteras.
- No se documentan sesgos conocidos ni tasas de alucinacion; en ASR los errores tipicos incluyen nombres propios, ruido de fondo y acentos no representados en el entrenamiento.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria.
- Aunque la licencia es Apache 2.0, conviene verificar los terminos del modelo base CohereLabs antes de uso comercial.
- No se especifican requisitos minimos de dispositivo ni consumo energetico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theoyinbooke/cohere-transcribe-2.0-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Proyecto Orttaai: https://github.com/theoyinbooke/orttaai
