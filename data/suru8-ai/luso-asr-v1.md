# suru8-ai/luso-asr-v1

## Resumen

luso-asr-v1 es un modelo de reconocimiento automático del habla (ASR) especializado en chichewa (chinyanja), la lengua principal de Malaui, desarrollado por Rexplore Research Labs dentro de la familia Luso de modelos para lenguas de Malaui. Se trata de un ajuste fino (finetune) del modelo base hf-audio/omniasr-ctc-3b-v2, con 3.081 millones de parámetros y un repo de 6,2 GB en pesos de 16 bits.

El modelo resuelve un problema concreto: la transcripción de voz en chichewa con una calidad muy superior a la de los sistemas multilingües generalistas. Frente a Whisper large-v3, que obtiene un WER superior al 100 % en chichewa, luso-asr-v1 alcanza un 22,0 % de WER en un conjunto de frases cotidianas propio y un 30,0 % en el test público FLEURS `ny_mw`. Es relevante porque la mayoría de los sistemas ASR de referencia apenas cubren lenguas africanas de bajos recursos, y este modelo reduce un 26 % los errores de palabra respecto a su propio punto de partida (Omnilingual CTC 3B).

La arquitectura es un codificador de voz seguido de una capa CTC, con una predicción cada 20 ms y entrada de audio a 16 kHz mono. El modelo se distribuye con licencia Apache-2.0, lo que permite uso comercial, y está etiquetado como compatible con endpoints de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de voz (speech encoder) + capa CTC (omniasr_ctc) |
| Parámetros totales | 3.081.398.832 (~3,08 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana recomendada de audio: hasta 30 s) |
| Tipos de cuantización | No disponible (pesos publicados en 16 bits, 6,2 GB) |
| Idiomas soportados | Chichewa / chinyanja (código `ny`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-CTC: un codificador de voz procesa la señal de audio y describe cada instante breve de la grabación, y una capa CTC selecciona en cada paso la pieza de texto más probable, uniendo después las piezas en palabras. La salida temporal es de una predicción cada 20 ms, con entrada de voz a 16 kHz, un solo canal y valores entre -1 y 1. El resultado es texto en chichewa en minúsculas y sin puntuación.

No se han detallado en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. Se sabe que es un ajuste fino sobre hf-audio/omniasr-ctc-3b-v2 y que el conjunto de test privado del autor ("Everyday sentences": 1.130 grabaciones, 3,8 horas, cuatro hablantes —dos mujeres y dos hombres— nunca vistos por el modelo) no se utilizó en entrenamiento, como tampoco el split de test público de FLEURS `ny_mw`.

## Capacidades

- Transcripción de voz a texto en chichewa (chinyanja) en una sola pasada rápida.
- Procesamiento por lotes de varias grabaciones simultáneas (hasta 8 a la vez según el autor).
- Segmentación de grabaciones largas mediante cortes en los momentos más silenciosos, ya que el rendimiento óptimo se da en clips de hasta 30 segundos.
- Salida de texto en minúsculas y sin puntuación, adecuada para búsqueda y archivado.
- Punto de partida para ajustes finos propios en chichewa.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo "thinking", visión ni audio generativo.
- No realiza diarización (no identifica quién habla).
- No apto para subtitulado en directo palabra a palabra: necesita el clip completo.

## Casos de uso

- Transcripción de entrevistas y reuniones: el modelo convierte grabaciones de conversaciones en chichewa en texto, y gracias a la segmentación por silencios en clips de 15–28 s se pueden procesar reuniones largas sin perder cobertura.
- Subtítulos y archivos de audio indexables: la salida en minúsculas y sin puntuación es directamente apta para generar pistas de subtítulos que luego se puntúan y para construir índices de búsqueda sobre programas de radio o lecciones grabadas.
- Programas de radio y lecciones educativas: al transcribir una hora de audio en unos 40 segundos en una NVIDIA A10G con 8 grabaciones simultáneas, permite transcribir catálogos completos de emisiones de forma económica.
- Notas de voz y comandos de voz en aplicaciones: el modelo tiene una huella de memoria de 6,2 GB de pesos y ~10 GB transcribiendo 8 grabaciones a la vez, lo que permite desplegar transcripción en chichewa en un servidor pequeño para apps de mensajería.
- Punto de partida para modelos propios: al estar bajo Apache-2.0 y con arquitectura CTC estándar en transformers, un equipo puede hacer fine-tuning adicional sobre dominios o dialectos concretos.
- Archivado legal o administrativo con revisión humana: para actas de reuniones o registros oficiales en chichewa, el modelo sirve como primera pasada (CER de 3,4 % en frases cotidianas) y un revisor humano corrige los nombres, números y palabras en inglés que suelen fallar.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER / CER en porcentaje, menor es mejor):

