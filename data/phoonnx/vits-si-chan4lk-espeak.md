# Phoonnx/vits-si-chan4lk-espeak

## Resumen

vits-si-chan4lk-espeak es una voz de síntesis de texto a voz (TTS) en cingalés (si) desarrollada por Phoonnx (TigreGotico Lda) a partir del modelo Piper de chan4lk. Se trata de una conversión a formato ONNX del modelo original `chan4lk/piper-tts-sinhala`, pensada para su uso con la librería phoonnx y, por extensión, con el ecosistema de asistentes de voz OVOS.

El modelo emplea la arquitectura VITS en su variante Piper, un sistema TTS neuronal de extremo a extremo que sintetiza audio a partir de fonemas IPA generados por espeak-ng. Trabaja a una frecuencia de muestreo de 22050 Hz, es monoaltavoz y acepta como entrada fonemas espeak para el idioma cingalés, además de puntuación de cláusula.

Su relevancia práctica radica en que ofrece una voz TTS abierta y ligera (63,5 MB en fp32, 19,3 MB en int8) para un idioma con pocos recursos como el cingalés, con licencia MIT y compatible con despliegue en CPU. La conversión no altera los pesos originales; las copias int8 los cuantizan dinámicamente para reducir el tamaño y el consumo de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Piper) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS, no modelo de lenguaje) |
| Tipos de cuantizacion | fp32 (original) e int8 (cuantización dinámica con onnxruntime.quantization.quantize_dynamic, pesos QInt8) |
| Idiomas soportados | cingalés (si) |
| Licencia | MIT |
| Formato de pesos | ONNX (`<graph>.onnx` y `<graph>_int8.onnx`) |
| Frecuencia de muestreo | 22050 Hz |
| Numero de hablantes | 1 (monoaltavoz) |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Fonetizador | espeak-ng, idioma si |
| Puntuacion | coma, punto, exclamación, interrogación, dos puntos y punto y coma (, . ! ? : ;) |
| Tamano del grafo | 63,5 MB (fp32), 19,3 MB (int8) |
| Pico de RSS | 278,8 MB (fp32), 242,1 MB (int8) |

## Arquitectura y entrenamiento

La arquitectura es VITS en la variante Piper, un modelo generativo de extremo a extremo que combina un codificador de texto, un decodificador acústico y un vocoder en un único grafo. La entrada no es texto en bruto sino fonemas IPA producidos por espeak-ng para el idioma cingalés, lo que exige disponer de espeak-ng en el entorno de inferencia. La salida es audio mono a 22050 Hz.

El entrenamiento lo realizó chan4lk en el modelo original `chan4lk/piper-tts-sinhala`, del cual esta ficha es una conversión cuantizada. La model card indica que el corpus OpenSLR Sinhala es la fuente de datos de entrenamiento, aunque el número de horas, tokens o composición exacta del dataset no está registrado. No se documentan fases de RLHF ni DPO, algo esperable en un sistema TTS. La conversión a ONNX no modifica los pesos; las copias int8 se generan con cuantización dinámica de onnxruntime 1.32.0 y se validan con una comprobación de audio finito, no silencioso y con longitud entre 0,8 y 1,25 veces la de la versión fp32.

## Capacidades

- Síntesis de voz en cingalés a partir de texto, con fonemización mediante espeak-ng.
- Salida de audio WAV mono a 22050 Hz.
- Soporte de puntuación de cláusula (, . ! ? : ;) para controlar el fraseo; phoonnx 1.96.1a1 y posteriores la conservan en la síntesis.
- Dos variantes de precisión: fp32 para máxima calidad y int8 para menor tamaño y menor consumo de memoria.
- Integración con la librería phoonnx y con el plugin `ovos-tts-plugin-phoonnx` para asistentes OVOS.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Asistentes de voz en cingalés: integración como motor TTS en OVOS mediante `ovos-tts-plugin-phoonnx`, configurando la voz `piper_community/chan4lk/piper-tts-sinhala` en `mycroft.conf`, para respuestas habladas en entornos domésticos o de escritorio.
- Lectura de contenidos en cingalés: conversión de artículos, noticias o documentación a audio para accesibilidad o consumo pasivo, aprovechando la baja latencia del modelo en CPU.
- Sistemas de anuncios y avisos automatizados: generación de mensajes hablados en aplicaciones de transporte, comercio o servicios públicos dirigidos a hablantes de cingalés.
- Prototipado de interfaces de voz: uso de la variante int8 en equipos modestos para iterar rápidamente en el diseño de flujos conversacionales sin depender de servicios en la nube.
- Educación y aprendizaje de idiomas: reproducción de frases en cingalés con pronunciación fonética controlada por espeak, útil para materiales didácticos.
- Despliegue en dispositivos de borde: el grafo int8 de 19,3 MB y un pico de RSS de 242,1 MB permiten ejecutar la síntesis en hardware limitado, como Raspberry Pi o mini-PC, sin GPU.
- Generación de audio para pruebas de pipelines de voz: creación de corpus sintéticos de audio en cingalés para evaluar sistemas ASR o de diálogo.

