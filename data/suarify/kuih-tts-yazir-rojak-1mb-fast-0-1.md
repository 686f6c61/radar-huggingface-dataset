# Suarify/kuih-tts-yazir-rojak-1mb-fast-0.1

## Resumen

Kuih TTS Yazir Rojak 1MB Fast 0.1 es un modelo de sintesis de voz (text-to-speech) publicado por Suarify en Hugging Face, distribuido en formato ONNX y disenado para funcionar con un peso de red neuronal de apenas 987.449 bytes (menos de 1 MB). El modelo esta orientado a la sintesis de habla en registros mixtos del sudeste asiatico: singlish, manglish, malayo, mandarin y texto mezclado entre estos idiomas, con salida mono a 24 kHz.

Se trata de la variante "Fast 0.1" del modelo base Suarify/kuih-tts-yazir-rojak-1mb-v0.1, sobre el que introduce optimizaciones de inferencia: sustituye el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador, manteniendo los pesos del hablante. Su relevancia radica en que ofrece una huella de memoria minima (sub-1 MB) con soporte multilingue y de code-switching, lo que permite despliegues en dispositivos con recursos muy limitados, aunque los activos de runtime y pronunciacion requieren almacenamiento adicional.

El modelo se publica bajo licencia Apache-2.0 y se distribuye con scripts de ejecucion local (Python, spaCy) y muestras de audio de validacion. El repositorio no incluye datos de parametros totales de la red, ni arquitectura interna detallada, ni resultados de benchmarks perceptuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX; el modelo base emplea un banco armonico sustituido por una suma en forma cerrada en esta variante) |
| Parametros totales | no disponible (peso ONNX de 987.449 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ms, zh (texto mixto singlish y manglish) |
| Licencia | Apache-2.0 (con excepciones para activos de terceros: Wiktionary CC BY-SA 4.0, lexicos hokkien CC BY-SA 4.0, fuentes canto CC BY 4.0) |
| Formato de pesos | ONNX (fichero kuih-tts-yazir-rojak-1mb-fast-0.1.onnx) |

## Arquitectura y entrenamiento

La model card describe el modelo como un grafo ONNX derivado del modelo base Suarify/kuih-tts-yazir-rojak-1mb-v0.1. La innovacion principal de la variante Fast 0.1 es de caracter computacional: retiene los pesos del hablante, sustituye el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador. La salida es audio mono a 24 kHz. No se detalla en la informacion disponible el tipo de red neuronal subyacente (por ejemplo, si es un modelo acustico con vocoder integrado, un modelo neural de forma de onda o una arquitectura hibrida), ni el numero de capas, dimensiones o parametros totales mas alla del tamano del fichero ONNX.

El autor indica que el numero de version de la variante Fast es independiente del de entrenamiento, y que los pesos y el codigo de runtime se liberan bajo Apache-2.0, con excepciones para activos con licencias upstream declaradas (lexicos y fuentes). No se proporcionan datos sobre el corpus de entrenamiento (numero de horas, composicion, uso de RLHF o DPO) ni detalles sobre el pipeline de entrenamiento en la informacion disponible. La validacion declarada comprende 60 comprobaciones de sintesis que producen salida finita, no silenciosa y por debajo del nivel de saturacion; el autor advierte explicitamente que estas comprobaciones no establecen precision de pronunciacion, equivalencia perceptual ni velocidad especifica por dispositivo.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles, malayo y mandarin.
- Soporte de texto mixto y code-switching en variantes singlish y manglish.
- Control de prosodia parametrizable en tiempo de sintesis: pitch en semitonos (--pitch), rango de movimiento tonal (--range) y velocidad de lectura (--speed).
- Salida de audio mono a 24 kHz.
- Ejecucion local mediante un script Python (synth.py) con dependencias declaradas en requirements.txt y un modelo linguistico de spaCy (en_core_web_sm).
- No se declaran capacidades de vision, audio de entrada, tool calling, razonamiento de multiples pasos ni agentes.

## Casos de uso

- Anuncios y avisos en comercios multilingues de Malasia o Singapur: el modelo puede generar avisos hablados que alternan malayo, ingles y mandarin, y el bajo tamano del grafo ONNX permite ejecutarlo en hardware de punto de venta o altavoces inteligentes sin GPU dedicada, con ajuste de pitch y velocidad para adaptar el tono al contexto del local.
- Juguetes y dispositivos embebidos con memoria limitada: con un peso de red de menos de 1 MB, el modelo puede integrarse en firmware o aplicaciones moviles donde el presupuesto de almacenamiento es critico, previa verificacion del almacenamiento adicional que requieren runtime y activos de pronunciacion.
- Prototipado rapido de interfaces de voz con code-switching: el control de --pitch y --speed permite generar variantes de locucion para pruebas de usabilidad o para doblaje de demos en entornos singlish y manglish sin contratar grabaciones.
- Accesibilidad local para hablantes de malayo y mandarin: lectura de texto en pantalla en aplicaciones de dispositivos con recursos restringidos, ajustando velocidad y rango tonal para mejorar la inteligibilidad en personas con deficit auditivo o cognitivo.
- Generacion de avisos en transporte publico o sistemas de megafonia embebidos: la sintesis puede integrarse en un pipeline local que convierte cadenas de texto en audio a 24 kHz mono para anuncios de parada o incidencias, con la salvedad de que la precision de pronunciacion no esta validada de forma perceptual.
- Investigacion en sintesis de voz de baja huella: el modelo sirve como linea base reproducible (fichero ONNX de 987.449 bytes, validacion de 60 comprobaciones con hashes documentados) para comparar tecnicas de compresion o de simplificacion armonica en TTS multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente documenta una validacion tecnica de 60 comprobaciones de sintesis (salida finita, no silenciosa y por debajo de full scale) y la coincidencia de duraciones con la fuente compacta en los demos; no se reportan metricas perceptuales (MOS, CMOS), de inteligibilidad (WER/PER) ni comparativas frente a otros TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El peso ONNX ocupa 987.449 bytes, por lo que la huella de red es inferior a 1 MB; el consumo total depende del runtime y de los activos de pronunciacion, no cuantificados en la informacion disponible.
- GPU recomendadas: no disponible; el modelo esta distribuido en ONNX y no se declara soporte especifico para CUDA, ROCm u otros backends.
- Uso en GPU consumer: no disponible de forma explicita; por el tamano del grafo es previsible que se ejecute en CPU, pero la informacion disponible no confirma requisitos ni rendimiento en GPUs como RTX 4090 u otras.
- Opciones de despliegue: ejecucion local con Python mediante requirements.txt y synth.py, y modelo linguistico spaCy en_core_web_sm; el autor menciona que la demo de navegador gestiona el streaming por separado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que las comprobaciones de validacion no establecen velocidad especifica por dispositivo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni referencias a modelos comparables de la misma categoria (TTS multilingue de menos de 1 MB). Como referencia interna del propio autor existe el modelo base Suarify/kuih-tts-yazir-rojak-1mb-v0.1, del que esta variante Fast 0.1 deriva y del que solo se indica que comparte pesos del hablante y duraciones de los demos.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Suarify/kuih-tts-yazir-rojak-1mb-fast-0.1 | no disponible (peso ONNX 987.449 bytes) | no disponible | en, ms, zh (singlish, manglish) | Apache-2.0 | Variante optimizada del base |
| Suarify/kuih-tts-yazir-rojak-1mb-v0.1 | no disponible | no disponible | no disponible | no disponible en la informacion | Modelo base citado por el autor |

## Limitaciones y advertencias

- La validacion publicada (60 comprobaciones de salida finita y no silenciosa) no establece precision de pronunciacion, equivalencia perceptual respecto al modelo base ni velocidad por dispositivo.
- No se dispone de benchmarks perceptuales ni de inteligibilidad, por lo que la calidad de voz no esta cuantificada.
- El autor advierte que el runtime y los activos de pronunciacion requieren almacenamiento adicional, de modo que el tamano total desplegado supera el fichero ONNX de 987.449 bytes.
- Riesgo de sesgos y de alucinacion: no disponible en la informacion proporcionada; al tratarse de un modelo TTS, el riesgo principal es de pronunciacion incorrecta en texto fuera de dominio, no documentado.
- Cobertura linguistica limitada a en, ms y zh, con enfasis en registros mixtos singlish y manglish; no se declaran otros idiomas.
- Restricciones de licencia: los pesos y el codigo de runtime se liberan bajo Apache-2.0, pero existen excepciones para activos de terceros (Wiktionary CC BY-SA 4.0, lexicos hokkien CC BY-SA 4.0, fuentes canto CC BY 4.0); es necesario revisar LICENSE y NOTICE del repositorio GitHub suarify/kuih-tts antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la ficha y el tamano del repo aparece como 0.0 GB en la API de Hugging Face, por lo que conviene descargar el repositorio completo y verificar los ficheros antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-v0.1/tree/d6cafbcc7c89b63be2c52f13b7c69ce20daa4008
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Fichero ONNX: kuih-tts-yazir-rojak-1mb-fast-0.1.onnx (en el repositorio del modelo)
- Muestras de audio: samples/preview.wav y samples/comparison.wav (en el repositorio del modelo)
- Validacion: validation.json (en el repositorio del modelo)