| Sistema | Tamaño | Everyday sentences (privado) | FLEURS `ny_mw` test (público) |
|---|---|---|---|
| **luso-asr-v1** | 3B | **22,0 / 3,4** | 30,0 / 6,4 |
| Omnilingual LLM | 7B | 25,5 / 5,1 | **27,0** / 6,6 |
| Omnilingual CTC | 7B | 26,3 / 4,3 | 29,5 / **6,3** |
| SeamlessM4T v2 large | 2,3B | 27,6 / 8,6 | 33,6 / 11,5 |
| Omnilingual CTC (punto de partida) | 3B | 29,5 / 4,8 | 32,9 / 6,9 |
| MMS 1B | 1B | 30,1 / 4,9 | 33,8 / 7,2 |
| Whisper large-v3 | 1,5B | 101,4 / 28,4 | 110,3 / 38,9 |

Notas del autor sobre la medición:
- El test privado "Everyday sentences" consta de 1.130 grabaciones (3,8 horas) de cuatro hablantes no vistos en entrenamiento; FLEURS es el test público oficial de chichewa (`ny_mw`, split test, 745 grabaciones de frases formales).
- Se evaluó con la decodificación más simple, sin modelo de lenguaje adicional, tras minusculizar y eliminar puntuación.
- El WER varía entre hablantes: 18,4 %, 20,8 %, 21,3 % y 26,8 % para los cuatro test.
- En FLEURS dos modelos del doble de tamaño (Omnilingual LLM 7B y Omnilingual CTC 7B) obtienen resultados ligeramente mejores.

## Requisitos de hardware

- Memoria GPU: 6,2 GB para cargar el modelo en 16 bits; ~10 GB transcribiendo 8 grabaciones simultáneamente.
- GPUs de referencia: el autor cita una NVIDIA A10G para el dato de velocidad (~90 veces más rápido que tiempo real; una hora de audio en ~40 segundos con 8 clips a la vez).
- GPU de consumo: con 6,2 GB de pesos en bf16, cabe en tarjetas consumer de 8 GB en adelante (por ejemplo, RTX 3060 8 GB, RTX 4060 Ti, RTX 4070/4090), siempre ajustando el tamaño de lote.
- Despliegue: transformers (AutoModelForCTC y AutoProcessor, requiere transformers>=5.24), accelerate y sentencepiece; el autor muestra carga con `dtype=torch.bfloat16`. No se documenta soporte de llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Preprocesado requerido: resampleo a 16 kHz mono con soundfile y soxr.
- Latencia y throughput: ~40 s por hora de audio en A10G con batch de 8 en grabaciones de hasta 30 s; clips largos deben fragmentarse.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas/tarea | WER FLEURS `ny_mw` | WER diario | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| luso-asr-v1 | 3B | chichewa ASR | 30,0 | 22,0 | Apache-2.0 | Hugging Face (0 descargas) |
| Omnilingual LLM | 7B | multilingüe ASR | 27,0 | 25,5 | No disponible | Hugging Face (hf-audio) |
| Omnilingual CTC | 7B | multilingüe ASR | 29,5 | 26,3 | No disponible | Hugging Face (hf-audio) |
| SeamlessM4T v2 large | 2,3B | multilingüe ASR/traducción | 33,6 | 27,6 | No disponible | Meta / Hugging Face |
| MMS 1B | 1B | multilingüe ASR | 33,8 | 30,1 | No disponible | Meta / Hugging Face |
| Whisper large-v3 | 1,5B | multilingüe ASR | 110,3 | 101,4 | MIT (Apache-2.0 en código) | OpenAI / Hugging Face |

## Limitaciones y advertencias

- Solo chichewa: en pruebas con tumbuka el autor reporta más del 60 % de palabras erróneas.
- No se ha probado en llamadas telefónicas, entornos ruidosos, conversaciones con varias personas hablando a la vez ni con code-switching chichewa-inglés.
- Nombres propios, números y palabras en inglés suelen aparecer mal escritos, y a veces se unen dos palabras en una.
- Algunos dialectos pueden funcionar peor que otros.
- Voces, edades y acentos distintos a los de entrenamiento pueden producir más errores; conviene probar con hablantes propios antes de desplegar.
- Riesgo de alucinación: el WER puede superar el 100 % cuando el sistema añade palabras no dichas (caso de Whisper en la tabla), por lo que no debe confiarse ciegamente en transcripciones largas sin revisión.
- Salida sin puntuación ni mayúsculas: requiere postprocesado si se necesita texto presentable.
- Privacidad: las transcripciones pueden contener información personal; debe obtenerse consentimiento para grabar y almacenar con cuidado.
- Uso en decisiones médicas, legales o de seguridad: exige revisión humana previa.
- Licencia Apache-2.0 con uso comercial permitido, sin restricciones adicionales declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suru8-ai/luso-asr-v1
- Modelo base: https://huggingface.co/hf-audio/omniasr-ctc-3b-v2
- Rexplore Research Labs: https://rexplore.ai
- Dataset de evaluación FLEURS: https://huggingface.co/datasets/google/fleurs
