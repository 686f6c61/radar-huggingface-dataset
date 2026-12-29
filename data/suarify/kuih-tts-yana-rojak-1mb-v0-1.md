# Suarify/kuih-tts-yana-rojak-1mb-v0.1

## Resumen

Kuih TTS 1MB · Yana v0.1 es un modelo compacto de texto a voz (TTS) desarrollado por Suarify, orientado a dar voz a frases en Singlish, Manglish, malayo, mandarín y mezclas de idiomas con un acento malasio. El modelo se distribuye como un único archivo ONNX de apenas 986.120 bytes (unos 0,94 MB) y sintetiza audio mono a 24 kHz, lo que lo convierte en una propuesta de despliegue extremadamente ligero.

La relevancia de esta versión radica en su tamaño: mantiene el codificador de texto y el predictor de tiempos de la familia de 2 MB, pero sustituye el decodificador por uno residual de 144 canales entrenado con características alineadas del modelo maestro. Es una versión experimental que prioriza la huella mínima frente a la inteligibilidad, y el propio autor advierte de que las validaciones realizadas (salida finita, no silenciosa y por debajo de escala completa en 60 entradas) no garantizan naturalidad ni inteligibilidad.

El modelo se publica bajo licencia Apache 2.0, es de acceso público sin token y está pensado para entornos con recursos muy limitados o para experimentación con TTS multilingüe en el sudeste asiático. No se dispone de datos sobre el tamaño de parámetros ni sobre el número de tokens de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; codificador de texto y predictor de tiempos de la familia de 2 MB con decodificador residual de 144 canales |
| Parametros totales | no disponible (el archivo ONNX ocupa 986.120 bytes) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se distribuye directamente en ONNX |
| Idiomas soportados | inglés (incluye Singlish y Manglish), malayo (ms), mandarín (zh); mezcla de idiomas |
| Licencia | Apache 2.0 (salvo componentes con licencia upstream declarada) |
| Formato de pesos | ONNX (`kuih-tts-1mb-yana-v0.1.onnx`) |

## Arquitectura y entrenamiento

El modelo es un sistema TTS compuesto por un codificador de texto, un predictor de tiempos y un decodificador residual de 144 canales. Los dos primeros componentes se heredan de la familia de modelos de 2 MB, mientras que el decodificador se entrena a partir de características alineadas del modelo maestro. La salida es audio mono a 24 kHz.

El pipeline incluye calibración de salida, una corrección de sonoridad sensible a la energía y limitación local de picos. Los datos de entrenamiento (número de horas, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz en inglés con acento malasio (Singlish y Manglish), malayo y mandarín, incluyendo frases mixtas entre estos idiomas.
- Generación de audio mono a 24 kHz.
- Control de velocidad, tono (en semitonos) y rango de movimiento de tono mediante parámetros (`--speed`, `--pitch`, `--range`).
- Ejecución local mediante ONNX Runtime y un frontend de pronunciación en Python.
- Soporte multilingüe en frases mixtas, por ejemplo combinando mandarín, inglés y malayo en una misma oración.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Prototipado de asistentes de voz para usuarios malasios o singapurenses: el modelo reproduce Singlish y Manglish, lo que permite validar experiencias conversacionales con acento local antes de invertir en un TTS de mayor tamaño.
- Dispositivos embebidos y aplicaciones de borde: con menos de 1 MB de pesos ONNX, cabe en microcontroladores, Raspberry Pi o navegadores, ideal para avisos de voz en puntos de venta o sistemas de megafonía.
- Agentes de atención al cliente con mezcla de idiomas: soporta frases que combinan mandarín y malayo con inglés (por ejemplo, avisos de llamada), útil para mercados multilingües del sudeste asiático.
- Generación de avisos y anuncios en comercios: la ligereza permite sintetizar en local frases como avisos de espera o anuncios de tienda sin depender de la nube.
- Juguetes, wearables y dispositivos interactivos: el tamaño permite almacenar el modelo en memoria de un dispositivo con recursos mínimos para respuestas de voz cortas.
- Experimentación académica con TTS de baja huella: útil como referencia para estudiar el impacto de reducir un decodificador de 2 MB a 1 MB con 144 canales residuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las 60 validaciones realizadas produjeron salida finita, no silenciosa y por debajo de escala completa, pero advierte de que ello no establece inteligibilidad ni naturalidad. Los únicos recursos de evaluación son muestras de audio (1 MB y comparativa A/B entre 2 MB y 1 MB) y un archivo `validation.json` con hashes SHA-256.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numérica; los pesos ONNX ocupan menos de 1 MB, por lo que la memoria residirá principalmente en el frontend de pronunciación y en las dependencias de Python.
- GPU: no se requiere GPU; puede ejecutarse en CPU. No se documentan GPU recomendadas.
- Cabe en cualquier GPU de consumo (e incluso en CPU o dispositivos embebidos) gracias a su huella submegabyte.
- Despliegue: ONNX Runtime como runtime principal; el repositorio incluye `synth.py` y `requirements.txt` para ejecución local. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

No hay comparativas directas publicadas con otros modelos TTS en la información disponible. La única referencia interna es la familia de 2 MB del mismo proyecto, cuya muestra A/B (`samples/Yana_AB.wav`) el autor ofrece para contrastar calidad. No se dispone de modelos comparables documentados en esta ficha.

## Limitaciones y advertencias

- Versión experimental: el propio autor la describe como "compact release" y advierte de que las validaciones no garantizan inteligibilidad ni naturalidad.
- Riesgo de artefactos en consonantes finales, tonos del mandarín y cambios de idioma dentro de una frase.
- El tamaño reducido (menos de 1 MB) implica una calidad de voz potencialmente inferior a la del modelo de 2 MB; se recomienda escuchar la comparativa A/B antes de usarla en producción.
- Licencia Apache 2.0 con excepción de componentes upstream (por ejemplo CC BY-SA 4.0 de Wiktionary o léxicos Hokkien, y CC BY 4.0 de fuentes cantonés), cuyos términos y créditos constan en el repositorio GitHub `suarify/kuih-tts` (`LICENSE` y `NOTICE`).
- Sin garantía ni responsabilidad: el modelo se entrega "AS IS" sin garantía de ningún tipo; Suarify no cubre garantía ni responsabilidad por ningún uso.
- Requiere descargar el repositorio completo con los pesos ONNX y ejecutar desde la raíz; además, el frontend necesita instalar el modelo de spaCy `en_core_web_sm`.
- No se dispone de información sobre el dataset de entrenamiento ni sobre sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestra 1 MB: `samples/Yana_1M.wav`
- Comparativa A/B (2 MB vs 1 MB): `samples/Yana_AB.wav`
- Validación y SHA-256: `validation.json`
- Pesos ONNX: `kuih-tts-1mb-yana-v0.1.onnx`
