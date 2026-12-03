# Rik0411/reach-asr-whisper-base-lora

## Resumen

reach-asr-whisper-base-lora es un adaptador LoRA para openai/whisper-base, desarrollado por el usuario Rik0411, disenado especificamente para mejorar el reconocimiento automatico del habla en audio telefonico degradado. El adaptador se entrena sobre habla de LibriSpeech pasada por una simulacion de linea telefonica: filtro de banda 300-3400 Hz, compresion G.711 mu-law a 8 kHz, ruido ambiental de ESC-50 a relaciones senal-ruido de -5 a 10 dB y un 5% de perdida de paquetes en tramas de 20 ms. El objetivo es acercar el rendimiento de un modelo Whisper de 74 millones de parametros a escenarios de telefonia real, donde el audio llega con ancho de banda limitado y ruido de fondo.

El modelo base, whisper-base, es un transformer encoder-decoder de OpenAI con 74 millones de parametros y una ventana de contexto de audio de 30 segundos. El adaptador LoRA (r=32, alpha=64, dropout 0.05) se aplica unicamente a las proyecciones q_proj y v_proj, lo que mantiene el coste de almacenamiento y computo muy bajo: el repositorio ocupa 0.0 GB y el entrenamiento completo se ejecuta en unos 6.5 minutos en una sola GPU Kaggle T4.

Su relevancia radica en que cuantifica explicitamente el compromiso entre audio limpio y audio degradado: mejora el WER en audio degradado de 23.76% a 21.20% (-2.56 pp) pero empeora en audio limpio de 4.37% a 5.24% (+0.87 pp). Es un adaptador de nicho, no un sustituto del modelo base, y su utilidad esta acotada a pipelines de ASR en telefonia, call centers o transcripcion de audio de banda estrecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) con adaptadores LoRA en q_proj y v_proj |
| Parametros totales | 74 millones (modelo base whisper-base); adaptador LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio (ventana de Whisper) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Whisper) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base openai/whisper-base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre openai/whisper-base, un transformer encoder-decoder con 74 millones de parametros que procesa espectrogramas mel de 80 canales en ventanas de 30 segundos. La tecnica de ajuste es LoRA con rango 32, alpha 64 y dropout 0.05, inyectada exclusivamente en las proyecciones de query y value de la atencion. El adaptador se puede fusionar con el modelo base mediante merge_and_unload, de modo que en inferencia no anade latencia apreciable.

El entrenamiento utiliza 2.000 utterances de LibriSpeech train.clean.100 (duraciones de 1 a 25 segundos) degradadas al vuelo con la simulacion de canal telefonico. La cadena de degradacion incluye filtro paso banda de 300-3400 Hz, compresion G.711 mu-law a 8 kHz, ruido de 15 categorias de ESC-50 con validez aparente para una llamada de emergencia (sirena, claxon, bebe llorando, etc.) a relaciones senal-ruido de -5 a 10 dB, y un 5% de perdida de paquetes en tramas de 20 ms. Los clips de ruido de entrenamiento y evaluacion son disjuntos. Las transcripciones se normalizan con EnglishTextNormalizer de Whisper. El regimen es de 2 epocas, learning rate 1e-4, batch 16, precision fp16, en una sola Kaggle T4 durante aproximadamente 6.5 minutos. No se menciona RLHF ni DPO.

## Capacidades

- Transcripcion de voz a texto en ingles sobre audio telefónico de banda estrecha (300-3400 Hz).
- Robustez mejorada frente a ruido ambiental (sirenas, claxon, llanto de bebe) a relaciones senal-ruido de -5 a 10 dB.
- Tolerancia a perdida de paquetes del 5% en tramas de 20 ms.
- Reconocimiento de habla leida en ingles (dominio LibriSpeech).
- Inferencia en ventanas de hasta 30 segundos de audio.
- Fusion del adaptador con el modelo base para despliegue sin sobrecoste de latencia.
- No soporta tool calling, function calling, agentes, vision ni audio mas alla de la transcripcion.
- No dispone de modo thinking ni capacidades multilingues (solo ingles).

## Casos de uso

- Transcripcion de llamadas en centros de atencion al cliente: el adaptador esta entrenado con la cadena exacta de degradacion de telefonia (filtro 300-3400 Hz, mu-law, ruido, perdida de paquetes), por lo que reduce el WER en audio de banda estrecha frente al modelo base.
- Analitica de calidad en call centers: transcripcion de grabaciones telefonicas para extraer metricas de sentimiento, cumplimiento o palabras clave, aprovechando la tolerancia al ruido ambiental de fondo.
- Triaje de llamadas de emergencia simuladas: el modelo mejora el WER en audio degradado con ruido de sirena y claxon, adecuado para prototipos de transcripcion en entornos de emergencia (sin audio real de emergencias).
- Pipelines de ASR para telefonia VoIP: integracion como etapa de transcripcion en sistemas que reciben audio G.711 a 8 kHz, donde el modelo base sin ajuste pierde precision.
- Investigacion en robustez de ASR: el adaptador sirve como referencia reproducible (codigo y notebook en GitHub) para estudiar el compromiso entre audio limpio y degradado.
- Transcripcion de audiolibros o habla leida con ruido de fondo: dado que el entrenamiento usa LibriSpeech, funciona bien en habla leida inglesa con contaminacion acustica moderada.
- Despliegue en hardware modesto: al ser un adaptador sobre whisper-base (74 M de parametros), cabe en GPUs de consumo y en CPU con cuantizacion del modelo base, lo que permite prototipado rapido.

