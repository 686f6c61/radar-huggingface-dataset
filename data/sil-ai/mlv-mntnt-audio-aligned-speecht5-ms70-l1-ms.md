# sil-ai/mlv-mntnt-audio-aligned-speecht5-ms70-l1-ms

## Resumen

mlv-mntnt-audio-aligned-speecht5-ms70-l1-ms es un modelo de sintesis de voz (text-to-speech) desarrollado por sil-ai, un grupo de investigacion vinculado al SIL International (Summer Institute of Linguistics). Se trata de un ajuste fino del modelo microsoft/speecht5_tts, entrenado para generar audio a partir de texto. El identificador sugiere un entrenamiento orientado a una lengua especifica (posiblemente mntnt, aunque no se detalla en la model card) con alineamiento audio-texto y un esquema de entrenamiento por capas o niveles (l1-ms).

El modelo emplea la arquitectura SpeechT5, un transformer encoder-decoder que combina representaciones de habla y texto en un espacio latente compartido, con un decoder autorregresivo que genera mel-espectrogramas y un vocoder (HiFi-GAN) que los convierte en forma de onda. Con 144,4 millones de parametros y un repositorio de 2,3 GB, es un modelo compacto y ligero, adecuado para despliegue en entornos con recursos limitados.

Su relevancia radica en su caracter de ajuste fino para una lengua de bajos recursos, un caso de uso tipico en el ambito de SIL: preservacion y digitalizacion de lenguas minoritarias mediante sintesis de voz. La licencia MIT facilita su reutilizacion comercial y su integracion en pipelines de TTS. No obstante, la documentacion es practicamente inexistente (la model card es autogenerada por el Trainer de Hugging Face), por lo que la evaluacion objetiva de su calidad queda limitada a la perdida de validacion reportada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (transformer encoder-decoder con decoder autorregresivo de mel-espectrogramas y vocoder HiFi-GAN) |
| Parametros totales | 144.440.034 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la entrada es texto, no secuencia de contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (el identificador sugiere una lengua especifica, no confirmada) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SpeechT5 es una arquitectura unificada de encoder-decoder que procesa texto y habla en un espacio latente compartido. Para la tarea de TTS, el encoder de texto procesa la secuencia de entrada y el decoder autorregresivo genera marcos de mel-espectrograma, que posteriormente se sintetizan en audio mediante un vocoder neuronal (HiFi-GAN en la version original de Microsoft). El modelo base microsoft/speecht5_tts fue preentrenado en grandes corpus de habla y texto en ingles; este ajuste fino parte de esos pesos.

El entrenamiento se realizo con el Trainer de Hugging Face sobre un dataset no identificado en la model card ("None dataset"). Los hiperparametros reportados son: learning rate 1e-4, batch total 32 (batch 8 con acumulacion de gradientes de 4), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler coseno con 2000 pasos de calentamiento, 20.000 pasos de entrenamiento y precision mixta nativa (AMP). El entrenamiento alcanzo aproximadamente 870 epocas, lo que sugiere un dataset muy pequeno (el numero de pasos por epoca es de unos 23). La perdida de entrenamiento descendio de 0,2979 a 0,2078, mientras que la perdida de validacion toco minimo en 0,2750 en el paso 3000 y luego aumento hasta 0,2949 en el paso 20000, indicando sobreajuste a partir de ese punto. Se usaron Transformers 4.57.1, PyTorch 2.8.0 y Datasets 3.6.0.

## Capacidades

- Sintesis de voz a partir de texto (text-to-audio): genera audio hablado en la lengua para la que fue ajustado.
- Generacion de mel-espectrogramas mediante decoder autorregresivo y conversion a forma de onda con vocoder.
- Modelo de un solo hablante o de hablante fijo, segun el dataset de ajuste (no se documenta soporte multi-hablante).
- No soporta tool calling ni function calling: es un modelo puramente generativo de audio.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el ajuste parece orientado a una unica lengua.
- No dispone de modo thinking, vision ni audio de entrada (no es un modelo speech-to-text).

## Casos de uso

