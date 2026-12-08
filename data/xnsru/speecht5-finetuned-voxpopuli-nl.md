# xnsru/speecht5-finetuned-voxpopuli-nl

## Resumen

speecht5-finetuned-voxpopuli-nl es un modelo de sintesis de voz (text-to-speech) desarrollado por el usuario xnsru como parte del curso de audio de Hugging Face (unidad 6). Se trata de un ajuste fino del modelo base microsoft/speecht5_tts sobre el subconjunto en neerlandes del dataset VoxPopuli, con el objetivo de adaptar el sintetizador original (entrenado mayoritariamente en ingles) a la fonetica y prosodia del neerlandes.

El modelo emplea la arquitectura SpeechT5, un transformer encoder-decoder que unifica tareas de habla y texto mediante representaciones compartidas. Con 144.433.890 parametros (unos 144 millones) y un tamano de repositorio de 0,6 GB en formato safetensors, es un modelo ligero que puede ejecutarse en hardware modesto. Genera mel-espectrogramas que deben convertirse a audio mediante un vocoder externo (HiFi-GAN) y requiere un speaker embedding para condicionar la voz.

Su relevancia es acotada: se trata de un experimento educativo con solo 1.422 ejemplos de entrenamiento y 300 pasos de ajuste, no de un modelo de produccion. Resulta util como referencia para quienes quieran replicar el flujo de fine-tuning de TTS con SpeechT5 en un idioma de bajos recursos o como base para experimentos propios en neerlandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (transformer encoder-decoder unificado habla-texto) |
| Parametros totales | 144.433.890 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | microsoft/speecht5_tts |
| Dataset de ajuste | qmeeus/voxpopuli (config nl) |
| Vocoder requerido | microsoft/speecht5_hifigan |

## Arquitectura y entrenamiento

SpeechT5 es una arquitectura encoder-decoder basada en transformer que comparte un espacio de representacion latente entre modalidades de habla y texto. En la tarea de text-to-speech, el encoder procesa los tokens de texto y el decoder genera una secuencia de mel-espectrogramas, que posteriormente se convierten en forma de onda mediante un vocoder neuronal (en este caso, HiFi-GAN). El modelo base microsoft/speecht5_tts fue preentrenado de forma multitarea sobre grandes corpus de habla y texto, lo que le proporciona capacidades de sintesis transferibles a nuevos idiomas mediante ajuste fino.

El ajuste realizado por xnsru utilizo el subconjunto neerlandes de VoxPopuli, con 1.422 ejemplos de entrenamiento (enunciados con acentos eliminados y digitos removidos) y 300 pasos de entrenamiento. Se reservaron 158 ejemplos para evaluacion. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un ajuste supervisado estandar sobre la perdida de reconstruccion del espectrograma. La innovacion tecnica es minima: el valor del modelo reside en la adaptacion de un sintetizador multilingue a un idioma concreto con recursos limitados.

## Capacidades

- Sintesis de voz (text-to-speech) en neerlandes a partir de texto escrito.
- Generacion de mel-espectrogramas condicionados por un speaker embedding, lo que permite variar la identidad de la voz de salida segun el embedding proporcionado.
- Integracion con el vocoder HiFi-GAN de Microsoft para la conversion de espectrograma a audio.
- Compatible con la libreria transformers y con la pipeline text-to-speech.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingue limitada al neerlandes; el modelo base soporta mas idiomas, pero este ajuste esta especializado en nl.
- No dispone de modo thinking, vision ni audio de entrada.

## Casos de uso

