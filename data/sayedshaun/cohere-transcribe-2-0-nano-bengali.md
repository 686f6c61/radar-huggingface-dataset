# SayedShaun/cohere-transcribe-2.0-nano-bengali

## Resumen

Cohere Transcribe 2.0 Nano: Bengali es un ajuste fino completo (*full fine-tune*) del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano para bengalí (bangla), publicado por el usuario SayedShaun. El modelo base no soporta bengalí, por lo que este ajuste cubre una laguna importante: ASR de código abierto con licencia Apache 2.0 y calidad razonable para uno de los idiomas con mayor número de hablantes del mundo.

El entrenamiento se realizó sobre aproximadamente 1.184 horas de audio bengalí (IndicVoices, OpenSLR-53, Vaani, Kathbath, Ben-10, Common Voice, Shrutilipi, FLEURS) durante unas 3,7 pasadas, seguidas de un ajuste adicional con dialectos regionales de Ben-10 y clips con números escritos como palabras. Emplea la arquitectura `cohere_asr_v2` de transformers, con 456,6 millones de parámetros en safetensors y cuantización no disponible en la ficha.

Su relevancia actual radica en que consigue un WER del 13,32 % en los conjuntos de test oficiales (Common Voice + FLEURS), mejorando el 13,68 % de la versión anterior, con un modelo de menos de 500 millones de parámetros desplegable en GPU de consumo. No es un lanzamiento oficial de Cohere.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (encoder-decoder tipo transformer, `cohere_asr_v2`) |
| Parametros totales | 456.614.791 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio fragmentado en tramos de 15 s; se descartaron 9 clips de test de más de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bengalí (bn) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 2,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de CohereLabs/cohere-transcribe-2.0-nano y se ha ajustado completamente en todas las capas del encoder y del decoder, excepto las partes de alineación temporal y los embeddings originales del tokenizador. Se añadieron 582 piezas bengalíes al tokenizador. La función de pérdida combinó 0,7 de atención y 0,3 de una cabeza CTC auxiliar (que no se incluye en la distribución final).

El entrenamiento constó de una primera pasada y unas 2,7 pasadas adicionales con SpecAugment, mostrando clips de Ben-10 tres veces por pasada. Después se promediaron los pesos de varias ejecuciones de ajuste extra con Ben-10 aplicando velocidad, volumen, ruido y habla de fondo aleatorios, suavizado de etiquetas y pesos promediados; la última incluyó Ben-10 más 34.948 clips sin dígitos (78,5 horas) con números escritos como palabras.

Datos de entrenamiento (parte visible en la model card):

| Fuente | Clips | Horas | Duración media (s) | Palabras medias | % horas |
|---|---|---|---|---|---|
| IndicVoices | 296.244 | 606,7 | 7,4 | 16,1 | 51,3 % |
| OpenSLR-53 | 217.391 | 214,1 | 3,5 | 3,2 | 18,1 % |
| Vaani | 114.219 | 157,3 | 5,0 | 11,2 | 13,3 % |
| Kathbath | 47.399 | 84,0 | 6,4 | 10,7 | 7,1 % |
| Ben-10 (dialectos regionales) | 11.837 | 52,7 | 16,0 | 34,8 | 4,5 % |
| Common Voice | 21.583 | 34,3 | 5,7 | 9,2 | 2,9 % |
| Shrutilipi | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible |

## Capacidades

- Transcripción automática de voz en bengalí (bangla) a texto, con puntuación cuando se usa la petición por defecto.
- Reconocimiento de dialectos regionales mediante decodificación por haces (`num_beams=4`), que en las pruebas del autor bajó el WER de Ben-10 unos 3 puntos.
- Manejo de audio largo: los clips de más de 15 segundos se cortan en puntos silenciosos y se vuelven a unir.
- Generación de números como palabras: los dígitos se suprimen vía `suppress_tokens` en la configuración de generación, porque el modelo a veces erraba el valor al escribir cifras.
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue con vLLM (`vllm[audio]>=0.36.0`) mediante la API `/v1/audio/transcriptions`.
- Control de repeticiones mediante `no_repeat_ngram_size=6` y `repetition_penalty=1.05` en vLLM.
- No soporta marcas de tiempo por palabra y no está entrenado para ellas en bengalí.

## Casos de uso

- Subtitulado y transcripción de medios en bengalí: el modelo convierte audio en texto con puntuación y puede trocear clips largos en puntos silenciosos, lo que encaja con flujos de generación de subtítulos donde no se necesitan timestamps exactos.
- Atención al cliente en centros de llamadas bangladeshíes: con 456 millones de parámetros se despliega en una sola GPU y transcripciones de llamadas de 5 a 30 segundos se resuelven con baja latencia; conviene revisar importes y fechas por la debilidad con números.
- Investigación sociolingüística y dialectal: permite transcribir corpus de dialectos regionales (Ben-10) con `num_beams=4`, aunque con WER del 58-62 % en los dialectos más difíciles (Chittagong, Kishoreganj) que exige revisión humana.
- Evaluación de calidad de datasets ASR: al servir como modelo de referencia rápido, se puede emplear para triage de grandes corpus de audio bengalí antes de una anotación humana.
- Archivado de radio y podcasts: transcripción batch de archivos largos mediante el troceado automático a 15 s y la re-unión posterior; ideal para digitalización de fondos sonoros.
- Prototipado de búsqueda por voz en bengalí: integrable con vLLM para exponer un endpoint HTTP compatible con OpenAI que un front-end pueda consumir.
- Pipelines de verificación de contenido: transcripción de audio subido por usuarios con `no_repeat_ngram_size=6` para evitar bucles, seguida de moderación basada en texto.

