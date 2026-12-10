# yaracostas/DOSPI-Whisper-Medium-Synthetic

## Resumen

DOSPI-Whisper-Medium-Synthetic (M1) es un modelo experimental de reconocimiento automático del habla (ASR) para castellano y gallego, desarrollado en el marco del proyecto académico DOSPI. Se obtiene mediante un fine-tuning completo de `openai/whisper-medium` sobre un corpus sintético de dominio médico en español y gallego, con el objetivo de estudiar la adaptación del modelo base al dictado clínico en ambos idiomas.

El modelo parte de la arquitectura Whisper Medium de OpenAI, un transformer encoder-decoder de 763.857.920 parámetros (unos 764 millones) especializado en transcripción de audio de hasta 30 segundos a 16 kHz. El entrenamiento se realizó sobre 7.910 audios sintéticos de entrenamiento y 883 de validación, con una duración conjunta aproximada de 9,41 horas, durante tres épocas con tasa de aprendizaje 1e-5 y batch efectivo de 16.

Su relevancia es doble: por un lado, aborda un dominio (ASR médico en gallego y castellano) con pocos recursos públicos; por otro, documenta una mejora sustancial frente al modelo base en un test humano independiente de 150 grabaciones, con un WER que baja del 16,87 % al 8,47 %. Se trata, no obstante, de un modelo de investigación no validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Medium) |
| Parametros totales | 763.857.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 30 segundos de audio por ventana (límite nativo de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (castellano), gl (gallego) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-medium |
| Tamano del repositorio | 3,1 GB |
| Pipeline | automatic-speech-recognition |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de Whisper Medium: un encoder de audio que procesa espectrogramas log-Mel de 30 segundos y un decoder autorregresivo que genera tokens de texto condicionados por el idioma y la tarea. El fine-tuning fue completo (no se congelaron capas), con tres épocas, tasa de aprendizaje 1e-5, semilla 42, batch por dispositivo 4 y acumulación de gradientes 4 (batch efectivo 16), seleccionando el checkpoint por pérdida de validación. El entrenamiento se ejecutó en una GPU A100 del CESGA.

El corpus de entrenamiento es sintético y de dominio médico ES-GL: 7.910 audios de entrenamiento y 883 de validación, con una duración conjunta aproximada de 9,41 horas. El autor indica que las particiones se separaron por grupos de frase original y se comprobaron coincidencias de texto normalizado; en los datos reales se separaron los hablantes de entrenamiento y validación, y el test humano se mantuvo independiente. No se documentan fases de RLHF ni DPO; el ajuste es supervisado sobre transcripciones.

## Capacidades

- Transcripción de voz a texto en castellano y gallego, con selección de idioma mediante el parámetro `language` (`es` o `gl`).
- Reconocimiento de habla de dominio médico: frases clínicas, terminología sanitaria y dictado de lectura en ambos idiomas.
- Procesamiento de audio mono a 16 kHz de hasta 30 segundos por ventana, con la posibilidad de segmentar audios más largos.
- Integración nativa con `transformers` mediante `AutoProcessor` y `AutoModelForSpeechSeq2Seq`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Tarea de transcripción (`task="transcribe"`); no se documenta soporte explícito de traducción entre idiomas.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Dictado clínico asistido: transcripción de notas médicas dictadas por profesionales en castellano o gallego, aprovechando el ajuste al dominio y la mejora de WER frente al modelo base en el test del autor.
- Documentación de consulta en gallego: generación de transcripciones en gallego para historiales o informes, un idioma con menor cobertura en modelos ASR generalistas.
- Investigación en ASR de bajo recurso: uso como punto de partida o referencia en experimentos de adaptación de Whisper a dominios especializados con corpus sintéticos.
- Evaluación de pipelines sintéticos de datos: el modelo sirve para medir el impacto de entrenar con voz sintética frente a voz real en tareas ASR.
- Prototipado de asistentes de voz sanitarios: integración en demos de captura de voz en entornos simulados, siempre con revisión humana de la transcripción.
- Benchmarking interno de ASR médico: comparación de WER/CER con otros fine-tunings de Whisper sobre el mismo test independiente de 150 grabaciones.

## Benchmarks y rendimiento

Test independiente de 150 grabaciones humanas (75 por idioma) de lectura de frases médicas. Métricas en porcentaje; menor es mejor.

| Modelo | WER original | CER original | WER postprocesado | CER postprocesado |
|---|---:|---:|---:|---:|
| Whisper Medium base (M0) | 16,87 % | 5,97 % | 14,29 % | 3,84 % |
| M1 (este modelo) | 8,47 % | 2,36 % | 8,47 % | 2,36 % |

El postprocesamiento de números se aplicó únicamente en la evaluación y no está incorporado al modelo. Los resultados corresponden a este test concreto y no demuestran eficacia clínica ni significación estadística.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 3 GB solo para pesos (764 M de parámetros), más overhead de activaciones y del processor.
- VRAM estimada en fp16/bf16: aproximadamente 1,5-2 GB para pesos, con margen adicional para el encoder y el decoder.
- GPU recomendadas: A100 (usada en entrenamiento), H100, L4, A10G o RTX 3090/4090 para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas con 4-6 GB o más de VRAM en fp16 (por ejemplo, RTX 3060, RTX 4060, RTX 2070).
- Opciones de despliegue: `transformers` con PyTorch (documentado por el autor), endpoints de Hugging Face; no se documenta compatibilidad explícita con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | WER en test del autor |
|---|---|---|---|---|---|
| DOSPI-Whisper-Medium-Synthetic (M1) | 763.857.920 | 30 s por ventana | es, gl | no disponible | 8,47 % |
| openai/whisper-medium (M0) | 763.857.920 | 30 s por ventana | multilingüe | MIT (modelo base) | 16,87 % |
| openai/whisper-small | ~244 M | 30 s por ventana | multilingüe | MIT | no disponible en este test |

La comparación directa solo es posible con el modelo base, ya que el test de 150 grabaciones es propio del proyecto DOSPI. Frente a Whisper Medium, M1 reduce el WER a aproximadamente la mitad, a costa de especializarse en dos idiomas y en dominio médico. No se dispone de datos de otros fine-tunings médicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está validado para decisiones clínicas ni para uso diagnóstico.
- Puede cometer errores en términos médicos, cifras, negaciones y nombres de medicamentos, con riesgo relevante en contextos sanitarios.
- El test de evaluación es reducido (150 grabaciones) y de habla leída; no representa todos los acentos, entornos acústicos ni situaciones clínicas reales.
- El corpus de entrenamiento es sintético (9,41 horas), lo que puede introducir un dominio limitado y sesgos propios del generador de voz.
- La licencia no está disponible: los permisos de redistribución de pesos y las condiciones de los datos de entrenamiento deben confirmarse antes de cualquier uso, incluido el comercial.
- El postprocesamiento de números usado en la evaluación no forma parte del modelo; sin él, el rendimiento en producción puede diferir del reportado.
- Solo cubre castellano y gallego; no se documenta soporte para otras lenguas.
- Las grabaciones humanas del test no se distribuyen, lo que limita la reproducibilidad externa de las métricas.
- El propio autor advierte que la ficha no concede ninguna licencia adicional.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/yaracostas/DOSPI-Whisper-Medium-Synthetic)
- [Modelo base openai/whisper-medium](https://huggingface.co/openai/whisper-medium)
- [Corpus sintético DOSPI ES-GL](https://huggingface.co/datasets/yaracostas/DOSPI-Synthetic-Medical-Speech-ES-GL)
- [Código, metodología y métricas (GitHub)](https://github.com/yaracostas/piia2-26/tree/main/entregas/cu-13-sintese-voz/dataset_sintetico)
