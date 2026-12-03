# turaco-research/turaco-asr-wes-base

## Resumen

turaco-asr-wes-base es un modelo de reconocimiento automático del habla (ASR) desarrollado por Turaco Research, una iniciativa centrada en tecnología de lenguaje y voz para lenguas africanas de bajos recursos. El modelo transcribe inglés pidgin camerunés (código ISO `wes`), una variedad lingüística ampliamente hablada en Camerún pero prácticamente ausente de los sistemas ASR comerciales. Se trata de un fine-tuning de OpenAI Whisper Base, lo que explica su reducido tamaño y su integración directa con el ecosistema Transformers.

El modelo resuelve un problema concreto de cobertura lingüística: los sistemas ASR multilingües convencionales obtienen tasas de error muy elevadas sobre pidgin camerunés. Según la model card, el modelo base lograba un WER del 86,92 % sobre el conjunto de test de Common Voice, mientras que este checkpoint lo reduce al 40,02 %, una mejora sustancial aunque todavía lejos de niveles de producción para muchas aplicaciones. La relevancia actual radica en que se publica como investigación abierta (Apache 2.0) con pesos completos, procesador, ajustes de generación y resultados de evaluación reproducibles.

Con 72,6 millones de parámetros y un repositorio de 0,3 GB, es un modelo ligero pensado para experimentación y para sentar bases de despliegue local en la región. La release se etiqueta explícitamente como experimental y el propio autor reconoce que el despliegue en navegador y móvil son objetivos pendientes de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Base de OpenAI, fine-tuning completo) |
| Parametros totales | 72.593.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper Base usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés pidgin camerunés (`wes`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de OpenAI Whisper Base, una arquitectura transformer encoder-decoder diseñada para ASR, y aplica un fine-tuning completo de todos los pesos (no solo del decoder). El entrenamiento se realizó durante 3 épocas sobre una Tesla T4 con el optimizador AdamW, learning rate de 1e-05 y batch efectivo de 32. Los datos de entrenamiento consisten en 6.171 grabaciones validadas (7,04 horas) de 9 hablantes, extraídas de Mozilla Common Voice Scripted Speech 27.0 — Cameroon Pidgin. El audio se procesó en mono a 16 kHz y se conservaron las transcripciones originales en ortografía pidgin.

La configuración de generación emplea modo de transcripción y el token de control de idioma inglés, lo que resulta coherente con el origen del modelo base. El checkpoint publicado corresponde a la época con menor WER de desarrollo (33,38 %). No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa. La partición de evaluación mantiene separados a los hablantes de desarrollo y test, y el subconjunto de "nuevos hablantes y prompts" excluye además frases vistas en entrenamiento tras normalización de texto.

## Capacidades

- Transcripción de voz a texto en inglés pidgin camerunés, con salida en ortografía pidgin.
- Procesamiento de audio mono a 16 kHz mediante el pipeline `automatic-speech-recognition` de Transformers.
- Integración directa con la librería Transformers y el ecosistema Hugging Face.
- Incluye procesador y ajustes de generación listos para uso.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada al par inglés/pidgin camerunés; no cubre otras lenguas africanas.

## Casos de uso

- Transcripción de entrevistas y testimonios en pidgin camerunés: el modelo permite digitalizar grabaciones de campo en investigación social o lingüística, con la advertencia de que el WER del 40 % exige revisión humana posterior.
- Subtitulado experimental de contenido local: para vídeos o pódcast en pidgin, el modelo puede generar borradores de subtítulos que un editor corrige, reduciendo el coste frente a la transcripción manual desde cero.
- Investigación lingüística y documentación de lenguas: útil para crear corpus anotados de pidgin a partir de audio de Common Voice u otras fuentes, dado que conserva la ortografía original.
- Prototipos de asistentes de voz locales: al ser un modelo de 72,6 M de parámetros, puede ejecutarse en hardware modesto para validar flujos de voz a texto antes de invertir en modelos mayores.
- Evaluación comparativa de ASR de bajos recursos: sirve como baseline reproducible para medir mejoras de futuros modelos sobre pidgin camerunés, con métricas ya publicadas (WER 40,02 % en test completo).
- Educación y accesibilidad: transcripción de material formativo o comunicaciones en pidgin para generar texto buscable, siempre con revisión humana por la tasa de error actual.
- Filtrado y búsqueda de archivos de audio: indexación aproximada de grabaciones en pidgin para localizar fragmentos por palabra clave, aceptando el ruido del 40 % de WER como coste asumible en búsqueda.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre particiones held-out de Mozilla Common Voice (WER y CER, menor es mejor):

| Particion de test | WER modelo base | WER turaco-asr-wes-base | CER modelo base | CER turaco-asr-wes-base |
|---|---:|---:|---:|---:|
| Todos los clips de test (322) | 86,92 % | 40,02 % | 59,42 % | 24,09 % |
| Nuevos hablantes y prompts (80) | 79,20 % | 43,98 % | 48,71 % | 28,06 % |

El checkpoint publicado se seleccionó por tener el menor WER de desarrollo: 33,38 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 72,6 M de parámetros; holgadamente por debajo de 1 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una Tesla T4, lo que indica que ese hardware es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, GTX 1660, etc.) e incluso en CPU para uso no interactivo.
- Opciones de despliegue: pipeline de Transformers, endpoints compatibles de Hugging Face; el uso con vLLM, llama.cpp u Ollama no está documentado para este modelo (Whisper no es compatible con llama.cpp/Ollama de forma nativa).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Rendimiento en pidgin |
|---|---|---|---|---|---|
| turaco-asr-wes-base | 72,6 M | ventanas de 30 s (Whisper Base) | `wes` | Apache 2.0 | WER 40,02 % (test completo) |
| OpenAI Whisper Base | 74 M | ventanas de 30 s | multilingüe (~99 idiomas) | MIT | WER 86,92 % (test completo) |
| OpenAI Whisper Small | 244 M | ventanas de 30 s | multilingüe (~99 idiomas) | MIT | no disponible |
| OpenAI Whisper Medium | 769 M | ventanas de 30 s | multilingüe (~99 idiomas) | MIT | no disponible |

