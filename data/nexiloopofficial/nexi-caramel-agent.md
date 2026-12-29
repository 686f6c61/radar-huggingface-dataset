# nexiloopofficial/NEXI-Caramel-Agent

## Resumen
NEXI-Caramel-Agent es un agente de voz conversacional en inglés, pensado para ejecutarse íntegramente en CPU (sin GPU), desarrollado por el usuario nexiloopofficial. El proyecto integra en un único pipeline reconocimiento de voz con Silero VAD, transcripción con faster-whisper, generación de respuestas con modelos Qwen3/Qwen2.5 Instruct y síntesis de voz con Piper (voz Caramel). No se trata de un modelo de lenguaje entrenado desde cero, sino de un empaquetado de componentes: la única "voz" propia son dos modelos Piper pequeños (caramel-female y caramel-male) entrenados para imitar a Caramel-2, además de pesos ONNX y GGUF para entorno Piper.

El interés de la publicación radica en su propuesta local y de bajo coste: el agente mantiene el micrófono abierto durante la generación y la reproducción, cancela el audio encolado cuando detecta habla del usuario y detiene la generación en el siguiente límite de token, ofreciendo turnos interrumpibles sin GPU. Los dos modelos Piper suman 1.720.574.976 parámetros en los metadatos del Hub (1,5 GB de repositorio) y el contexto de conversación es una ventana pequeña que descarta el intercambio más antiguo al llenarse. La model card documenta evaluación automática de WER y similitud de hablante, latencias y consumo de memoria en Linux; los idiomas soportados se limitan al inglés según la descripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de agente de voz: Silero VAD + faster-whisper (STT) + Qwen3/Qwen2.5 Instruct (LLM) + Piper (TTS ONNX). Modelos Piper de tipo VITS/TTS según librería `piper` |
| Parametros totales | 1.720.574.976 (metadatos del Hub; suma de pesas del repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card indica únicamente que la ventana es pequeña y se descartan los intercambios más antiguos) |
| Tipos de cuantizacion | No disponible de forma explícita; la model card menciona pesos GGUF e imatrix como tags del repositorio |
| Idiomas soportados | Inglés (según la model card; el campo de idiomas del Hub está vacío) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (las voces Piper `.onnx` con `.onnx.json`), GGUF |

## Arquitectura y entrenamiento
El repositorio empaqueta un agente conversacional completo en lugar de un modelo único. La cadena es: micrófono → Silero VAD → faster-whisper → Qwen3/Qwen2.5 Instruct → Piper. La respuesta empieza a transmitirse desde la primera cláusula delimitada por puntuación, y el autor indica que no se divide a mitad de cláusula para no degradar la pronunciación. El micrófono sigue activo durante la generación y la reproducción: el habla detectada cancela el audio encolado y detiene la generación en el siguiente límite de token. El autor aclara que se trata de turn-taking interrumpible, no del modelo speech-to-speech simultáneo de Cuddle-1, y que sin auriculares la VAD durante la reproducción no hace cancelación de eco acústico.

Las voces `caramel-female` y `caramel-male` son modelos Piper pequeños entrenados para imitar a Caramel-2, y el autor las describe explícitamente como imitaciones cercanas, no como el modelo original (que sigue disponible aparte en `nexiloopofficial/NEXI-Caramel-2`). La configuración de producción usa `noise_scale=0.0`; la voz femenina aumentada emplea `length_scale=1.2` y `noise_w=0.1`, y la masculina `length_scale=1.0` y `noise_w=0.0`. Antes de los entrenamientos finales de la voz masculina y de la femenina aumentada se excluyeron las filas que coincidían exactamente con cualquiera de las 20 frases fijas o las 15 frases de generalización, por lo que los WER reportados no son pruebas de memorización.

## Capacidades
- Reconocimiento de voz en inglés con finer-whisper (`tiny.en` en los benchmarks; `base.en` en la evaluación de calidad) y detección de actividad vocal con Silero VAD.
- Síntesis de voz en inglés con dos voces Piper (`caramel-female`, `caramel-male`) con imitación cercana de Caramel-2.
- Generación de respuestas conversacionales con Qwen3 1.7B o Qwen2.5 0.5B Instruct; la model card menciona específicamente Qwen3/Qwen2.5 Instruct y una variante "fast" con Qwen2.5 0.5B.
- Turnos interrumpibles: cancelación de audio encolado y parada de generación en el siguiente límite de token al detectar habla del usuario.
- Streaming por cláusulas delimitadas por puntuación para reducir el tiempo hasta el primer audio.
- Memoria de conversación en RAM con contexto reciente y descarte del intercambio más antiguo al llenarse la ventana.
- Normalización del habla opcional en la evaluación (habilitada en el benchmark de tres turnos con Qwen3 1.7B).
- Ejecución solo en CPU en Windows, Linux y macOS; tags de tooling para integración con endpoints compatibles.
- No se documentan capacidad de visión, audio nativo en el LLM, function calling ni modo razonamiento en la información disponible.

