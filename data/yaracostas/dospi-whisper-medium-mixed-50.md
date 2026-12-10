# yaracostas/DOSPI-Whisper-Medium-Mixed-50

## Resumen

DOSPI-Whisper-Medium-Mixed-50 (también referido como M4) es un modelo experimental de reconocimiento automático del habla (ASR) para castellano y gallego, desarrollado en el marco del proyecto académico DOSPI. Se construye mediante fine-tuning completo de `openai/whisper-medium` sobre un subconjunto mixto de audio sintético y real orientado al dictado médico. El objetivo es medir cuánto mejora un Whisper Medium genérico cuando se adapta a un dominio especializado y bilingüe (español-gallego) con un corpus pequeño pero controlado.

El modelo conserva la arquitectura encoder-decoder transformer propia de la familia Whisper, con unos 764 millones de parámetros y una ventana de audio de 30 segundos por segmento. La aportación principal no es arquitectónica sino de adaptación de dominio: el autor reporta una reducción drástica del WER en un test independiente de frases médicas leídas, pasando del 16,87 % del modelo base al 6,07 % de M4 antes de postprocesado.

Es relevante ahora porque ejemplifica una tendencia práctica: especializar modelos ASR abiertos en dominios verticales (sanidad, legal, técnico) y en lenguas minorizadas como el gallego, donde los modelos generalistas tienen un rendimiento notablemente peor. No obstante, se trata de un artefacto de investigación con 0 descargas en el momento de la consulta, sin licencia declarada y sin validación clínica, por lo que su uso en producción exige cautela y verificación propia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper Medium) |
| Parametros totales | 763.857.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana nativa de Whisper) |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos en safetensors sin cuantizar) |
| Idiomas soportados | es (castellano), gl (gallego) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,1 GB |
| Modelo base | openai/whisper-medium |
| Libreria | transformers |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-medium`, un transformer encoder-decoder con atención estándar y 764 millones de parámetros, diseñado originalmente para transcripción multilingüe sobre ventanas de 30 segundos de audio a 16 kHz. El fine-tuning fue completo (no LoRA ni adaptadores) durante tres épocas, con tasa de aprendizaje 1e-5, semilla 42, batch por dispositivo 4 y acumulación de gradientes 4 (batch efectivo 16), seleccionando el checkpoint por pérdida de validación. El entrenamiento se ejecutó en una GPU A100 del CESGA.

Los datos consisten en un subconjunto mixto equilibrado aproximadamente al 50 % por duración de cada origen, con 6.974 audios de entrenamiento y 744 de validación, sumando unas 9,40 horas. El corpus combina audio sintético (generado en el proyecto DOSPI ES-GL) y audio humano real. El autor aplicó controles de fuga: separación por grupos de frase original en el sintético, verificación de coincidencias de texto normalizado y separación de hablantes entre entrenamiento y validación en los datos reales. El test humano de 150 grabaciones (75 por idioma) se mantuvo completamente independiente. No se menciona uso de RLHF ni DPO; es un fine-tuning supervisado clásico con entropía cruzada.

## Capacidades

- Transcripción de voz a texto en castellano y gallego, con selección explícita de idioma mediante el parámetro `language` en `generate`.
- Adaptación al dominio médico: vocabulario y fraseología de dictado clínico, con mejoras sustanciales frente al modelo base en el test del autor.
- Manejo de audio mono a 16 kHz en segmentos de hasta 30 segundos, el límite nativo de Whisper; para audios más largos es necesario trocear y concatenar.
- Compatible con el ecosistema `transformers` (`AutoProcessor`, `AutoModelForSpeechSeq2Seq`) y con endpoints compatibles según los tags del repositorio.
- Tareas de transcripción (`task="transcribe"`); la traducción a inglés no está declarada como objetivo del fine-tuning.
- No se declaran capacidades de tool calling, agentes, visión, audio generation ni modo de razonamiento extendido; es un modelo ASR puro.

## Casos de uso

- Dictado médico asistido: transcripción de notas clínicas dictadas por personal sanitario en castellano o gallego, aprovechando la adaptación al vocabulario médico. Adecuado por el salto de WER reportado (16,87 % a 6,07 %) en frases médicas leídas, aunque requiere revisión humana.
- Documentación clínica bilingüe en Galicia: entornos donde el profesional alterna castellano y gallego y se necesita un único modelo que cubra ambos idiomas sin cambiar de pipeline.
- Prototipos de investigación en ASR de dominio: base para experimentos de adaptación de Whisper a vocabularios especializados con corpus pequeños (menos de 10 horas), replicando la metodología del autor.
- Generación de transcripciones para corpus de evaluación: uso como sistema de referencia en estudios comparativos de ASR médico o de lenguas minorizadas.
- Subtitulado de material formativo sanitario: transcripción de clases, simulaciones o vídeos de formación médica en español y gallego para generar subtítulos revisables.
- Preprocesado de audio para pipelines de NLP clínico: convertir grabaciones de consulta en texto para posteriores tareas de extracción de entidades o resumen, siempre con supervisión y sin uso en decisiones clínicas.
- Evaluación comparativa de modelos base frente a especializados: útil como punto de control en estudios que midan el efecto del fine-tuning de dominio en Whisper Medium.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un test independiente de 150 grabaciones humanas (75 por idioma) de lectura de frases médicas. Métricas en porcentaje; menor es mejor.

| Modelo | WER original | CER original | WER postprocesado | CER postprocesado |
|---|---:|---:|---:|---:|
| Whisper Medium base (M0) | 16,87 % | 5,97 % | 14,29 % | 3,84 % |
| DOSPI-Whisper-Medium-Mixed-50 (M4) | 6,07 % | 1,87 % | 5,77 % | 1,55 % |

El postprocesado de números se aplicó únicamente durante la evaluación y no está incorporado al modelo. El autor advierte que los resultados corresponden a este test concreto, de habla leída y tamaño reducido, y no demuestran eficacia clínica ni significación estadística. No se han publicado resultados en benchmarks estándar (Common Voice, FLEURS, MLS) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 3 GB solo para pesos, más overhead de activaciones y procesador; en la práctica unos 4-6 GB con batch 1.
- En fp16/bf16: aproximadamente 1,6 GB de pesos, con un consumo total típico de 2-4 GB según longitud de audio y batch.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060, RTX 4090, así como en GPUs de 8 GB con margen amplio.
- GPU recomendadas para producción: A100, H100, L40S o A10G para throughput alto; RTX 4090 para desarrollo y despliegues pequeños.
- Despliegue: `transformers` con `AutoModelForSpeechSeq2Seq`, servidores tipo TGI o vLLM (soporte ASR variable según versión), y exportación a otros runtimes si se convierte a formatos alternativos (no se distribuyen GGUF ni ONNX en el repositorio).
- CPU: viable para uso puntual con `transformers` en fp32, aunque con latencia alta; no hay cuantizaciones publicadas que faciliten CPU-only.
- Latencia y throughput: no disponibles en la información proporcionada; para Whisper Medium en A100 se suele situar en el orden de decenas de segmentos de 30 s por segundo en batch, pero no hay medición específica de este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DOSPI-Whisper-Medium-Mixed-50 | 764 M | 30 s | es, gl | no disponible | Hugging Face, 0 descargas |
| openai/whisper-medium | 764 M | 30 s | multilingüe (99 idiomas) | MIT (según OpenAI) | Hugging Face, ampliamente usado |
| openai/whisper-large-v3 | 1.550 M | 30 s | multilingüe | MIT (según OpenAI) | Hugging Face |
| whisper-small | 244 M | 30 s | multilingüe | MIT (según OpenAI) | Hugging Face |

Frente a `whisper-medium` original, DOSPI-M4 sacrifica cobertura multilingüe a cambio de mejor WER en dominio médico es-gl según el test del autor. Frente a `whisper-large-v3`, el modelo de OpenAI tiene el doble de parámetros y mejor rendimiento general, pero no está especializado en gallego ni en dictado médico. No se dispone de comparaciones publicadas con otros modelos ASR especializados en gallego (por ejemplo, variantes de Whisper fine-tuneadas por la comunidad) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor declara explícitamente que no está validado para decisiones clínicas.
- Errores documentados en términos médicos, números, negaciones y nombres de medicamentos, categorías críticas en contexto sanitario.
- El test de evaluación es reducido (150 grabaciones) y de habla leída; no representa acentos diversos, ruido ambiental ni habla espontánea de consulta real.
- Sin significación estadística demostrada en la comparación de resultados.
- Licencia no declarada: los permisos de redistribución de pesos y las condiciones de los datos de entrenamiento deben confirmarse antes de cualquier uso, incluido el comercial. La model card indica que no concede licencia adicional.
- Cobertura limitada a castellano y gallego; no debe esperarse buen rendimiento en otros idiomas pese a heredar el tokenizador multilingüe de Whisper.
- Ventana de 30 segundos: requiere segmentación externa para audios largos, con riesgo de cortes en frases y pérdida de contexto entre segmentos.
- Riesgo de alucinación típico de Whisper en silencios, ruido o audio de baja calidad; conviene aplicar detección de actividad de voz y filtros post-transcripción.
- Sin cuantizaciones publicadas ni formatos alternativos (GGUF, ONNX), lo que limita despliegues en entornos sin GPU.
- Sesgos potenciales heredados del corpus sintético y del modelo base, no evaluados en la información disponible.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yaracostas/DOSPI-Whisper-Medium-Mixed-50
- Modelo base: https://huggingface.co/openai/whisper-medium
- Código, metodología y métricas: https://github.com/yaracostas/piia2-26/tree/main/entregas/cu-13-sintese-voz/dataset_sintetico
- Corpus sintético DOSPI ES-GL: https://huggingface.co/datasets/yaracostas/DOSPI-Synthetic-Medical-Speech-ES-GL
