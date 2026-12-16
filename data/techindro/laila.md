# techindro/Laila

## Resumen

Laila es un modelo de reconocimiento automático del habla (ASR) desarrollado por techindro que adapta el modelo base `ai4bharat/indicwhisper-hi` (arquitectura Whisper-Small) mediante técnicas de ajuste eficiente de parámetros (LoRA). El objetivo es mejorar la transcripción de voz con acento indio y de habla con alternancia de códigos (code-switching) hindi-inglés, un escenario habitual en la India donde los modelos globales como Whisper cometen más errores por diferencias fonéticas, rítmicas y de convención de transcripción (devanagari frente a romano).

El modelo congela los aproximadamente 244 millones de parámetros del encoder-decoder Transformer base y entrena únicamente 3,5 millones de parámetros (un 1,5 % del total) mediante adaptadores LoRA (`r=32`, `lora_alpha=64`) aplicados a las proyecciones `q_proj` y `v_proj` de las 72 capas de atención del encoder y del decoder. El repo de Hugging Face ocupa 0,0 GB y no incluye pesos completos visibles en la información disponible; los adaptadores se distribuyen por separado como ficheros de aproximadamente 14 MB intercambiables en caliente para los dominios `hinglish`, `bhojpuri` e `indian_english`.

La relevancia actual radica en que demuestra que es posible adaptar ASR a variantes lingüísticas locales con un coste de entrenamiento muy bajo (una única GPU T4 gratuita de 16 GB) y con adaptadores ligeros que se pueden intercambiar sin duplicar el modelo base, lo que facilita el despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Transformer (Whisper-Small / IndicWhisper) con adaptadores LoRA |
| Parametros totales | ~244 M (base congelada) + 3,5 M entrenables (1,5 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 s (chunking de 30 s); contexto de texto no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi, inglés con acento indio, hinglish (code-switching), bhojpuri; otros no disponibles |
| Licencia | MIT (según badge de la model card); la ficha de Hugging Face indica "no disponible" |
| Formato de pesos | Safetensors (adaptadores LoRA); pesos base no incluidos en el repo |

## Arquitectura y entrenamiento

Laila se construye sobre `ai4bharat/indicwhisper-hi`, un encoder-decoder Transformer de tipo Whisper-Small con unos 244 millones de parámetros congelados, con compatibilidad de reserva con `openai/whisper-small`. La adaptación se realiza con LoRA sobre las proyecciones de query y value (`q_proj`, `v_proj`) de las 72 capas de atención del encoder y del decoder, con rango `r=32` y `lora_alpha=64`, lo que da lugar a adaptadores de aproximadamente 14 MB intercambiables en caliente para los dominios `hinglish`, `bhojpuri` e `indian_english`.

El pipeline de preprocesado incluye remuestreo a 16 kHz mono, espectrogramas log-Mel de 80 canales, troceado en ventanas de 30 s y detección de actividad de voz (Silero VAD) en streaming para filtrar silencios y segmentos no hablados antes de la decodificación. Durante el entrenamiento se aplica aumento de ruido mezclando ruido de ventilador, calle y multitud a relaciones señal-ruido aleatorias de 5 a 20 dB. La model card menciona un conmutador de escritura (devanagari frente a romano hinglish) y normalización para el cálculo de WER/CER. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) para hindi, inglés con acento indio, hinglish y bhojpuri.
- Transcripción con conmutador de escritura entre devanagari y romano hinglish.
- Detección de actividad de voz (Silero VAD) en streaming para filtrar silencios y ruido.
- Robustez ante ruido ambiental gracias al aumento de ruido durante el entrenamiento (5-20 dB de SNR).
- Adaptadores LoRA intercambiables en caliente por dominio lingüístico sin recargar el modelo base.
- Evaluación con métricas WER y CER normalizadas.
- No se mencionan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; el modelo es exclusivamente de ASR.

## Casos de uso

