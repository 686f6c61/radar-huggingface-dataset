# zhagaramlabs/vattaaram-v1

## Resumen

Vattaaram v1 (வட்டாரம், "region" o "dialecto") es un clasificador de audio para voz en tamil desarrollado por Zhagaram Labs. Se trata de un ajuste fino de `openai/whisper-tiny` en su variante `WhisperForAudioClassification`, y clasifica fragmentos de audio de 16 kHz o 8 kHz (incluido audio telefónico) en seis categorías: cuatro macro-regiones dialectales de Tamil Nadu, tamil estándar formal leído y habla coloquial con alternancia tamil-inglés (tanglish).

Su relevancia radica en que permite enrutar reconocedores de voz, prompts de LLM y voces de TTS según el registro y la variante dialectal real del hablante, algo poco cubierto en modelos de tamil. El modelo tiene un tamaño muy reducido, no necesita código remoto (`trust_remote_code`) y se publica bajo licencia Apache 2.0, lo que facilita su despliegue en entornos de atención telefónica y pipelines de voz.

Con evaluaciones sobre 1.102 clips de hablantes estrictamente no vistos (0 % de solapamiento de hablante o conversación), obtiene un 69,06 % de precisión global y 0,6488 de macro-F1 a 16 kHz, y un 67,06 % (0,6237 macro-F1) en audio telefónico de 8 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper tiny para clasificación de audio (`WhisperForAudioClassification`) |
| Parametros totales | 8.308.486 según metadatos del Hub (la model card indica ~13M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificador de audio; ventana derivada de Whisper tiny) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tamil (ta), inglés (en) en habla, incluyendo tanglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de `openai/whisper-tiny` como extractor de características y lo remata con una cabeza de clasificación sobre seis clases. No requiere código personalizado: se carga con las clases estándar de `transformers` (`pipeline`, `AutoModelForAudioClassification` y `AutoFeatureExtractor`). El modelo base es de tamaño tiny, con unos 39M de parámetros en Whisper tiny completo; los metadatos del Hub reportac 8.308.486 parámetros en los pesos publicados y la model card afirma ~13M, discrepancia que conviene verificar.

El entrenamiento parte de 6.128 clips divididos en 4.362 de entrenamiento, 664 de validación y 1.102 de test, particionados estrictamente por identificador de hablante y de conversación. Las fuentes incluyen un corpus dialéctico de cuatro regiones con 109 hablantes distintos, OpenSLR SLR65 (tamil multihablante, CC BY-SA 4.0) para el estándar formal y `zhagaramlabs/tamil-conversational-speech` para tanglish. Se aplicó aumentación con un 25 % de simulación de telefonía de banda estrecha a 8 kHz y ruido de sala aditivo, entropía cruzada con balanceo de clases, 8 épocas, tamaño de lote 32 y tasa de aprendizaje 5e-5, con ~90 segundos de cómputo en una NVIDIA RTX PRO 6000 Blackwell. No se menciona RLHF ni DPO, al tratarse de una tarea de clasificación.

Las etiquetas son: `0` `northern_chennai`, `1` `western_kongu`, `2` `central_delta`, `3` `southern_madurai_nellai`, `4` `formal_standard` y `5` `tanglish_codeswitch`.

## Capacidades

- Identificación de dialecto regional de tamil en seis clases: norte/Chennai, oeste/Kongu, central/Delta del Cauvery, sur/Madurai-Nellai, tamil estándar formal leído y tanglish coloquial.
- Separación muy fiable del registro formal frente al coloquial y del code-switching tamil-inglés frente al tamil monolingüe.
- Entrada de audio a 16 kHz y a 8 kHz, con degradación mínima en telefonía (2,00 puntos de precisión).
- Uso directo con la librería `transformers` y con pipelines de audio-classification, sin `trust_remote_code`.
- Integración con endpoints compatibles según los tags del Hub.
- Capacidad multilingüe limitada a tamil e inglés hablado, con foco en tanglish.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni modo de razonamiento explícito: es exclusivamente un clasificador.

## Casos de uso

- Enrutado de ASR en atención telefónica: clasificar primero el audio entrante en registro dialectal y tanglish para seleccionar el modelo de reconocimiento o el diccionario de pronunciación adecuado, con la ventaja de funcionar a 8 kHz de banda telefónica.
- Selección de voz TTS: enrutar una voz sintética regional acorde al dialecto detectado en el llamante, mejorando la naturalidad percibida en servicios de voz públicos.
- Ajuste de prompts de LLM: usar la clase devuelta para adaptar el prompt del asistente (por ejemplo, registro formal frente a coloquial, o instrucciones mixtas tamil-inglés en tanglish).
- Investigación sociolingüística y análisis de corpus: etiquetar grandes volúmenes de grabaciones con la variante regional para estudios de dialectología tamil o para minado de datos de voz.
- Prefiltrado en datasets de voz: separar automáticamente clips de tamil estándar, dialectos regionales y tanglish antes de entrenar otros modelos o de balancear corpus.
- Control de calidad de grabaciones: detectar si un locutor mantiene el registro formal solicitado en doblaje, locución publicitaria o lectura de noticias.
- Priorización de revisión manual: gracias a la alta precisión del estándar formal (0,9953 F1) y tanglish (0,9286 F1), filtrar automáticamente esos casos y reservar la revisión humana para los dialectos regionales más ambiguos.

## Benchmarks y rendimiento

Evaluación Uraikal Track A8 sobre 1.102 clips de hablantes y conversaciones estrictamente no vistos (0 % de solapamiento respecto a los conjuntos de entrenamiento y validación).

