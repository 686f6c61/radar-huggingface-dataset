# veripazari/whisper-large-v3-turbo-turkish

## Resumen

Whisper Large v3 Turbo TR es un ajuste fino del modelo openai/whisper-large-v3-turbo para reconocimiento automatico del habla (ASR) en turco. El modelo original fue desarrollado por Selim Çavaş (usuario selimc en Hugging Face) y esta version ha sido archivada y documentada en turco por la plataforma VeriPazarı. Se trata de un modelo encoder-decoder basado en la arquitectura Transformer de Whisper, con aproximadamente 809 millones de parametros, derivado de la variante "turbo" de Whisper Large v3 que reduce el numero de capas del decoder respecto al modelo large completo.

El problema que resuelve es la transcripcion de audio en turco con una calidad superior a la del modelo base multilingue, gracias al ajuste fino sobre el conjunto de datos Common Voice 17.0 en su configuracion turca. Es relevante para la comunidad de habla turca porque existen pocos modelos ASR especializados y abiertos para este idioma, y este se distribuye con licencia MIT, lo que facilita su uso comercial y su integracion en productos.

El entrenamiento se realizo utilizando unicamente el 25% de los datos turcos disponibles en Common Voice 17.0, segun indica el propio autor, debido a limitaciones de GPU en Google Colab. A pesar de esta restriccion, el modelo alcanza un WER de 18,92 en el split de test segun los resultados declarados. El contexto de audio nativo de Whisper es de 30 segundos por ventana, ampliable mediante chunking en el pipeline de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ampliable con chunking) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; compatible con fp16 y fp32 via transformers |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI en su variante large-v3-turbo: un encoder Transformer que procesa espectrogramas Mel de audio y un decoder autorregresivo que genera tokens de texto. La variante turbo reduce el numero de capas del decoder respecto a large-v3 (de 32 a 4 capas segun la documentacion publica de OpenAI), lo que disminuye el coste computacional en inferencia manteniendo el encoder completo. El modelo base fue entrenado por OpenAI con datos multilingues a gran escala y tecnicas de weak supervision.

El ajuste fino se realizo sobre el 25% de los datos turcos de Common Voice 17.0, con los siguientes hiperparametros: learning rate 1e-05, batch size de entrenamiento 16, batch de evaluacion 8, semilla 42, optimizador Adam con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal con 500 pasos de warmup, 4000 pasos de entrenamiento y precision mixta nativa (AMP). El entrenamiento se ejecuto con Transformers 4.45.2, PyTorch 2.4.1+cu121, Datasets 3.0.1 y Tokenizers 0.20.1. No se menciona el uso de RLHF ni DPO; se trata de un ajuste fino supervisado convencional sobre pares audio-transcripcion.

## Capacidades

- Transcripcion de audio en turco (speech-to-text) con salida de texto plano.
- Generacion de marcas de tiempo (timestamps) a nivel de segmento mediante el parametro return_timestamps del pipeline.
- Procesamiento por lotes (batch) y chunking de audio largo en ventanas de 30 segundos.
- Reconocimiento de voz para comandos hablados en turco.
- Generacion automatica de subtitulos para videos en turco.
- No soporta tool calling ni function calling (es un modelo ASR, no un LLM conversacional).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al turco segun la model card (aunque el modelo base es multilingue, el ajuste fino esta orientado a tr).

## Casos de uso

