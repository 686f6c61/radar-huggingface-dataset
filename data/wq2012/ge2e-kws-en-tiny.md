# wq2012/ge2e-kws-en-tiny

## Resumen

GE2E-KWS English Tiny es un modelo de deteccion de palabras clave (keyword spotting) y wake-word en ingles desarrollado por wq2012, entrenado en JAX/Flax como implementacion clean-room bajo licencia Apache-2.0. Emplea una arquitectura Conformer orientada a streaming con tan solo 387.273 parametros, lo que lo hace adecuado para entornos con recursos muy limitados como microcontroladores, dispositivos embebidos y aplicaciones de borde. Su rasgo diferencial es la funcionalidad zero-shot: permite detectar cualquier palabra clave definida por el usuario en tiempo de ejecucion, sin reentrenar el modelo, mediante un perfil de enrolamiento (audio o texto sintetizado con TTS).

El modelo se distribuye en formatos ONNX y TFLite con cuantizacion INT8, con un peso de entre 452 KB y 753 KB segun el formato, y soporta inferencia en streaming con estado. Segun la evaluacion del autor, mantiene una paridad verificada entre inferencia offline y streaming (`max |Δcos| = 1.56e-07`) y un RTF de 0.0061 en CPU monohebra. Es relevante ahora porque reduce el coste de despliegue de wake-words personalizables a tamanos por debajo del megabyte y sin dependencias de JAX en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer para streaming (keyword spotting) |
| Parametros totales | 387.273 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio en streaming; el benchmark de stream continuo usa ventana de 1,0 s) |
| Tipos de cuantizacion | INT8 (ONNX y TFLite) |
| Idiomas soportados | en (ingles, entrenamiento y uso principal); evaluacion zero-shot adicional en 9 idiomas MSWC |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (estatico, dinamic-T, sin JAX), TFLite INT8 |

## Arquitectura y entrenamiento

El modelo es un Conformer compacto de 387.273 parametros orientado a streaming con estado. El entrenamiento se realizo en JAX/Flax y se exporto a ONNX dinamico-T y TFLite sin dependencias de JAX en inferencia, segun el autor como implementacion clean-room. La model card no detalla el numero de tokens de audio de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF/DPO (no aplicables a un modelo de KWS).

Las innovaciones tecnicas destacadas por el autor incluyen: enrolamiento zeroshot por audio o por texto (con sintesis via Kokoro-82M, Piper-VITS, KittenTTS o Gemini TTS), paridad entre inferencia offline y streaming verificada numericamente (`max |Δcos| = 1.56e-07`), y entrenamiento con datos sinteticos y aumentos adversarios segun la serie de papers GraphemeAug y Synth4Kws. El modelo evalua 35 palabras de Speech Commands v0.02 excluidas del entrenamiento en regimen zero-shot.

## Capacidades

- Deteccion de palabras clave (keyword spotting) y wake-word en ingles.
- Funcionalidad zero-shot: permite definir palabras clave nuevas en tiempo de inferencia mediante un perfil de enrolamiento de 4 muestras de audio o via TTS a partir de texto.
- Soporte de audio en streaming con estado (modelo stateful streaming) con ventana de 1,0 s observada en los benchmarks.
- Enrolamiento mediante TTS con multiples backends (Kokoro-82M, Piper-VITS, KittenTTS y Gemini TTS con API key del usuario).
- Inferencia en CPU monohebra con RTF de 0.0061 (9,19 ms por clip de 1,5 s).
- Exportacion a ONNX dinamico-T y TFLite INT8 sin dependencias de JAX.
- Capacidad multilingue limitada: aunque el modelo se declara en ingles, la evaluacion MSWC zero-shot cubre 9 idiomas con EER macro medio de 7,31 %.

## Casos de uso

- Wake-word en dispositivos embebidos y microcontroladores: el modelo cabe en menos de 1 MB (753 KB en TFLite INT8, 452 KB en ONNX) y corre en CPU monohebra, lo que permite integrarlo en altavoces inteligentes o asistentes de bajo consumo sin GPU.
- Enrolamiento de wake-words personalizables por el usuario: con la API de enrolamiento por texto o audio (`enroll_from_text` / `enroll_from_waveforms`) se puede definir una palabra clave nueva en produccion sin reentrenar ni volver a descargar pesos.
- Deteccion continuada en audio largo: el soporte de streaming con estado permite ejecutar `detect_stream` sobre fuentes de audio continuas, con umbral configurable (`threshold=0.55` en el ejemplo de la model card).
- Filtros de activacion en pipelines de ASR: usar KWS como etapa previa para activar un reconocedor de voz mayor solo cuando se detecta la palabra clave, reduciendo el consumo de GPU en despliegues con GPU compartida.
- Enrolamiento sintetico sin grabaciones del usuario: para entornos donde el usuario no puede grabar muestras, se pueden generar muestras TTS con Kokoro o Piper y enrolar el perfil directamente desde texto.
- Evaluacion de sistemas de KWS zero-shot en investigacion: el modelo publica metricas DET-AUC, EER y c-AUC sobre Speech Commands v2, MSWC y LibriPhrase, lo que lo convierte en una referencia reproducible para comparar metodos.
- Aplicaciones de privacidad en el borde: al ejecutarse localmente en CPU y no requerir red, el procesamiento de audio sensible puede permanecer en el dispositivo.

## Benchmarks y rendimiento

