# projectlosangeles/pianoear

## Resumen

PianoEAR es un sintetizador neuronal de piano en estereo de alta fidelidad que convierte eventos MIDI en audio. Lo desarrolla Project Los Angeles (Aleksandr Sigalov) y se construye como un ajuste fino (fine-tune) del vocoder musical EAR VAE2 de EAR LAB, un VAE orientado a sintesis de audio. El modelo resuelve el problema de la sintesis de piano realista sin muestras: en lugar de depender de librerias de samples o de sintesis fisica, aprende una representacion latente del timbre del piano a partir de grabaciones reales.

El repositorio ocupa 1,1 GB y la model card lo presenta como "first-of-its-kind, SOTA, HQ, Hi-Fi stereo neural piano MIDI synthesizer". Se distribuye bajo licencia Apache 2.0, con pesos en formato compatible con el ecosistema de Hugging Face (safetensors, aunque el formato exacto no se detalla en la informacion disponible) y una libreria de Python (`pianoear`) instalable via pip. Su relevancia actual radica en que propone una alternativa neuronal a los bancos de samples para produccion musical, con salida estereo y sin necesidad de muestras de piano en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE (variational autoencoder) de audio, ajustado sobre EAR VAE2 (vocoder musical) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de la model card; el modelo es de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 1,1 GB; presumiblemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

PianoEAR es un ajuste fino de `earlab/EAR_VAE2`, un VAE (autoencoder variacional) para audio musical que actua como vocoder neuronal. El modelo toma eventos MIDI de piano y los mapea a una representacion latente que el decodificador del VAE reconstruye como audio estereo. La model card no detalla el numero de parametros, la dimension del espacio latente ni la tasa de muestreo de salida.

El entrenamiento se realizo sobre tres conjuntos de datos: MAESTRO v3.0.0 (rendiciones clasicas de piano con alineamiento MIDI-audio), PianoVAM v1 y SMD (Zenodo). No se especifica el numero de tokens, horas de audio, ni si hubo etapas de refinamiento adversarial o perceptual. La model card indica que el desarrollo se hizo mediante "vibe-coding" con un modelo de IA de OpenAI (Astra 6.3), lo que conviene tener en cuenta al evaluar la documentacion tecnica.

## Capacidades

- Sintesis de piano a partir de MIDI: genera audio estereo de alta fidelidad desde eventos MIDI.
- Salida estereo Hi-Fi: la model card la describe como "Hi-Fi stereo".
- Sintesis neuronal sin muestras: no requiere bancos de samples de piano en inferencia.
- Integracion como libreria Python: paquete `pianoear` instalable via pip, con notebooks de entrenamiento e inferencia.
- Ajuste fino sobre un vocoder preentrenado: reutiliza el espacio latente de EAR VAE2.
- No se documentan capacidades de texto, codigo, vision, tool calling ni agentes; el modelo es exclusivamente de audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Produccion musical y maquetas: un compositor puede escribir una partitura en MIDI y obtener una pista de piano estereo sin cargar librerias de samples, lo que simplifica el flujo de trabajo en DAWs.
- Renderizado rapido de ideas: al no depender de muestras, el modelo permite generar versiones preliminares de arreglos de piano para validar armonia y dinamica antes de grabar con un pianista real.
- Educacion musical: generar interpretaciones de referencia de ejercicios MIDI para que estudiantes escuchen el resultado esperado de una pieza.
- Investigacion en sintesis de audio: sirve como caso de estudio de ajuste fino de un VAE de audio (EAR VAE2) a un dominio instrumental concreto.
- Prototipado de instrumentos virtuales: integrar el modelo en un plugin o pipeline que reciba MIDI en tiempo real o por lotes y devuelva audio.
- Generacion de datasets aumentados: producir variaciones de audio a partir de MIDI etiquetado para entrenar otros modelos de transcripcion o analisis musical.
- Demos y publicaciones: la model card enlaza muestras en SoundCloud (masterizadas y crudas) para evaluar la calidad subjetiva antes de integrar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la metrica `accuracy` en los metadatos, pero no se aporta ningun valor numerico ni conjunto de evaluacion asociado. Tampoco se comparan resultados con sintetizadores de referencia (por ejemplo, FluidSynth con SoundFonts o modelos de sintesis fisica). Las unicas evidencias de calidad son las muestras de audio enlazadas en SoundCloud.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,1 GB, lo que sugiere que el modelo cabe con holgura en GPUs de consumo, pero no se confirma el tamano real de los pesos en memoria.
- GPU recomendadas: no disponible. Al tratarse de un VAE de audio, una GPU consumer (RTX 3060 o superior) deberia ser suficiente en principio, aunque no hay datos publicados.
- Cabe en GPU consumer: probablemente si, segun el tamano del repo, sin confirmacion del autor.
- Opciones de despliegue: libreria Python `pianoear` (pip) y notebooks de inferencia incluidos en el repo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PianoEAR | VAE de audio (fine-tune de EAR VAE2) | no disponible | no aplica | Apache 2.0 | Hugging Face + pip |
| EAR VAE2 (`earlab/EAR_VAE2`) | Vocoder musical VAE (modelo base) | no disponible | no aplica | no disponible | Hugging Face + GitHub |
| Sintetizadores basados en samples (p. ej. SoundFonts) | Muestreo | no aplica | no aplica | variable | Amplia |
| Sintesis fisica de piano (p. ej. Pianoteq) | Modelado fisico | no aplica | no aplica | propietaria | Comercial |