## Benchmarks y rendimiento

Evaluación con decodificación greedy, petición `<|nopnc|>`, `no_repeat_ngram_size=6`; mayúsculas y puntuación ignoradas.

| Fuente | Conjunto | Clips | Horas | WER | CER |
|---|---|---|---|---|---|
| Common Voice | test | 9.402 | 16,7 | 12,86 | 3,11 |
| FLEURS `bn_in` | test | 911 | 3,4 | 15,64 | 4,90 |
| Kathbath | validation | 2.236 | 4,1 | 9,53 | 1,84 |
| IndicVoices | validation | 4.005 | 6,6 | 13,29 | 4,71 |
| OpenSLR-37 | no usado en entrenamiento | 1.846 | 2,9 | 20,69 | 3,87 |
| Ben-10 (dialectos) | validation | 1.666 | 8,0 | 61,72 | 34,94 |
| Ben-10, petición `<|pnc|>` y 4 haces | validation | 1.666 | 8,0 | 57,90 | 31,20 |
| Oficiales (Common Voice + FLEURS) | test | 10.313 | 20,1 | 13,32 | 3,41 |

La versión anterior obtenía 13,68 de WER en los conjuntos oficiales y 67,34 en Ben-10. En vLLM, con penalización de repetición de 1,05, el WER fue 13,6 frente a 13,9 en Transformers sobre 400 clips oficiales, y 66,3 frente a 63,0 sobre 80 clips regionales. Los conjuntos de validación se usaron para monitorizar el entrenamiento y comparar versiones, por lo que sus cifras pueden ser ligeramente optimistas.

## Requisitos de hardware

- VRAM estimada en fp16: en torno a 1 GB de pesos (456 M de parámetros) más activaciones; el repo de 2,8 GB incluye ficheros auxiliares. En cuantización de 8 bits o 4 bits podría bajar de 0,5 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o más, como RTX 3060, RTX 4060, RTX 4070 o RTX 4090; también A100 o H100 para despliegue por lotes con vLLM.
- Opciones de despliegue: Transformers (`transformers>=5.27`, torch, librosa, accelerate), vLLM (`vllm[audio]>=0.36.0`) como servidor OpenAI-compatible con `/v1/audio/transcriptions`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica explícitamente que no ha probado la velocidad de inferencia y que `num_beams=4` es más lento que la decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| SayedShaun/cohere-transcribe-2.0-nano-bengali | 456,6 M | no disponible | bn | apache-2.0 | WER 13,32 en CV+FLEURS; 61,72 en Ben-10 |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | no incluye bn | no disponible | no soporta bengalí |
| Versión anterior del ajuste bengalí | no disponible | no disponible | bn | no disponible | WER 13,68 en CV+FLEURS; 67,34 en Ben-10 |
| Alternativas ASR bengalí (p. ej. wav2vec2/Whisper ajustados) | no disponible | no disponible | bn | no disponible | no disponible en la información proporcionada |

## Limitaciones y advertencias

- Dialectos regionales: todavía comete errores con frecuencia, con WER del 58 al 62 % en Ben-10; Chittagong y Kishoreganj son los más difíciles.
- Números: algunas palabras numéricas siguen saliendo mal o ausentes; hay que revisar importes, fechas y teléfonos.
- Repeticiones: el modelo puede quedarse repitiendo; se recomienda mantener `no_repeat_ngram_size=6` en la configuración de generación.
- vLLM ignora `suppress_tokens`, por lo que pueden aparecer cifras (3 de 300 transcripciones con números en las pruebas, una con valor incorrecto).
- Sin marcas de tiempo fiables: las partes de alineación temporal no se entrenaron para bengalí.
- Sin probar en audio ruidoso ni telefónico; tampoco se ha medido la velocidad de inferencia.
- Los idiomas originales del modelo base probablemente han empeorado tras el ajuste completo.
- En los conjuntos de validación las métricas pueden ser ligeramente optimistas por haber servido para seleccionar versión.
- Licencia Apache 2.0 sin restricciones conocidas para uso comercial, pero el modelo no es un lanzamiento oficial de Cohere; conviene revisar la licencia del modelo base y la procedencia de los datasets de entrenamiento antes de un uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SayedShaun/cohere-transcribe-2.0-nano-bengali
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
- Shrutilipi: https://huggingface.co/datasets/ai4bharat/Shrutilipi
- Vaani: https://huggingface.co/datasets/ARTPARK-IISc/Vaani
- Ben-10: https://huggingface.co/datasets/bengaliAI/Ben-10
- FLEURS: https://huggingface.co/datasets/google/fleurs
- OpenSLR-53: https://www.openslr.org/53/
- Common Voice: https://commonvoice.mozilla.org/
