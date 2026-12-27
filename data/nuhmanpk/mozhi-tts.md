# nuhmanpk/mozhi-tts

## Resumen

Mozhi-TTS es un paquete de Python y una CLI de síntesis de voz (text-to-speech) en malayalam, desarrollado por el usuario de Hugging Face nuhmanpk. Se publica como el paquete `mozhi-tts`, que envuelve el modelo de pesos `nuhmanpk/mozhi-tts-v1` (versión v4 del modelo), afinado a partir del propio `mozhi-tts-v1`. Su objetivo es ofrecer TTS en malayalam de forma gratuita, sin clave de API ni coste por carácter, y ejecutable íntegramente en CPU de un portátil, de modo que el texto no abandona la máquina del usuario.

Técnicamente destaca por su eficiencia: declara una velocidad 7,2 veces superior al tiempo real en una CPU Apple M3 con 4 hilos y un primer audio tras 0,57 s, con una descarga de 196 a 365 MB según el backend y funcionamiento offline posterior. El repo ocupa 0,4 GB. Soporta nueve voces, escritura en alfabeto malayalam o en «Manglish» (malayalam transcrito con letras latinas), lectura de números, dinero, fechas y horas como palabras, y etiquetas en línea de emoción y pausa como `[happy]`, `[long pause]` o `[narration]`.

Es relevante porque cubre un idioma con pocos recursos (código `ml`) con un modelo pequeño, licencia MIT en el paquete y CC BY-SA 4.0 en el modelo, y despliegue sin GPU, lo que lo hace apto para aplicaciones locales, lectura de accesibilidad y prototipos sin infraestructura de inferencia dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la card indica descargas de 196 a 365 MB según el backend) |
| Idiomas soportados | malayalam (`ml`); admite entrada en Manglish transcrita a malayalam |
| Licencia | MIT para el paquete `mozhi-tts`; CC BY-SA 4.0 para el modelo `nuhmanpk/mozhi-tts-v1` |
| Formato de pesos | no disponible (tamano del repo: 0,4 GB) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo (tipo de red, número de parámetros ni composición del dataset de entrenamiento). La model card identifica el modelo como `mozhi-tts-v1`, versión v4, afinado a partir de `nuhmanpk/mozhi-tts-v1`, y el pipeline declarado es `text-to-speech` con la librería `mozhi-tts`.

Los datos de evaluación que sí se publican se centran en la calidad de la síntesis: en frases ordinarias no vistas, la versión v4 obtiene un 2,32 % de errores por carácter frente al 2,30 % de la v3.5, y un 2,22 % en el benchmark de 100 frases de Mozhi, frente a un 2,89 % en grabaciones humanas. El sistema incorpora procesado lingüístico previo a la síntesis: transliteración de Manglish a escritura malayalam (método `transliterate`), normalización de números, importes, fechas y horas a palabras malayalam, segmentación automática de párrafos largos en frases y control prosódico mediante etiquetas en línea de emoción y pausa.

## Capacidades

- Síntesis de voz en malayalam a partir de texto en alfabeto malayalam.
- Entrada en Manglish (malayalam escrito con letras latinas), con transliteración interna a escritura malayalam.
- Nueve voces diferenciadas (entre ellas Thara, Nila, Arjun, Kannan y Sooraj).
- Control de emoción y pausas mediante etiquetas en línea: `[happy]`, `[very happy]`, `[sad]`, `[fearful]`, `[angry]`, `[surprised]`, `[narration]`, `[news]`, `[conversational]`, `[pause]` y `[long pause]`.
- Estilos de locución mediante el parámetro `style` (por ejemplo, `narration`) y control de velocidad con `speed` y `pace` (por ejemplo, `fast`).
- Lectura de números, moneda (₹), fechas y horas convertidos a palabras malayalam.
- Segmentación automática de párrafos largos en frases y pausas de párrafo.
- Ejecución en CPU sin GPU, con funcionamiento offline tras la descarga inicial.
- Interfaz doble: paquete de Python (`mozhi_tts.load()`, `mozhi_tts.save()`) y comando de terminal `mozhi-tts`.
- Guía de redacción del texto de entrada (AGENTS.md) para maximizar la calidad de la salida.
- Demo web ejecutable en el navegador del usuario (Hugging Face Spaces).

## Casos de uso

