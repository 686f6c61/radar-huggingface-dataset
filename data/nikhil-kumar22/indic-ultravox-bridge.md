# Nikhil-kumar22/indic-ultravox-bridge

## Resumen

Indic-Ultravox-Bridge es un modelo de audio-a-texto desarrollado por el usuario Nikhil-kumar22 que conecta un codificador de voz IndicConformer de AI4Bharat con el modelo de lenguaje Krutrim-1-instruct de Krutrim AI Labs. Su objetivo es habilitar asistentes de voz y respuesta a preguntas habladas en nueve idiomas indios (hindi, bengalí, guyaratí, maratí, panyabí, canarés, telugu, malabar y tamil), un nicho escasamente cubierto por los modelos de audio-LLM predominantes, orientados al inglés.

El modelo emplea una arquitectura de tipo Ultravox: un adaptador proyecta las representaciones del codificador de audio al espacio de embeddings del LLM, con 80.229.376 parámetros en los pesos publicados y un tamaño de repositorio de 0,3 GB en formato safetensors. La longitud de contexto, los parámetros totales del LLM subyacente y los detalles de entrenamiento no están disponibles en la información proporcionada.

Es relevante ahora porque la mayoría de los audio-LLM open source (Qwen-Audio, SALMONN, etc.) tienen un soporte limitado de idiomas indios, mientras que este modelo combina un ASR nativo para esas lenguas con un LLM entrenado específicamente para ellas. El acceso está restringido (gated) y la licencia es la Krutrim Community License Agreement v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador tipo Ultravox sobre codificador IndicConformer + LLM Krutrim-1-instruct |
| Parametros totales | 80.229.376 (pesos publicados; parámetros del LLM no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hi, bn, gu, mr, pa, kn, te, ml, ta (9 idiomas indios) |
| Licencia | krutrim-community-license-agreement-version-1.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el patrón de un audio-language model (Ultravox): un codificador de audio (IndicConformer de AI4Bharat, base_model con finetune) produce representaciones que se proyectan mediante un módulo puente ("bridge") al espacio de embeddings de entrada del LLM (Krutrim-1-instruct). El pipeline declarado es audio-text-to-text, y el modelo está etiquetado como ASR y spoken-question-answering.

Los datasets citados en las etiquetas son ai4bharat/kathbath, openslr/librispeech_asr, CohereForAI/aya_dataset y ai4bharat/indic-instruct-data-v0.1, junto con las referencias arXiv 2208.11761 (Whisper), 2402.06619 (IndicConformer) y 2401.15006 (Ultravox). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en nueve idiomas indios.
- Respuesta a preguntas habladas (spoken-question-answering) con salida de texto.
- Instrucciones audio-text-to-text (el audio se integra en el contexto del LLM).
- Capacidades lingüísticas en hindi, bengalí, guyaratí, maratí, panyabí, canarés, telugu, malabar y tamil.
- Herencia de las capacidades del LLM subyacente (Krutrim-1-instruct) tras el puente, si bien no están detalladas en la model card.
- No se documentan tool calling, modo thinking, visión, audio saliente ni agentes multi-paso.

## Casos de uso

- Atención al cliente en idiomas indios: el modelo puede transcribir consultas de voz y responder en el mismo idioma gracias al puente entre IndicConformer y el LLM.
- Asistente de voz accesible para personas con baja alfabetización: la interacción hablada en la lengua materna elimina la barrera de entrada de texto.
- Respuesta a preguntas sobre bases de conocimiento habladas: preguntas en audio a documentos o FAQ en hindi, bengalí, etc.
- Búsqueda por voz en aplicaciones móviles: integración en apps para consulta manos libres en los nueve idiomas cubiertos.
- Accesibilidad y kioscos de información: consultas por voz en hiri motu... (no aplica); en un kiosco gubernamental con usuarios de distintos estados de la India.
- Evaluación académica de audio-LLM para lenguas de bajos recursos: servir de base para investigaciones en reconocimiento y comprensión de voz en idiomas indios.
- Investigación sobre puentes de audio: al usar el adaptador tipo Ultravox, permite experimentar con cambios de codificador o LLM de forma modular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada; el repositorio pesa 0,3 GB en safetensors, pero los pesos del LLM base no están incluidos en esos 80 M de parámetros.
- GPU recomendadas: no disponible; con 80 M de parámetros en el puente y un LLM aparte, el consumo depende del LLM utilizado.
- Viabilidad en GPU consumer: no disponible.
- Opciones de despliegue: no disponibles; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Indic-Ultravox-Bridge | 80 M (pesos publicados) + LLM | no disponible | 9 indios | Krutrim Community v1.0 | Gated |
| Ultravox (referencia) | depende del LLM | no disponible | principalmente inglés | depende del LLM base | abierto |
| Qwen-Audio | no disponible aquí | no disponible | múltiples, limitado en indios | no disponible aquí | abierto |
| SALMONN | no disponible aquí | no disponible | no disponible | no disponible aquí | abierto |

Los datos de los modelos alternativos no proceden de la información proporcionada, por lo que la comparativa es orientativa; la principal diferencia de Indic-Ultravox-Bridge es su especialización en nueve idiomas indios con un codificador ASR nativo (IndicConformer).

## Limitaciones y advertencias

- Acceso restringido (gated): hay que aceptar las condiciones en Hugging Face para descargar el modelo.
- Licencia krutrim-community-license-agreement-version-1.0: no es una licencia open source estándar; conviene revisar las condiciones antes de uso comercial.
- El modelo solo cubre nueve idiomas indios; no está entrenado para castellano ni inglés general.
- No se especifican la longitud de contexto, el LLM exacto que carga el puente ni los procedimientos de entrenamiento, lo que dificulta la evaluación de robustez.
- Riesgo de alucinación heredado del LLM subyacente, especialmente en respuestas audiovisuales o cuando la transcripción ASR contiene errores.
- Sesgos: no se documentan, pero al entrenarse con datasets indios (Kathbath, Indic-Instruct) pueden aparecer sesgos de dominio y de registro.
- Con 23 descargas y 0 likes, el modelo es muy reciente y no tiene validación comunitaria; conviene evaluarlo en un conjunto propio antes de producción.
- No hay información sobre cuantizaciones disponibles ni formatos GGUF, lo que limita el despliegue en hardware consumer de forma directa.

## Enlaces

- Hugging Face: https://huggingface.co/Nikhil-kumar22/indic-ultravox-bridge
- Paper Whisper: arXiv 2208.11761 (https://arxiv.org/abs/2208.11761)
- Paper IndicConformer: arXiv 2402.06619 (https://arxiv.org/abs/2402.06619)
- Paper Ultravox: arXiv 2401.15006 (https://arxiv.org/abs/2401.15006)
- Dataset Kathbath: https://huggingface.co/datasets/ai4bharat/kathbath
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset Aya: https://huggingface.co/datasets/CohereForAI/aya_dataset
- Dataset Indic-Instruct: https://huggingface.co/datasets/ai4bharat/indic-instruct-data-v0.1
- Modelo base IndicConformer: https://huggingface.co/ai4bharat/IndicConformer
- Modelo base Krutrim-1-instruct: https://huggingface.co/krutrim-ai-labs/Krutrim-1-instruct