| Metrica / Clase | Soporte | Baseline sin entrenar | Vattaaram v1 (16 kHz) | Vattaaram v1 (8 kHz) |
|---|---:|---:|---:|---:|
| Precision global | 1.102 | 17,79 % | 69,06 % | 67,06 % |
| Macro F1 | 1.102 | 0,0503 | 0,6488 | 0,6237 |
| `formal_standard` (F1) | 213 | 0,0000 | 0,9953 (P 99,1 % / R 100,0 %) | 0,9884 |
| `tanglish_codeswitch` (F1) | 210 | 0,0000 | 0,9286 (P 92,9 % / R 92,9 %) | 0,9161 |
| `central_delta` (F1) | 135 | 0,0000 | 0,6418 (P 48,3 % / R 95,6 %) | 0,5837 |
| `southern_madurai_nellai` (F1) | 196 | 0,3020 | 0,5695 (P 50,8 % / R 64,8 %) | 0,5907 |
| `western_kongu` (F1) | 143 | 0,0000 | 0,5077 (P 56,4 % / R 46,2 %) | 0,4211 |
| `northern_chennai` (F1) | 205 | 0,0000 | 0,2500 (P 72,1 % / R 15,1 %) | 0,2422 |

Mejora de +51,27 puntos porcentuales sobre el baseline sin entrenar en precisión global a 16 kHz. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks de generación, al no aplicar a un clasificador de audio.

## Requisitos de hardware

- VRAM para inferencia: el modelo tiene menos de 10M de parámetros en los pesos publicados (la model card indica ~13M), por lo que ocupa decenas de MB en FP32 y menos de 50 MB en FP16; la memoria del encoder de Whisper tiny más activaciones es muy reducida.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento se realizó en una NVIDIA RTX PRO 6000 Blackwell en ~90 segundos, lo que implica requisitos de entrenamiento también modestos.
- Cabe en GPU de consumo: sí, en cualquier GPU NVIDIA consumer (GTX 1060 en adelante, RTX 3060/4060/4090), así como en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline o `AutoModelForAudioClassification`), TGI y servidores compatibles con endpoints; la exportación a GGUF o llama.cpp no está documentada, y Ollama no aplica dado el tipo de modelo.
- Latencia y throughput: no disponibles; por el tamaño del encoder, se espera una inferencia del orden de milisegundos por clip en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Clases / tarea | Contexto / audio | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| zhagaramlabs/vattaaram-v1 | 8,3M (Hub) / ~13M (card) | 6 clases: 4 dialectos tamil, formal, tanglish | 16 kHz y 8 kHz | 69,06 % accuracy, 0,6488 macro-F1 (Track A8) | Apache 2.0 | Hugging Face, 0 descargas |
| openai/whisper-tiny (baseline sin ajustar) | ~39M (Whisper tiny completo) | ASR / representaciones generales | Audio de 30 s | 17,79 % accuracy como clasificador sin entrenar | Apache 2.0 | Hugging Face |
| Clasificadores de dialecto árabe como QADI / NADI (referencia) | Depende del backbone (BERT/CNN) | Dialecto árabe (4-5 clases) | Texto | No comparable directamente | Variadas | Investigación |

No se conocen modelos públicos comparables específicos para clasificación de dialectos de tamil; las alternativas realistas serían otros backbones de audio (Wav2Vec2, MMS) reentrenados para la misma tarea, sin resultados publicados equivalentes.

## Limitaciones y advertencias

- Confusión regional entre hablantes no vistos: con ~76 hablantes regionales en entrenamiento, la clase `northern_chennai` tiene una precisión del 72,1 % cuando se predice, pero solo un 15,1 % de exhaustividad; muchos enunciados del norte se absorben en `central_delta`.
- El `central_delta` tiene alta exhaustividad (95,6 %) pero baja precisión (48,3 %), lo que indica sobrepredicción de esa clase.
- `western_kongu` es la clase regional más débil (0,5077 F1 a 16 kHz y 0,4211 F1 a 8 kHz).
- El modelo no cubre dialectos de la diáspora ni tamil de Sri Lanka; la model card indica que quedan pendientes para una futura versión Ootru.
- El rango de audio útil depende de la ventana de Whisper tiny; los clips más largos deben trocearse y agregarse manualmente.
- Riesgo de clasificar erróneamente audio en otros idiomas o con mucho ruido: el modelo siempre devolverá una de las seis clases.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento de terceros incluyen OpenSLR SLR65 bajo CC BY-SA 4.0; conviene revisar el cumplimiento de atribución si se redistribuye el modelo.
- La diferencia entre los metadatos del Hub (8,3M) y la model card (~13M) no está explicada; conviene verificar antes de dimensionar despliegues.
- Cero descargas y cero *likes* en el Hub en el momento de esta ficha: el modelo está recién publicado (31 de diciembre de 2026) y no tiene validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhagaramlabs/vattaaram-v1
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Código de entrenamiento: https://github.com/zhagaramlabs/lab/blob/main/scripts/train_vattaaram_v1.py
- Página del modelo: https://zhagaramlabs.com/models/vattaaram/
- Benchmark Uraikal Track A8: https://github.com/zhagaramlabs/uraikal
- Corpus Tanglish: `zhagaramlabs/tamil-conversational-speech` (Hugging Face)
- Corpus OpenSLR SLR65: https://www.openslr.org/65/
- Página de Zhagaram Labs: https://zhagaramlabs.com
