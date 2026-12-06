# Phoonnx/vits-hr_hr-cv

## Resumen

vits-hr_hr-cv es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui a partir de su toolkit TTS y empaquetado en formato ONNX por Phoonnx para su uso en la libreria phoonnx. El modelo esta especializado en croata (codigo de idioma `hr`, variante `hr-HR`) y se entrena sobre el corpus Common Voice, segun indica la model card. Su funcion es convertir texto escrito en croata en audio sintetizado con una calidad natural razonable, resolviendo la necesidad de voces TTS para un idioma con relativamente pocos recursos comerciales.

La relevancia de este modelo reside en su empaquetado: al estar en formato ONNX y disponible a traves de phoonnx, puede integrarse en pipelines de sintesis de voz en Python y en el ecosistema OVOS (Open Voice OS) sin depender del framework original de Coqui. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace ligero y adecuado para despliegues en entornos con recursos limitados, incluidos dispositivos de borde.

El modelo forma parte de la coleccion VITS de Phoonnx, que agrupa distintos modelos VITS empaquetados para su libreria. No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los detalles completos del entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica contexto de texto largo) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | croata (`hr`, `hr-HR`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres (graphemes) |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |
| Dataset de entrenamiento | Common Voice (segun la model card) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. VITS produce audio directamente a partir de texto sin necesidad de un vocoder separado, lo que simplifica el despliegue. El modelo original fue entrenado por Coqui y publicado en su release v0.8.0 de modelos TTS.

El front-end de texto utiliza un `GraphemePhonemizer` de la libreria scriptconv, que normaliza el texto y lo convierte en la secuencia de caracteres de entrada del modelo, sin pasar por un sistema de fonemas explicito. El dataset de entrenamiento es Common Voice en croata, segun la model card. No se dispone de informacion sobre el numero de horas de audio, el numero de tokens de entrenamiento ni sobre si se aplicaron tecnicas de RLHF o DPO (no aplicables tipicamente a TTS). Tampoco se detallan innovaciones tecnicas adicionales mas alla de las propias de VITS.

## Capacidades

- Sintesis de voz a partir de texto en croata (`hr-HR`).
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Normalizacion de texto y conversion a entrada del modelo mediante scriptconv (GraphemePhonemizer).
- Integracion en el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Uso en Python mediante `TTSModelManager` y carga de la voz `coqui/hr-cv-vits`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada exclusivamente al croata.

## Casos de uso

- Lectura de contenido en croata: el modelo puede convertir articulos, noticias o documentacion en croata a audio para su consumo en formato podcast o audiolibro, aprovechando su entrenamiento especifico en ese idioma.
- Asistentes de voz en OVOS: se integra mediante `ovos-tts-plugin-phoonnx` y se selecciona en `mycroft.conf`, permitiendo dotar de voz croata a asistentes domesticos basados en Open Voice OS.
- Accesibilidad para personas con discapacidad visual: sintesis de texto de pantalla o documentos en croata para lectura por voz en aplicaciones de accesibilidad.
- Sistemas de navegacion o anuncios automatizados: generacion de avisos hablados en croata para aplicaciones de transporte, industria o domotica.
- Prototipado de interfaces conversacionales: al ser un modelo ligero (0,1 GB) en ONNX, permite iterar rapidamente en el desarrollo de prototipos de voz sin infraestructura pesada.
- Despliegue en dispositivos de borde: su tamano reducido y formato ONNX facilitan la inferencia en entornos con recursos limitados, como Raspberry Pi o dispositivos empotrados.
- Generacion de contenido multimedia: doblaje o locucion automatizada de videos y materiales formativos en croata.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,1 GB) se estima un consumo de memoria muy bajo, inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: al ser un modelo ligero en ONNX, puede ejecutarse en CPU sin problemas; GPU no imprescindible. Cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecucion via ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamano |
|---|---|---|---|---|---|
| vits-hr_hr-cv (este) | VITS | Croata | BSD-3-Clause | ONNX | 0,1 GB |
| Otros VITS de la coleccion Phoonnx | VITS | Varios | Segun modelo | ONNX | Variable |
| Modelos TTS comerciales (por ejemplo, Google Cloud TTS, Azure TTS) | Propietaria | Multiples, incluido croata | Propietaria | API | No aplica |
| Piper TTS | VITS | Multiples | MIT (mayoria) | ONNX | Variable |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo solo soporta croata; no es multilingue.
- Al estar entrenado sobre Common Voice, la calidad y cobertura pueden verse limitadas por la cantidad y diversidad de ese corpus para croata.
- Riesgo de pronunciacion incorrecta en palabras extranas, siglas o nombres propios no presentes en el corpus de entrenamiento.
- No se dispone de informacion sobre sesgos de genero, edad o acento en la voz sintetizada.
- La licencia BSD-3-Clause permite uso comercial, pero se recomienda verificar los terminos del modelo original de Coqui y del corpus Common Voice para usos concretos.
- No apto para tareas de razonamiento, codigo, matematicas ni agentes; es exclusivamente un modelo TTS.
- No se han publicado metricas objetivas de calidad (MOS) en la informacion disponible, por lo que la evaluacion de calidad debe realizarse empiricamente.
- El front-end basado en graphemes (sin fonemas explicitos) puede producir errores en palabras con ortografia irregular.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hr_hr-cv
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Modelo original Coqui TTS (release v0.8.0): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--hr--cv--vits.zip
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
