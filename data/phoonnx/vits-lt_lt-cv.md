# Phoonnx/vits-lt_lt-cv

## Resumen

vits-lt_lt-cv es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui a partir de su toolkit TTS (version 0.8.0) y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo convierte texto en lituano (lt-LT) en audio, tomando como entrada los caracteres del texto (front-end de grafemas, sin fonemizacion fonetica compleja) y generando forma de onda directamente mediante un decoder generativo condicionado por variables latentes.

El modelo esta entrenado sobre el corpus Common Voice en lituano, segun se desprende de la nomenclatura `lt-cv` y de la tabla de licencias de la model card. Su relevancia practica radica en que es una de las pocas opciones abiertas y ligeras (repo de 0,1 GB) para sintesis de voz en lituano, un idioma con escasa cobertura en el ecosistema TTS. El empaquetado en ONNX por parte de Phoonnx permite ejecutarlo sin depender del stack original de PyTorch/Coqui, integrarlo en pipelines ligeros y usarlo dentro del asistente OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica en TTS) ni el volumen exacto del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; el repo ocupa 0,1 GB) |
| Idiomas soportados | lituano (lt-LT) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (empaquetado para la libreria phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto condicionado por alineamiento monotono (MAS, monotonic alignment search), un prior variacional y un decoder generativo basado en normalizing flows y un discriminador adversarial (GAN) para producir la forma de onda directamente, sin vocoder externo. El entrenamiento tipico de VITS combina perdidas adversariales, de reconstruccion espectral y de duracion, lo que permite generar audio de forma mas natural que los pipelines concatenativos clasicos.

En este caso concreto, el modelo procede del release oficial de Coqui TTS v0.8.0 (`tts_models--lt--cv--vits`) y se ha reempaquetado en ONNX para phoonnx. El front-end de texto es de tipo grafema: phoonnx delega la normalizacion en la libreria scriptconv y usa `GraphemePhonemizer` de `scriptconv.phonemizers.base`, de modo que la entrada al modelo son directamente caracteres del texto lituano, sin conversion a fonemas IPA. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset (mas alla de la referencia a Common Voice) ni si se aplicaron tecnicas de RLHF o fine-tuning adicional.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en lituano (lt-LT).
- Entrada por grafemas: acepta texto plano y lo normaliza mediante scriptconv antes de la sintesis.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con el asistente de voz OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en ONNX, lo que permite inferencia sin PyTorch y despliegue ligero.
- No soporta tool calling, function calling, agentes, vision ni audio de entrada; es exclusivamente un modelo TTS.
- Capacidad multilingue limitada a un unico idioma (lituano).

## Casos de uso

- Lectura de contenido en lituano: convertir articulos, documentacion o textos de interfaz a audio para aplicaciones de accesibilidad o consumo pasivo, aprovechando el front-end de grafemas que simplifica la integracion con texto sin procesar.
- Asistente de voz para OVOS: el modelo se integra directamente como plugin de TTS en `mycroft.conf`, permitiendo dotar a un asistente domestico de voz en lituano con un unico cambio de configuracion.
- Generacion de audiolibros o podcasts automatizados: sintesis por frases con salida WAV facilita el encadenado de segmentos y el post-procesado (normalizacion de volumen, concatenacion).
- Sistemas de navegacion o avisos por voz en lituano: el tamano reducido del modelo (0,1 GB) permite empaquetarlo en dispositivos con recursos limitados y generar avisos dinamicos en tiempo de ejecucion.
- Prototipado de interfaces conversacionales en lituano: al ser ONNX y no requerir GPU dedicada, sirve para validar flujos de voz en entornos de desarrollo antes de escalar a un modelo de mayor calidad.
- Localizacion de aplicaciones: generar locuciones en lituano para tutoriales, menus o mensajes de error sin depender de servicios de TTS en la nube, manteniendo los datos en local.
- Investigacion en TTS de bajos recursos: como punto de partida o baseline para comparar con modelos mas recientes en un idioma con poca cobertura, dado que el modelo es abierto y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repo (0,1 GB) el modelo es muy ligero y cabe holgadamente en GPU de consumo e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente; no se requiere A100 ni H100. En CPU la inferencia es viable para sintesis por frases.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050 en adelante, RTX 3060, RTX 4090, etc.), asi como en Raspberry Pi y dispositivos embebidos para frases cortas.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime de forma directa. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-lt_lt-cv (este) | VITS | lt-LT | BSD-3-Clause | ONNX | Empaquetado para phoonnx, entrenado sobre Common Voice |
| Piper (voces lituanas) | VITS | multi (incluye lt) | MIT (segun proyecto) | ONNX | Ecosistema alternativo de TTS ligero; disponibilidad de voz lituana no verificada en la informacion |
| Coqui TTS VITS original | VITS | multi | BSD-3-Clause (segun lista Coqui) | PyTorch | Mismo modelo upstream, requiere stack PyTorch/Coqui |
| Modelos TTS multilingues grandes (p. ej. XTTS) | GPT-based | multi | no disponible | PyTorch | Mayor calidad y clonacion de voz, pero mucho mas pesados |

La comparativa con Piper y XTTS se ofrece como referencia de categoria; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo mono-idioma: solo sintetiza lituano (lt-LT); el texto en otros idiomas producira una pronunciacion incorrecta o ruido.
- Front-end de grafemas: al no usar fonemizacion fonetica, la pronunciacion de palabras ambiguas, siglas o numeros depende de la normalizacion de scriptconv y puede ser imprecisa.
- Calidad acotada por el corpus: entrenado sobre Common Voice, un dataset de voz espontanea y ruidosa; la naturalidad y prosodia pueden ser inferiores a modelos entrenados con estudios de grabacion.
- Riesgo de artefactos y alucinacion acustica: los modelos VITS pueden generar ruidos, silencios anomalos o pronunciaciones erroneas en entradas fuera de distribucion (simbolos, texto muy largo).
- Sin datos de benchmarks: no hay metricas publicas de MOS, WER ni inteligibilidad en la informacion disponible, lo que dificulta evaluar su calidad objetiva.
- Licencia BSD-3-Clause: permite uso comercial y modificacion con atribucion y sin endoso; conviene conservar el aviso de copyright y revisar la licencia del corpus Common Voice subyacente.
- Dependencia del ecosistema phoonnx/scriptconv: el uso fuera de ese stack requiere manejar directamente el modelo ONNX y su preprocesado de texto.
- Sin soporte de clonacion de voz ni control de estilo o emocion mas alla de lo que permita la arquitectura base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-lt_lt-cv
- Modelo upstream (Coqui TTS v0.8.0): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--lt--cv--vits.zip
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Paper de VITS: https://arxiv.org/abs/2106.06103
