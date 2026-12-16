# Scrya/cohere-transcribe-2.0-singlish-v1

## Resumen

Scrya/cohere-transcribe-2.0-singlish-v1 es un modelo de reconocimiento automático del habla (ASR) obtenido por ajuste fino de Cohere Transcribe 2.0 (2B parámetros) sobre 1.482 horas de inglés de Singapur (Singlish) procedentes de seis partes del IMDA National Speech Corpus (NSC). El ajuste se orientó a audio de salas de reuniones: la mayor parte de los datos son conversacionales y se añadió ruido de oficina y voces de fondo durante el entrenamiento, además de incluir NSC Part 2, con frases leídas cargadas de nombres, comidas, lugares y marcas de Singapur.

El modelo es relevante porque cubre un nicho poco atendido por los ASR generalistas: el inglés coloquial de Singapur con partículas como "lah" y "lor", y lo hace con salida puntuada y en mayúsculas. Los pesos publicados son la media de dos ejecuciones de ajuste fino, en formato transformers (`model.safetensors` en bf16, 4,29 GB), con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cohere_asr_v2 (modelo secuencia a secuencia de ASR, clase `AutoModelForSpeechSeq2Seq`) |
| Parametros totales | 2.147.268.983 (2,15B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; fp32 usado en la evaluacion) |
| Idiomas soportados | en (ingles de Singapur / Singlish); solo se entreno y evaluo con prompt en ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, 4,29 GB); repositorio de 12,9 GB con config, processor y tokenizer |

## Arquitectura y entrenamiento

El modelo parte de CohereLabs/cohere-transcribe-2.0, un ASR de 2B parámetros con arquitectura `cohere_asr_v2` y pipeline `automatic-speech-recognition`. El ajuste fino se realizo sobre 1.482 horas de audio en ingles de Singapur procedentes de seis partes del NSC (Partes 2 a 6), con seleccion de datos y hiperparametros orientados a habla en salas de reuniones: predominio de conversacion, adicion de ruido de oficina y hablantes de fondo, y frases leidas con entidades locales de Singapur. Los pesos finales son el promedio de dos ejecuciones de ajuste fino.

La salida se entrena para escribir texto con puntuacion y mayusculas, conservar muletillas ("uh", "um") y particulas ("lah", "lor"), y deletrear los numeros como palabras ("twenty five" en lugar de "25"): ninguno de los 85.545 transcripts de test contiene un digito. El autor indica que solo se uso el modo de transcripcion `verbatim` por defecto y que no se conoce el comportamiento del modo `clean` tras el ajuste.

## Capacidades

