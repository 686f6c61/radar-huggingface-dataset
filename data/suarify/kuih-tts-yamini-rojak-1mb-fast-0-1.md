# Suarify/kuih-tts-yamini-rojak-1mb-fast-0.1

## Resumen

Yamini · Rojak · Kuih TTS 1MB Fast 0.1 es un modelo de sintesis de voz (text-to-speech) en formato ONNX publicado por Suarify. Genera audio mono a 24 kHz a partir de texto en ingles, malayo/manglish y mandarin, incluyendo mezclas de idiomas (singlish, manglish). El objetivo del proyecto es ofrecer un motor TTS extremadamente compacto —el grafo ONNX ocupa 987 449 bytes, menos de 1 MB— que pueda ejecutarse en dispositivos con recursos muy limitados.

El modelo deriva de Suarify/kuih-tts-yamini-rojak-1mb-v0.1: la variante "Fast 0.1" conserva los pesos del hablante pero sustituye el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador. El numero de version "Fast" es independiente del versionado de entrenamiento.

Su relevancia actual radica en el despliegue en el borde: es un TTS de menos de 1 MB con licencia Apache-2.0 y ejecucion local via ONNX, orientado a entornos donde el tamano del modelo y la latencia importan mas que la naturalidad maxima. Incluye degradados de tono en semitonos, rango de movimiento tonal y velocidad ajustable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (grafo ONNX de sintesis de voz; detalles de arquitectura no publicados) |
| Parametros totales | No disponible (el fichero ONNX pesa 987 449 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (text-to-speech) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), malayo/manglish (ms), mandarin (zh); singlish y manglish |
| Licencia | Apache-2.0 (con excepciones por licencias upstream declaradas, p. ej. CC BY-SA 4.0 de Wiktionary/Hokkien y CC BY 4.0 de fuentes cantonenses) |
| Formato de pesos | ONNX (fichero kuih-tts-yamini-rojak-1mb-fast-0.1.onnx); audio de salida a 24 kHz mono |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo (tipo de red, capas, atencion, etc.). Lo que si se detalla es que el grafo ONNX "Fast 0.1" deriva del modelo base Suarify/kuih-tts-yamini-rojak-1mb-v0.1 y aplica tres optimizaciones: reemplaza el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador. Se conservan los pesos del hablante.

No se proporcionan datos sobre volumen de entrenamiento, composicion del dataset, uso de RLHF/DPO ni otras innovaciones de entrenamiento. El runtime y los recursos de pronunciacion (que incluyen un modelo de spaCy, `en_core_web_sm`) requieren almacenamiento adicional al del fichero ONNX.

## Capacidades

- Sintesis de voz monolingue en ingles, malayo y mandarin.
- Soporte de texto mixto y code-switching: singlish, manglish y mezclas de idiomas en una misma frase, con el ejemplo "Already close meh? Can wait lah.".
- Control de prosodia: pitch en semitonos (`--pitch`), rango de movimiento tonal (`--range`) y velocidad de lectura (`--speed`).
- Salida de audio a 24 kHz mono.
- Ejecucion local via ONNX, sin necesidad de token, login ni acceso privado de Hugging Face.
- No se documentan capacidades de clonacion de voz, tool calling, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Avisos y notificaciones en dispositivos embebidos: el grafo de menos de 1 MB cabe en memoria flash de microcontroladores o sistemas de gama baja, permitiendo anuncios de voz locales sin conexion.
- Aplicaciones de mensajeria en Singapur y Malasia: sintetiza frases con mezclas de ingles, malayo y mandarin (singlish/manglish) como "Already close meh? Can wait lah.", adecuado para leer chats en voz alta.
- Lectura de interfaz (TTS de accesibilidad) en aplicaciones moviles o de escritorio: al ser ONNX y Apache-2.0, puede integrarse en apps sin dependencias de nube.
- Prototipado rapido de voice bots multiidioma: permite probar flujos de voz en en/ms/zh con un modelo unico y ligero antes de pasar a un TTS de mayor calidad.
- Agentes de voz en el borde con presupuesto de almacenamiento minimo: el modelo se descarga en segundos y se ejecuta con el script `synth.py` del repositorio.
- Generacion de clips de voz para pruebas automatizadas: las demos de comparacion (preview.wav y comparison.wav) permiten validar longitudes y salida no silenciosa en pipelines de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que las 60 comprobaciones de sintesis produjeron salida finita, no silenciosa y por debajo de escala completa, y que las longitudes de las demos coincidieron con las del modelo compacto de origen. No se dan metricas de MOS, inteligibilidad o velocidad de sintesis.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con un ONNX de 987 449 bytes mas assets de runtime y pronunciacion, el consumo de memoria seria del orden de decenas a centenares de MB, no confirmado por el autor.
- GPU recomendadas: no se especifican; al ser un modelo de ~1 MB, cualquier CPU o GPU NVIDIA/AMD/Apple Silicon con ONNX Runtime seria suficiente en la practica, pero no hay datos oficiales.
- Cabe en GPUs de consumo e incluso en dispositivos sin GPU; no hay lista oficial de dispositivos verificados.
- Opciones de despliegue: ONNX Runtime mediante el script `synth.py` del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: no disponibles. La model card advierte explicitamente que sus comprobaciones no establecen velocidad especifica por dispositivo.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. Las alternativas tipicas de TTS (Coqui TTS, Piper, VITS) no aparecen referenciadas en la model card ni se dispone de sus datos en el contexto, por lo que la comparativa queda como no disponible.

## Limitaciones y advertencias

- La model card advierte que las validaciones realizadas no establecen exactitud de pronunciacion, equivalencia perceptiva ni velocidad especifica por dispositivo.
- El repositorio se muestra con tamano 0.0 GB; el runtime, los recursos de pronunciacion y el modelo de spaCy `en_core_web_sm` requieren almacenamiento adicional.
- Licencia Apache-2.0 para pesos y codigo, pero las normas completas y creditos estan en el repositorio suarify/kuih-tts (LICENSE y NOTICE) y existen excepciones upstream: CC BY-SA 4.0 (Wiktionary/Hokkien) y CC BY 4.0 (fuentes cantonenses). Es necesario revisar el NOTICE antes de uso comercial.
- Sin garantia: el modelo y sus salidas se ofrecen "AS IS", sin garantia de ningun tipo ni cobertura de responsabilidad por parte de Suarify.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- Modelo de publicacion muy reciente (24 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- El soporte multilingue se limita a en, ms y zh; no hay otros idiomas documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.1/tree/e4f5a05df6e1b40992c374f52210f4d57a4f7cda
- Repositorio de codigo: https://github.com/suarify/kuih-tts
- Fichero ONNX: kuih-tts-yamini-rojak-1mb-fast-0.1.onnx (en el repositorio del modelo)
- Muestras de audio: samples/preview.wav y samples/comparison.wav (en el repositorio del modelo)
- Validacion: validation.json (en el repositorio del modelo)
