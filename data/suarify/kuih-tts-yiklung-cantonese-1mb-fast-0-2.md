# Suarify/kuih-tts-yiklung-cantonese-1mb-fast-0.2

## Resumen

Kuih TTS Yiklung Cantonese 1 MB Fast 0.2 es un modelo de síntesis de voz (text-to-speech) en cantonés desarrollado por Suarify, una voz masculina que genera audio mono a 24 kHz a partir de caracteres chinos, tanto tradicionales como simplificados. Su rasgo diferencial es el tamaño extremo: todo el peso del modelo cabe en un único fichero ONNX de 992 KB, con 1,09 millones de parámetros en total, lo que permite ejecutarlo en cualquier entorno con CPU, incluida una Raspberry Pi o un navegador, sin necesidad de GPU.

El modelo es una versión acelerada de `kuih-tts-yiklung-cantonese-1mb-v0.2`, con los mismos pesos y la misma voz, pero con unas rutinas de cálculo simplificadas que lo hacen aproximadamente el doble de rápido en un solo hilo de CPU (67x tiempo real frente a 29x). La relevancia de esta ficha radica en que demuestra que es posible obtener una voz cantonesa inteligible y con timbre reconocible en menos de un megabyte, un formato ideal para aplicaciones embebidas, accesibilidad sin conexión o TTS en el navegador donde el ancho de banda y la memoria son críticos.

El modelo es de código abierto (licencia CC-BY-4.0), con pesos empaquetados a 8 bits (parte de audio) y mayoritariamente a 4 bits (parte de texto), descomprimidos una sola vez al cargar el fichero. La card no reporta arquitectura de red concreta, número de capas ni datos de entrenamiento detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; red neuronal empaquetada en ONNX, formada por un bloque de audio y un bloque de texto desacoplados (Kokoro v1.1 como base) |
| Parametros totales | 1,09 M (0,57 M de audio + 0,52 M de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada por línea; no se indica longitud máxima) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (audio) y ~4 bits (texto), descomprimidos una vez al cargar |
| Idiomas soportados | Cantonés (yue); entrada en caracteres chinos tradicionales o simplificados |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (fichero único de 992 KB) |
| Frecuencia de muestreo de salida | 24 kHz, mono |
| Tamano del fichero | 992 KB |

## Arquitectura y entrenamiento

El modelo está compuesto por dos bloques desacoplados. El bloque de audio (0,57 M de pesos) parte de `kuih-tts-yiklun-rojak-1mb-v0.2` y se trasladó a esta voz con aproximadamente 600 líneas leídas por el modelo mayor de 9 MB (`kuih-tts-yiklung-cantonese-9mb-v0.1`). El bloque de texto (0,52 M de pesos) aprendió a reproducir el timing, el tono y las características del modelo de 9 MB a partir de 6.000 líneas.

La innovación principal de la versión "Fast" está en las rutinas numéricas: sustituye 96 ondas sinusoidales por una fórmula cerrada y usa una transformada de Fourier en dos pasos, lo que reduce el coste aritmético sin cambiar el resultado sonoro. La entrada al modelo es `input_ids` (vocabulario Kokoro v1.1 obtenido mediante la herramienta `frontend/`), y se controla con los parámetros `speed` (float32), `pitch` (semitones, por defecto 0) y `range` (movimiento de altura de tono, con 1 = normal). No se reporta el número de tokens de entrenamiento ni si hubo RLHF o DPO; el entrenamiento del bloque de audio se hizo con líneas leídas por un modelo maestro (OmniVoice) y el texto de entrenamiento proviene del corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0). La conversión a jyutping y la normalización de escritura se realizan con ToJyutping y OpenCC.

## Capacidades

- Síntesis de voz en cantonés a partir de texto en caracteres chinos (tradicionales y simplificados).
- Control de velocidad (paramétrico `speed`).
- Control de tono y expresividad (`pitch` y `range`).
- Salida de audio mono a 24 kHz.
- Inferencia en CPU sin GPU, con un único fichero ONNX.
- Ejecutable mediante `onnxruntime`, `soundfile`, `numpy`, `opencc-python-reimplemented` y `ToJyutping`.
- Voz masculina (identidad vocal única, no multi-hablante).
- No soporta tool calling ni agentes; no es un modelo de lenguaje conversacional.
- No soporta otros idiomas fuera del cantonés.

## Casos de uso

- Lectura de textos en voz alta para aplicaciones de accesibilidad: el fichero ONNX de 992 KB se puede cargar en un móvil o una Raspberry Pi para leer automáticamente notificaciones, correos o mensajes en cantonés sin conexión a red.
- Avisos en transporte o comercio local: con 67x tiempo real en un solo hilo de CPU, se pueden generar anuncios (por ejemplo, en una estación de metro o en una tienda) en tiempo real a partir de texto y encolarlos en un sistema embebido.
- Tarjetas o módulos de aprendizaje de cantonés: el control de `speed` permite ralentizar la locución para estudiantes, y el modelo puede integrarse en aplicaciones educativas web sin depender de servicios en la nube.
- Asistentes de accesibilidad para personas con discapacidad visual: el modelo lee textos de cualquier pantalla en dialecto cantonés y puede integrarse como módulo TTS local en lectores de pantalla.
- Generación de voz en navegador: aunque la velocidad en navegador no está medida, el tamaño de 992 KB permite cargar el modelo en el cliente sin descargar pesos pesados, útil para chatbots o formularios con respuesta hablada sin enviar texto a un servidor.
- Sistemas de sonido ambiental en comercios y espectáculos: al ser un modelo open source y CC-BY-4.0, se puede incrustar en hardware empotrado para anuncios de audio en cantonés y personalizar la velocidad o el tono según la situación.
- Proyectos de investigación en TTS de baja huella: sirve como línea base de referencia para comparar métodos de compresión y destilación en síntesis de voz, al ofrecer un punto de partida con métricas reportadas (UTMOS, error de carácter).

