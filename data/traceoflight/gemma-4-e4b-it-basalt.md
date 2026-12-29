# TraceofLight/Gemma-4-E4B-it-Basalt

## Resumen

Gemma-4-E4B-it-Basalt es un empaquetado FP8 del modelo multimodal google/gemma-4-E4B-it, publicado por el usuario TraceofLight bajo licencia Apache-2.0. Se trata de un derivado de inferencia, no de un modelo entrenado desde cero: su objetivo es condensar en un único fichero Basalt de 11,86 GiB los pesos cuantizados a FP8 (E4M3) del modelo base junto con las torres de visión y audio en BF16 y el drafter MTP de Google (google/gemma-4-E4B-it-assistant) para decodificación especulativa.

El pack resuelve un problema operativo concreto: ejecutar un modelo any-to-any (texto, imagen, vídeo y audio) con un runtime ligero propio y con decodificación especulativa integrada, todo en un único artefacto. El repositorio ocupa 25,5 GB y declara 151 descargas en su primera semana de vida (creado el 22 de diciembre de 2026).

Es relevante porque el Basalt oficial no soporta Gemma 4 E4B; el autor mantiene un fork (rama feature/gemma4-e4b_multimodal) con etiquetas por versión (e4b-v0.12.0). Los datos publicados sobre calidad y velocidad son comparaciones propias frente al modelo BF16 original y frente a llama.cpp Q8_0, con muestras pequeñas de imagen, vídeo y audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basado en google/gemma-4-E4B-it (transformer multimodal con torres de visión y audio); empaquetado en formato Basalt |
| Parametros totales | No disponible (el nombre E4B sugiere la familia E4B de Gemma 4, pero no se publica el recuento exacto) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 (E4M3) en atención, MLP y cabeza de salida; proyecciones PLE en FP8 con tabla en BF16; embeddings de tokens en BF16; torres de visión y audio en BF16; drafter MTP en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Basalt (fichero único Gemma-4-E4B-it-F8.basalt, 11,86 GiB); el repo completo ocupa 25,5 GB |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-E4B-it, desarrollado por Google DeepMind, de arquitectura transformer multimodal con capacidad any-to-any: acepta texto, imagen, vídeo y audio. El pack Basalt no modifica el entrenamiento; redistribuye los pesos en un contenedor propio con cuantización FP8 E4M3 en las capas de atención, MLP y cabeza de salida, manteniendo en BF16 los embeddings de tokens y las torres de visión y audio. Las proyecciones PLE (per-layer embeddings) van en FP8 con la tabla en BF16.

La innovación técnica del pack es la integración en un solo fichero del drafter MTP google/gemma-4-E4B-it-assistant en FP8, que habilita decodificación especulativa (verificado con 2 y 4 tokens de borrador). El runtime necesario es un fork de Basalt mantenido por TraceofLight, con compilación mediante CMake (preset release) y etiquetas por versión de Basalt; la rama feature/gemma4-e4b_multimodal es la más actualizada. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto multimodal con entrada de imagen, vídeo y audio (pipeline any-to-any).
- Soporte de decodificación especulativa mediante el drafter MTP incluido (2 y 4 tokens de borrador medidos).
- Entrada de vídeo por fotogramas (medido con 32 fotogramas) y audio (WAV nativo; otros formatos requieren FFmpeg).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.
- Vision y audio activados en el runtime con la opción --vision dynamic.

## Casos de uso

- Transcripción y análisis de audio en servidores ligeros: el pack procesa clip de audio (27 posiciones medidas) con una latencia de primer token de 180 ms para 17 s de habla en una RTX 5070 Ti, lo que permite pipelines de voz casi en tiempo real si se aplica VAD previo para descartar silencios.
- Análisis de vídeo con muestreo de fotogramas: con 32 fotogramas de entrada y decodificación especulativa de 4 tokens, el modelo alcanza 323,9 tok/s en RTX 5080, adecuado para resúmenes de vídeo o etiquetado automático de clips cortos.
- Descripción de imágenes en producción: con 123 ms de primer token en RTX 5070 Ti (PCIe 4.0 x4), es viable para clasificación y captioning por lotes en un servicio interno con requisitos de baja latencia.
- Servicio de chat multimodal con contexto largo: el prompt de 6.000 tokens se procesa en 172 ms en RTX 5080, lo que permite conversaciones multi-turno con historial extenso e imágenes adjuntas.
- Despliegue en una única GPU consumer: al ocupar 11,86 GiB el fichero FP8, cabe en GPUs de 16 GB o más (RTX 5080/5070 Ti) y evita la necesidad de servidores con múltiples aceleradores.
- Evaluación comparativa de cuantización FP8 frente a BF16: el pack publica KLD medio de 0,0069 en texto (4.088 posiciones) frente al BF16 original, útil para proyectos que necesitan validar la degradación de calidad antes de migrar a FP8.
- Pruebas de motores de inferencia alternativos: permite comparar Basalt frente a llama.cpp Q8_0 en el mismo hardware y con el mismo drafter, con cifras de 154,7 frente a 136,7 tok/s sin borrador.

## Benchmarks y rendimiento

Calidad frente al modelo BF16 original (respuestas greedy):

