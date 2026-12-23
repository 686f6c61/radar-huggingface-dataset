# turaco-research/turaco-asr-wes-small-v3

## Resumen

Turaco Kongossa (identificador en el Hub `turaco-research/turaco-asr-wes-small-v3`) es un modelo de reconocimiento automático del habla (ASR) especializado en *Cameroonian Pidgin English* (WES), un idioma incluido en Common Voice. Lo desarrolla Turaco Research como parte de su familia de modelos de voz para lenguas africanas y se obtiene mediante *fine-tuning* de `openai/whisper-small` (aproximadamente 241,7 millones de parámetros) sobre grabaciones de Mozilla Common Voice 27.0.

El modelo transcribe audio de 16 kHz mono en hasta 30 segundos y conserva la ortografía pidgin empleada en Common Voice. Su relevancia radica en que los sistemas ASR multilingües genéricos suelen degradar gravemente el pidgin camerunés; Kongossa reduce el WER en 15,01 puntos porcentuales y el CER en 9,91 puntos porcentuales frente a la versión anterior `turaco-asr-wes-base` evaluada sobre las mismas 454 grabaciones de test.

Se publica con pesos completos de Whisper, procesador, ajustes de generación y datos de evaluación en formato `safetensors` bajo la librería `transformers`. El autor lo etiqueta como experimental y recomienda su uso en grabaciones cortas, verificando nombres, números y palabras omitidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 30 segundos por segmento (ventana estándar de Whisper) |
| Tipos de cuantizacion | No disponible (pesos en `safetensors` de precisión completa; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | WES (Cameroonian Pidgin English); el modelo base soporta multilingüe, pero el fine-tuning se centra en pidgin |
| Licencia | No disponible explícitamente; se remite a la licencia del modelo upstream `openai/whisper-small` y a los términos del dataset Common Voice |
| Formato de pesos | `safetensors` (repo de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder con 241,7 millones de parámetros diseñado para transcripción y traducción de voz. Turaco Research aplicó *fine-tuning* sobre pares de audio de 16 kHz mono y transcripciones validadas de Mozilla Common Voice 27.0 en la variante Cameroon Pidgin, manteniendo todas las grabaciones de una misma frase normalizada en un único split para evitar fugas de datos.

El conjunto de entrenamiento consta de 8.464 grabaciones (9,624 horas, 16 identificadores de hablante), validación de 92 grabaciones (0,109 horas, 14 hablantes) y test de 454 grabaciones (0,525 horas, 15 hablantes). El entrenamiento se realizó en una NVIDIA H100 con AdamW, tasa de aprendizaje máxima de 7e-06 y tamaño de lote efectivo de 32, aplicando *time masking* y *frequency masking* solo durante el entrenamiento. Se seleccionó el paso 795 minimizando la suma de WER y CER en validación (WER 14,51 %, CER 7,34 % en validación). No se menciona RLHF, DPO ni decodificación especulativa; la decodificación por defecto es greedy y se ofrecen cinco haces como alternativa.

## Capacidades

- Transcripción de voz a texto en Cameroonian Pidgin English (WES) con la ortografía pidgin de Common Voice.
- Procesamiento de audio mono de 16 kHz con duración de hasta 30 segundos por segmento.
- Decodificación configurable: greedy (`num_beams=1`, por defecto) o búsqueda por haces (`num_beams=5`), que mejora WER/CER a costa de mayor tiempo de decodificación.
- Compatibilidad con la API `pipeline("automatic-speech-recognition")` de `transformers` (versión 4.57.6 en el ejemplo del autor) y con `endpoints_compatible`.
- Uso del token de idioma inglés (`language="en"`) para seleccionar la configuración de Whisper empleada en el entrenamiento; la salida permanece en pidgin.
- No se documentan capacidades de *tool calling*, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción de entrevistas y testimonios en pidgin camerunés: el modelo convierte grabaciones cortas (hasta 30 segundos por segmento) en texto con la ortografía pidgin estándar de Common Voice, útil para proyectos de documentación lingüística.
- Subtitulado de vídeos y contenido local: se segmenta el audio en bloques de hasta 30 segundos y se transcribe cada bloque con `num_beams=5` para maximizar la precisión, integrándolo en un pipeline de postproducción.
- Investigación en ASR de bajos recursos: sirve como línea base reproducible (pesos, métricas y datos de evaluación publicados) para comparar nuevos modelos de pidgin camerunés.
- Sistemas de atención ciudadana en Camerún: transcripción de mensajes de voz cortos en aplicaciones de servicios públicos o salud, con verificación humana posterior de nombres y números.
- Análisis de encuestas y llamadas de campo: procesamiento por lotes de grabaciones de 16 kHz mono para extraer texto y aplicar después análisis cualitativo o etiquetado.
- Prototipos de asistentes de voz locales: al ser un Whisper small (1,0 GB en el repo), puede ejecutarse en hardware modesto para demos y pruebas de concepto en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre las mismas 454 grabaciones de test (menor es mejor):

| Modelo | Decodificación | WER | CER |
|---|---|---:|---:|
| turaco-asr-wes-base | Greedy | 37,10 % | 21,26 % |
| Turaco Kongossa | Greedy | 22,10 % | 11,35 % |
| Turaco Kongossa | Five beams | **20,12 %** | **10,35 %** |

Mejora frente a `turaco-asr-wes-base` con greedy: 15,01 puntos porcentuales de WER y 9,91 puntos de CER. En validación (paso 795): WER 14,51 % y CER 7,34 %. También se probaron los pesos publicados en una GPU L4 con cinco haces, manteniendo el greedy como configuración por defecto. El scoring ignora mayúsculas y la mayor parte de la puntuación. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU o HumanEval, no aplicables a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 241,7 millones de parámetros en `safetensors` de precisión completa el peso ronda 1 GB, por lo que la inferencia en FP32/FP16 cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor reporta evaluación en NVIDIA L4 y entrenamiento en NVIDIA H100; para inferencia son suficientes GPUs de gama media o incluso CPU para audios cortos.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060 o superiores), aunque no se publican cifras medidas.
- Opciones de despliegue: `transformers` (`pipeline("automatic-speech-recognition")`), endpoints compatibles del Hub; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica que `num_beams=5` implica mayor tiempo de decodificación que greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER (test pidgin) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turaco Kongossa (`turaco-asr-wes-small-v3`) | 241,7 M | Hasta 30 s | 20,12 % (5 haces) / 22,10 % (greedy) | No disponible (remite a upstream) | Hub de Hugging Face |
| turaco-asr-wes-base | No disponible (Whisper small, ~241 M) | Hasta 30 s | 37,10 % (greedy) | No disponible | Hub de Hugging Face |
| openai/whisper-small | 241,7 M | Hasta 30 s | No disponible para pidgin camerunés | Licencia MIT (upstream) | Hub de Hugging Face |

No se dispone de datos comparativos frente a otros modelos ASR especializados en pidgin camerunés en la información proporcionada.

## Limitaciones y advertencias

- El test contiene 50 frases ausentes del entrenamiento, pero los hablantes se solapan entre splits: las métricas miden frases nuevas leídas por voces conocidas, no hablantes nuevos.
- Los resultados no establecen precisión en conversaciones, grabaciones ruidosas ni audio largo.
- El scoring ignora mayúsculas y la mayor parte de la puntuación, lo que puede sobreestimar la calidad percibida del texto.
- Riesgo de errores en nombres propios, números y palabras omitidas; el autor recomienda verificar las transcripciones contra el audio antes de confiar en ellas.
- Licencia no especificada de forma explícita: el uso comercial depende de la licencia de `openai/whisper-small` y de los términos de Mozilla Common Voice, que deben revisarse.
- Modelo etiquetado como experimental y con muy pocas descargas (18) y likes (1) en el momento de la consulta; no hay evidencia de uso en producción.
- Limitado a audio de 16 kHz mono y segmentos de hasta 30 segundos; audios más largos requieren segmentación previa.
- Sesgos conocidos: no documentados por el autor; el conjunto de entrenamiento procede de 16 hablantes de Common Voice, lo que limita la diversidad de acentos y condiciones de grabación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turaco-research/turaco-asr-wes-small-v3
- Organización Turaco Research: https://huggingface.co/turaco-research
- Modelo base: https://huggingface.co/openai/whisper-small
- Código y guía de entrenamiento: https://github.com/turaco-research/turaco-kongossa-asr-wes
- Dataset Mozilla Common Voice 27.0 — Cameroon Pidgin: https://mozilladatacollective.com/datasets/cmu61lm5800kco107ohj0e507
- Repositorio OpenAI Whisper: https://github.com/openai/whisper
- Versión anterior: https://huggingface.co/turaco-research/turaco-asr-wes-base
