# unbatch/quraq-1.7b

## Resumen
Quraq-1.7B es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Unbatch y afinado a partir de Qwen/Qwen3-ASR-1.7B. Resuelve la transcripcion de voz en kazajo, ruso e ingles, incluido el habla que alterna entre idiomas dentro de una misma frase o palabra (code-switching), con salida ya puntuada, en mayusculas y con numeros en digitos. Es relevante porque los sistemas ASR generalistas fallan de forma severa en kazajo (Qwen3-ASR base: 99,9 % WER en FLEURS kk) y en habla mixta kazajo-ruso (80-128 % de WER en Whisper large-v3-turbo), y este modelo reduce esos errores a rangos utiles para produccion.

El modelo tiene 2.038.052.480 parametros (etiquetado comercialmente como 1.7B), se distribuye en BF16 con un tamano de repositorio de 4,1 GB y una ocupacion en memoria de GPU de unos 5 GB. La longitud de contexto no esta documentada en la informacion disponible (es un modelo ASR basado en un backbone de tipo Qwen3, no un modelo de texto de contexto largo).

Etiquetas: safetensors, qwen3_asr, quraq, speech-to-text, code-switching, kazakh, russian, english, automatic-speech-recognition, kk, ru, en.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR derivado de Qwen/Qwen3-ASR-1.7B (arquitectura interna detallada no disponible en la informacion proporcionada) |
| Parametros totales | 2.038.052.480 (etiquetado como 1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo se publica en BF16) |
| Idiomas soportados | Kazajo (kk), ruso (ru), ingles (en), con deteccion automatica de idioma y code-switching |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, repositorio de 4,1 GB) |
| Pipeline | automatic-speech-recognition |
| Modelo base | Qwen/Qwen3-ASR-1.7B |
| Salida | Texto transcrito con puntuacion, mayusculas y numeros como digitos |

## Arquitectura y entrenamiento
El modelo es un ajuste fino (fine-tuning) de Qwen/Qwen3-ASR-1.7B sobre un corpus propio de 1.480,6 horas, integramente bajo licencias que permiten uso comercial. La composicion del conjunto de entrenamiento es: 525,0 h de kazajo de govnejri/kazakh_speech_mfa_punctuation (KSC2, MIT); 497,5 h de ruso e ingles de espnet/yodas-granary (CC-BY-3.0); 98,8 h de kazajo de farabi-lab/kazakh-stt (AFL-3.0); 79,5 h de ruso de Vikhrmodels/ToneBooks (Apache-2.0); 59,8 h de ruso de bond005/sova_rudevices (CC-BY-4.0); 207,3 h de clips empalmados o unidos artificialmente para generar habla mixta; y 12,6 h de frases sinteticas generadas con Qwen3-TTS (Apache-2.0 y MIT). Los conjuntos InflexionLab/Aralas y Joarnixon/open-stt-calls se reservaron exclusivamente para evaluacion.

La innovacion principal es la construccion de datos de code-switching y de audio telefonico simulado (8 kHz) mediante empalme y uniones de clips existentes, ademas de la generacion sintetica de frases mixtas. El resultado es un modelo que mantiene la deteccion automatica de idioma dentro de la misma emision (se recomienda usar language=None) y que produce texto con puntuacion y formato numerico. No se documentan en la informacion disponible detalles sobre RLHF, DPO o decodificacion especulativa; las etapas de entrenamiento y el comando exacto de la ejecucion final estan en docs/TRAINING.md del repositorio.

## Capacidades
- Transcripcion automatica del habla (ASR) en kazajo, ruso e ingles con deteccion automatica del idioma.
- Code-switching real: reconoce y transcribe cambios de idioma dentro de una frase o incluso de una palabra (por ejemplo, `Kubernetes-те`, `TikTok-та`).
- Salida formateada: puntuacion, mayusculas correctas y numeros expresados en digitos.
- Manejo de audio de calidad telefonica: evaluado con versiones simuladas a 8 kHz de los conjuntos de prueba (tel8k), crudo en movil (farabi_kk) y en dispositivos ruidosos (sova_ru).
- Evaluacion sobre grabaciones espontaneas y de llamadas reales (open_calls_ru), con rendimiento comparable a Whisper large-v3-turbo.
- Interfaz de servidor compatible con OpenAI mediante el bridge del repositorio (`python -m quraq.serve_bridge --backend qwen3_asr`).
- Deteccion del idioma de cada emision, accesible en el resultado (`result.language`).
- Modelo hermano orientado a streaming y a menor consumo: unbatch/quraq-stream-0.6b.

