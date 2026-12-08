# Synapsr/komz-max-v0.4

## Resumen

Komz Max v0.4 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (`br`), desarrollado por Synapsr dentro de la familia Komz. Se construye como un fine-tuning del checkpoint Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton, a su vez derivado de Whisper Large-v3-Turbo de OpenAI, y se distribuye exclusivamente en formato CTranslate2 para su uso directo con faster-whisper. Resuelve el problema de la transcripción de audio en bretón, una lengua de bajos recursos con escasa cobertura en los sistemas ASR comerciales.

El modelo parte de la arquitectura Whisper Large-v3-Turbo (809 millones de parámetros, encoder de 128 mel y decoder de 4 capas) y se ha afinado sobre un corpus de 301,9 horas de audio en bretón de alta precisión, que combina 76,2 horas de material humano verificado con 220 horas de radio bretona de seis emisoras y 6 horas en francés. Se ofrece en dos variantes: FP16 (1.622,9 MB) e INT8 (819,1 MB), con precisión prácticamente idéntica entre ambas.

Es relevante ahora porque cubre una lengua minoritaria con resultados competitivos frente a su modelo base, especialmente en dominios como radio (14,46 % WER en Selaou Gold) y voz común (5,11 % WER en Common Voice 22), y porque su licencia MIT y su compatibilidad directa con faster-whisper facilitan el despliegue en producción. La model card lo marca como versión archivada (legacy), sustituida por v0.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Large-v3-Turbo (encoder 128-mel + decoder de 4 capas) |
| Parametros totales | 809 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | CTranslate2 FP16 y CTranslate2 int8_float16 (INT8) |
| Idiomas soportados | bretón (`br`), francés (`fr`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (FP16 en raíz, INT8 en subcarpeta `int8/`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer encoder-decoder de Whisper Large-v3-Turbo, con un encoder que procesa espectrogramas de 128 bandas mel y un decoder reducido a 4 capas, lo que da un total de 809 millones de parámetros. Es un modelo de ASR puro: recibe audio y genera transcripción, sin capacidades de texto libre, razonamiento ni tool calling. La conversión a CTranslate2 permite su ejecución con faster-whisper.

El entrenamiento se realizó sobre 301,9 horas de audio en bretón, compuestas por 76,2 horas de material humano de alta precisión (corpus multi-hablante y de estudio), 220 horas de radio bretona de seis emisoras clasificadas como Tier-1 Platinum y 6 horas en francés. Se usaron pesos maestros en FP32 con precisión mixta BF16. La model card declara verificación de ausencia de fuga de test (zero test leakage) y menciona una errata metodológica de diciembre de 2026 sobre cifras anteriores en Common Voice 22, sin detallar el contenido completo de la corrección.

## Capacidades

- Transcripción de voz a texto en bretón y francés.
- Reconocimiento sobre audio de radio, estudio y voz común.
- Funcionamiento en FP16 e INT8 con precisión prácticamente equivalente.
- Compatibilidad directa con faster-whisper y CTranslate2 (`WhisperModel("Synapsr/komz-max-v0.4")`).
- Rendimiento declarado de 66,2× tiempo real en RTX 5080 (FP16) y 50,2× (INT8).
- Sin bucles de repetición declarados en Common Voice 22.
- No soporta tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de archivos de radio bretona: el modelo está entrenado con 220 horas de radio de seis emisoras y alcanza 14,46 % WER en Selaou Gold, por lo que es adecuado para digitalizar y subtitular emisiones.
- Subtitulado y archivo de medios en bretón: con 66,2× tiempo real en RTX 5080, permite procesar horas de audio en minutos para generar subtítulos y transcripciones buscables.
- Investigación lingüística y corpus de lenguas minoritarias: facilita la creación de corpus transcritos de bretón con una licencia MIT que permite su uso académico y comercial.
- Despliegue en servidores modestos: la variante INT8 de 819 MB con 50,2× tiempo real permite servir transcripción en GPUs de gama media o en CPU con mayor latencia.
- Aplicaciones de accesibilidad para hablantes de bretón: transcripción en tiempo casi real de conversaciones o contenido audiovisual para personas con dificultades auditivas.
- Preservación del patrimonio oral: transcripción de entrevistas, grabaciones históricas y material etnográfico en bretón para su catalogación y consulta.
- Integración en pipelines de procesamiento por lotes: la API de faster-whisper permite encolar ficheros y procesar grandes volúmenes con la variante INT8 para reducir coste de memoria.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Tamano | Velocidad (RTX 5080) | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) |
|---|---:|---:|---:|---:|---:|
| Komz Max v0.4 (CT2 FP16) | 1.623 MB | 66,2× RT | 14,46 % / 7,69 % | 46,03 % / 24,14 % | 5,11 % / 1,12 % |
| Komz Max v0.4 (CT2 INT8) | 819 MB | 50,2× RT | 14,48 % / 7,65 % | 45,53 % / 24,08 % | 4,91 % / 1,10 % |
| Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton (CT2) | 1.620 MB | 54,9× RT | 15,10 % / 8,51 % | 52,21 % / 29,79 % | ~4,52 % (model card del autor) |
| Synapsr/komz-mini-v0.3 (móvil) | 136,5 MB | 86,3× CPU / 1.459× GPU | 19,02 % / 10,20 % | 46,00 % / 25,42 % | 22,52 % / 10,10 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB para FP16 y 0,9 GB para INT8, más el overhead de runtime de CTranslate2.
- GPU recomendadas: RTX 5080 (referencia de velocidad del autor), RTX 4090, A100, H100; cualquier GPU con al menos 2 GB de VRAM libre para FP16.
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 3060, RTX 4060 y superiores; la variante INT8 reduce aún más el requisito.
- Despliegue: faster-whisper (recomendado, formato nativo CTranslate2), CTranslate2 directamente; no se distribuyen pesos en safetensors ni GGUF, por lo que llama.cpp/Ollama no son opciones directas sin conversión.
- Latencia y throughput declarados: 66,2× tiempo real en FP16 y 50,2× en INT8 sobre RTX 5080; 86,3× en CPU y 1.459× en GPU para el modelo mini de referencia, no aplicable a este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER Selaou Gold | WER Public Gold | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Komz Max v0.4 | 809 M | audio 30 s | 14,46 % | 46,03 % | MIT | Hugging Face (CTranslate2) |
| Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton | 809 M | audio 30 s | 15,10 % | 52,21 % | no disponible | Hugging Face |
| Synapsr/komz-mini-v0.3 | no disponible (136 MB) | audio 30 s | 19,02 % | 46,00 % | no disponible | Hugging Face |
| Whisper Large-v3-Turbo original | 809 M | audio 30 s | no disponible | no disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- Modelo archivado (legacy): la model card indica que ha sido sustituido por Synapsr/komz-max-v0.5, con mejoras de hasta -20,27 puntos de WER en bretón blind Gwenedeg/Vannetais.
- Resultados de benchmarks no verificados (`verified: false`): las cifras proceden del autor y no han sido validadas de forma independiente.
- WER elevado en Public Gold Dev (46,03 % FP16): el rendimiento es muy variable según el dominio; no es adecuado para audio fuera de los dominios de entrenamiento sin evaluación previa.
- Errata metodológica declarada en diciembre de 2026 sobre cifras anteriores de Common Voice 22; la model card no detalla el alcance completo de la corrección.
- Cobertura limitada a bretón y francés; no soporta otros idiomas ni tareas de texto.
- Sin capacidades de tool calling, agentes, visión ni razonamiento multi-paso.
- Solo se distribuye en CTranslate2; no hay pesos safetensors ni GGUF, lo que limita su uso fuera de faster-whisper/CTranslate2.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base Bretagne y de Whisper Large-v3-Turbo.
- Riesgo de alucinación y bucles de repetición inherente a los modelos Whisper, aunque el autor declara ausencia de bucles en Common Voice 22.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-max-v0.4
- Modelo base: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton
- Versión sucesora: https://huggingface.co/Synapsr/komz-max-v0.5
- Modelo mini de la familia: https://huggingface.co/Synapsr/komz-mini-v0.3
- Conversión CT2 del modelo base: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Sitio del proyecto Komz: https://komz.synapsr.io
- faster-whisper (GitHub): https://github.com/SYSTRAN/faster-whisper
- Dataset Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