Resultados declarados en la model card (INT8 ONNX, evaluacion zero-shot, `N_enroll = 4`, 3 trials; DET-Curve menor es mejor):

| Benchmark | Metrica | Valor medido |
|---|---|---|
| Speech Commands v2 (35 palabras no vistas) | DET-AUC / EER | 2,49 % / 7,73 % |
| Speech Commands v2 grupos confundibles | c-AUC / c-EER | 10,94 % / 17,08 % |
| GraphemeAug (negativos duros adversarios) | c-AUC | 9,87 % |
| LibriPhrase Easy / Hard (135k pares cada uno) | DET-AUC | 12,47 % / 32,93 % |
| MSWC English (palabras no vistas) | EER zero-shot | 6,21 % |
| Stream continuo (LibriSpeech + MUSAN, ventana 1,0 s) | FRR @ 1,0 FA/hr | 48,40 % |

Evaluacion MSWC strict zero-shot en 9 idiomas:

| Idioma | EER zero-shot | DET-AUC |
|---|---|---|
| en | 6,21 % | 1,63 % |
| zh-CN | 12,02 % | 6,05 % |
| es | 10,22 % | 3,82 % |
| de | 5,38 % | 1,24 % |
| fr | 7,80 % | 2,40 % |
| it | 5,79 % | 1,42 % |
| pt | 4,34 % | 0,86 % |
| ru | 5,19 % | 1,23 % |
| ar | 8,85 % | 2,96 % |
| Media macro (9 idiomas) | 7,31 % | — |

Rendimiento de inferencia medido por el autor:

| Metrica | Valor |
|---|---|
| Tamanio ONNX INT8 (utterance) | 452,40 KB |
| Tamanio ONNX INT8 (streaming con estado) | 457,67 KB |
| Tamanio TFLite INT8 | 753,25 KB |
| RTF CPU monohebra | 0,0061 (9,19 ms por clip de 1,5 s) |
| Paridad offline vs. streaming (max abs Δcos) | 1,56e-07 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ha medido en CPU y su tamano (< 1 MB) no requiere GPU.
- GPU recomendadas: no disponibles en la informacion proporcionada; el diseno apunta a despliegue en CPU embebida.
- Cabe en GPU de consumo y en dispositivos embebidos sin problema por tamano, aunque no hay datos de benchmarks en GPU.
- Opciones de despliegue: runtime `ge2e-kws` (Python, `pip install ge2e-kws`, con `GE2EKWSRuntime.from_pretrained("en_tiny")`), ONNX Runtime y TFLite (`tflite-runtime` en el borde). No se mencionan vLLM, llama.cpp, Ollama ni TGI porque no corresponde a un modelo de lenguaje.
- Latencia y throughput estimados: RTF de 0,0061 en CPU monohebra (9,19 ms por clip de 1,5 s), segun el autor.

## Comparativa con modelos similares

No se incluyen modelos comparables en la informacion proporcionada. El autor referencia su propia serie (GE2E-KWS, Synth4Kws, GraphemeAug, LLM-Synth4KWS) y frameworks de wake-word como rescoring, pero la model card no ofrece una tabla comparativa contra modelos de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GE2E-KWS English Tiny | 387.273 | no disponible (streaming, ventana 1,0 s) | EER 7,73 % SCv2 zero-shot | Apache-2.0 | ONNX y TFLite |
| Otros modelos de KWS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- "This is not an officially supported Google product": el autor advierte explicitamente de que no es un producto oficial de Google.
- Sesgos conocidos: no se describen sesgos de genero, acento o hablante en la model card; los benchmarks usan datasets de habla publicos (Speech Commands, LibriSpeech, MSWC) y no se reporta rendimiento en dominios con ruido extremo o microfonos de baja calidad.
- Riesgo de falsos negativos en streaming continuo: en el benchmark de stream continuo (LibriSpeech + MUSAN), la tasa de rechazo verdadero a 1,0 FA/hora es del 48,40 %, lo que implica una deteccion imperfecta en audio real prolongado.
- Limitaciones de idioma: el modelo se declara en ingles; el rendimiento zero-shot en otros idiomas cae (por ejemplo, EER de 12,02 % en zh-CN frente a 6,21 % en en).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser una implementacion clean-room el usuario debe verificar que no infringa patentes de terceros; no se incluye aviso legal adicional en la model card.
- Caveat para produccion: no se ha publicado el dataset de entrenamiento ni la distribucion de datos, y el modelo tiene 0 descargas y 0 likes, lo que indica ausencia de validacion independiente en el momento de la ficha.
- Requiere elegir un umbral (`threshold`) y validar las tasas de falsas alarmas y rechazos en el dominio especifico antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ge2e-kws-en-tiny
- Paquete `ge2e-kws` en PyPI: https://pypi.org/project/ge2e-kws/
- GE2E-KWS (IEEE SLT 2024 Best Paper Finalist): https://arxiv.org/abs/2410.16647
- Synth4Kws: https://arxiv.org/abs/2407.16840
- Utilizing TTS Synthesized Data for Efficient KWS: https://arxiv.org/abs/2407.18879
- Adversarial Training of KWS to Minimize TTS Overfitting: https://arxiv.org/abs/2408.10463
- GraphemeAug (Interspeech 2025): https://arxiv.org/abs/2505.14814
- LLM-Synth4KWS (Interspeech 2025): https://arxiv.org/abs/2505.22995
- Backends TTS mencionados: Kokoro-82M, Piper-VITS, KittenTTS y Gemini TTS (API key del usuario)