## Casos de uso
- Transcripcion de atencion al cliente en Kazajistán: las llamadas reales suelen mezclar frases de kazajo, ruso y terminos tecnicos en ingles. El modelo llega a 30,7 % WER en open_calls_ru, en linea con Whisper large-v3-turbo, y no se descompone en el cambio de idioma.
- Subtitulado de podcasts y contenido conversacional: en aralas_test_disjoint (podcasts con habla mixta) obtiene 59,1 % WER frente al 128,2 % de Whisper y el 97,4 % del Qwen3-ASR base, lo que lo hace viable para transcript con revision humana.
- Sistemas de grabacion para contact center con audio telefonico: soporta audio a 8 kHz (17,3 % WER en tel8k_fleurs_kk, 32,1 % en tel8k_tim2190_cs), el formato habitual de la telefonia IP.
- Notas de reunion y transcripcion movil de equipos bilingues: 12,4 % WER en farabi_kk (grabaciones moviles) y 4,9 % en fleurs_en, adecuado para captura en dispositivos.
- Generacion de datos de entrenamiento y evaluacion de modelos kazajo: los conjuntos de prueba y scripts de benchmarking del repositorio permiten usarlo como referencia (baseline) para medir otros ASR en kazajo y habla mixta.
- Integracion en asistentes de voz o agentes mediante API local: el bridge compatible con OpenAI (`serve_bridge`) permite desplegar el modelo y consumirlo desde aplicaciones con llamadas estandar, con una ocupacion de memoria de unos 5 GB.
- Normalizacion de transcripciones parabusqueda y analisis: la salida ya incluye puntuacion y numeros como digitos, lo que reduce el trabajo de postprocesado antes de indexar o analizar el texto.

## Benchmarks y rendimiento
Resultados en word error rate (WER, menor es mejor). Todos los modelos eligieron el idioma por si mismos; el scorer ignora puntuacion y mayusculas.

| Conjunto de prueba | Descripcion | Quraq-1.7B | Whisper large-v3-turbo | Qwen3-ASR-1.7B (base) |
|---|---|---:|---:|---:|
| `fleurs_kk` | Kazajo, lectura | **11,4 %** | 22,4 % | 99,9 % |
| `tel8k_fleurs_kk` | Kazajo, telefono 8 kHz | **17,3 %** | 39,6 % | — |
| `farabi_kk` | Kazajo, movil | **12,4 %** | 20,8 % | — |
| `fleurs_ru` | Ruso, lectura | 7,1 % | **5,4 %** | 6,2 % |
| `tel8k_fleurs_ru` | Ruso, telefono 8 kHz | 11,1 % | **8,4 %** | — |
| `sova_ru` | Ruso, dispositivos ruidosos | **18,1 %** | 19,4 % | — |
| `open_calls_ru` | Ruso, llamadas reales | **30,7 %** | 31,2 % | — |
| `fleurs_en` | Ingles, lectura | 4,9 % | 5,3 % | **4,3 %** |
| `tim2190_cs` | Kazajo + ruso mezclados | **26,1 %** | 80,6 % | 100,6 % |
| `tel8k_tim2190_cs` | Mezclado, telefono 8 kHz | **32,1 %** | 83,5 % | — |
| `aralas_test_disjoint` | Podcasts, mezclado | **59,1 %** | 128,2 % | 97,4 % |

Notas: `tel8k` indica las mismas grabaciones pasadas por una linea telefonica simulada de 8 kHz. El WER puede superar el 100 % cuando el modelo anade palabras extra. Frente a Whisper large-v3-turbo, Quraq-1.7B es mejor en kazajo, habla mixta e ingles leido, equivalente en `sova_ru` y `open_calls_ru` (diferencia dentro del margen de error) y peor en `fleurs_ru` y `tel8k_fleurs_ru`. Los intervalos de confianza, character error rates, tipos de error y protocolo de test estan en BENCHMARKS.md del repositorio.