- Accesibilidad y lectura de contenidos en malayalam: el modelo convierte artículos, noticias o documentos largos en audio en CPU local, sin coste por carácter, gracias a la segmentación automática de párrafos y a la velocidad declarada de 7,2× el tiempo real.
- Locución de noticias y boletines: con las etiquetas `[news]` y el cambio entre voces (por ejemplo, Thara y Arjun en la demo de dos locutores), se pueden generar boletines con alternancia de presentadores.
- Audiolibros y cuentos infantiles: las etiquetas `[narration]`, `[fearful]`, `[happy]` y las pausas permiten narrar relatos con matices emocionales y ritmo controlado mediante `speed` y `pace`.
- Anuncios y avisos públicos: la lectura de horas, fechas e importes como palabras malayalam (por ejemplo, «₹2,450», «9:30») resulta adecuada para avisos de trenes, facturas o comunicados de oficina.
- Atención al cliente y telefonía local: con la etiqueta `[conversational]` y la voz Sooraj o Thara se pueden generar respuestas de voz para sistemas IVR o mensajes de espera sin enviar texto a servicios externos.
- Integración en aplicaciones Python y pipelines de accesibilidad: la API de tres líneas (`load`, llamada al objeto `tts`, `save`) permite incrustar TTS en herramientas de escritorio, bots o generadores de contenido sin dependencias de GPU.
- Prototipado y evaluación de voces: la demo en navegador y la CLI facilitan comparar voces y estilos antes de integrar el modelo en producción.
- Generación de material educativo en Manglish: la transliteración interna permite que usuarios que escriben malayalam con letras latinas obtengan audio en malayalam correcto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Errores por carácter, frases ordinarias no vistas (v4) | 2,32 % |
| Errores por carácter, frases ordinarias no vistas (v3.5) | 2,30 % |
| Errores por carácter, benchmark Mozhi de 100 frases (v4) | 2,22 % |
| Errores por carácter, grabaciones humanas de referencia | 2,89 % |
| Velocidad en CPU Apple M3, 4 hilos | 7,2× el tiempo real |
| Tiempo hasta el primer audio | 0,57 s |
| Tamano de descarga | 196 a 365 MB según el backend |

La model card indica además que la v4 mejora frente a la v3.5 en trabalenguas, palabras largas y frases cortas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de síntesis de voz.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse sin GPU; la card reporta 7,2× el tiempo real en una CPU Apple M3 con 4 hilos y 0,57 s hasta el primer audio.
- VRAM estimada para GPU: no disponible, ya que el caso de uso declarado es CPU.
- GPU recomendadas: no disponibles; no se documenta soporte ni requisitos de GPU.
- Cabe en GPU de consumo: no aplica según la documentación disponible (el despliegue objetivo es CPU).
- Almacenamiento: descarga única de 196 a 365 MB según el backend; el repositorio ocupa 0,4 GB.
- Opciones de despliegue: paquete de Python `mozhi-tts` (instalación mediante script `install.sh`), CLI `mozhi-tts` y demo web en Hugging Face Spaces que se ejecuta en el dispositivo del usuario. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,57 s hasta el primer audio y 7,2× el tiempo real en Apple M3 con 4 hilos; no se publican cifras para otras CPU.

## Comparativa con modelos similares

No se han proporcionado datos de otros sistemas TTS en malayalam en la información disponible para establecer una comparativa con cifras verificables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mozhi-tts (v4) | no disponible | no disponible | 2,32 % CER en frases no vistas; 7,2× tiempo real en CPU M3 | Paquete MIT; modelo CC BY-SA 4.0 | Hugging Face y PyPI/script de instalación |
| Alternativas TTS en malayalam | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura lingüística limitada a malayalam (`ml`); no se declara soporte de otros idiomas.
- La licencia del paquete es MIT, pero la del modelo base `nuhmanpk/mozhi-tts-v1` es CC BY-SA 4.0, lo que implica obligaciones de atribución y compartición bajo la misma licencia para obras derivadas del modelo; conviene revisar el uso comercial del modelo, no solo del código.
- No se publica información sobre la arquitectura, el dataset de entrenamiento ni los sesgos del modelo, por lo que no es posible evaluar sesgos de voz, género o prosodia.
- El control de emociones depende de etiquetas en línea; la card recomienda una redacción concreta del texto (una frase por idea, sin puntuación decorativa, `[pause]` en lugar de puntos suspensivos). Un formato incorrecto puede degradar la calidad.
- Los datos de calidad son errores por carácter sobre benchmarks propios y frases no vistas; no hay evaluación con hablantes nativos independientes más allá de la referencia de grabaciones humanas (2,89 %).
- El rendimiento reportado (7,2× tiempo real) corresponde a una CPU Apple M3 con 4 hilos; en CPU más modestas la latencia puede ser mayor y no se publican cifras.
- El modelo tiene 0 descargas y 3 «likes» en el momento de la consulta, lo que indica un proyecto reciente y con poca validación externa; la fecha de creación del repositorio es el 14 de noviembre de 2026.
- No se documentan mecanismos de seguridad para contenido sensible ni limitaciones de longitud máxima de entrada más allá de la segmentación automática en frases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nuhmanpk/mozhi-tts
- Modelo base: https://huggingface.co/nuhmanpk/mozhi-tts-v1
- Demo web en el navegador: https://huggingface.co/spaces/nuhmanpk/mozhi-tts-web
- Guía de redacción del texto: https://huggingface.co/nuhmanpk/mozhi-tts/blob/main/AGENTS.md
- Script de instalación: https://huggingface.co/nuhmanpk/mozhi-tts/resolve/main/install.sh
- Licencia del paquete: https://huggingface.co/nuhmanpk/mozhi-tts/blob/main/LICENSE
- Licencia del modelo: https://huggingface.co/nuhmanpk/mozhi-tts-v1/blob/main/LICENSE
- Muestras de audio: https://huggingface.co/nuhmanpk/mozhi-tts/resolve/main/samples/story_1min.wav, https://huggingface.co/nuhmanpk/mozhi-tts/resolve/main/samples/news_1min.wav, https://huggingface.co/nuhmanpk/mozhi-tts/resolve/main/samples/thara_script_0.wav, https://huggingface.co/nuhmanpk/mozhi-tts/resolve/main/samples/thara_script_1.wav, https://huggingface.co/nuhmanpk/mozhi-tts/resolve/main/samples/thara_script_2.wav