## Casos de uso
- Asistente de voz local en escritorio sin GPU: un usuario con un portátil o un mini-PC ejecuta el pipeline completo (VAD, whisper, Qwen2.5 0.5B o Qwen3 1.7B, Piper) y mantiene conversaciones interactivas con interrupción por voz, con picos de memoria de 925–935 MiB en un hilo o dos hilos según la tabla del autor.
- Atención en kiosko o terminal con privacidad de datos: al ejecutarse íntegramente en local no requiere enviar audio a la nube; adecuado para entornos donde el audio no puede salir del equipo, aunque con ventana de contexto pequeña que limita diálogos largos.
- Prototipado de agentes de voz interrumpibles: sirve como base de referencia para evaluar latencias de primer audio (0,73–1,05 s en Qwen2.5 0.5B en dos o un hilo, 2,6 s con Qwen3 1.7B en dos núcleos) y políticas de cancelación de audio antes de llevar un agente a producción.
- Integración en aplicaciones de accesibilidad: dictado y respuesta hablada en inglés con un coste computacional bajo (RTF de TTS entre 0,052 y 0,073 en dos hilos), aprovechando que el modelo corre en CPU y no compite por GPU con otras tareas.
- Evaluación de voces Piper personalizadas: el repositorio incluye el material de entrenamiento y evaluación en `training/`, y la model card publica WER, coseno de hablante y RTF comparados con voces Piper estándar, Kokoro-82M y Kitten TTS Nano, útil para desarrolladores que quieran valorar la calidad de síntesis en CPU.
- Generación de audio para prototipos de conversación en CI o entornos sin GPU: los pesos ONNX de Piper con dos hilos alcanzan RTF de 0,052–0,073 y 369–378 MiB de pico de RSS, lo que permite generar clips de voz de forma reproducible en servidores económicos.
- Base para agentes de voz multiusuario en pruebas: los benchmarks por núcleo fijado (1 y 2 CPUs lógicas) sirven de guía para dimensionar cuántas instancias caben en un servidor Xeon o equivalente.

## Benchmarks y rendimiento
La model card no incluye benchmarks de los modelos de lenguaje (Qwen3/Qwen2.5) sino de la calidad y velocidad de las voces Piper. Se reproduce la tabla de evaluación automática con faster-whisper `base.en` sobre 20 frases fijas y 15 frases de generalización:

| Voz | Errores de palabra (fijas) | Coseno de hablante | RTF TTS |
|---|---:|---:|---:|
| `caramel-female` | 0,00 % | 0,9614 | 0,052 |
| `caramel-male` | 0,00 % | 0,9741 | 0,073 |
| Piper LJ Speech stock | 1,21 % | 0,6460 (frente a la profesora femenina) | 0,073 |

En el conjunto más difícil de 15 frases, la estudiante femenina obtuvo 1,47 % de WER frente al 4,41 % de Piper stock. La comparativa de dos hilos en CPU Xeon Platinum 8259CL sobre 35 frases:

| Voz | WER fijas | WER difícil | WER combinado | RTF | RSS pico (MiB) | Coseno profesora (fem. / masc.) |
|---|---:|---:|---:|---:|---:|---:|
| Caramel female | 0,00 % | 1,47 % | 0,66 % | 0,054 | 378 | 0,9683 / 0,6936 |
| Caramel male | 0,00 % | 2,21 % | 1,00 % | 0,059 | 369 | 0,6567 / 0,9586 |
| Piper LJ Speech medium | 1,21 % | 3,68 % | 2,33 % | 0,050 | 357 | 0,6292 / 0,5559 |
| Kokoro-82M v1.0 (af_heart) | 0,61 % | 0,74 % | 0,66 % | 0,430 | 3348 | 0,6405 / 0,6013 |
| Kitten TTS Nano 0.1 | 3,64 % | 2,21 % | 2,99 % | 0,120 | 222 | 0,6343 / 0,5311 |

Latencias del agente completo con Qwen2.5 0.5B en dos hilos y voz masculina/femenina: 927,9–934,9 MiB de RSS pico y 0,728–0,779 s medianos hasta el primer audio; en un hilo, 925,0–929,9 MiB y 1,041–1,048 s. Con Qwen3 1.7B y normalización del habla en dos núcleos: 2.305,2–2.314,3 MiB y 2,605–2,598 s. Estas cifras son medidas de servidor Xeon, no de un portátil Core i7 de 2020–2022.

