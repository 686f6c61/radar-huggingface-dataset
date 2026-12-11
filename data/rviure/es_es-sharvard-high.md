# Rviure/es_ES-sharvard-high

## Resumen

es_ES-sharvard-high es una voz sintética femenina en castellano para el sintetizador Piper, desarrollada por Rviure (proyecto RVIURE) como parte de una plataforma de compañía conversacional para personas mayores en residencias. El modelo se distribuye como un checkpoint de Piper en formato ONNX, muestrea a 22.050 Hz y está pensado para síntesis de voz de alta calidad en tiempo real sobre hardware modesto, que es precisamente el nicho de Piper: TTS ligero, determinista y desplegable en local sin GPU.

La relevancia de este modelo no está en su tamaño ni en su arquitectura (es un VITS pequeño, típico de Piper), sino en su método de construcción: con solo unos 30 minutos de audio del Sharvard Corpus no se puede entrenar una voz desde cero, así que el autor partió de su voz catalana `Rviure/ca_ES-ona-high` y aplicó ajuste fino con fonemas castellanos de espeak-ng durante 721 pasadas. Es un ejemplo práctico de adaptación cross-lingual de voces TTS con datos muy limitados.

La model card reporta una tasa de error de palabra (WER medido con Whisper) de 1,2 por 100 palabras con Whisper small y 0,7 con Whisper large-v3-turbo, frente a 6,2 y 1,7 de la voz `es_ES-sharvard-medium` de la misma locutora. La licencia es CC BY-SA 3.0, heredada del modelo de partida, con obligación de atribución múltiple y copyleft sobre obras derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end), empaquetado para Piper |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por frase; sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (checkpoint ONNX de Piper; no se documentan variantes) |
| Idiomas soportados | castellano (es) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | ONNX (librería piper) |

Otros datos: frecuencia de muestreo 22.050 Hz, un solo hablante (femenino), tamaño del repositorio 0,1 GB, pipeline `text-to-speech`.

## Arquitectura y entrenamiento

El modelo es una voz Piper, es decir, una red VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) que mapea fonemas a forma de onda de forma directa, sin vocoder separado. Piper envuelve el modelo en ONNX para inferencia CPU-friendly y baja latencia, lo que explica su uso habitual en asistentes locales, Raspberry Pi y sistemas embebidos. No hay datos publicados sobre número de parámetros ni sobre la configuración exacta de la red en la información disponible.

El entrenamiento es un ajuste fino (fine-tuning) de la voz catalana `Rviure/ca_ES-ona-high` sobre el Sharvard Corpus: 700 frases, aproximadamente 30 minutos de audio de una locutora femenina, grabadas por V. Aubanel, M. L. García Lecumberri y M. Cooke (Universidad de Edimburgo). La entrada fonética se genera con espeak-ng en su inventario castellano. Se realizaron 721 pasadas de ajuste (de la 278 a la 999). No se documenta uso de RLHF, DPO ni decodificación especulativa; es un pipeline TTS supervisado clásico.

## Capacidades

- Síntesis de voz (text-to-speech) en castellano a 22.050 Hz, un único hablante femenino.
- Fonemización mediante espeak-ng con inventario castellano.
- Inferencia en CPU con el runtime de Piper (ONNX), sin necesidad de GPU.
- Salida de audio determinista y de baja latencia, adecuada para streaming por frases.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo puramente de síntesis.
- No tiene modo thinking, visión ni audio de entrada; solo texto a audio.
- No es multilingüe: únicamente castellano.

## Casos de uso

- Compañía conversacional para personas mayores en residencias: es el caso para el que se entrenó; se integra en el pipeline de RVIURE para leer respuestas de un LLM en castellano con voz natural y cercana.
- Lectura de noticias y contenido web: Piper procesa frases de forma incremental, por lo que puede narrar artículos largos en tiempo real en un servidor modesto o en una Raspberry Pi.
- Asistentes de voz locales y privados: al ejecutarse en CPU y sin llamadas a la nube, encaja en despliegues con requisitos de privacidad (sanidad, administración, domótica).
- Audiolibros y podcast sintéticos: la calidad reportada (WER 0,7 con Whisper large-v3-turbo) permite generar locuciones de varios minutos con revisión humana ligera.
- Sistemas de accesibilidad: lectura de pantalla para personas con discapacidad visual en castellano, con latencia baja y sin dependencia de servicios externos.
- Avisos y megafonía automatizada: anuncios en transporte, comercio o edificios públicos donde se necesita una voz clara, repetible y desplegable en hardware barato.
- Prototipado de interfaces de voz: al ser un checkpoint ONNX pequeño (0,1 GB), sirve para validar flujos de conversación antes de invertir en voces comerciales.

