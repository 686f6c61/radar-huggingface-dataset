# ShUnYA200/ShunyaVoice-v1

## Resumen

ShunyaVoice-v1 es un modelo de sintesis de voz (text-to-speech) multilingue desarrollado por ShUnYA200, disenado para generar habla expresiva en hindi, marati e ingles sobre CPU. El sistema combina tres componentes: un modelo de flow matching para generar espectrogramas mel (29,6 M de parametros), un vocoder Vocos que convierte el espectrograma en audio a 24 kHz (11,3 M de parametros) y un modulo de prosodia que decide melodia y timing (2,2 M de parametros), con un total aproximado de 43 M de parametros y unos 86 MB de pesos.

Su relevancia radica en que cubre un nicho poco poblado: TTS expresivo y ligero para lenguas indias, con control de emociones mediante etiquetas insertadas en el texto que pueden cambiar a mitad de frase (por ejemplo, de tristeza a alegria). Al ejecutarse sin GPU, es adecuado para entornos con recursos limitados, prototipado rapido y despliegue en dispositivos.

El proyecto ha sido entrenado desde cero por un autor individual, principalmente en Google Colab, y se publica bajo licencia Apache 2.0, si bien con una advertencia relevante sobre el uso comercial derivada de la herramienta de alineamiento empleada en el preprocesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching (acoustic model) + Vocos (vocoder) + modulo de prosodia |
| Parametros totales | ~43,1 M (29,6 M + 11,3 M + 2,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch en float) |
| Idiomas soportados | Ingles (en), hindi (hi), marati (mr) |
| Licencia | Apache 2.0 (con caveat de uso comercial) |
| Formato de pesos | PyTorch (.pt: `voice.pt`, `vocoder.pt`, `melody.pt`) |

Componentes detallados segun la model card:

| Componente | Fichero | Parametros | Tamano | Funcion |
|---|---|---|---|---|
| AcousticFlowV1 | `voice.pt` | 29,6 M | 59 MB | Texto a espectrograma mel (flow matching) |
| Vocos37V5 | `vocoder.pt` | 11,3 M | 23 MB | Espectrograma a audio de 24 kHz |
| ProsodyFlowV1 | `melody.pt` | 2,2 M | 4 MB | Melodia y timing |

## Arquitectura y entrenamiento

La arquitectura se divide en tres modulos encadenados. AcousticFlowV1 transforma el texto en un espectrograma mel mediante flow matching, una familia de modelos generativos que aprenden un campo vectorial continuo entre distribuciones, alternativa a los difusores clasicos. Vocos37V5 actua como vocoder neural que sintetiza la forma de onda a 24 kHz a partir del espectrograma. ProsodyFlowV1 modela la melodia y la duracion de cada segmento, lo que permite la variacion expresiva y el control de emociones.

El entrenamiento se realizo desde cero, segun el autor, mayoritariamente en Google Colab. Los datos empleados incluyen, para ingles, HiFi-TTS, LibriTTS-R, VCTK (CC BY 4.0) y CREMA-D (ODbL 1.0), este ultimo con anotaciones emocionales; para hindi y marati se uso el corpus Rasa de AI4Bharat (CC BY 4.0). El alineamiento temporal de los audios en hindi y marati se calculo con el alineador MMS_FA de Meta, con licencia CC BY-NC 4.0 (no comercial). No se detalla el numero total de tokens ni si hubo etapas de RLHF o DPO.

## Capacidades

