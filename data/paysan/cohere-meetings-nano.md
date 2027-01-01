# paysan/cohere-meetings-nano

## Resumen

Cohere Meetings · Nano es un adaptador de tipo LoRA (rango 8) publicado por el usuario paysan sobre el modelo base CohereLabs/cohere-transcribe-2.0-nano, orientado a transcripcion automatica de reuniones en ingles con etiquetado anonimo de hablantes (diarizacion). El adaptador anade una red de actividad objetivo y actualizaciones de atencion sobre el modelo congelado, con 1.607.168 parametros en 3.222.792 bytes, y se distribuye en formato safetensors con licencia Apache 2.0.

El problema que resuelve es la transcripcion de audio de reuniones con multiples participantes y asignacion cronologica de etiquetas de hablante (speaker diarization) sin identificar identidades. Requiere un cargador propio incluido en el snapshot y probabilidades de actividad de hablante externas (ocho probabilidades independientes cada 10 ms), por lo que no es compatible con pipelines ASR genericos ni con PEFT estandar.

Su relevancia radica en que mejora el rendimiento de diarizacion del modelo base congelado sobre grabaciones adicionales del corpus NOTSOFAR, reduciendo el cpWER normalizado de 32,31 % a 21,95 %, a costa de un adaptador de pequeno tamano y sin reentrenar el modelo base. Se trata de un artefacto de investigacion con evidencia limitada y restricciones de uso claras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 8 sobre modelo ASR congelado, con red de actividad objetivo (target-activity network) y actualizaciones de atencion |
| Parametros totales | 1.607.168 parametros en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Exportacion en FP16 redondeada; el benchmark original uso pesos del adaptador en FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado sobre el modelo base congelado CohereLabs/cohere-transcribe-2.0-nano (referencia de commit d99838e261282b5198596c33d7a106ca66230ff0). Ademas de las matrices LoRA, incorpora una red de actividad objetivo y actualizaciones especificas de atencion disenadas para aprovechar probabilidades de actividad de hablante suministradas de forma externa. No emplea un pipeline ASR convencional: requiere un cargador propio (modulo `meetings.infer`) y una matriz de actividad de hablantes alineada temporalmente con el audio.

Los datos de entrenamiento incluyeron AMI, LibriSpeech, ICSI y un subconjunto filtrado de otoSpeech con pseudo-etiquetas del Cohere 2B aisladas por pista individual. La evaluacion se realizo sobre 16 grabaciones adicionales del corpus NOTSOFAR, y el desarrollador indica que los 12 hablantes evaluados aparecian en grabaciones de evaluacion anteriores, lo que introduce una posible fuga de identidad. No se describe el uso de RLHF ni DPO.

## Capacidades

- Transcripcion automatica de habla (ASR) en ingles con marcas temporales a nivel de palabra (fichero `words.json`).
- Diarizacion anonima de hablantes: asigna etiquetas de hablante que se reinician por grabacion; no reconoce identidades reales.
- Integracion con probabilidades de actividad de hablante externas (ocho probabilidades independientes cada 10 ms); compatible con salidas de NVIDIA Nemotron 3 Diarization mediante `--nemotron LIBRARY GGUF`.
- Procesamiento de audio en formato 16 kHz mono.
- Manejo de multiples hablantes (ocho pistas de actividad en su configuracion por defecto).
- No es un modelo de generacion de texto, codigo ni vision; no ofrece tool calling ni modo de razonamiento.

## Casos de uso