- Sintesis de voz para lenguas de bajos recursos: el modelo puede generar audio en la lengua objetivo para la que fue ajustado, contribuyendo a la digitalizacion y preservacion de lenguas minoritarias. Es adecuado por su tamano reducido y su licencia permisiva.
- Lectura de textos y documentos: conversion de contenido escrito (articulos, materiales educativos) a audio para accesibilidad o para comunidades con tradicion oral.
- Integracion en aplicaciones de asistencia por voz: generacion de respuestas habladas en un asistente de dominio limitado, dado el bajo coste computacional del modelo.
- Produccion de material didactico audio: narracion de lecciones o vocabulario en la lengua objetivo para programas de alfabetizacion.
- Prototipado de interfaces de voz: su tamano (144 M de parametros) permite desplegarlo en CPU o GPU de gama baja para pruebas de concepto rapidas.
- Investigacion en TTS de bajas recursos: sirve como punto de partida para experimentos de ajuste fino con datasets pequenos, dado que documenta hiperparametros y curvas de entrenamiento.

## Benchmarks y rendimiento

La model card declara un unico resultado en el conjunto de evaluacion: perdida de validacion de 0,2949 (y perdida de entrenamiento final de 0,2078). No se han publicado resultados de benchmarks estandar (MOS, WER, MCD, etc.) en la informacion disponible. El model-index no incluye resultados adicionales.

| Metrica | Valor |
|---|---|
| Perdida de validacion (final) | 0,2949 |
| Perdida de validacion (minima) | 0,2750 (paso 3000) |
| Perdida de entrenamiento (final) | 0,2078 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (144 M de parametros, ~0,6 GB en fp32); en la practica, el vocoder y los buffers intermedios elevan el uso a 1-2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, GTX 1660). Tambien funciona en CPU con latencia aceptable para frases cortas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (pipeline text-to-audio), con posibilidad de exportacion a ONNX; no se documentan variantes GGUF ni soporte nativo en llama.cpp u Ollama (no aplica a TTS). vLLM y TGI no estan orientados a este tipo de modelo.
- Latencia y throughput: no disponibles. Por el tamano del modelo, se espera sintesis en tiempo real o superior en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| sil-ai/mlv-mntnt-audio-aligned-speecht5-ms70-l1-ms | 144,4 M | texto (TTS) | MIT | Hugging Face |
| microsoft/speecht5_tts | ~144 M | texto (TTS) | MIT | Hugging Face |
| Coqui TTS (XTTS v2) | ~no disponible | texto (TTS multilingue, clonacion) | Coqui Public Model License (no comercial en algunos usos) | Hugging Face / GitHub |
| VITS (varios ajustes) | ~no disponible | texto (TTS) | variable segun ajuste | Hugging Face |

La comparacion directa con XTTS v2 o VITS es limitada porque este modelo esta especializado en una lengua concreta y no documenta capacidades de clonacion ni multilingues. Frente a microsoft/speecht5_tts, la diferencia principal es el ajuste fino sobre un dataset especifico, con el consiguiente sobreajuste observado en validacion.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card es autogenerada y no describe el dataset, la lengua objetivo ni las condiciones de uso previstas.
- Sobreajuste: la perdida de validacion aumenta de forma sostenida a partir del paso 3000, lo que sugiere que el modelo final puede no generalizar bien fuera del conjunto de entrenamiento.
- Dataset no identificado ("None dataset"): imposible evaluar la representatividad, el tamano o la calidad de los datos de entrenamiento.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede producir pronunciaciones incorrectas, artefactos o audio ininteligible en entradas fuera de distribucion.
- Sesgos: al desconocerse el dataset, no se pueden evaluar sesgos de hablante, genero o variante dialectal.
- Limitaciones de idioma: el modelo esta ajustado para una lengua concreta; su uso en otras lenguas producira resultados deficientes.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Para produccion: conviene validar la inteligibilidad con hablantes nativos y medir MOS antes de desplegar; no se recomienda su uso como unica fuente de sintesis sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/sil-ai/mlv-mntnt-audio-aligned-speecht5-ms70-l1-ms
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Paper de SpeechT5: https://arxiv.org/abs/2110.07205
- Repositorio de SIL International: https://huggingface.co/sil-ai
