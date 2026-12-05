# Phoonnx/pockettts-de-kyutai-unicode

## Resumen

pockettts-de-kyutai-unicode es un modelo de síntesis de voz (text-to-speech) para alemán, desarrollado originalmente por Kyutai como parte de su familia Pocket TTS y empaquetado en formato ONNX por Phoonnx para su uso con la librería phoonnx. El modelo convierte texto en alemán (codificado como puntos de código Unicode) en audio mediante una arquitectura Pocket TTS que incluye un modelo de flujo, un acondicionador de texto y un códec neuronal Mimi para la decodificación de audio.

El paquete incluye cinco ficheros ONNX (flow_lm_main, text_conditioner, flow_lm_flow, mimi_decoder y mimi_encoder) en dos precisiones: fp32 (439,5 MB) e int8 (165,1 MB). Está pensado para inferencia en CPU, con un factor de tiempo real de 0,337 en fp32 y 0,198 en int8 medido en un AMD Ryzen 5 7600 con 4 hilos, lo que lo hace adecuado para despliegues ligeros y sistemas embebidos.

Su relevancia actual radica en que ofrece TTS alemán de calidad razonable con un consumo de memoria muy bajo (630-899 MiB de pico) y sin necesidad de GPU, algo poco habitual en modelos de voz neuronales. Está integrado en el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx y cuenta con 26 voces predefinidas en alemán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (flow matching + códec Mimi) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 e int8 |
| Idiomas soportados | alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | puntos de código Unicode |
| Tamano del repositorio | 0,8 GB |
| Ficheros del modelo | flow_lm_main.onnx, text_conditioner.onnx, flow_lm_flow.onnx, mimi_decoder.onnx, mimi_encoder.onnx |
| Memoria pico (fp32) | 899 MiB |
| Memoria pico (int8) | 630 MiB |
| Factor de tiempo real (fp32) | 0,337 |
| Factor de tiempo real (int8) | 0,198 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai, que combina un modelo de flujo (flow_lm_main y flow_lm_flow) para la generación de representaciones acústicas latentes con un acondicionador de texto (text_conditioner) que procesa la entrada. La decodificación a forma de onda se realiza mediante el códec neuronal Mimi (mimi_decoder), y se incluye también un codificador Mimi (mimi_encoder) en el paquete. La conversión a ONNX procede del repositorio KevinAHM/pocket-tts-onnx, y el modelo original de kyutai/pocket-tts/languages/german.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente documenta el proceso de empaquetado, la conversión a ONNX y las métricas de rendimiento en CPU. La innovación técnica destacable es la eficiencia: el modelo completo en int8 ocupa 165,1 MB y funciona en tiempo real en CPU con 4 hilos. La entrada de texto se realiza mediante puntos de código Unicode a través del fonemizador UnicodeCodepointPhonemizer de la librería scriptconv.

## Capacidades

- Síntesis de voz (text-to-speech) en alemán a partir de texto codificado como puntos de código Unicode.
- Generación de audio en formato WAV mediante la API synthesize_wav de phoonnx.
- 26 voces predefinidas en alemán (alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, eponine, estelle, eve, fantine, george, giovanni, jane, javert, jean, juergen, lola, marius, mary, michael, paul, peter_yearsley, rafael, stuart_bell, vera).
- Inferencia en CPU sin necesidad de GPU.
- Integración con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Normalización de texto y conversión de script mediante la librería scriptconv.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente (es un modelo exclusivamente de voz).
- No dispone de modo thinking, visión ni audio de entrada (aunque incluye un codificador Mimi, el pipeline es text-to-speech).

## Casos de uso

