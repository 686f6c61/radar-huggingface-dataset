# Suarify/kuih-tts-yeeling-cantonese-1mb-fast-0.1

## Resumen

Yeeling Cantonese Kuih TTS 1MB Fast 0.1 es un modelo de sintesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, especializado exclusivamente en cantonés (codigo de idioma `yue`). El modelo ocupa 987.449 bytes en su grafo ONNX y genera audio mono a 24 kHz, con soporte para entrada en chino tradicional o simplificado.

Se trata de una adaptacion optimizada del modelo Yeeling Cantonese 1 MB v0.2 (decoder step 1.500), a su vez derivado de una fuente de 9 MB. La version "Fast" mantiene los pesos del hablante, sustituye el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador. El objetivo es ofrecer un sintetizador de voz extremadamente compacto para despliegue en entornos con recursos muy limitados.

Su relevancia radica en el reducido tamano del grafo (menos de 1 MB), la licencia Apache-2.0 que permite uso comercial, y la ausencia de requisitos de autenticacion o acceso privado en Hugging Face. No obstante, el autor advierte explicitamente de que no se ha validado la correccion tonal ni la naturalidad percibida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal en ONNX con decoder; detalles arquitectonicos no especificados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (grafo ONNX de 987.449 bytes; cuantizacion no especificada) |
| Idiomas soportados | cantonés (`yue`), con entrada en chino tradicional o simplificado |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

Especificaciones adicionales relevantes:

| Parametro | Valor |
|---|---|
| Frecuencia de muestreo | 24 kHz mono |
| Tamano del archivo ONNX | 987.449 bytes |
| Decoder steps de entrenamiento | 1.500 |
| Version base | Yeeling Cantonese 1 MB v0.2 |

## Arquitectura y entrenamiento

La model card describe un decoder entrenado durante 1.500 pasos, adaptado de una fuente de 9 MB. La version Fast conserva los pesos del hablante y aplica optimizaciones de inferencia: reemplazo del banco armonico explicito por una suma en forma cerrada, precalculo de la normalizacion de solapamiento y simplificacion de la interpolacion del limitador. No se detalla la arquitectura interna (transformer, convolucional u otra) ni el numero de parametros.

Datos de entrenamiento citados por el autor: audio del modelo teacher (k2-fsa), verificacion con SenseVoiceSmall (FunAudioLLM), textos del corpus `leeduckgo/cantonese-life-scenarios-corpus` bajo CC-BY-4.0, y herramientas de fonemas cantonenses (Jyutping) para conversion de fonetica y de escritura. La perdida de validacion se define como MSE normalizado de caracteristicas del decoder sobre ventanas reservadas. El autor indica que el proxy de tono compara v0.1 y v0.2 frente al original en diez demos, promediando diferencias medianas absolutas de tono en semitonos sobre tramas sonoras tras normalizacion temporal lineal, y senala que esto no establece la correccion de los tonos cantoneses ni la naturalidad percibida. No se reportan datos sobre RLHF o DPO.

## Capacidades

- Sintesis de voz en cantonés a 24 kHz mono a partir de texto en chino tradicional o simplificado.
- Control de tono en semitonos mediante el parametro `--pitch`.
- Control de rango de movimiento tonal mediante `--range`.
- Control de velocidad de lectura mediante `--speed` (una velocidad mayor acorta la lectura).
- Conversion de texto a fonemas Jyutping como parte del pipeline de sintesis.
- Ejecucion en local mediante un script `synth.py` incluido en el repositorio.
- Streaming gestionado de forma separada en la demo de navegador (segun el autor).
- No hay evidencia en la informacion disponible de soporte de tool calling, agentes, vision, audio de entrada o razonamiento multi-paso.

## Casos de uso