## Benchmarks y rendimiento

Los resultados reportados en la card, medidos sobre 125 líneas en cantonés no vistas durante el entrenamiento, son:

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,53 | 1,52 | 1,66 |
| Coincidencia de voz con el 9 MB (1 = igual) | 0,95 | 0,95 | 1 |
| Líneas entendidas por SenseVoice (error de carácter <= 35 %) | 108 de 125 | no ejecutado | 104 de 125 |
| Error de carácter medio, mismas líneas | 16 % | no ejecutado | 19 % |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 67x tiempo real | 29x | 20x |
| Tamano del fichero | 992 KB | 985 KB | 9,3 MB |

La velocidad en navegador no está medida. La comparativa es solo interna a la tabla; el autor advierte que UTMOS mide calidad del sonido, no acento ni tonos.

## Requisitos de hardware

- VRAM: 0 GB; el modelo es CPU-only por diseño (ONNX). El fichero completo ocupa 992 KB en disco y en memoria.
- GPU recomendadas: no se requieren GPU; cualquier CPU moderna sirve. Como referencia, el autor cita un Ryzen 7 7730U donde se alcanzan 67x tiempo real por hilo.
- Cabe en cualquier dispositivo con CPU y memoria suficiente para cargar un fichero de ~1 MB y sus dependencias.
- Despliegue: `onnxruntime` (CPU) con los scripts de `frontend/` y `synth.py` del repositorio. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI porque no es un LLM.
- Latencia y throughput: 67x tiempo real en 1 hilo de CPU (Ryzen 7 7730U) para la versión Fast; la velocidad en navegador no está medida. Las interacciones por segundo marco y el consumo energético no se reportan.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Velocidad (1 hilo CPU) | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|---|
| 1 MB Fast 0.2 (este) | 1,09 M | 992 KB | 67x tiempo real | CC-BY-4.0 | Cantonés | ONNX, código abierto |
| 1 MB v0.2 | 1,09 M | 985 KB | 29x tiempo real | CC-BY-4.0 | Cantonés | ONNX, código abierto |
| 9 MB v0.1 | no disponible | 9,3 MB | 20x tiempo real | CC-BY-4.0 | Cantonés | ONNX, código abierto |
| OmniVoice (maestro de audio) | no disponible | no disponible | no disponible | no disponible | Cantonés | usado como fuente de audio |

La comparativa directa se limita a los tres modelos de la misma familia; no se han identificado en la información disponible otros modelos TTS cantonés de tamaño comparable para comparar.

## Limitaciones y advertencias

- Solo habla cantonés; no produce otros idiomas.
- Las frases cortas y las palabras raras pueden salir poco inteligibles.
- Las puntuaciones reportadas provienen de evaluaciones automáticas (UTMOS, SenseVoice), no de pruebas de escucha humana.
- El autor señala que el valor UTMOS de esta voz es bajo también en el modelo de 9 MB (1,66), lo que sugiere una calidad de sonido limitada en toda la familia.
- El error de carácter medio de SenseVoice es del 16 %, que implica que una parte sustancial de las líneas puede no ser completamente inteligible para un oído humano.
- No se reportan sesgos específicos, pero al ser un modelo entrenado sobre un corpus acotado de escenarios cotidianos y con una única voz masculina, la cobertura de variedades dialectales y registros es reducida.
- Riesgo de alucinación de voz no aplica estrictamente, pero sí de pronunciación incorrecta de términos fuera del corpus.
- La licencia CC-BY-4.0 obliga a mantener el crédito de los autores al usar o compartir el modelo; el código de ejecución está bajo Apache-2.0. Es necesario revisar `LICENSE` y `NOTICE` del repositorio de GitHub.
- La velocidad en navegador y la latencia real en hardware de producción no están caracterizadas.
- El modelo no viene con evaluación de desempeño en entornos con ruido ni sobre textos largos; la longitud máxima de entrada no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-1mb-fast-0.2
- Modelo de referencia 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-1mb-v0.2
- Modelo base 1 MB (Yiklun): https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.2
- Modelo maestro 9 MB: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Corpus de entrenamiento (CC-BY-4.0): https://huggingface.co/datasets/leeduckgo/cantonese-life-scenarios-corpus
- OmniVoice (fuente de audio maestro): https://github.com/k2-fsa/OmniVoice
- SenseVoiceSmall (modelo de comprobación): https://github.com/FunAudioLLM/SenseVoiceSmall