## Benchmarks y rendimiento

La model card incluye una validación de calidad (QA) sin ASR, basada en comprobación de longitud y silencio, sobre 3 frases de FLORES-200 devtest, medida en un AMD Ryzen 5 7600 de 6 núcleos:

| Metrica | fp32 | int8 |
|---|---|---|
| Resultado QA | pasa | pasa |
| Caracteres por segundo | 13,5 a 14,4 | no disponible |
| Longitud int8 / fp32 | no aplica | 0,92 a 1,00 |
| Tamano del grafo | 63,5 MB | 19,3 MB |
| Pico de RSS | 278,8 MB | 242,1 MB |
| RTF (mediana de 3, 4 hilos) | 0,022 | 0,067 |

El RTF es el tiempo de síntesis dividido por la duración del audio; valores inferiores a 1 indican síntesis más rápida que tiempo real. No se han publicado resultados de benchmarks estándar (MOS, WER con ASR, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU con ONNX Runtime.
- Memoria RAM: pico de RSS de 278,8 MB en fp32 y 242,1 MB en int8.
- GPU: no es necesaria; no se documenta soporte GPU en la información disponible.
- Cabe en cualquier equipo de consumo: el grafo int8 de 19,3 MB y el fp32 de 63,5 MB son aptos para Raspberry Pi, mini-PC y portátiles básicos.
- Despliegue: phoonnx (con espeak-ng instalado o el port espyak mediante `phoonnx[espeak]`), plugin `ovos-tts-plugin-phoonnx` para OVOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: RTF de 0,022 en fp32 y 0,067 en int8 con 4 hilos en Ryzen 5 7600, es decir, síntesis entre 15 y 45 veces más rápida que tiempo real en ese hardware.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Phoonnx/vits-si-chan4lk-espeak | VITS (Piper) | cingalés | 63,5 MB fp32 / 19,3 MB int8 | MIT | ONNX | Conversión cuantizada del modelo Piper de chan4lk |
| chan4lk/piper-tts-sinhala | VITS (Piper) | cingalés | no disponible | MIT | Piper | Modelo original upstream, sin conversión ONNX documentada |
| Otras voces Piper comunitarias | VITS (Piper) | varios | variable | variable | ONNX/Piper | El ecosistema Piper ofrece voces para decenas de idiomas con el mismo esquema de despliegue |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo monoaltavoz y monoidioma: solo sintetiza cingalés y una única voz; no admite cambio de hablante ni otros idiomas.
- Dependencia de espeak-ng: la fonemización se realiza con espeak-ng; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Calidad no evaluada con ASR: la validación se limita a comprobar que el audio no es silencioso y que su duración es coherente; no hay métricas de inteligibilidad ni de naturalidad (MOS).
- Datos de entrenamiento no registrados: se desconoce el volumen y la composición exacta del corpus, lo que dificulta evaluar sesgos o cobertura dialectal.
- Riesgo de pronunciación incorrecta en palabras fuera del dominio de entrenamiento o con grafías poco frecuentes.
- Licencia MIT: permite uso comercial y modificación, pero se debe atribuir a chan4lk como autor original del modelo y a TigreGotico Lda por la conversión.
- La cuantización int8 introduce una ligera degradación de calidad y aumenta el RTF (0,067 frente a 0,022), aunque mantiene la longitud del audio dentro del rango aceptable.
- No apta para tareas de comprensión, razonamiento o generación de texto; es exclusivamente un motor TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-si-chan4lk-espeak
- Modelo upstream: https://huggingface.co/chan4lk/piper-tts-sinhala
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- TigreGotico: https://tigregotico.pt