| Entrada | KLD medio | Mismo token top |
|---|---|---|
| Texto (4.088 posiciones) | 0.0069 | 97.5% |
| Imagenes (5 imagenes, 120 posiciones) | 0.007–0.018 | 94.2% |
| Video (32 fotogramas, 16 posiciones) | 0.017 | 16/16 |
| Audio (2 clips, 27 posiciones) | 0.012 o menos | 26/27 |

Referencia: llama.cpp Q8_0 obtiene 0.0018 y 98.6% en el mismo texto.

Velocidad en texto, RTX 5080, una petición, greedy (comparado con llama.cpp Q8_0, commit 8387d23, mismo drafter; los formatos de peso difieren, por lo que no es una comparación a igual calidad):

| Metrica | Este pack | llama.cpp |
|---|---|---|
| Generacion sin borrador | 154.7 tok/s | 136.7 tok/s |
| Generacion, 2 tokens de borrador | 294.7 tok/s | 239.0 tok/s |
| Generacion, 4 tokens de borrador | 323.9 tok/s | 262.0 tok/s |
| Prompt, 2.000 tokens | 57 ms | 105 ms |
| Prompt, 6.000 tokens | 172 ms | 299 ms |

Latencia de primer token en RTX 5070 Ti (PCIe 4.0 x4):

| Entrada | Este pack | llama.cpp |
|---|---|---|
| Una imagen | 123 ms | 97 ms |
| 17 s de habla | 180 ms | 96 ms |

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 11,86 GiB en FP8; con overhead de runtime y KV cache, se recomienda al menos 16 GB de VRAM.
- GPUs recomendadas: RTX 5080 (medida en los benchmarks de texto) y RTX 5070 Ti (medida en latencia multimodal); no se han publicado cifras para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en tarjetas de 16 GB o más; no se especifica comportamiento en 12 GB.
- Opciones de despliegue: Basalt (fork de TraceofLight, bin/basalt serve con --vision dynamic); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Requisitos adicionales: FFmpeg obligatorio para vídeo y audio que no sea WAV; compilación con CMake (preset release) del fork.
- Latencia y throughput: 323,9 tok/s con 4 tokens de borrador en texto, 57 ms para 2.000 tokens de prompt, 123 ms de primer token con una imagen y 180 ms con 17 s de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD texto) | Rendimiento texto (RTX 5080) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-E4B-it-Basalt (este pack) | no disponible | no disponible | 0.0069 | 323.9 tok/s (4 draft), 57 ms prompt 2k | Apache-2.0 | Hugging Face + fork Basalt |
| google/gemma-4-E4B-it (BF16) | no disponible | no disponible | referencia | no disponible | Apache-2.0 | Hugging Face |
| llama.cpp Q8_0 de Gemma 4 E4B | no disponible | no disponible | 0.0018 | 262.0 tok/s (4 draft), 105 ms prompt 2k | Apache-2.0 (modelo) | llama.cpp commit 8387d23 |

El pack FP8 no añade parámetros falsos: el "0.0069" es la referencia de cuantización y el "0.0018" de llama.cpp es superior en calidad de texto, aunque el port de Basalt gana en velocidad y en soporte de audio/vídeo embebido en un único fichero.

## Limitaciones y advertencias

- El audio de más de 30 segundos se divide en trozos de 30 segundos, lo que puede perder coherencia en transcripciones largas.
- El audio en silencio puede describirse como habla; el modelo base tiene el mismo comportamiento, por lo que se debe ejecutar VAD previamente y enviar solo segmentos con voz.
- Las muestras de imagen (5 imágenes, 120 posiciones), vídeo (16 posiciones) y audio (27 posiciones) son pequeñas; las métricas KLD tienen poca cobertura.
- La comparación de velocidad con llama.cpp no es a igual calidad: los formatos de peso difieren y llama.cpp obtiene mejor KLD.
- Basalt oficial no soporta Gemma 4 E4B; hay que compilar el fork del autor, con el coste de mantenimiento que implica depender de un repositorio personal.
- El changelog registra un byte corrupto en una weight de la capa 28 del MLP, corregido en la versión v0.1.1; conviene verificar la versión descargada.
- No se dispone de información sobre sesgos, idiomas soportados, restricciones de uso comercial más allá de Apache-2.0 ni comportamiento del modelo en contextos largos.
- Requiere FFmpeg para vídeo y audio no WAV; la dependencia no está empaquetada dentro del fichero .basalt.

## Enlaces

- Hugging Face: https://huggingface.co/TraceofLight/Gemma-4-E4B-it-Basalt
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Drafter MTP: https://huggingface.co/google/gemma-4-E4B-it-assistant
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Basalt (jesdga95): https://github.com/jesdga95/basalt
- Fork de TraceofLight (rama): https://github.com/TraceofLight/basalt/tree/feature/gemma4-e4b_multimodal
- Fork de TraceofLight (tag e4b-v0.12.0): https://github.com/TraceofLight/basalt/tree/e4b-v0.12.0
- Guía de compilación: https://github.com/TraceofLight/basalt/blob/feature/gemma4-e4b_multimodal/docs/building.md
- README en coreano: ./README.ko.md (en el repositorio del modelo)
