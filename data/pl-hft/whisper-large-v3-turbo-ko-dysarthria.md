# PL-HFT/whisper-large-v3-turbo-ko-dysarthria

## Resumen

Whisper-large-v3-turbo-ko-dysarthria es un modelo de reconocimiento automático del habla (ASR) en coreano, derivado de `openai/whisper-large-v3-turbo` mediante la fusión de un adaptador LoRA entrenado específicamente sobre corpus de habla disártrica y habla típica. Lo publica el usuario PL-HFT y resuelve un problema concreto: el ajuste fino exclusivo sobre habla disártrica mejora la transcripción de hablantes con trastornos del habla pero degrada gravemente el rendimiento sobre hablantes típicos (olvido catastrófico). Este checkpoint fusionado entrena conjuntamente sobre ambos dominios y mejora simultáneamente las dos poblaciones.

El modelo mantiene la arquitectura encoder-decoder Transformer de Whisper large-v3-turbo, con 808,9 millones de parámetros totales, y se distribuye como checkpoint autónomo en `safetensors` (float16), sin necesidad de `peft` ni de fusionar adaptadores en tiempo de ejecución. Está pensado para un único idioma (coreano) y una única tarea (transcripción), con un contrato de audio de 16 kHz mono y segmentos de hasta 29,5 segundos.

Es relevante para investigación aplicada en accesibilidad y tecnologías del habla: demuestra que un ajuste LoRA conjunto sobre corpus mixtos (disártrico + típico) evita el sobreajuste al dominio patológico y, además, generaliza mejor en un conjunto externo de habla de conferencias no visto durante el entrenamiento. La licencia MIT facilita su uso comercial, si bien el rendimiento en dominios externos cae de forma notable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Transformer (Whisper large-v3-turbo) |
| Parámetros totales | 808.878.080 (808,9 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta 29,5 s (ventana nativa de Whisper) |
| Tipos de cuantización | float16 (checkpoint publicado); GGUF disponible en repositorio separado |
| Idiomas soportados | coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors (float16, 587 tensores, 1.617.824.864 bytes) |

## Arquitectura y entrenamiento

El modelo es un Whisper large-v3-turbo estándar: un encoder-decoder Transformer con atención estándar, entrenado originalmente por OpenAI para ASR multilingüe y traducción de voz. Sobre esa base se aplicó un ajuste fino con LoRA de rango `r=64` y `lora_alpha=128` sobre 232 módulos, durante 1 época, sobre un corpus combinado de habla disártrica y habla típica en coreano. El adaptador resultante se fusionó en el modelo base en float32 y se guardó en float16, de modo que el checkpoint final es autónomo y no requiere dependencias de PEFT.

La innovación principal no es arquitectónica sino metodológica: el entrenamiento conjunto sobre ambos dominios (disártrico y típico) en lugar de ajuste exclusivo sobre disartria. Según la model card, esto resuelve el compromiso entre mejorar el habla patológica y no degradar el habla típica, y además produce mejor generalización sobre un conjunto externo de habla de conferencias (AI-Hub 71627). No se especifica en la información disponible el número de tokens de audio ni la composición exacta del dataset más allá de las fuentes AI-Hub 013 y 109. No se menciona RLHF ni DPO, algo esperable en un modelo ASR.

## Capacidades

- Transcripción de voz a texto en coreano (`transcribe`), con el token de idioma fijado a `korean`.
- Reconocimiento robusto de habla disártrica (trastornos del habla), objetivo central del ajuste.
- Reconocimiento de habla típica en coreano sin degradación respecto al modelo base.
- Procesamiento de audio de 16 kHz mono en segmentos de hasta 29,5 segundos.
- Uso mediante `transformers` pipeline o `WhisperForConditionalGeneration` directo.
- Compatibilidad con despliegue en endpoints (`endpoints_compatible` en los tags).
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción: es un modelo ASR puro.

## Casos de uso

- Subtitulado y transcripción de habla disártrica en entornos clínicos o de rehabilitación: el ajuste específico sobre AI-Hub 013 reduce el CER al 0,59 % en ese dominio, muy por debajo de lo esperable en un Whisper sin ajustar.
- Accesibilidad en aplicaciones de comunicación aumentativa y alternativa (AAC): personas con disartria pueden dictar texto a un sistema que transcribe con alta fidelidad, gracias al CER del 1,83 % de WER en el conjunto disártrico.
- Transcripción de reuniones y clases en coreano con hablantes típicos: el modelo mantiene un CER del 1,53 % en el conjunto típico (AI-Hub 109), por lo que sirve como ASR general en coreano sin sacrificar calidad.
- Sistemas mixtos de atención al cliente donde conviven hablantes con y sin trastornos del habla: al no degradar el habla típica, un único modelo cubre ambos perfiles sin enrutamiento previo.
- Investigación en tecnologías del habla y evaluación de metodologías de ajuste LoRA conjunto: el checkpoint y el adaptador LoRA publicado permiten reproducir y comparar el efecto del entrenamiento combinado frente al ajuste de dominio único.
- Despliegue en producción con licencia MIT: integrable en pipelines de transcripción comercial sin restricciones de licencia, con pesos en float16 y versión GGUF para inferencia en CPU o GPUs modestas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente, `verified: false`):