- Sintesis de voz en ingles, hindi y marati, con 24 kHz de frecuencia de muestreo.
- Control de emociones en linea mediante etiquetas: `[neutral]`, `[happy]`, `[excited]`, `[sad]`, `[tearful]`, `[angry]`, `[fearful]`, `[disgusted]`, `[surprised]`, `[worried]`, `[tender]`, `[thoughtful]`, `[curious]`, `[confident]`, `[embarrassed]`, `[nervous]`.
- Modificadores de intensidad (`[very happy]`, `[slightly sad]`) y de estilo de diccion: `[whisper]`, `[slow]`, `[fast]`, `[soft]`, `[loud]`, `[stammering]`, `[normal]`.
- Etiquetas de estructura y voz: `[breath]`, `[pause]`, `[male]`, `[female]`.
- Cambio de emocion a mitad de frase: la etiqueta permanece activa hasta la siguiente.
- Seleccion de voz por genero (`male`/`female`) y de idioma (`hi`, `mr`, `en`).
- Modo rapido (`--fast`) que reduce tiempo de sintesis a costa de calidad.
- Ejecucion en CPU sin GPU.
- No soporta risa, llanto ni canto.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Accesibilidad y lectura en voz alta: el modelo permite narrar texto en hindi y marati para usuarios con discapacidad visual o para audiolibros; su naturaleza ligera (86 MB) permite integrarlo en aplicaciones locales sin depender de servicios en la nube.
- Asistentes de voz para lenguas indias: al soportar hindi, marati e ingles en un mismo modelo, se puede construir un asistente multilingue que alterne idioma en funcion del usuario, con 43 M de parametros ejecutables en CPU.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan generar avisos o respuestas habladas en entornos de bajo recurso (Raspberry Pi, portatiles sin GPU) pueden embarcar el modelo en aplicaciones locales.
- Contenido educativo expresivo: las etiquetas de emocion permiten narrar material didactico con enfasis variable (por ejemplo, `[excited]` al introducir un tema, `[calm]` o `[thoughtful]` al explicar), lo que mejora la atencion en cursos de idiomas o ciencias.
- Doblaje y preproduccion de audio: para grabaciones preliminares de anuncios o podcast en hindi/marati, el modelo puede generar una pista de voz de referencia antes de la locucion definitiva, ajustando emociones y pausas con `[pause]` y `[breath]`.
- Automatizacion de respuestas en telefonia o IVR: con un sintetizador ligero en CPU se pueden generar mensajes dinamicos para sistemas de atencion telefonica en hindi o marati sin requerir GPU.
- Investigacion en TTS multilingue: al ser un proyecto de codigo y pesos abiertos, sirve como base y linea base para estudios sobre flow matching aplicado a lenguas de bajos recursos o sobre control emocional en TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se han documentado metricas objetivas como MOS, WER, CER ni comparativas numericas con otros sistemas TTS en la model card ni en los enlaces proporcionados.

## Requisitos de hardware

- VRAM estimada: no requiere VRAM dedicada; el modelo esta pensado para ejecutarse en CPU. Los pesos suman unos 86 MB, por lo que caben en memoria RAM de cualquier equipo moderno.
- GPU recomendadas: no aplica; el autor indica explicitamente que funciona en un ordenador normal sin tarjeta grafica. Un entorno GPU no es necesario.
- Cabe en GPU consumer: si, trivialmente (por ejemplo, cualquier GPU con unos cientos de MB libres); no obstante, el caso de uso principal es CPU.
- Opciones de despliegue: script Python propio (`shunya.py`), paquete Python `shunya`, entorno Google Colab con CPU gratuita. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo TTS de este tamano).
- Latencia y throughput: no disponibles; solo se menciona la opcion `--fast` como modo mas rapido, sin cifras.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion proporcionada. Como referencia estructural, cabria contrastarlo con otros TTS ligeros y multilingues (por ejemplo, sistemas basados en VITS o Piper), pero no hay datos en la fuente para construir una tabla con parametros, contexto, rendimiento y licencia comparables. Se indica, por tanto: no disponible.

## Limitaciones y advertencias

- Calidad vocal variable: el autor reconoce que el modelo puede sonar robotico en algunas frases y linea a linea.
- Errores en nombres propios y palabras nuevas (el ejemplo citado es "ChatGPT"), que pueden pronunciarse mal.
- Algunas emociones (como `worried` o `embarrassed`) se construyen mezclando las basicas y suenan mas asperas.
- Incapacidad de generar risa, llanto o canto.
- Restriccion de licencia para uso comercial: aunque los pesos se publican bajo Apache 2.0, el preprocesado temporal de los datos de hindi y marati uso MMS_FA (CC BY-NC 4.0, no comercial). El autor advierte explicitamente que hay que revisar esta circunstancia antes de usar ShunyaVoice en un producto de pago.
- Cobertura idiomatica limitada a tres lenguas (en, hi, mr); no se menciona soporte de acentos o variantes dialectales.
- Sesgos: no se documenta analisis de sesgos; al entrenarse con corpus como VCTK y CREMA-D, podria heredar desequilibrios de genero o de hablantes de esas fuentes.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en forma de pronunciaciones incorrectas o prosodia inadecuada.
- Documentacion escasa de evaluacion objetiva: no hay benchmarks publicados, lo que dificulta estimar su calidad en produccion.
- Proyecto de autor individual, con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte inciertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShUnYA200/ShunyaVoice-v1
- Repositorio de codigo en GitHub: https://github.com/Shunya2003/Shunya-audio
- Notebook de demostracion en Colab: https://colab.research.google.com/github/Shunya2003/Shunya-audio/blob/main/demo_colab.ipynb
- HiFi-TTS (dataset): https://www.openslr.org/109/
- LibriTTS-R (dataset): https://www.openslr.org/141/
- VCTK (dataset): https://datashare.ed.ac.uk/handle/10283/3443
- CREMA-D (dataset): https://github.com/CheyneyComputerScience/CREMA-D
- Rasa (dataset de AI4Bharat): https://huggingface.co/datasets/ai4bharat/Rasa
- MMS_FA (documentacion de PyTorch Audio): https://docs.pytorch.org/audio/2.8.0/generated/torchaudio.pipelines.MMS_FA.html