- Asistentes de voz en alemán para domótica y OVOS: el modelo se integra mediante ovos-tts-plugin-phoonnx y permite seleccionar la voz en mycroft.conf, sintetizando respuestas en tiempo real en CPU con un factor de 0,198 en int8, adecuado para dispositivos de bajo consumo como Raspberry Pi.
- Lectura de notificaciones y alertas en sistemas embebidos: con 165,1 MB en int8 y 630 MiB de memoria pico, cabe en dispositivos con recursos limitados para anunciar eventos, correos o recordatorios en alemán.
- Audiolibros y contenido largo en alemán: el bajo factor de tiempo real permite generar horas de audio en CPU en menos tiempo que la duración del propio audio, sin depender de GPU.
- Accesibilidad para personas con discapacidad visual: lectura de pantalla en alemán con 26 voces disponibles para adaptar el timbre al usuario.
- Pruebas automatizadas de sistemas de diálogo: generación de utterances sintéticas en alemán para construir datasets de evaluación de ASR o de modelos de intención, con WER de referencia de 0,195 en int8 frente a 0,220 en fp32.
- Prototipado rápido de interfaces de voz: instalación con pip install --pre phoonnx y uso de la API TTSModelManager para integrar TTS alemán en aplicaciones Python sin infraestructura de GPU.
- Sistemas de megafonía o anuncios públicos en alemán: síntesis en tiempo real en CPU para anuncios en estaciones, aeropuertos o comercios.

## Benchmarks y rendimiento

| Metrica | fp32 | int8 |
|---|---|---|
| Tamano de ficheros | 439,5 MB | 165,1 MB |
| Memoria pico | 899 MiB | 630 MiB |
| Factor de tiempo real (menor es mejor) | 0,337 | 0,198 |
| Word error rate (5 frases de comprobación) | 0,220 (dos ejecuciones) | 0,195 |

Mediciones realizadas en un AMD Ryzen 5 7600 con 4 hilos. El factor de tiempo real es la mediana de 3 ejecuciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un modelo de voz y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo se ejecuta en CPU. Memoria RAM pico de 899 MiB en fp32 y 630 MiB en int8.
- GPU recomendadas: no disponibles ni necesarias; el modelo está optimizado para CPU.
- Cabe en cualquier CPU consumer moderna; medido en AMD Ryzen 5 7600 con 4 hilos.
- Opciones de despliegue: phoonnx (pip install --pre phoonnx), plugin ovos-tts-plugin-phoonnx para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: factor de tiempo real de 0,337 (fp32) y 0,198 (int8), es decir, el modelo sintetiza audio entre 3 y 5 veces más rápido que tiempo real en la CPU de referencia.

## Comparativa con modelos similares

| Modelo | Idioma | Tamano | Memoria pico | RTF | Licencia | Formato |
|---|---|---|---|---|---|---|
| pockettts-de-kyutai-unicode (int8) | de | 165,1 MB | 630 MiB | 0,198 | CC-BY-4.0 | ONNX |
| pockettts-de-kyutai-unicode (fp32) | de | 439,5 MB | 899 MiB | 0,337 | CC-BY-4.0 | ONNX |
| Otras voces Pocket TTS de la colección Phoonnx | varios | no disponible | no disponible | no disponible | CC-BY-4.0 | ONNX |

No se dispone de datos de otros modelos TTS comparables (Piper, Coqui TTS, Kokoro, etc.) en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa con alternativas externas.

## Limitaciones y advertencias

- Modelo exclusivamente en alemán; no soporta otros idiomas.
- No es un modelo de lenguaje: no genera texto, razona ni ejecuta código; cualquier uso fuera de TTS no es aplicable.
- Riesgo de alucinación acústica: como todo modelo generativo de voz, puede producir pronunciaciones incorrectas, artefactos o prosodia inadecuada en textos con nombres propios, siglas o palabras poco frecuentes.
- El WER de referencia (0,195-0,220) se midió sobre solo 5 frases de comprobación, una muestra muy reducida que no garantiza el rendimiento en dominios diversos.
- Los sesgos de pronunciación y timbre dependen de los datos de entrenamiento originales de Kyutai, no documentados en la información disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución al autor original (Kyutai) y a los empaquetadores (Phoonnx, KevinAHM). Es necesario conservar la atribución.
- El modelo está empaquetado para phoonnx; su uso fuera de esta librería requiere adaptar los ficheros ONNX manualmente.
- No se documentan limitaciones de longitud de contexto ni de longitud máxima de texto de entrada.
- La fecha de creación del repositorio (2026-11-14) es posterior a la fecha actual de referencia habitual; verificar la vigencia del recurso antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/pockettts-de-kyutai-unicode
- Modelo original de Kyutai: https://huggingface.co/kyutai/pocket-tts/tree/main/languages/german
- Conversión ONNX: https://huggingface.co/KevinAHM/pocket-tts-onnx/tree/main/onnx/german
- Colección Pocket TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