| Conjunto de evaluación | Muestras (N) | CER (%) | WER (%) |
|---|---|---|---|
| Combinado disártrico + típico (AI-Hub 013 + 109) | 38.599 | 1,17 | 4,93 |
| Disártrico (AI-Hub 013) | 15.495 | 0,59 | 1,83 |
| Típico (AI-Hub 109) | 23.104 | 1,53 | 6,86 |
| Externo, habla de conferencias (AI-Hub 71627) | 10.000 | 11,69 | 28,80 |

El contraste entre los conjuntos internos (CER entre 0,59 % y 1,53 %) y el externo (CER 11,69 %, WER 28,80 %) indica una generalización limitada fuera de la distribución de entrenamiento, aunque el autor señala que el modelo combinado mejora también en ese conjunto externo respecto al ajuste de dominio único. No se han publicado comparaciones directas con el modelo base ni con otros ASR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: en torno a 1,6-2 GB para los pesos, más overhead de activaciones y del feature extractor; en la práctica, 3-4 GB de VRAM son suficientes para audio de hasta 29,5 s.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. El modelo es pequeño para su categoría (808,9 M de parámetros).
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas, e incluso en CPU con la versión GGUF.
- Opciones de despliegue: `transformers` (pipeline o clase directa), endpoints compatibles, y `transcribe.cpp` mediante el repositorio GGUF publicado por el mismo autor. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto de audio | Licencia | Notas |
|---|---|---|---|---|---|
| PL-HFT/whisper-large-v3-turbo-ko-dysarthria | 808,9 M | coreano | 29,5 s | MIT | Ajustado a disartria + habla típica coreana |
| openai/whisper-large-v3-turbo | ~809 M | multilingüe (99 idiomas) | 29,5 s | MIT | Modelo base; sin ajuste específico a disartria |
| PL-HFT/whisper-large-v3-turbo-ko-dysarthria-LoRA | ~809 M + adaptador | coreano | 29,5 s | MIT | Adaptador PEFT, requiere fusión en runtime |
| Whisper large-v3 | ~1.550 M | multilingüe | 29,5 s | MIT | Mayor tamaño, mayor coste de inferencia |

La comparativa con otros ASR coreanos especializados en disartria no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo coreano; no transcribe ni traduce otros idiomas.
- Degradación notable en dominios externos: CER del 11,69 % y WER del 28,80 % en habla de conferencias, muy por encima de los conjuntos internos.
- Riesgo de alucinación típico de Whisper en audio con ruido, silencios largos o segmentos no lingüísticos; conviene aplicar detección de silencio y segmentación previa.
- Sesgos potenciales derivados de los corpus AI-Hub 013 y 109: la distribución de hablantes, acentos y condiciones de grabación condiciona el rendimiento real.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- Límite de segmento de 29,5 s: audios más largos requieren segmentación manual o con pipeline.
- Requiere audio de 16 kHz mono; el remuestreo y la conversión a mono deben hacerse antes de la inferencia.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los corpus AI-Hub empleados en el entrenamiento si se redistribuye el modelo en productos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PL-HFT/whisper-large-v3-turbo-ko-dysarthria
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Adaptador LoRA: https://huggingface.co/PL-HFT/whisper-large-v3-turbo-ko-dysarthria-LoRA
- Versión GGUF: https://huggingface.co/PL-HFT/whisper-large-v3-turbo-ko-dysarthria-GGUF
- Colección del autor: https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Model card en coreano: https://huggingface.co/PL-HFT/whisper-large-v3-turbo-ko-dysarthria/blob/main/README.ko.md
