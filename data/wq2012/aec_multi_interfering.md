# wq2012/aec_multi_interfering

## Resumen

AecMultiInterfering es un modelo neuronal de cancelación acústica de eco (AEC, por sus siglas en inglés) desarrollado por el autor wq2012 como reproducción de código abierto del trabajo "Textual Echo Cancellation" presentado en IEEE SLT 2021. Se trata de un modelo seq2seq con atención multi-fuente que procesa la señal de micrófono junto con una señal de referencia (el audio de reproducción TTS) para eliminar el eco y las voces interferentes, devolviendo únicamente la voz del usuario limpia.

El modelo está entrenado específicamente para el escenario de múltiples voces interferentes, donde la señal de referencia contiene habla sintética de 109 hablantes distintos (CSTR VCTK) mezclada a 0 dB SNR con voz de usuario de LibriTTS a 24 kHz, simulando condiciones reverberantes (RT60 = 0,25 s). Esta configuración es más exigente que la de un solo interferente y refleja escenarios reales de reproducción de contenido TTS durante una llamada o interacción por voz.

Con 18,5 millones de parámetros entrenables y un checkpoint de 222 MB, el modelo es extremadamente ligero. Su versión cuantizada en TFLite ocupa solo 19,18 MB, lo que lo hace adecuado para despliegue en dispositivos con recursos limitados. La relevancia actual radica en su aplicación a pipelines de voz en tiempo real donde la cancelación de eco basada en referencia textual resulta crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2seq con atención multi-fuente (SpeechEncoderV1 + TtsEncoderV2 + MultiSourceFbeDecoderV1) |
| Parametros totales | 18.501.730 variables totales; 18.496.991 entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa tramas de audio; referencia de ~180-230 KB) |
| Tipos de cuantizacion | Dynamic-range quantized (TFLite); checkpoint completo en float |
| Idiomas soportados | No disponible (procesa audio, no texto; vocabulario ASCII de 98 símbolos para el encoder TTS) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint Lingvo/TensorFlow y modelo TFLite cuantizado |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura seq2seq con dos encoders de audio independientes. El primero, SpeechEncoderV1, procesa la mezcla del micrófono mediante 2 capas Conv2D 3x3 con stride (2,2), una capa Bi-CLSTM con stride (1,1) y 3 capas Bi-LSTM. El segundo, TtsEncoderV2, procesa la señal de referencia TTS usando un vocabulario ASCII de 98 símbolos, embeddings de 512 dimensiones, 3 capas Conv1D y una capa Bi-LSTM. El decoder, MultiSourceFbeDecoderV1, emplea atención monotónica GMM multi-fuente, un Pre-Net de 2x256, una LSTM autorregresiva de 2 capas, factor de reducción de tramas r=4 y una PostEditConvNet convolucional 1D de 5 capas.

El entrenamiento se realizó sobre 400 utterances de entrenamiento, 100 de validación, 100 de test-clean y 100 de test-other, todas a 24 kHz, mezcladas a 0 dB SNR con respuestas al impulso sintéticas por el método de imagen (RT60 = 0,25 s). Se usó early stopping por pérdida de validación sobre el split dev, con 500 pasos de entrenamiento, batch size 8 y Adam con lr = 1e-3. No se menciona uso de RLHF ni DPO; el modelo se entrena con pérdida de reconstrucción espectral. La innovación principal es el uso de la señal de referencia textual/TTS como entrada lateral para guiar la cancelación de eco, en lugar de depender únicamente de la señal acústica.

## Capacidades

- Cancelación de eco acústico con señal de referencia TTS en escenarios de múltiples voces interferentes.
- Separación de la voz del usuario respecto a la reproducción de habla sintética de 109 hablantes (VCTK).
- Procesamiento de audio a 24 kHz con reverberación simulada (RT60 = 0,25 s).
- Generación de audio limpio de la voz del usuario con métricas de calidad evaluadas mediante WER y MCD.
- Funcionamiento con entrada lateral de referencia de aproximadamente 180-230 KB.
- Inferencia en formato TFLite cuantizado para despliegue en dispositivos de recursos limitados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (es un modelo de audio, no de lenguaje).
- Capacidades multilingües no disponibles; el encoder TTS usa un vocabulario ASCII de 98 símbolos.

## Casos de uso

- Cancelación de eco en asistentes de voz: el modelo elimina la reproducción TTS del altavoz captada por el micrófono, permitiendo interacciones manos libres donde el asistente habla y escucha simultáneamente. Su ventana de referencia de ~200 KB cubre reproducciones de varios segundos.
- Llamadas VoIP con reproducción de contenido: en escenarios donde se reproduce audio TTS durante una llamada, el modelo separa la voz del usuario de la señal de referencia, mejorando la inteligibilidad para el receptor.
- Sistemas de megafonía interactiva: en entornos con reproducción de anuncios sintéticos y captación simultánea de voz, el modelo cancela la interferencia de múltiples hablantes TTS a 0 dB SNR.
- Preprocesamiento para ASR en dispositivos: al reducir el WER de 50,77% (señal de micrófono) a 6,84% en test-clean, el modelo sirve como etapa previa a sistemas de reconocimiento de voz en entornos ruidosos con eco.
- Videoconferencia en salas con altavoces: el modelo puede integrarse en pipelines de audio para eliminar el eco de la reproducción de otros participantes sintetizados o grabados.
- Evaluación de algoritmos AEC: sirve como baseline neuronal reproducible para comparar con métodos clásicos como NLMS en condiciones de múltiples interferentes.
- Despliegue en dispositivos edge: con 19,18 MB en TFLite cuantizado, es viable en hardware embebido para cancelación de eco local sin conexión.