## Benchmarks y rendimiento

La model card reporta una evaluación de inteligibilidad: 12 frases de conversación, tres repeticiones cada una, transcritas con Whisper y medidas como errores por cada 100 palabras.

| Voz | Whisper small | Whisper large-v3-turbo |
|---|---|---|
| `es_ES-sharvard-medium`, hablante 1 (misma locutora) | 6,2 | 1,7 |
| **es_ES-sharvard-high (esta)** | **1,2** | **0,7** |

Además, en una prueba a ciegas con cinco versiones, fue la preferida por los oyentes. No se han publicado resultados de benchmarks estándar (MOS, MCD, RTF) en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; Piper ejecuta el modelo ONNX en CPU. El repositorio ocupa 0,1 GB, por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En GPU (A100, H100, RTX 4090) funcionaría, pero no aporta ventaja significativa frente a CPU para este tamaño.
- Cabe en cualquier consumer GPU y en placas de bajo consumo (Raspberry Pi 4/5, mini-PC Intel N100).
- Opciones de despliegue: runtime oficial de Piper (`piper1-gpl`), integraciones con Home Assistant, y bindings de ONNX Runtime. No se documenta soporte de vLLM, TGI ni llama.cpp (no aplican a TTS).
- Latencia y throughput: no disponibles en la información proporcionada; Piper suele operar en tiempo real o por debajo en CPU, pero no hay cifras publicadas para esta voz.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| es_ES-sharvard-high (este) | Piper/VITS, 1 hablante | es | 22.050 Hz | CC BY-SA 3.0 | Hugging Face |
| es_ES-sharvard-medium | Piper/VITS, 1 hablante (misma locutora) | es | no disponible | no disponible | Hugging Face |
| Rviure/ca_ES-ona-high | Piper/VITS, 1 hablante | ca | no disponible | CC BY-SA 3.0 | Hugging Face (modelo de partida) |
| Voces Piper es_ES del repositorio oficial | Piper/VITS, varios hablantes | es | variable | variable (a menudo MIT/CC) | Hugging Face / rhasspy |

La comparación directa con otras voces Piper en castellano no está disponible en la información proporcionada; los datos de WER de la tabla anterior solo permiten comparar con la variante medium de la misma locutora.

## Limitaciones y advertencias

- Es una voz sintética: cualquier aplicación debe indicar al oyente que no está hablando con una persona, tal como advierte el autor.
- Solo cubre castellano; no es multilingüe ni admite cambio de idioma.
- Un único hablante femenino: no hay variedad de voces ni control de estilo emocional documentado.
- Entrenada con unos 30 minutos de audio y ajuste fino sobre una voz catalana; puede presentar artefactos en dominios alejados del corpus (números, siglas, nombres propios, tecnicismos).
- Riesgo de pronunciación incorrecta en fonemas ajenos al inventario de espeak-ng castellano.
- Licencia CC BY-SA 3.0: el uso comercial está permitido, pero obliga a atribuir a los autores del Sharvard Corpus (Aubanel, García Lecumberri y Cooke), a la Universitat Politècnica de Catalunya y a Col·lectivaT (grabaciones de Ona, vía el modelo de partida), y a distribuir cualquier obra derivada bajo la misma licencia (copyleft).
- El WER medido con Whisper es una proxy de inteligibilidad, no una medida de naturalidad; no sustituye a una evaluación MOS con oyentes.
- Sin datos publicados de sesgos, latencia ni throughput; conviene validar en el hardware objetivo antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rviure/es_ES-sharvard-high
- Modelo de partida (catalán): https://huggingface.co/Rviure/ca_ES-ona-high
- Piper (repositorio oficial): https://github.com/OHF-Voice/piper1-gpl
- Sharvard Corpus (Zenodo): https://doi.org/10.5281/zenodo.3547446
