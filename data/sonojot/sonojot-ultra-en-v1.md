# SonoJot/sonojot-ultra-en-v1

## Resumen

SonoJot Ultra EN v1 es una versión cuantizada y optimizada para inferencia local del modelo Qwen3-ASR-1.7B, un sistema de reconocimiento automático del habla (ASR) basado en un LLM de audio. Lo desarrolla SonoJot, un proyecto independiente que publica variantes comprimidas y recetas de decodificación sobre modelos base de terceros. El modelo resuelve el problema de ejecutar ASR de calidad cercana a BF16 en hardware de consumo: reduce el peso original de unos 3,8 GB en BF16 a 1.370,6 MB mediante cuantización Gram-GPTQ de 4 bits y un recorte de vocabulario inglés.

La relevancia actual reside en su relación precisión/tamaño: según el autor, mantiene un WER muy próximo al modelo base (12,66 % frente a 12,63 % en EDACC; 4,73 % frente a 4,70 % en FLEURS-EN) ocupando aproximadamente un tercio del espacio. Además, el autor publica una receta complementaria, CTC-Rescore-Ultra, que combina este modelo con sonojot-desktop-en-v1 para mejorar el WER a costa de un pequeño empeoramiento en FLEURS.

Arquitectónicamente hereda el diseño speech-LLM de Qwen3-ASR: un encoder de audio (AuT) conectado mediante un proyector a un decoder tipo transformer. El modelo es monolingüe inglés, con licencia Apache-2.0 y formato de pesos safetensors compatible con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech-LLM (encoder de audio AuT + proyector + decoder transformer), derivada de Qwen3-ASR-1.7B |
| Parametros totales | 1.274.487.562 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ int4 (bloque 32, esquema g2_gptq4_b32), embeddings INT8, encoder de audio INT8, proyector y normas en BF16; tag adicional 8-bit |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint Qwen/Qwen3-ASR-1.7B-hf, que combina un encoder de audio con un decoder de lenguaje. La variante de SonoJot aplica un esquema de cuantización híbrido: embeddings de 80.010 filas en INT8 tras un recorte de vocabulario específico para inglés, encoder AuT en INT8, decoder LLM en 4 bits con GPTQ por bloques de 32 y proyector y normas en BF16. El recorte de vocabulario y la calibración se realizaron con 128 clips públicos de licencias permisivas (Apache-2.0, CC-BY, CC0), sin fuga de datos de los benchmarks de evaluación.

No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base ni si hubo fases de RLHF o DPO. La innovación principal no está en el entrenamiento sino en la compresión y en la receta de decodificación: el autor documenta una técnica de rescoring CTC sin entrenamiento (CTC-Rescore-Ultra) que aplica la puntuación forward CTC de sonojot-desktop-en-v1 sobre las hipótesis Beam-4 del modelo, y una preparación para decodificación especulativa exacta con un draft model que reporta una aceleración de verificación en GPU de 3,06× (3,78 tokens por paso) con paridad de tokens del 98-99 %.

## Capacidades

- Reconocimiento automático del habla en inglés con puntuación, mayúsculas y normalización inversa de texto (ITN) nativas; el autor reporta un 85,3 % de ITN bruto en FLEURS.
- Transcripción de audio de dominio general, reuniones (AMI), voz telefónica y acentos (EDACC).
- Decodificación por haz (Beam-4) y modo standalone.
- Receta de rescoring CTC combinada con un segundo modelo para reducir WER.
- Compatible con decodificación especulativa exacta usando un modelo draft.
- Integración con la librería transformers y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción local de reuniones: el modelo cubre los conjuntos AMI-IHM y AMI-SDM con WER de 10,07 % y 29,28 % en modo standalone, adecuado para actas automáticas en equipos con GPU de consumo.
- Subtitulado y postproducción de vídeo en inglés: la puntuación y el casing nativos reducen el postprocesado necesario antes de generar subtítulos.
- Dictado y notas de voz en aplicaciones de escritorio: el paquete de 1,37 GB y los 3,54 GiB de VRAM pico permiten integrarlo en apps locales sin depender de la nube.
- Procesamiento por lotes de archivos de audio: el rendimiento reportado de 40,3× tiempo real en GPU permite transcribir grandes volúmenes en servidores modestos.
- Investigación en ASR y cuantización: sirve como referencia reproducible de cuantización GPTQ sobre un speech-LLM, con receta de calibración pública documentada.
- Evaluación de pipelines de decodificación: la receta CTC-Rescore y el modo especulativo permiten experimentar con estrategias de rescoring y aceleración sin reentrenar.
- Transcripción de audio con acentos: el conjunto EDACC-500 (WER de 12,14 % en modo paired) lo hace útil para material con acento no estándar, aunque con mayor tasa de error.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| WER OpenASR-7 medio, standalone g2 | 6,08 % |
| WER OpenASR-7 medio, paired CTC-Rescore-Ultra | 5,65 % |
| WER EDACC-500 con acento, paired | 12,14 % |
| WER FLEURS-EN, standalone g2 | 4,73 % |

