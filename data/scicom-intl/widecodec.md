# Scicom-intl/WideCodec

## Resumen

WideCodec es un codec neuronal de audio (tokenizador y decodificador) desarrollado por Scicom-intl que opera a 44,1 kHz con una tasa de bits extremadamente baja: 0,8 kbps. Se trata de un ajuste fino (finetune) únicamente del decodificador del modelo base neuphonic/neucodec, manteniendo intacto el codificador y, por tanto, generando exactamente los mismos códigos que el modelo original. La innovación principal reside en reconstruir audio de alta fidelidad (44,1 kHz) a partir de una representación discreta de tan solo 50 tokens por segundo y un único libro de códigos FSQ.

El modelo es relevante porque demuestra que es posible mantener una calidad perceptual competitiva con codecs de mayor tasa de bits (como DAC a ~8 kbps o NeMo-44k a ~6-9 kbps) empleando una fracción mínima del ancho de banda. Esto lo hace atractivo para pipelines de compresión de voz, transmisión en tiempo real, almacenamiento eficiente de corpus de audio y como componente de sistemas TTS o de modelado de lenguaje sobre audio.

La arquitectura se apoya en el paquete `neucodec` (PyTorch) con un decodificador de profundidad 20, obligatorio para cargar los pesos correctamente. El repositorio ocupa 309 GB e incluye tanto los pesos de inferencia (`pytorch_model.bin`) como un checkpoint completo de Lightning (`last.ckpt`) para reanudar entrenamiento. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec neuronal (encoder/decoder) basado en NeuCodec; decodificador de profundidad 20 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio; 50 tokens/s, hop 882) |
| Tipos de cuantizacion | FSQ con `levels=[4]×8`, 1 codebook |
| Idiomas soportados | Agnóstico al idioma (el codebook está congelado); entrenado con datos multilingües |
| Licencia | Apache 2.0 |
| Formato de pesos | `pytorch_model.bin` (inferencia), `last.ckpt` (checkpoint Lightning) |

## Arquitectura y entrenamiento

WideCodec reutiliza la arquitectura de NeuCodec: un codificador que ingiere audio mono a 16 kHz y produce códigos discretos mediante cuantización FSQ (Finite Scalar Quantization) con un único libro de códigos de 8 dimensiones y 4 niveles cada una, lo que arroja 16 bits por frame a 50 frames por segundo (800 bps). El decodificador, que es la única parte reentrenada, reconstruye audio a 44,1 kHz con un hop de 882 muestras. Los códigos son idénticos a los del modelo base; solo cambian la tasa de muestreo de reconstrucción y la fidelidad.

El entrenamiento se realizó en dos etapas. La primera (pasos 0 a 1,58 M) usó una mezcla ruidosa de aproximadamente 6.500 horas proveniente de 8 corpus base más `scale44k`, mayoritariamente podcasts y audio de multitudes. La segunda etapa consistió en un finetune sobre audio limpio filtrado por DNSMOS a ≥44,1 kHz, incluyendo TTS-Clean44k, Clean-Podcast, un pool de profesores limpios y EARS/Expresso. En total se emplearon 336 datasets adicionales (162 a 48 kHz y 174 a 44,1 kHz) para diversidad acústica. No se usó TTS sintético. No se menciona RLHF ni DPO, dado que no es un modelo generativo de texto.

## Capacidades

- Tokenización y reconstrucción de audio de voz a 44,1 kHz con 0,8 kbps.
- Codificación de audio mono a 16 kHz en entrada y decodificación a 44,1 kHz en salida.
- Compresión extrema: 50 tokens por segundo con un único codebook FSQ.
- Independencia del idioma: el codebook está congelado y es agnóstico al contenido lingüístico.
- Reconstrucción de alta fidelidad perceptual (UTMOSv2 2.919, por encima del ground truth de 2.822).
- Compatibilidad con el ecosistema `neucodec` y scripts de inferencia incluidos (`infer_widecodec.py`).
- Soporte de procesamiento por archivo o directorio completo.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un LLM).

## Casos de uso

- Compresión y almacenamiento de corpus de voz: permite archivar horas de audio a 0,8 kbps manteniendo calidad perceptual alta, reduciendo drásticamente el espacio frente a WAV o MP3.
- Transmisión de voz en tiempo real: con 50 tokens/s y 0,8 kbps, es adecuado para canales de baja capacidad o entornos con ancho de banda restringido, manteniendo salida a 44,1 kHz.
- Componente de sistemas TTS: al ser un decodificador de alta fidelidad, puede integrarse como etapa final de un pipeline de síntesis que genere tokens discretos.
- Modelado de lenguaje sobre audio: los tokens discretos y compactos permiten entrenar modelos autorregresivos sobre secuencias de audio sin explotar el contexto.
- Preprocesamiento para reconocimiento de voz: la representación discreta puede servir como entrada comprimida a sistemas ASR, reduciendo coste computacional.
- Investigación en codecs neuronales: sirve como referencia para estudiar el equilibrio entre tasa de bits, fidelidad espectral y naturalidad perceptual.
- Archivado de podcasts y grabaciones de campo: el entrenamiento incluye podcasts multilingües, lo que lo hace adecuado para contenido de voz larga y diversa.