La comparativa cuantitativa no esta disponible: no hay datos publicados de parametros, latencia ni metricas objetivas para PianoEAR ni para EAR VAE2 en la informacion proporcionada.

## Limitaciones y advertencias

- Documentacion tecnica escasa: no se publican parametros, arquitectura detallada, tasa de muestreo ni metricas objetivas.
- Riesgo de artefactos y alucinacion auditiva: al ser un modelo generativo, puede producir notas con timbre inconsistente, ruido o artefactos en pasajes densos o extremos dinamicos; no se documenta evaluacion objetiva.
- Sesgo de dominio: entrenado con MAESTRO, PianoVAM y SMD, mayoritariamente piano clasico y acustico; el rendimiento en otros estilos (jazz, pop, piano electrico) no esta evaluado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base EAR VAE2 tiene su propia licencia que conviene verificar antes de redistribuir pesos derivados.
- Etiqueta de idioma "en" en los metadatos: es irrelevante para un modelo de audio y puede confundir en filtros de busqueda.
- Adopcion muy baja: 0 descargas y 1 like en el momento de la consulta; no hay comunidad ni soporte contrastado.
- Desarrollo asistido por IA generativa: la model card lo declara explicitamente, lo que aumenta el riesgo de errores no revisados en la documentacion y el codigo.
- Sin garantias de produccion: no se documentan pruebas de estres, latencia en tiempo real ni compatibilidad con DAWs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/projectlosangeles/pianoear
- Repositorio GitHub: https://github.com/asigalov61/pianoear
- Notebook de entrenamiento: https://huggingface.co/projectlosangeles/pianoear/blob/main/notebooks/PianoEAR_Training_Notebook.ipynb
- Notebook de inferencia: https://huggingface.co/projectlosangeles/pianoear/blob/main/notebooks/PianoEAR_Inference_Notebook.ipynb
- Muestras en SoundCloud (masterizadas): https://soundcloud.com/aleksandr-sigalov-61/sets/pianoear
- Muestras en SoundCloud (crudas): https://soundcloud.com/aleksandr-sigalov-61/sets/pianoear-enhanced
- Dataset MAESTRO v3.0.0: https://huggingface.co/datasets/projectlosangeles/maestro-v3.0.0
- Dataset PianoVAM v1: https://huggingface.co/datasets/PianoVAM/PianoVAM_v1
- Dataset SMD: https://zenodo.org/records/24585449
- EAR VAE2 en Hugging Face: https://huggingface.co/earlab/EAR_VAE2
- EAR VAE2 en GitHub: https://github.com/Eps-Acoustic-Revolution-Lab/EAR_VAE2
- EAR LAB en GitHub: https://github.com/Eps-Acoustic-Revolution-Lab