Desglose por conjunto (WER %, menor es mejor), según la model card:

| Configuracion | Tamano activo | OA-7 | Pooled-8 | Macro-8 | Fast-5 | LS-C | LS-O | AMI-IHM | AMI-SDM | VP | E22 | Giga | SPGI | EDACC | FLEURS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ultra g2 standalone 4-bit | 1.370,6 MB | 6,08 | 7,09 | 8,98 | 6,30 | 1,67 | 3,45 | 10,07 | 29,28 | 6,35 | 9,98 | 8,41 | 2,61 | 12,66 | 4,73 |
| Ultra + CTC-Rescore (Beam-4) | 1.630,0 MB | 5,65 | 6,50 | 8,28 | 5,70 | 1,44 | 2,95 | 9,05 | 26,65 | 5,98 | 9,07 | 8,42 | 2,64 | 12,14 | 4,99 |
| Qwen3-ASR-1.7B BF16 (stock) | ~3.800 MB | 5,76 | — | — | 6,26 | 1,61 | 3,34 | 10,01 | 29,40 | 6,23 | 10,12 | 8,38 | 2,64 | 12,63 | 4,70 |

VoiceCodeBench (300 clips, 1.482 entidades técnicas):

| Sistema | Huella | WER invariante de formato | CTEM % | TSR % |
|---|---:|---:|---:|---:|
| ElevenLabs Scribe v2 | API nube | 6,87 % | 89,88 % | 62,67 % |
| Deepgram Nova-3 | API nube | 8,16 % | 90,15 % | 65,67 % |
| SonoJot Ultra + CTC-Rescore | 1,63 GB local | 7,32 % | 82,19 % | 43,33 % |
| SonoJot Ultra g2 standalone | 1,37 GB local | 7,61 % | 80,57 % | 40,00 % |
| Cohere Transcribe 03-2026 | 4,13 GB local | 7,12 % | 79,22 % | 35,33 % |
| Parakeet-TDT-0.6B-v3 | 0,6B | 9,32 % | 77,19 % | 36,00 % |

## Requisitos de hardware

- VRAM pico reportada: 3,54 GiB en modo standalone.
- Paquete de pesos: 1.370,6 MB en disco; la receta paired requiere además sonojot-desktop-en-v1 (259,4 MB), hasta 1.630,0 MB combinados.
- Cabe en GPUs de consumo con al menos 4 GB de VRAM; no se especifican modelos concretos de GPU recomendados.
- Throughput reportado: 40,3× tiempo real en GPU.
- Aceleración con decodificación especulativa: 3,06× en la fase de verificación en GPU.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SonoJot Ultra EN v1 | 1,27B (4-bit) | no disponible | Apache-2.0 | Hugging Face, 47 descargas | 1,37 GB, ASR inglés, WER OA-7 6,08 % |
| Qwen3-ASR-1.7B (base) | 1,7B | no disponible | Apache-2.0 | Hugging Face | 3,8 GB BF16, WER OA-7 5,76 % (dato del paper) |
| Parakeet-TDT-0.6B-v3 | 0,6B | no disponible | CC BY 4.0 | Hugging Face | Menor huella, WER VoiceCodeBench 9,32 % |
| Cohere Transcribe 03-2026 | 2B | no disponible | no disponible | Local | 4,13 GB BF16, WER VoiceCodeBench 7,12 % |

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, lo que descarta su uso en entornos multilingües.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (campo verified: false).
- El conjunto OpenASR-7 es un harness interno del autor, no un benchmark público estándar, lo que dificulta la comparación externa.
- El modo paired CTC-Rescore mejora OpenASR-7 y EDACC pero empeora FLEURS (4,73 % a 4,99 %), un compromiso que debe evaluarse según el dominio.
- El rendimiento en AMI-SDM es notablemente peor (29,28 % standalone), por lo que la transcripción de reuniones con micrófonos múltiples es frágil.
- Riesgo de alucinación inherente a los speech-LLM: pueden generar texto no presente en el audio, especialmente en silencios o ruido.
- No se documentan sesgos específicos ni evaluaciones de robustez ante ruido, música o habla superpuesta.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las atribuciones de los datos de calibración y del modelo base.
- No hay información sobre longitud máxima de audio procesable ni sobre el contexto del decoder.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SonoJot/sonojot-ultra-en-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Modelo complementario para CTC-Rescore: https://huggingface.co/SonoJot/sonojot-desktop-en-v1
- Portal de investigación y benchmarks: https://cody-stevens.github.io/sonojot-research/
- Repositorio de investigación: https://github.com/Cody-Stevens/sonojot-research
- Aplicación SonoJot: https://sonojot.com
- Modelo usado para transcripciones de calibración: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Dataset LoquaciousSet: https://huggingface.co/datasets/speechbrain/LoquaciousSet
