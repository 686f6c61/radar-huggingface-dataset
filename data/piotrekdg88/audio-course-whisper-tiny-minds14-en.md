# Piotrekdg88/audio-course-whisper-tiny-minds14-en

## Resumen

Whisper Tiny MINDS-14 en-US es un ajuste fino (fine-tuning) de `openai/whisper-tiny` para reconocimiento automático del habla (ASR) en ingles, desarrollado por el usuario Piotrekdg88 como entrega practica del curso de audio de Hugging Face (Unidad 5). El modelo parte del checkpoint base de Whisper Tiny, con 37,76 millones de parametros, y se ha entrenado sobre las primeras 450 muestras de la configuracion `en-US` del dataset PolyAI/minds14, evaluandose sobre las 113 muestras restantes (indices 450 a 562).

La relevancia de este modelo es acotada y experimental: se trata de un ejercicio docente, no de un modelo de produccion. Su interes tecnico reside en que documenta de forma transparente el proceso de adaptacion de un modelo ASR pequeno mediante LoRA en las matrices de cross-attention del decoder, entrenado localmente en CPU, y publica metricas comparativas frente al checkpoint base (WER normalizado de 0,3636 frente a 0,4038 del original). Su licencia Apache 2.0 y su formato safetensors lo hacen facilmente desplegable con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos propia de Whisper; no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-tiny`, un transformer encoder-decoder disenado para transcripcion de audio con ventanas de 30 segundos. Sobre este checkpoint se aplico un ajuste fino con LoRA en las matrices de cross-attention del decoder, cuyos pesos se han fusionado (merged) en el checkpoint final publicado. El entrenamiento se realizo localmente en CPU, lo que explica el caracter ligero y acotado del experimento.

Los datos de entrenamiento son las primeras 450 muestras de la configuracion `en-US` de PolyAI/minds14 en su orden original, un dataset de intenciones de dominio bancario (MINDS-14, licencia CC BY 4.0). La evaluacion se realizo sobre las 113 muestras restantes (indices 450 a 562). La generacion se configuro para transcripcion en ingles con longitud maxima de 225 tokens. El WER normalizado se calcula con el `BasicTextNormalizer` de Whisper. No se documenta el uso de RLHF, DPO ni otros metodos de alineacion.

## Capacidades

- Transcripcion de audio a texto en ingles (automatic speech recognition).
- Especializacion en el dominio del dataset MINDS-14 en-US (consultas de intencion bancaria).
- Generacion configurada para transcripcion en ingles con longitud maxima de 225 tokens.
- Compatible con el pipeline `automatic-speech-recognition` de transformers.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Prototipado educativo de ASR: sirve como ejemplo reproducible de fine-tuning con LoRA sobre Whisper para aprender el flujo completo de adaptacion y evaluacion con WER.
- Transcripcion de consultas bancarias en ingles: el modelo esta ajustado sobre el dominio de MINDS-14, por lo que puede usarse para transcribir grabaciones de intenciones bancarias cortas en ese dominio concreto.
- Evaluacion comparativa de tecnicas de ajuste: permite medir la mejora de WER (0,3636 frente a 0,4038 del base) al aplicar LoRA en cross-attention del decoder.
- Pruebas de despliegue ligero en CPU: con 37,76 millones de parametros y 0,2 GB de repo, es adecuado para validar pipelines de inferencia en entornos sin GPU.
- Base para experimentos de data augmentation o curriculum en ASR de dominio especifico, partiendo de un checkpoint ya adaptado.
- Integracion en demos de la libreria transformers para mostrar el pipeline de reconocimiento de voz en aplicaciones docentes o de investigacion preliminar.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de evaluacion de MINDS-14 en-US (indices 450-562, 113 muestras):

| Metrica | Valor | Modelo base (misma evaluacion) |
|---|---|---|
| WER (normalizado) | 0,3636 | 0,4038 |
| WER ortografico (wer_ortho) | 0,3621 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (37,76 millones de parametros, repo de 0,2 GB); no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible; el modelo fue entrenado en CPU, por lo que la inferencia en CPU es viable.
- Cabe en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER MINDS-14 en-US | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper Tiny MINDS-14 en-US (este) | 37,76 M | no disponible | 0,3636 (normalizado) | Apache 2.0 | Hugging Face |
| openai/whisper-tiny (base) | 37,76 M | no disponible | 0,4038 (normalizado, misma evaluacion) | Apache 2.0 | Hugging Face |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Evaluacion muy pequena y en dominio (113 muestras de MINDS-14 en-US); no establece precision en otros acentos ingleses ni en conversaciones completas, segun el propio autor.
- Riesgo de alucinacion y transcripciones erroneas fuera del dominio bancario de MINDS-14.
- Solo soporta ingles (`en`); no hay capacidades multilingues documentadas.
- Las metricas declaradas en el model-index no estan verificadas (`verified: false`).
- Licencia Apache 2.0: permite uso comercial, pero el dataset MINDS-14 es CC BY 4.0 y no se incluyen grabaciones en el repositorio.
- Modelo de caracter experimental y docente (curso de audio de Hugging Face), sin garantias de robustez para produccion.
- No se documentan cuantizaciones ni formatos alternativos a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/Piotrekdg88/audio-course-whisper-tiny-minds14-en
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset: https://huggingface.co/datasets/PolyAI/minds14
- Curso de audio de Hugging Face (Unidad 5): https://huggingface.co/learn/audio-course/chapter5/hands_on