- Actas de reuniones en ingles: el sistema generaria transcripciones cronologicas con etiquetas de hablante anonimas, adecuado para reuniones de hasta ocho participantes cuando no se requiere identificar quien habla.
- Analisis de reuniones corporativas y grabaciones de investigacion: al permitir probabilidades de actividad externas (por ejemplo, desde Nemotron), puede combinarse con sistemas de diarizacion especializados para reducir errores de asignacion.
- Investigacion sobre diarizacion y evaluacion ASR: util en entornos academicos para comparar cpWER y WER cronologico frente al modelo base congelado.
- Preprocesado de audios multicanal o grabaciones de conferencia (AMI, ICSI, NOTSOFAR): el adaptador se ha entrenado y evaluado sobre estos corpus, lo que facilita su uso en investigacion sobre ese tipo de material.
- Integracion en pipelines de parte interesada con validacion humana: puede producir transcripciones etiquetadas para revision manual en auditoria de reuniones, teniendo en cuenta las advertencias sobre solapamientos.
- Experimentacion con adaptadores LoRA: sirve de ejemplo de como ampliar un modelo ASR con modulos auxiliares de actividad sin reentrenar el modelo base.

## Benchmarks y rendimiento

Resultados sobre 16 grabaciones adicionales del corpus NOTSOFAR (metricas proporcionadas por el autor):

| Metrica | Cohere Meetings · Nano | Modelo base congelado |
|---|---|---|
| WER cronologico | 26,09 % | No disponible |
| cpWER bruto | 24,35 % | No disponible |
| cpWER normalizado | 21,95 % | 32,31 % |

Notas: todos los hablantes aparecieron en grabaciones anteriores de evaluacion; el benchmark original uso pesos FP32, mientras que el safetensors distribuido es FP16 redondeado. El autor indica que ambos modelos empeoraron el WER cronologico en DiPCo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; el adaptador mide aproximadamente 3,2 MB, por lo que el coste dominante es el modelo base CohereLabs/cohere-transcribe-2.0-nano.
- GPU recomendadas: no disponible.
- Ejecucion en GPU de consumo: no disponible.
- Opciones de despliegue: requieren el cargador incluido (`meetings.infer`), no compatible con pipelines ASR alojados ni PEFT generico; no se indica soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; se especifica audio a 16 kHz mono con probabilidades de actividad cada 10 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idioma | Licencia | Diarizacion | Disponibilidad |
|---|---|---|---|---|---|---|
| paysan/cohere-meetings-nano | Adaptador LoRA sobre Cohere Transcribe 2.0 Nano | 1.607.168 (adaptador) | Ingles | Apache 2.0 | Si, anonima con actividad externa | Hugging Face |
| paysan/cohere-meetings-2b | Adaptador sobre base mayor (2B) | No disponible | Ingles | No disponible | SIP (adaptador hermanno) | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | Modelo base ASR | No disponible | Ingles | No disponible | No (diarizacion mediante adaptador) | Hugging Face |
| Multi-Talker Parakeet | Modelo ASR multicanal | No disponible | Ingles | No disponible | Comparado en receta del autor | No disponible |

No se dispone de mas datos de modelos comparables. El desarrollador compara con Multi-Talker Parakeet en la receta de investigacion, pero no se incluyen cifras en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no disponibles.
- Riesgo de alucinacion: no aplica directamente por ser ASR, pero puede haber omisiones de habla solapada o copias entre hablantes; se recomienda verificar atribuciones importantes contra el audio.
- Limitaciones de idioma: solo ingles.
- Limitaciones tecnicas: requiere un cargador propio y probabilidades de actividad externas; no funciona en pipelines ASR alojados ni con PEFT generico. El adaptador no identifica hablantes reales. No se han documentado resultados de generalizacion ni de latencia.
- Restricciones de licencia: Apache 2.0 para el adaptador; la licencia del modelo base debe verificarse por separado.
- Caveats de produccion: evidencia limitada (16 grabaciones, hablantes ya vistos en evaluacion anterior), regresion del WER en DiPCo y exportacion FP16 que difiere del benchmark original en FP32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paysan/cohere-meetings-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio y benchmarks: https://github.com/PaysanCorrezien/cohere-meetings
- Otro adaptador: https://huggingface.co/paysan/cohere-meetings-2b

Nota: los resultados de la busqueda web proporcionados corresponden a entradas de diccionario y enciclopedias sobre la palabra francesa "paysan" y no son relevantes para este modelo; no se han incorporado enlaces de esa busqueda.