## Requisitos de hardware
- Inferencia solo en CPU; no requiere GPU ni VRAM concreta para el pipeline de agente, aunque el pico de RSS total depende del LLM elegido.
- Con Qwen2.5 0.5B: 927,9–934,9 MiB de RSS con un LLM "fast" en la tabla de tres turnos; con Qwen3 1.7B y normalización: ~2,3 GiB.
- Kits de TTS solos: 369–378 MiB de RSS para las voces Caramel; 357 MiB para Piper LJ Speech; 3348 MiB para Kokoro-82M; 222 MiB para Kitten TTS Nano.
- Cabe en cualquier CPU de escritorio con al menos 1–2 núcleos dedicados, siempre que el sistema operativo sea Windows, Linux o macOS; el autor indica que los benchmarks usaron afinidad de CPU con AVX-512 activado.
- Opciones de despliegue: Piper para las voces ONNX, faster-whisper para STT, Silero VAD, y Qwen vía APIs compatibles; la model card menciona endpoints compatibles y GGUF/imatrix, por lo que cabe llama.cpp u Ollama para el LLM.
- Latencia: primer audio mediano de 0,728–0,779 s con dos hilos y Qwen2.5 0.5B, 1,041–1,048 s con un hilo, y 2,598–2,605 s con Qwen3 1.7B en dos núcleos. Piper aislado: RTF 0,078 (femenina) y 0,082 (masculina) con un hilo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXI-Caramel-Agent (voces Piper) | 1.720.574.976 en el repo | No disponible (pequeña) | WER combinado 0,66 % (fem.) / 1,00 % (masc.); RTF 0,054 / 0,059; RSS 378 / 369 MiB | GPL-3.0 | Hugging Face, 1255 descargas, 1,5 GB |
| Piper LJ Speech medium | No disponible | No aplica (TTS) | WER combinado 2,33 %; RTF 0,050; RSS 357 MiB | No disponible en la información | Modelo estándar Piper |
| Kokoro-82M v1.0 (af_heart) | 82 M | No aplica (TTS) | WER combinado 0,66 %; RTF 0,430; RSS 3348 MiB | No disponible en la información | Referencia de la comparativa del autor |
| Kitten TTS Nano 0.1 | No disponible | No aplica (TTS) | WER combinado 2,99 %; RTF 0,120; RSS 222 MiB | No disponible en la información | Referencia de la comparativa del autor |
| NEXI-Caramel-2 | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face (repositorio separado del mismo autor) |

Advertencia del autor: estas pruebas comparan voces seleccionadas sobre un conjunto pequeño de frases en inglés y no miden naturalidad ni constituyen un ranking global; además, el coseno de hablante no es una puntuación MOS perceptiva.

## Limitaciones y advertencias
- Idioma: el agente está pensado para inglés; el campo de idiomas del Hub está vacío y no se documentan capacidades multilingües.
- Ventana de contexto pequeña: la model card indica que se descarta el intercambio más antiguo al llenarse, lo que limita diálogos largos o con mucha información arrastrada.
- Calidad de voz: las voces son imitaciones de Caramel-2, no el modelo original, y conservan una cadencia Piper más sintética que la profesora; la model card lo califica de similitud subjetiva alta.
- Riesgo de interrupciones falsas: la VAD durante la reproducción no es cancelación de eco acústica; el autor recomienda auriculares, y sin ellos la voz del agente puede disparar la cancelación de su propia salida.
- Licencia GPL-3.0: copyleft; cualquier redistribución o producto derivado debe cumplir las obligaciones de la GPL, lo que puede ser restrictivo para uso comercial cerrado (revisar con asesoría legal; la información disponible no detalla excepciones).
- Riesgo de alucinación: como cualquier pipeline con LLM, las respuestas generadas pueden ser incorrectas; no se documentan mitigaciones ni evaluaciones del LLM.
- Los resultados de calidad se obtuvieron con 20 y 15 frases y una métrica de embedding (Resemblyzer), no con pruebas perceptivas MOS ni benchmarks públicos estandarizados.
- Los benchmarks de latencia y memoria son de un servidor Xeon Platinum 8259CL y no garantizan las mismas cifras en portátiles domésticos.
- Dependencias externas: el pipeline requiere Silero VAD, faster-whisper, Qwen3/Qwen2.5 y Piper; la integración concreta, versiones y dependencias exactas no están detalladas en la información proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nexiloopofficial/NEXI-Caramel-Agent
- Caramel-2 original del mismo autor: https://huggingface.co/nexiloopofficial/NEXI-Caramel-2
- Archivos de demo: `DEMOS.md` en el repositorio del modelo
- Prompt de agente de programación: `CODING_AGENT_PROMPT.md` en el repositorio del modelo
- Informe de ingeniería final: `FINAL_REPORT.md` en el repositorio del modelo
- Artefactos de entrenamiento y evaluación: carpeta `training/` del repositorio del modelo
