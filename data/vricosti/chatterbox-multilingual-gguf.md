# vricosti/chatterbox-multilingual-gguf

## Resumen

Chatterbox Multilingual GGUF es una conversión al formato GGUF del modelo de síntesis de voz Resemble AI Chatterbox Multilingual v3, realizada por el desarrollador vricosti para su propio port en C++/ggml denominado chatterbox.cpp. El modelo original lo desarrolla Resemble AI y está pensado para generación de voz a partir de texto con clonación de voz zero-shot a partir de una muestra de referencia del hablante.

El paquete se distribuye en dos ficheros GGUF cuantizados a q4_0: uno para el modelo T3 (generador de tokens de habla, de estilo Llama, en torno a 0,5 mil millones de parámetros) y otro para el decodificador S3Gen (encoder, flow matching y vocoder HiFT), junto con el encoder de hablante y el tokenizador de voz necesario para la clonación. En conjunto, el repositorio ocupa 1,1 GB y el recuento real de parámetros en safetensors es de 264.068.050.

Su relevancia práctica está en que permite ejecutar un sistema TTS multilingüe con clonación de voz en CPU o GPU de consumo mediante un binario C++ con servidor HTTP integrado, sin depender de PyTorch. El port cubre 18 idiomas en su tokenizador, aunque no todos los que declara el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T3 (transformer estilo Llama, generador de tokens de habla) + S3Gen (encoder, flow matching, vocoder HiFT) |
| Parametros totales | 264.068.050 (safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_0 (unica publicada en este repo) |
| Idiomas soportados | en, es, fr, de, it, pt, nl, pl, tr, sv, da, fi, no, el, ms, sw, ar, ko (18 en el tokenizador C++); el original anade he, hi, ja, ru, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (dos ficheros: T3 y S3Gen) |

## Arquitectura y entrenamiento

El sistema se compone de dos etapas. El modelo T3 es un transformer de estilo Llama de aproximadamente 0,5 mil millones de parámetros que genera tokens de habla a partir del texto y de las condiciones del hablante; incluye su propio tokenizador, el encoder de voz y una voz integrada. El decodificador S3Gen transforma esos tokens en audio mediante un encoder, un módulo de flow matching y un vocoder HiFT, apoyándose en un encoder de hablante y un tokenizador de voz para la clonación.

Los pesos proceden de ResembleAI/chatterbox en la revisión 5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18 (ficheros t3_mtl23ls_v3.safetensors, s3gen.pt, ve.pt, conds.pt y grapheme_mtl_merged_expanded_v1.json), convertidos con los scripts de chatterbox.cpp. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación destacable es la portabilidad: la conversión a GGUF con cuantización q4_0 permite inferencia en C++/ggml sobre CPU, Vulkan, Metal y CUDA con un servidor HTTP residente.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) en 18 idiomas mediante el tokenizador del port C++.
- Clonación de voz zero-shot usando el encoder de hablante y el tokenizador de voz incluidos en el fichero S3Gen.
- Voz integrada por defecto, utilizable sin muestra de referencia.
- Salida de audio en formato WAV a través de la CLI tts-cli.
- Servicio HTTP residente mediante chatterbox-server, con soporte de aceleración por GPU (--gpu).
- Ejecución en CPU y en backends Vulkan, Metal y CUDA.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Generación de audiolibros y contenido narrado: el modelo convierte texto largo en voz de forma local, y la voz integrada o una muestra del narrador permiten mantener un timbre consistente entre capítulos.
- Doblaje y localización de vídeo: al cubrir 18 idiomas, se puede sintetizar la misma locución en es, fr, de, it, pt, etc., clonando la voz del actor original cuando se cuente con su consentimiento.
- Asistentes de voz embebidos: chatterbox-server expone un endpoint HTTP que se integra en aplicaciones locales o dispositivos sin GPU dedicada, ya que el binario corre en CPU.
- Accesibilidad y lectura de pantalla: síntesis de voz personalizada para usuarios que necesitan una voz concreta, ejecutándose en el propio equipo sin enviar texto a servicios externos.
- Prototipado de interfaces conversacionales: la CLI tts-cli permite generar muestras rápidas en WAV para evaluar prosodia y naturalidad antes de integrar el modelo en un producto.
- Generación de voces para videojuegos y narrativa interactiva: la clonación zero-shot permite crear voces de personajes a partir de muestras cortas, con la ventaja de que todo el pipeline es local y de licencia MIT.
- Investigación en TTS multilingüe: al ser un port C++/ggml, sirve para medir latencia y consumo en hardware variado (CPU, Vulkan, Metal, CUDA) sin la sobrecarga de un stack de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los dos ficheros q4_0 suman aproximadamente 1,13 GB (344.985.408 B para T3 y 788.379.872 B para S3Gen), por lo que la inferencia cabe holgadamente en cualquier GPU de consumo con 4 GB o más.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el port soporta CUDA, Vulkan y Metal, por lo que es compatible con A100, H100, RTX 4090 y GPUs integradas con Vulkan o Metal.
- Cabe en GPU de consumo: sí, dado el tamaño reducido de los pesos cuantizados.
- Opciones de despliegue: chatterbox.cpp (tts-cli y chatterbox-server), con backends CPU, Vulkan, Metal y CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que es un pipeline TTS específico.
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: el fichero S3Gen cuantizado requiere una build de chatterbox.cpp que lea la proyección de hablante según su tipo de almacenamiento (commit e1533f7 del fork o posterior); builds anteriores producen silencio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Chatterbox Multilingual GGUF (este repo) | 264 M (base) | no disponible | 18 en el port C++ | MIT | GGUF |
| ResembleAI/chatterbox (original) | 264 M | no disponible | 23 segun model card | MIT | safetensors / PyTorch |
| Alternativas TTS open source de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de benchmarks que permitan comparar calidad de audio o latencia con otras alternativas.

## Limitaciones y advertencias

- El port C++ no tokeniza aún he, hi, ja, ru y zh, aunque el modelo original los declare; esos idiomas no están disponibles en esta conversión.
- Solo se publica cuantización q4_0, lo que puede degradar la calidad de audio frente a los pesos originales en precisión completa.
- Las builds antiguas de chatterbox.cpp generan silencio con el S3Gen cuantizado; es obligatorio usar el commit e1533f7 o posterior.
- Riesgo de alucinación y artefactos en la prosodia: no se documentan métricas de calidad ni evaluaciones subjetivas (MOS) en la información disponible.
- Sesgos de hablante y de idioma: no se detallan en la model card; la clonación de voz puede reproducir sesgos del hablante de referencia.
- Restricción ética explícita: no se debe clonar una voz sin el consentimiento de la persona a la que pertenece.
- Licencia MIT para los pesos, heredada del modelo original (Copyright (c) 2025 Resemble AI); permite uso comercial, pero conviene verificar las condiciones del modelo base.
- El repositorio tiene 0 likes y 1655 descargas, con fecha de creación y actualización muy próximas (3 de diciembre de 2026), lo que sugiere poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vricosti/chatterbox-multilingual-gguf
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Port C++/ggml chatterbox.cpp: https://github.com/vricosti/chatterbox.cpp