- Generacion de avisos de voz en cantonés para aplicaciones moviles o dispositivos embebidos: el grafo ONNX de menos de 1 MB permite integrar sintesis de voz en entornos con almacenamiento y memoria muy restringidos.
- Locuciones para interfaces de kiosco o ascensores en Hong Kong y comunidades de habla cantonesa: el modelo genera audio a 24 kHz con control de velocidad y tono para adaptarse a mensajes cortos.
- Prototipado rapido de lectores de pantalla en cantonés: la ejecucion local con un script Python y sin dependencias de acceso privado facilita pruebas de concepto.
- Sistemas de anuncios automatizados en comercios con clientela cantonesa: mensajes como "你今日食咗飯未呀？" (ejemplo de la model card) pueden generarse bajo demanda con control de prosodia basica.
- Investigacion en sintesis de voz de bajisimo recurso: el modelo sirve como punto de partida para experimentos de destilacion o comparacion de modelos TTS compactos bajo licencia Apache-2.0.
- Evaluacion comparativa de pipelines TTS en ONNX: el repositorio incluye `validation.json` con transcripciones y hashes, lo que facilita reproducir pruebas de determinismo en pipelines de CI.
- Generacion de material de aprendizaje de idioma cantones para audios de frases cortas: el control de velocidad permite ajustar el ritmo de lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Datos de validacion reportados por el autor (no son benchmarks estandar):

| Prueba | Resultado |
|---|---|
| Checks de sintesis | 60 de 60 produjeron salida finita y no silenciosa por debajo de full scale |
| Longitud de demos | Coincide con la fuente compacta |
| MSE de caracteristicas del decoder (validacion) | Valor no cuantificado en la informacion disponible |
| Proxy de tono (semitonos) | Comparacion v0.1/v0.2 frente al original en diez demos; valor no cuantificado en la informacion disponible |

El autor advierte que estas comprobaciones no establecen la precision de pronunciacion, la equivalencia perceptiva ni la velocidad especifica por dispositivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El grafo ONNX ocupa 987.449 bytes, pero la model card indica que el runtime y los activos de pronunciacion requieren almacenamiento adicional.
- GPU recomendadas: no disponibles. No se especifica ninguna GPU en la informacion proporcionada.
- Ejecucion en GPU de consumo: no confirmada en la informacion disponible; el formato ONNX y el tamano reducido sugieren viabilidad en hardware modesto, pero el autor no lo certifica.
- Opciones de despliegue: ejecucion local mediante `python -m pip install -r requirements.txt` y `python synth.py`; demo de navegador con streaming separado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS ONNX).
- Latencia y throughput estimados: no disponibles; el autor aclara que la velocidad puede variar por dispositivo y que el numero de version "Fast" es independiente de la version de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yeeling Cantonese Kuih TTS 1MB Fast 0.1 | 987.449 bytes (ONNX) | No aplica | Sin benchmarks publicados; 60/60 checks de sintesis validos | Apache-2.0 | Hugging Face, sin autenticacion |
| Yeeling Cantonese 9 MB v0.1 (fuente) | 9 MB | No aplica | Sin datos en la informacion disponible | Apache-2.0 segun el repositorio suarify/kuih-tts | Hugging Face (Suarify) |
| Yeeling Cantonese 1 MB v0.2 (base) | 1 MB | No aplica | Sin benchmarks publicados; proxy de tono comparado en diez demos | Apache-2.0 | Hugging Face (Suarify) |

No se dispone de informacion sobre otros modelos TTS en cantonés comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente cantones, sin soporte multilingue declarado.
- No se ha establecido la correccion de los tonos cantoneses: el propio autor indica que el proxy de tono no puede establecer la correccion tonal ni la naturalidad percibida.
- Las 60 comprobaciones de sintesis no establecen precision de pronunciacion ni equivalencia perceptiva.
- El autor ofrece el modelo y sus salidas "AS IS", sin garantia de ningun tipo ni responsabilidad por su uso.
- La licencia Apache-2.0 cubre pesos y codigo de runtime, pero la model card advierte de licencias upstream declaradas: CC BY-SA 4.0 (Wiktionary o lexicones hokkien) y CC BY 4.0 (fuentes cantonesas, como el corpus de entrenamiento). Es necesario revisar `LICENSE` y `NOTICE` en el repositorio de GitHub antes de uso comercial.
- El repositorio figura con tamano 0.0 GB y 0 descargas en Hugging Face; el modelo es muy reciente (creado el 2026-12-24).
- No se dispone de datos sobre sesgos, contexto de entrada maximo, latencia por dispositivo ni requisitos minimos de hardware.
- La demo de navegador gestiona el streaming de forma separada; el comportamiento en streaming en local no se detalla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-1mb-fast-0.1
- Modelo fuente de 9 MB: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1
- Repositorio GitHub de runtime y licencias: https://github.com/suarify/kuih-tts
- Corpus de entrenamiento: `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0)
- Modelo teacher (referencia en model card): k2-fsa
- Modelo de verificacion: SenseVoiceSmall (FunAudioLLM)