- Subtitulado automatico de videos en turco: el modelo transcribe audio en ventanas de 30 segundos y puede emitir timestamps, lo que permite generar ficheros de subtitulos alineados con el video para plataformas de contenido o archivos audiovisuales.
- Transcripcion de reuniones y actas: integrado en un pipeline de ASR con chunking, permite convertir grabaciones de reuniones en turco a texto para su posterior resumen o busqueda.
- Atencion al cliente por voz: el modelo puede transcribir llamadas o mensajes de voz en turco para alimentar sistemas de analitica o clasificacion de intenciones, aprovechando su licencia MIT para uso comercial.
- Comandos de voz en aplicaciones: con un WER de referencia de 18,92 en Common Voice, es adecuado para prototipos de asistentes o interfaces por voz en turco donde no se requiera precision absoluta.
- Generacion de subtitulos para accesibilidad: conversion de contenido audiovisual turco a texto para cumplir requisitos de accesibilidad en plataformas educativas o institucionales.
- Investigacion en ASR para turco: sirve como punto de partida para ajustes finos adicionales o para comparar tecnicas de entrenamiento con pocos datos, dado que el autor documenta el uso parcial del dataset.
- Archivado y transcripcion de entrevistas o material de campo: util para investigadores que necesiten transcribir grabaciones en turco de forma local con transformers y GPU consumer.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| WER | Common Voice 17.0 (tr) | test | 18,9229 |
| Loss | Common Voice 17.0 (tr) | evaluacion | 0,3123 |

Evolucion durante el entrenamiento segun la model card:

| Training loss | Epoch | Step | Validation loss | WER |
|---|---|---|---|---|
| 0,1223 | 1,6 | 1000 | 0,3187 | 24,4415 |
| 0,0501 | 3,2 | 2000 | 0,3123 | 20,9720 |
| 0,0226 | 4,8 | 3000 | 0,3010 | 19,6183 |
| 0,0010 | 6,4 | 4000 | 0,3123 | 18,9229 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ASR en turco.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6 GB solo para pesos (809 M de parametros), mas overhead de activaciones y buffers; en la practica se recomienda al menos 4 GB de VRAM para audio de 30 segundos con batch pequeno.
- En fp32, los pesos ocupan unos 3,2 GB, por lo que se recomienda al menos 6 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; para batch grande o produccion se puede usar A100, H100 o L4.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas.
- Opciones de despliegue: pipeline de transformers (como en el ejemplo de la model card), vLLM no aplica directamente a ASR Whisper, TGI no soporta Whisper de forma nativa; alternativas practicas incluyen transformers con batch, faster-whisper (si se convierte el modelo) y servidores propios con PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware, del batch y de la duracion del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER (tr, CV17) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veripazari/whisper-large-v3-turbo-turkish | 808,9 M | 30 s por ventana | 18,92 (declarado) | MIT | Hugging Face |
| openai/whisper-large-v3-turbo (base) | no disponible en la informacion | 30 s por ventana | no disponible | MIT (modelo OpenAI) | Hugging Face |
| selimc/whisper-large-v3-turbo-turkish (original) | no disponible en la informacion | 30 s por ventana | no disponible | MIT | Hugging Face |

No se dispone en la informacion proporcionada de datos de WER para los modelos comparables ni de otras alternativas ASR especificas para turco, por lo que la comparativa cuantitativa no puede completarse.

## Limitaciones y advertencias

- El modelo fue entrenado solo con el 25% de los datos turcos de Common Voice 17.0, lo que limita su cobertura de acentos, dominios y condiciones acusticas.
- WER de 18,92 en test implica que aproximadamente una de cada cinco palabras se transcribe incorrectamente en ese conjunto; no es adecuado para transcripcion literal de alta precision sin revision humana.
- Sesgos conocidos: no documentados en la model card; al entrenarse con Common Voice, puede heredar sesgos de representacion de hablantes del dataset.
- Riesgo de alucinacion: los modelos Whisper pueden generar texto plausible en segmentos de silencio o ruido; se recomienda validacion en produccion.
- Limitacion de idioma: ajustado especificamente para turco; el rendimiento en otros idiomas no esta garantizado ni documentado.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificacion con atribucion; se debe conservar el aviso de copyright.
- Caveat de produccion: la model card indica que esta version es un archivo de la original de selimc; conviene verificar que los pesos corresponden al autor original y no a una modificacion.
- No dispone de soporte nativo para cuantizacion GGUF en la informacion proporcionada; el despliegue eficiente requiere convertir el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/whisper-large-v3-turbo-turkish
- Modelo original: https://huggingface.co/selimc/whisper-large-v3-turbo-turkish
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Plataforma VeriPazarı: https://veripazari.com.tr