- Transcripción de atención al cliente en centros de contacto indios: el modelo puede procesar audio de llamadas donde el cliente alterna hindi e inglés en la misma frase, usando el adaptador `hinglish` y el VAD para segmentar las intervenciones.
- Subtitulado de vídeo y contenido multimedia en hindi e inglés con acento indio: el pipeline de 30 s por ventana y el conmutador de escritura permiten generar subtítulos en devanagari o en romano según el destino.
- Sistemas de voz para asistentes y aplicaciones móviles en la India: los adaptadores de ~14 MB se pueden intercambiar en caliente según la región o el dominio, reduciendo el coste de despliegue frente a mantener varios modelos completos.
- Investigación en ASR multilingüe y code-switching: el modelo sirve como línea base reproducible para estudiar el efecto de LoRA en variantes dialectales con un coste de entrenamiento de una GPU T4.
- Evaluación de calidad de audio y transcripción en entornos ruidosos: el aumento de ruido de 5-20 dB permite usar el modelo en escenarios de calle o multitud donde otros ASR degradan su precisión.
- Prototipado educativo y demos locales: la interfaz Gradio incluida (`space/app.py`) permite probar micrófono, subida de ficheros, VAD y conmutador de escritura en local o en Colab con GPU T4 gratuita.
- Anonimización o indexación de grabaciones: la transcripción automática de audio en hindi e inglés facilita la búsqueda sobre archivos de voz y el cumplimiento de requisitos de accesibilidad.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados clave con columnas para Laila, Whisper-Small (zero-shot) y mejora, pero el contenido de la tabla está truncado en la información proporcionada ("Trainable Parame..."), por lo que no se dispone de las cifras completas de WER/CER ni de las métricas comparativas.

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene ~244 M parámetros; en precisión completa (fp32) ocuparía aproximadamente 1 GB, y en fp16/bf16 alrededor de 0,5 GB, más los adaptadores LoRA (~14 MB). No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: la model card indica que el entrenamiento cabe en una GPU T4 gratuita de 16 GB; para inferencia es suficiente una GPU consumer de gama media.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 4-8 GB de VRAM (GTX 1650, RTX 3060, RTX 4090) dado el tamaño del modelo base; no se especifican requisitos mínimos oficiales.
- Opciones de despliegue: PyTorch 2.0+, Hugging Face Transformers, PEFT (LoRA), interfaz Gradio local (`space/app.py`) y notebook de Colab con GPU T4; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laila (techindro) | ~244 M base + 3,5 M LoRA | Ventanas de 30 s de audio | Hindi, inglés indio, hinglish, bhojpuri | MIT (según badge) | Hugging Face, GitHub, Zenodo |
| Whisper-Small (OpenAI) | ~244 M | Ventanas de 30 s de audio | Multilingüe (99 idiomas) | MIT | Abierto |
| IndicWhisper (AI4Bharat) | ~244 M (Whisper-Small) | Ventanas de 30 s de audio | Hindi y otras lenguas índicas | No disponible | Abierto |

La comparativa se basa en la información proporcionada; no se dispone de cifras de rendimiento comparativas completas para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- El contenido de la tabla de resultados está truncado en la información disponible, por lo que no se pueden verificar las mejoras cuantitativas frente a Whisper-Small zero-shot.
- La ficha de Hugging Face no declara licencia ni idiomas en sus metadatos; la licencia MIT aparece solo como badge en la model card, lo que conviene verificar antes de uso comercial.
- El repo de Hugging Face ocupa 0,0 GB, lo que sugiere que los pesos base no están incluidos y deben obtenerse de `ai4bharat/indicwhisper-hi` o `openai/whisper-small`; es necesario revisar la disponibilidad real de los adaptadores.
- El modelo está especializado en hindi, inglés con acento indio, hinglish y bhojpuri; no se garantiza su rendimiento en otras lenguas o acentos.
- Riesgo de alucinación en ASR: como todo modelo Whisper, puede generar transcripciones plausibles pero incorrectas en segmentos con ruido extremo o silencios mal detectados.
- No se especifican datos de sesgos, composición del dataset de entrenamiento ni evaluación de robustez fuera de los dominios declarados.
- La información sobre cuantización, latencia y throughput no está disponible, lo que limita la planificación de despliegues en producción.
- El modelo es exclusivamente de reconocimiento de voz; no debe esperarse soporte de generación de texto, razonamiento ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/techindro/Laila
- GitHub: https://github.com/techindro
- Repositorio GitHub del proyecto: https://github.com/techindro/Laila
- Notebook de Colab: https://colab.research.google.com/github/techindro/Laila/blob/main/notebooks/Laila_IndicWhisper_LoRA_FineTuning.ipynb
- Paper en Zenodo (DOI): https://doi.org/10.5281/zenodo.24358453
- Badge Zenodo: https://zenodo.org/badge/DOI/10.5281/zenodo.24358453.svg
- Licencia MIT: https://opensource.org/licenses/MIT
- Modelo base IndicWhisper: https://huggingface.co/ai4bharat/indicwhisper-hi
- Modelo base Whisper-Small: https://huggingface.co/openai/whisper-small
- Documentación de Transformers: https://huggingface.co/docs/transformers
- PEFT (LoRA): https://github.com/huggingface/peft