## Benchmarks y rendimiento

Resultados de WER sobre 300 utterances de LibriSpeech validation (clean), con intervalos de confianza del 95% por bootstrap pareado sobre 10.000 remuestreos:

| Condicion | whisper-base zero-shot | adaptador | Cambio |
|---|---|---|---|
| Audio limpio | 4.37% | 5.24% | +0.87 pp [+0.35, +1.40] |
| Audio degradado | 23.76% | 21.20% | -2.56 pp [-3.85, -1.31] |

Desglose por banda de SNR (sin intervalos por bucket):

| Banda SNR | n | Zero-shot | Fine-tuned | Delta |
|---|---|---|---|---|
| -5 a 0 dB | 99 | 38.19% | 32.53% | 5.67 pp |
| 0 a 5 dB | 104 | 20.93% | 19.11% | 1.82 pp |
| 5 a 10 dB | 97 | 13.16% | 12.75% | 0.41 pp |
| Limpio | 300 | 4.37% | 5.24% | -0.87 pp |

El adaptador recupera 2.56 de los 19.39 puntos que cuesta el canal telefonico (aproximadamente el 13% de la brecha, -10.8% relativo). En audio limpio empeora un 19.9% relativo, aunque la linea base es baja.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para whisper-base (74 M de parametros); el adaptador LoRA anade un coste despreciable y puede fusionarse con merge_and_unload.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una Kaggle T4.
- Cabe en GPU de consumo: si, en GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en CPU con cuantizacion del modelo base.
- Opciones de despliegue: transformers con PEFT, llama.cpp (si se convierte el modelo fusionado a GGUF), Whisper.cpp (requiere conversion del modelo fusionado), ONNX Runtime; vLLM y TGI no estan orientados a Whisper.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo tardo unos 6.5 minutos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER audio degradado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reach-asr-whisper-base-lora | 74 M (base) + LoRA | 30 s | 21.20% | MIT | Hugging Face |
| openai/whisper-base (zero-shot) | 74 M | 30 s | 23.76% | MIT | Hugging Face |
| openai/whisper-small | 244 M | 30 s | no disponible | MIT | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | 30 s | no disponible | MIT | Hugging Face |

No se han publicado en la informacion disponible resultados de whisper-small ni whisper-large-v3 sobre la misma cadena de degradacion, por lo que la comparacion cuantitativa solo es posible frente al modelo base zero-shot.

## Limitaciones y advertencias

- No se utilizo audio real de llamadas de emergencia (no existe publicamente); el canal se construye a partir de habla leida de LibriSpeech y ruido de ESC-50. La afirmacion correcta es "ajustado para habla ruidosa en banda telefonica", no "entrenado con llamadas de emergencia".
- Solo habla leida: LibriSpeech es ingles de audiolibros. Habla espontanea, con acento, alterada o con solapamiento de voces queda fuera de distribucion y no se midio.
- Empeora en audio limpio (+0.87 pp); para audio de banda ancha limpio conviene usar el modelo base.
- Las etiquetas de SNR por utterance se miden antes del canal, por lo que el desglose por bandas ordena por una condicion aproximada; los numeros globales no dependen de esas etiquetas.
- Un solo seed, una sola ejecucion de entrenamiento y 300 utterances de evaluacion: la robustez estadistica es limitada.
- Solo ingles y ventana maxima de 30 segundos (limite de Whisper).
- Riesgo de alucinacion inherente a Whisper en segmentos con ruido extremo o silencio; no se caracterizo en la model card.
- Sesgos no evaluados: el habla de LibriSpeech tiene una distribucion demografica concreta que puede no representar la poblacion objetivo.
- Licencia MIT para el adaptador y el codigo; el modelo base es MIT (OpenAI), LibriSpeech es CC BY 4.0 y ESC-50 es CC BY-NC 3.0, lo que puede condicionar el uso comercial derivado del dataset de ruido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rik0411/reach-asr-whisper-base-lora
- Modelo base: https://huggingface.co/openai/whisper-base
- Repositorio GitHub (codigo, pipeline y evaluacion): https://github.com/CyberRik/reach-asr
- Demo en vivo (base vs fine-tuned): https://huggingface.co/spaces/Rik0411/reach-asr
- Auditoria de evaluacion: https://github.com/CyberRik/reach-asr/blob/master/docs/evaluation-audit.md
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset ESC-50: https://huggingface.co/datasets/ashraq/esc50