## Benchmarks y rendimiento

Resultados de la reproducción de código abierto sobre 100 mezclas por split, con intervalos de confianza bootstrap del 95%:

| Metrica | test-clean (N=100) | test-other (N=100) | Referencia del paper |
|---|---|---|---|
| WER (%) | 6,84% (IC 95%: 4,98-8,85) | 14,86% (IC 95%: 11,25-18,79) | 6,90% / 19,8% |
| MCD (dB) | 4,65 dB (IC 95%: 4,28-5,02) | 4,67 dB (IC 95%: 4,28-5,06) | 5,04 dB / 5,72 dB |
| Tamano entrada lateral (KB) | 203,138 KB | 185,351 KB | 230 KB |
| Complejidad (GFLOPS) | 5,48 GFLOPS | 5,00 GFLOPS | 8,62 GFLOPS |

Comparativa con baselines en la condición de múltiples interferentes (N=100 por split):

| Metodo | WER test-clean (%) | WER test-other (%) | MCD test-clean (dB) | MCD test-other (dB) | Entrada lateral (KB) | GFLOPS |
|---|---|---|---|---|---|---|
| GroundTruth | 3,06 | 6,85 | 0,00 | 0,00 | 0,000 | 0,00 |
| MicrophoneSignal | 50,77 | 67,33 | 7,50 | 7,82 | 0,000 | 0,00 |
| NlmsAec | 34,22 | 48,58 | 7,01 | 7,43 | 203,138 | 0,21 |
| AecMultiInterfering | 6,84 | 14,86 | 4,65 | 4,67 | 203,138 | 5,48 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (checkpoint de 222 MB); aproximadamente 20-50 MB en TFLite cuantizado.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo es viable en GPUs integradas y aceleradores edge.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) e incluso en CPU para inferencia en tiempo real dada su baja complejidad (5-5,5 GFLOPS).
- Opciones de despliegue: TensorFlow/Lingvo para el checkpoint completo, TFLite para el modelo cuantizado, y el paquete PyPI textual-echo-cancellation (v0.2.3).
- Latencia y throughput: no disponibles en la información proporcionada. La complejidad de 5,48 GFLOPS sugiere viabilidad en tiempo real en hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | WER test-clean (%) | WER test-other (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AecMultiInterfering | 18,5 M | Ref. ~203 KB | 6,84 | 14,86 | Apache 2.0 | Hugging Face |
| AecSingleInterfering | No disponible | Ref. 235,4 KB | 7,91 | 17,29 | Apache 2.0 | Hugging Face |
| TecSingleInterfering | No disponible | Ref. 0,074 KB | 29,76 | 50,59 | Apache 2.0 | Hugging Face |
| NlmsAec (clásico) | No aplica | Ref. 203,1 KB | 34,22 | 48,58 | No aplica | Baseline |

## Limitaciones y advertencias

- Entrenado únicamente con datos sintéticos de LibriTTS y VCTK; puede degradarse en condiciones acústicas reales no representadas (ruido de fondo, reverberación distinta, micrófonos de diversa calidad).
- El vocabulario ASCII de 98 símbolos del encoder TTS limita la referencia a texto en caracteres ASCII; no soporta otros alfabetos o idiomas de forma nativa.
- Riesgo de alucinación en la reconstrucción de audio: la PostEditConvNet y el decoder autorregresivo pueden generar artefactos espectrales en segmentos con baja relación señal-ruido.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica explícitamente que no es un producto oficialmente soportado por Google.
- El modelo fue entrenado con solo 400 utterances; la generalización a dominios acústicos distintos es limitada.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling ni razonamiento. Su uso está restringido a procesamiento de audio.
- La evaluación se realizó con Qwen3-ASR-0.6B-F16 vía audio.cpp para WER, lo que introduce dependencia del sistema ASR en las métricas reportadas.
- El tamaño de la entrada lateral (~200 KB) impone un límite práctico a la duración de la referencia TTS que puede procesarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/aec_multi_interfering
- Repositorio GitHub: https://github.com/wq2012/tec
- Paquete PyPI: https://pypi.org/project/textual-echo-cancellation/
- Demo interactiva: https://huggingface.co/spaces/wq2012/tec
- Paper (arXiv:2008.06006): https://arxiv.org/pdf/2008.06006
- Página de demos de audio: https://google.github.io/speaker-id/publications/TEC/
- Modelo relacionado AecSingleInterfering: https://huggingface.co/wq2012/aec_single_interfering
- Modelo relacionado TecSingleInterfering: https://huggingface.co/wq2012/tec_single_interfering
- Modelo relacionado VanillaSeq2seq: https://huggingface.co/wq2012/vanilla_seq2seq_single_interfering