- Prototipado de TTS en neerlandes: permite generar audio sintetico en neerlandes con pocos recursos de computo, util para validar pipelines de sintesis antes de invertir en modelos mayores.
- Educacion y docencia: sirve como ejemplo practico de fine-tuning de SpeechT5 para cursos de audio y procesamiento del habla, replicando el flujo del curso de Hugging Face.
- Generacion de audiolibros o contenido narrado en neerlandes: con un speaker embedding adecuado, puede producir narraciones para prototipos o demos internas.
- Accesibilidad: conversion de texto a voz para aplicaciones de lectura asistida en neerlandes, siempre que se acepte la calidad limitada del ajuste.
- Investigacion en TTS de bajos recursos: punto de partida para experimentar con tecnicas de adaptacion de dominio o de idioma sobre SpeechT5.
- Pruebas de integracion con vocoders: permite evaluar el acoplamiento entre SpeechT5 y distintos vocoders (HiFi-GAN u otros) en un idioma distinto del ingles.
- Generacion de datos sinteticos de voz para aumento de datos en tareas de ASR en neerlandes, con las cautelas propias de audio sintetico.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son los de la model card, medidos sobre el split de test de VoxPopuli (config nl):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Loss | VoxPopuli (qmeeus/voxpopuli, nl) | test | 0,5114 |

No se han publicado resultados de benchmarks adicionales (MOS, WER, MCD u otras metricas perceptuales o de inteligibilidad) en la informacion disponible. El valor de loss no es directamente comparable con modelos de terceros al no existir una evaluacion estandarizada comun.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp32 para los 144 millones de parametros, mas el vocoder HiFi-GAN (que anade unos cientos de MB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen amplio. Tambien funciona en CPU, aunque con mayor latencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU para uso no interactivo.
- Opciones de despliegue: transformers (pipeline text-to-speech), con vocoder microsoft/speecht5_hifigan y embeddings de speechbrain/spkrec-xvect-voxceleb. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a TTS de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo pequeno, se espera una generacion rapida en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idioma | Disponibilidad |
|---|---|---|---|---|---|
| speecht5-finetuned-voxpopuli-nl | 144 M | no disponible | apache-2.0 | nl | Hugging Face |
| microsoft/speecht5_tts | 144 M (aprox.) | no disponible | apache-2.0 | multilingue (predominio en) | Hugging Face |
| Coqui TTS (modelos VITS) | variable | no aplica | MPL-2.0 / otras | multilingue | Coqui / Hugging Face |
| Piper (voces neerlandesas) | variable (ligero) | no aplica | MIT / otras | nl entre otros | GitHub / Hugging Face |

La comparacion con alternativas de la misma categoria es limitada porque no se dispone de metricas perceptuales publicadas para este ajuste. Frente al modelo base, la diferencia principal es la especializacion en neerlandes; frente a soluciones como Piper o Coqui TTS, este modelo ofrece la ventaja de integrarse directamente en transformers, a costa de una calidad probablemente inferior por el escaso volumen de entrenamiento.

## Limitaciones y advertencias

- Calidad limitada: solo 1.422 ejemplos y 300 pasos de entrenamiento; es esperable una prosodia y naturalidad pobres en comparacion con sintetizadores entrenados a mayor escala.
- Riesgo de alucinacion acustica: puede generar artefactos, ruidos o pronunciaciones incorrectas, especialmente en palabras fuera del vocabulario observado.
- Sesgo de dominio: el dataset VoxPopuli proviene de discursos parlamentarios, por lo que el estilo y el registro estan sesgados hacia habla formal y politica.
- Cobertura de idioma restringida al neerlandes; no debe usarse para otros idiomas sin un nuevo ajuste.
- Requiere componentes externos (vocoder HiFi-GAN y speaker embedding) para producir audio; no es un modelo autocontenido.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias de calidad ni soporte; conviene verificar las condiciones del dataset VoxPopuli y del modelo base para usos derivados.
- No apto para produccion sin una evaluacion perceptual previa (MOS, pruebas de inteligibilidad) y sin un ajuste adicional con datos propios.
- Sin datos de cuantizacion publicados; no se garantiza el comportamiento en formatos distintos de safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xnsru/speecht5-finetuned-voxpopuli-nl
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Vocoder HiFi-GAN: https://huggingface.co/microsoft/speecht5_hifigan
- Embeddings de speaker (SpeechBrain): https://huggingface.co/speechbrain/spkrec-xvect-voxceleb
- Dataset VoxPopuli: https://huggingface.co/datasets/qmeeus/voxpopuli
- Curso de audio de Hugging Face (unidad 6): https://huggingface.co/learn/audio-course
