# Sridharccc/whisper-small-ta

## Resumen

Whisper Small TA es un ajuste fino (fine-tuning) del modelo openai/whisper-small para reconocimiento automatico del habla (ASR) en tamil (codigo ISO `ta`). Lo publica el usuario Sridharccc en Hugging Face bajo licencia Apache 2.0. El modelo parte de la arquitectura encoder-decoder transformer de Whisper y conserva sus 241,7 millones de parametros, especializandose en transcripcion de audio en tamil.

El modelo resuelve la necesidad de transcripcion automatica en un idioma de bajos recursos como el tamil, donde los modelos multilingues genericos de Whisper suelen rendir por debajo de lo deseable. Al ser un fine-tuning sobre whisper-small, mantiene la compatibilidad total con la libreria transformers y con el pipeline de automatic-speech-recognition, lo que facilita su integracion en aplicaciones existentes.

Es relevante porque demuestra el patron habitual de adaptacion de Whisper a idiomas especificos con recursos limitados: pocos pasos de entrenamiento (500), learning rate bajo (1e-5) y un unico checkpoint publicado. El autor reporta un WER del 17,56 % en su conjunto de evaluacion, aunque la model card no documenta el dataset utilizado ni la composicion de los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper-small usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | tamil (`ta`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de openai/whisper-small, un transformer encoder-decoder disenado para ASR. El encoder procesa espectrogramas mel de audio en ventanas de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. Whisper-small tiene 241,7 millones de parametros y fue originalmente entrenado por OpenAI sobre 680.000 horas de audio supervisado multilingue.

El ajuste fino se realizo con el Trainer de transformers sobre un dataset no identificado en la model card (aparece como "None dataset"). Los hiperparametros documentados son: learning rate 1e-5, batch size de 32 en entrenamiento y evaluacion, optimizador AdamW con betas (0,9; 0,999), scheduler constant_with_warmup con 50 pasos de calentamiento, 500 pasos de entrenamiento totales (3,9 epocas), semilla 42 y precision mixta nativa AMP. No se documenta el numero de tokens de audio, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables en ASR). Las versiones de framework declaradas son Transformers 5.27.0, PyTorch 2.11.0+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Transcripcion de audio a texto en tamil, incluyendo reconocimiento de habla continua.
- Deteccion implicita del idioma de entrada segun el token de idioma configurado (tamil).
- Compatibilidad con el pipeline `automatic-speech-recognition` de transformers.
- Soporte de inferencia con audio de hasta 30 segundos por ventana, con posibilidad de segmentacion para audios mas largos.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de vision ni audio generativo; solo ASR.
- Capacidad multilingue limitada al tamil (el fine-tuning puede degradar el rendimiento en otros idiomas respecto al modelo base).

## Casos de uso

- Transcripcion de reuniones y entrevistas en tamil: el modelo convierte grabaciones de audio en texto para actas o busqueda posterior, aprovechando la ventana de 30 segundos de Whisper y la segmentacion por chunks.
- Subtitulado automatico de video en tamil: integrable en pipelines de postproduccion para generar subtitulos SRT a partir de la pista de audio.
- Atencion al cliente en tamil: transcripcion de llamadas o mensajes de voz para su analisis, clasificacion o enrutamiento en centros de contacto.
- Generacion de corpus textual en tamil: conversion de archivos de audio (podcasts, radio, archivos historicos) en texto para entrenamiento de otros modelos o para busqueda semantica.
- Accesibilidad: transcripcion en tiempo casi real de discursos o clases para personas con discapacidad auditiva en comunidades tamil.
- Investigacion linguistica: analisis de corpus orales en tamil, anotacion fonetica o estudios de variacion dialectal a partir de transcripciones automaticas.
- Integracion en asistentes de voz: como modulo ASR previo a un modulo de comprension del lenguaje o de traduccion.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en la model card, medidos sobre un conjunto de evaluacion no documentado:

| Metrica | Valor |
|---|---|
| Loss (validacion) | 0,3439 |
| WER (word error rate) | 17,5641 % |
| WER ortho (ortografico) | 56,9060 % |

El model-index del repositorio no contiene resultados adicionales. No hay comparaciones publicadas con otros modelos en la informacion disponible. La discrepancia entre el WER estandar (17,56 %) y el WER ortografico (56,91 %) sugiere que la evaluacion ortografica es especialmente sensible a la normalizacion del texto tamil, pero el autor no detalla la metodologia.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1 GB solo para pesos (241,7 M de parametros), mas overhead de activaciones y buffers de audio.
- VRAM estimada en FP16/BF16: en torno a 0,5 GB de pesos, con picos de 1-2 GB segun el tamano del batch.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU para audios cortos.
- Cabe holgadamente en GPU consumer e incluso en entornos con poca VRAM; el cuello de botella es el procesamiento de audio, no la memoria.
- Opciones de despliegue: transformers con pipeline de ASR, vLLM no aplica (no es un modelo de lenguaje generativo puro), llama.cpp no soporta Whisper de forma nativa; alternativas: faster-whisper (implementacion CTranslate2) si se convierte el modelo, o el propio pipeline de transformers con `device="cuda"`.
- Latencia y throughput: no disponibles en la informacion proporcionada; para whisper-small se suele medir en tiempo real factor (RTF) inferior a 1 en GPU consumer, pero no hay datos oficiales de este fine-tuning.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | WER reportado |
|---|---|---|---|---|---|
| Sridharccc/whisper-small-ta | 241,7 M | ventanas de 30 s | tamil | Apache 2.0 | 17,56 % (dataset no documentado) |
| openai/whisper-small | 241,7 M | ventanas de 30 s | multilingue (99 idiomas) | Apache 2.0 | no disponible en esta ficha |
| openai/whisper-medium | 769 M | ventanas de 30 s | multilingue | Apache 2.0 | no disponible en esta ficha |
| openai/whisper-large-v3 | 1.550 M | ventanas de 30 s | multilingue | Apache 2.0 | no disponible en esta ficha |

La comparacion directa con otros fine-tunings en tamil no esta disponible en la informacion proporcionada. Frente al modelo base, la ventaja esperada es un mejor rendimiento en tamil a costa de perder capacidad multilingue; frente a whisper-medium o large-v3, la ventaja es el menor coste computacional.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta el dataset de entrenamiento ni el de evaluacion, lo que impide reproducir o validar el WER declarado.
- El WER ortografico del 56,91 % es muy alto y sugiere problemas de normalizacion o de manejo de la ortografia tamil; conviene validar el modelo en datos propios antes de usarlo en produccion.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto plausible que no corresponde al audio, especialmente en silencios o ruido.
- El fine-tuning con solo 500 pasos y un learning rate bajo puede no haber adaptado suficientemente el modelo al tamil; el rendimiento en dominios distintos al de entrenamiento es incierto.
- El modelo solo soporta tamil; no debe usarse para otros idiomas sin esperar degradacion severa.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sin datos de sesgos: no se documenta el origen de los hablantes ni la variedad dialectal cubierta, por lo que puede fallar en acentos o registros no representados.
- No hay informacion sobre el preprocesado de audio esperado (frecuencia de muestreo, normalizacion); se asume el estandar de Whisper (16 kHz mono).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sridharccc/whisper-small-ta
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper en OpenAI: https://github.com/openai/whisper
- Documentacion del pipeline ASR de transformers: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.AutomaticSpeechRecognitionPipeline