## Requisitos de hardware
- Memoria de GPU: aproximadamente 5 GB en uso para inferencia en BF16 (repositorio de 4,1 GB).
- Cabe sobradamente en GPU de consumo con 6-8 GB o mas (por ejemplo, RTX 3060 8GB, RTX 4070, RTX 4090), asi como en GPUs de centro de datos (A100, H100, L4, L40S).
- Tipo de computo requerido: CUDA con `dtype=torch.bfloat16`; el ejemplo oficial usa `device_map="cuda:0"`.
- Despliegue: paquete `qwen-asr` (`Qwen3ASRModel.from_pretrained`) y servidor compatible con OpenAI via `python -m quraq.serve_bridge --backend qwen3_asr --model-id unbatch/quraq-1.7b --port 8002`. No se documentan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama ni TGI; al estar publicado solo en safetensors BF16, no hay pesos GGUF listos para usar.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativa para entornos con menos recursos o streaming en tiempo real: unbatch/quraq-stream-0.6b.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER `fleurs_kk` | WER mixto (`tim2190_cs`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Quraq-1.7B | 2.038 M | kk, ru, en (con code-switching) | 11,4 % | 26,1 % | Apache-2.0 | Hugging Face, GitHub |
| Qwen3-ASR-1.7B (base) | 1,7B nominales | Multilingue (incluye kk, ru, en) | 99,9 % | 100,6 % | No indicada en la informacion disponible | Hugging Face (Qwen/Qwen3-ASR-1.7B) |
| Whisper large-v3-turbo (OpenAI) | No disponible | ~99 idiomas | 22,4 % | 80,6 % | MIT | OpenAI / open source |
| Quraq-stream-0.6b | No disponible | kk, ru, en | No disponible | No disponible | No indicada en la informacion disponible | Hugging Face |

Resumen comparativo: frente al modelo base, Quraq-1.7B sacrifica 0,6 puntos de WER en ingles leido (4,9 % vs 4,3 %) y 0,9 puntos en ruso leido (7,1 % vs 6,2 %), pero reduce el error en kazajo de 99,9 % a 11,4 % y en habla mixta de 100,6 % a 26,1 %. Frente a Whisper large-v3-turbo, mejora 11 puntos en kazajo leido, 22,3 en kazajo telefonico y 23-51 puntos en habla mixta y podcasts, mientras que empeora aproximadamente 1,7 puntos en ruso leido y 2,7 en ruso telefonico.

## Limitaciones y advertencias
- Regresion en ruso e ingles limpios: el rendimiento es ligeramente inferior al del modelo base Qwen3-ASR-1.7B en ruso leido (7,1 % frente a 6,2 %) e ingles leido (4,9 % frente a 4,3 %), como coste de anadir kazajo.
- Habla espontanea, solapada o muy ruidosa sigue siendo dificil: en podcasts el WER es del 59,1 %.
- El conjunto `tim2190_cs` de habla mixta solo tiene 31 clips, por lo que sus cifras son aproximadas.
- Riesgo de alucinacion y repeticion: como otros modelos generativos, puede repetir o inventar texto ante ruido; se recomienda recortar silencios con deteccion de actividad vocal (VAD) antes de transcribir.
- No debe usarse sin revision humana en decisiones medicas, legales o similares.
- Restriccion de interfaz: el paquete `qwen-asr` no acepta `"Kazakh"` como idioma forzado; para ello hay que usar el paquete `quraq` del repositorio.
- La longitud de contexto, los tipos de cuantizacion disponibles y las metricas de latencia no estan documentados en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento si se redistribuye el corpus o se derivan modelos (CC-BY-3.0, CC-BY-4.0, AFL-3.0, MIT, Apache-2.0).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/unbatch/quraq-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Modelo hermano en streaming: https://huggingface.co/unbatch/quraq-stream-0.6b
- Repositorio, gateway y evaluacion: https://github.com/unbatch/quraq
- Documentacion de benchmarks: https://github.com/unbatch/quraq/blob/main/docs/BENCHMARKS.md
- Documentacion de entrenamiento: https://github.com/unbatch/quraq/blob/main/docs/TRAINING.md
- Sitio del autor: https://unbatch.dev
- Dataset kazajo KSC2: https://huggingface.co/datasets/govnejri/kazakh_speech_mfa_punctuation
- Dataset ruso e ingles: https://huggingface.co/datasets/espnet/yodas-granary
- Dataset kazajo: https://huggingface.co/datasets/farabi-lab/kazakh-stt
- Dataset ruso ToneBooks: https://huggingface.co/datasets/Vikhrmodels/ToneBooks
- Dataset ruso de dispositivos ruidosos: https://huggingface.co/datasets/bond005/sova_rudevices