- Transcripcion de voz a texto en ingles de Singapur (Singlish) con puntuacion, mayusculas y particulas locales.
- Reconocimiento de habla conversacional en entornos ruidosos: ruido de oficina y hablantes de fondo incorporados en el entrenamiento.
- Manejo de nombres, comidas, lugares y marcas de Singapur (entrenado con NSC Part 2).
- Salida en modo `verbatim` con muletillas y numeros deletreados como palabras.
- Compatible con `transformers` (>= 5.27.0) mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor`, con `apply_transcription_request`.
- No dispone de tool calling, modo de razonamiento, vision ni audio generativo: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones en Singapur: el modelo se ajusto especificamente con conversacion y ruido de oficina, por lo que es adecuado para actas de reuniones con varios hablantes y ruido ambiental, usando `language="en"` y modo `verbatim`.
- Subtitulado de contenido local: series, podcasts o videos con ingles de Singapur, aprovechando la salida ya puntuada y en mayusculas para reducir postprocesado.
- Atencion al cliente telefónica: las llamadas a HDB, MOE y MSF (NSC Part 6.3, WER normalizado 5,83%) son un caso directamente representado en los datos de entrenamiento.
- Analisis de debates y entrevistas: NSC Part 5 (debates entre dos hablantes, WER 5,91%) sugiere buen rendimiento en audio de estudio con dos participantes.
- Dictado de frases con entidades locales: nombres propios, marcas y platos de Singapur, donde los ASR genericos suelen fallar (NSC Part 2, WER normalizado 3,83%).
- Pipelines de transcripcion para investigacion sociolinguistica: el modo `verbatim` conserva muletillas y particulas, util para estudiar variacion del habla.
- Grabaciones con microfono lejano: NSC Part 4 (telefonos a unos 2 m, WER 11,74%) marca el limite practico de distancia de microfono; util para priorizar la calidad de captura.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el IMDA National Speech Corpus:

| Conjunto de test | Descripcion | WER normalizado |
|---|---|---|
| NSC Part 2 | Frases leidas con nombres de Singapur | 3,83% |
| NSC Part 3 SDM | Conversaciones en salas separadas | 8,80% |
| NSC Part 3 Same Room | Conversaciones en una sala, microfonos cercanos | 8,93% |
| NSC Part 4 | Conversaciones en una sala, telefonos a ~2 m | 11,74% |
| NSC Part 5 | Debates entre dos hablantes | 5,91% |
| NSC Part 6.3 | Llamadas a HDB, MOE y MSF | 5,83% |
| NSC Partes 3 a 6 | Agregado | 8,27% |

WER con formato (cuenta mayusculas y puntuacion): 4,46% en Part 2 y 14,25% en Partes 3 a 6. Las puntuaciones se obtuvieron con el modelo en fp32; en bf16 el texto coincide en 84.175 de los 85.545 clips y ninguna puntuacion cambia mas de 0,01 puntos. El test de Part 4 excluye 760 clips donde el interlocutor habla sin estar en la etiqueta, por lo que sus puntuaciones son mejores que las de Parakeet-Singlish (dato citado por el autor, sin cifra disponible).

## Requisitos de hardware

- VRAM estimada: unos 4,3 GB en bf16 para los pesos; con activaciones y procesador de audio, el uso practico ronda los 5-6 GB en fp16/bf16 (estimacion, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; A100, H100 o L40S para lotes grandes y transcripcion masiva.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060 12 GB, RTX 4070, RTX 4090 (en bf16/fp16); en fp32 necesitaria unos 8,6 GB solo de pesos.
- Opciones de despliegue: `transformers` >= 5.27.0 con `AutoModelForSpeechSeq2Seq` y `device_map="auto"`; el repositorio esta marcado como `endpoints_compatible`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Scrya/cohere-transcribe-2.0-singlish-v1 | 2,15B | ASR ajustado a Singlish (NSC) | Apache 2.0 | Hugging Face (53 descargas) |
| CohereLabs/cohere-transcribe-2.0 | 2B (modelo base) | ASR generalista de Cohere | no disponible en esta ficha | Hugging Face |
| Parakeet-Singlish | no disponible | ASR para Singlish | no disponible | citado por el autor, sin enlace |

El modelo solo puede compararse directamente con su base y con Parakeet-Singlish segun el propio autor, que afirma que las puntuaciones de Part 4 son mejores que las de Parakeet-Singlish; no se aportan cifras de Parakeet en la informacion disponible.

## Limitaciones y advertencias

- Solo se entreno y evaluo con prompt en ingles y modo `verbatim`; el comportamiento del modo `clean` tras el ajuste es desconocido.
- La salida deletrea los numeros como palabras y conserva muletillas y particulas; no es adecuada si se esperan digitos o texto limpio sin postprocesado.
- El rendimiento cae en grabaciones con microfono lejano (Part 4, 11,74% de WER normalizado), aunque el autor advierte que ese test excluye 760 clips con hablante no etiquetado.
- Los resultados son declarados por el autor y no estan verificados (`verified: false`); no hay comparativa verificada con otros modelos.
- El repositorio es un ajuste comunitario (autor Scrya) con 53 descargas y 0 likes; no hay garantia de mantenimiento ni soporte.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribucion.
- Riesgo de alucinacion y sesgos especificos: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scrya/cohere-transcribe-2.0-singlish-v1
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