La comparación con Whisper Small y Medium es pertinente por tamaño y familia, pero no se dispone de sus resultados sobre pidgin camerunés en la información proporcionada. Frente al modelo base, la mejora es de 46,9 puntos de WER en el test completo y de 35,2 puntos en el subconjunto de nuevos hablantes.

## Limitaciones y advertencias

- WER del 40,02 % en test completo: sigue siendo elevado para producción sin revisión humana; el subconjunto de nuevos hablantes empeora hasta el 43,98 %.
- Entrenado solo con 7,04 horas de audio de 9 hablantes: alta probabilidad de sobreajuste a esas voces y de degradación con hablantes no vistos.
- El corpus de evaluación es habla leída (Common Voice); el rendimiento en habla conversacional, con ruido o en dispositivo no se ha medido.
- Riesgo de alucinación en la transcripción, especialmente con audio ruidoso o acentos alejados de los datos de entrenamiento.
- Etiquetado como experimental por el propio autor; no recomendado para uso crítico sin validación adicional.
- Sesgos derivados de la composición demográfica de Common Voice (9 hablantes) y de la variedad de pidgin representada.
- Licencia Apache 2.0 permite uso comercial, pero la calidad actual no justifica su uso en producción sin control humano.
- El token de control de idioma es inglés, lo que puede introducir sesgos hacia la ortografía inglesa en casos ambiguos.
- Despliegue en navegador y móvil no validado todavía según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turaco-research/turaco-asr-wes-base
- Organización Turaco Research: https://huggingface.co/turaco-research
- Modelo base OpenAI Whisper Base: https://huggingface.co/openai/whisper-base
- Dataset Mozilla Common Voice Scripted Speech 27.0 — Cameroon Pidgin: https://mozilladatacollective.com/datasets/cmu61lm5800kco107ohj0e507
- Métricas de entrenamiento y evaluación (metrics.json): https://huggingface.co/turaco-research/turaco-asr-wes-base/blob/main/metrics.json