## Benchmarks y rendimiento

Evaluación sobre 9.291 clips (50 por cada uno de 188 datasets limpios ≥44,1 kHz, con más de 400 etiquetas de idioma/dialecto), usando faster-UTMOSv2 y medidas espectrales contra ground truth.

| codec | SR nativa | tokens/s | codebooks | bitrate | UTMOSv2 | mel-L1 ↓ | HF≥11k | rolloff |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ground truth | — | — | — | — | 2.822 | — | 0.00244 | 8263 |
| nvidia nemo44k | 44.1k | ~86 | RVQ (varios) | ~6–9 kbps | 2.903 | 0.379 | 0.00196 | 8372 |
| **WideCodec (2026-08-16)** | 44.1k | **50** | **1** | **~0.8 kbps** | **2.919** | 0.571 | 0.00223 | 9011 |
| WideCodec (2026-07-21) | 44.1k | 50 | 1 | ~0.8 kbps | 2.788 | 0.571 | 0.00223 | 9011 |
| dac | 44.1k | 86 | 9 | ~8 kbps | 2.672 | **0.341** | 0.00156 | 8185 |
| snac44k | 44.1k | multi-scale | 3–4 | ~2.6 kbps | 2.340 | 0.493 | 0.00158 | 8402 |
| encodec48k | 48k | 150 | RVQ | 24 kbps | 2.042 | 0.458 | 0.00169 | 8800 |

En un conjunto held-out de 1.330 clips de 138 fuentes ausentes del entrenamiento, WideCodec obtiene 2.807 frente a 2.654 del modelo anterior (+0,153, t pareada = +14,2), y PESQ-WB mejora +0,017 (t = +7,5).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño del decodificador (profundidad 20) y del batch.
- GPU recomendadas: no especificadas; el código de ejemplo usa `.cuda()`, por lo que requiere una GPU compatible con PyTorch.
- Cabe en GPU consumer: probablemente sí para inferencia en FP32/FP16, pero no se confirma en la información disponible.
- Opciones de despliegue: paquete `neucodec` con PyTorch; script `infer_widecodec.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un codec de audio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | SR nativa | tokens/s | codebooks | bitrate | UTMOSv2 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| **WideCodec** | 44.1k | 50 | 1 | ~0.8 kbps | 2.919 | Apache 2.0 | Hugging Face (Scicom-intl) |
| nvidia nemo44k | 44.1k | ~86 | RVQ | ~6–9 kbps | 2.903 | no disponible | no disponible |
| dac | 44.1k | 86 | 9 | ~8 kbps | 2.672 | no disponible | no disponible |
| snac44k | 44.1k | multi-scale | 3–4 | ~2.6 kbps | 2.340 | no disponible | no disponible |
| encodec48k | 48k | 150 | RVQ | 24 kbps | 2.042 | no disponible | no disponible |

## Limitaciones y advertencias

- El decodificador exige `decoder_depth=20`; cualquier otro valor provoca un desajuste de arquitectura.
- El codificador ingiere únicamente audio mono a 16 kHz; la salida es 44,1 kHz, pero la información de entrada está limitada a 16 kHz.
- La fidelidad espectral (mel-L1 0.571) es peor que la de DAC (0.341) y NeMo-44k (0.379), aunque la naturalidad perceptual (UTMOSv2) sea superior.
- El modelo es agnóstico al idioma, pero el entrenamiento está sesgado hacia contenido de podcasts de Malasia/Singapur y datasets multilingües concretos; puede no representar bien todos los idiomas.
- No se han publicado datos sobre sesgos demográficos o acústicos específicos.
- Riesgo de artefactos en audio fuera de distribución (ruido extremo, música, habla no humana).
- El repositorio es muy grande (309 GB) por incluir el checkpoint completo de entrenamiento; la descarga para solo inferencia puede requerir filtrar archivos.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni soporte.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Scicom-intl/WideCodec
- Modelo base: https://huggingface.co/neuphonic/neucodec
- Dataset malaysia-ai/malaysian-podcast-youtube: https://huggingface.co/datasets/malaysia-ai/malaysian-podcast-youtube
- Dataset malaysia-ai/singaporean-podcast-youtube: https://huggingface.co/datasets/malaysia-ai/singaporean-podcast-youtube
- Dataset malaysia-ai/Multilingual-TTS: https://huggingface.co/datasets/malaysia-ai/Multilingual-TTS
- Dataset malaysia-ai/malaysian-cartoons-youtube: https://huggingface.co/datasets/malaysia-ai/malaysian-cartoons-youtube
- Dataset malaysia-ai/malaysian-movie-youtube: https://huggingface.co/datasets/malaysia-ai/malaysian-movie-youtube
- Dataset ylacombe/expresso: https://huggingface.co/datasets/ylacombe/expresso
- Dataset nytopop/expresso-conversational: https://huggingface.co/datasets/nytopop/expresso-conversational
- Dataset 1rsh/gujarati-f-openslr: https://huggingface.co/datasets/1rsh/gujarati-f-openslr
- Dataset Aashish17405/audio-dataset: https://huggingface.co/datasets/Aashish17405/audio-dataset
