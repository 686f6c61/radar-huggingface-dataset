# nuhmanpk/mozhi-tts

## Resumen

`mozhi-tts` es la librería de Python y línea de comandos para Mozhi-TTS v4, un sistema de síntesis de voz (text-to-speech) en malayalam desarrollado por el usuario de Hugging Face `nuhmanpk`. El paquete envuelve un modelo base (`nuhmanpk/mozhi-tts-v1`) afinado para generar audio a partir de texto en escritura malayalam o en Manglish (malayalam transcrito con letras latinas), con nueve voces disponibles y soporte de etiquetas inline de emoción y pausa (`[happy]`, `[sad]`, `[long pause]`, `[narration]`, etc.).

Su relevancia radica en que ofrece TTS de calidad utilizable en CPU sin GPU: según la model card, procesa 7,2 veces más rápido que el tiempo real en un portátil con Apple M3 y 4 hilos, con un primer audio en 0,57 s tras una descarga única de unos 365 MB, y funciona sin conexión. El modelo reporta un 2,22 % de errores de carácter en el benchmark interno de 100 frases de Mozhi (las grabaciones humanas de referencia tienen un 2,89 %), lo que lo sitúa en un nivel de precisión competitivo para una lengua de recursos limitados como el malayalam.

La ficha describe el paquete `nuhmanpk/mozhi-tts` (repo de 0,3 GB, librería `mozhi-tts`, pipeline `text-to-speech`, licencia MIT), que apunta como modelo base a `nuhmanpk/mozhi-tts-v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no describe la arquitectura interna del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo TTS; la entrada es texto a sintetizar, sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | malayalam (`ml`), con entrada también en Manglish (malayalam en alfabeto latino) |
| Licencia | MIT (paquete); el modelo base `mozhi-tts-v1` figura con CC BY-SA 4.0 en el badge de la model card |
| Formato de pesos | no disponible (el repo ocupa 0,3 GB; no se detalla el formato de los ficheros) |

## Arquitectura y entrenamiento

La información proporcionada no incluye detalles sobre la arquitectura interna del modelo (tipo de red, número de parámetros, mecanismo de atención o códec de audio). Se sabe que `mozhi-tts` es un paquete de inferencia sobre el modelo `nuhmanpk/mozhi-tts-v1` (versión v4), afinado a partir de ese mismo modelo base según los metadatos de Hugging Face (`base_model:finetune:nuhmanpk/mozhi-tts-v1`).

Tampoco se documentan el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí describe funcionalidades de post-procesado e inferencia implementadas en el paquete: transliteración de Manglish a escritura malayalam (`tts.transliterate`), expansión de números, moneda (₹), fechas y horas a palabras en malayalam, segmentación automática de párrafos largos en frases, control de velocidad (`speed`, `pace`) y soporte de etiquetas inline de estilo y emoción. También menciona una guía de redacción (`AGENTS.md`) orientada a mejorar la calidad de salida.

## Capacidades

- Síntesis de voz en malayalam a partir de texto en escritura malayalam o en Manglish (malayalam escrito con letras latinas), con transliteración previa consultable.
- Nueve voces distintas (entre ellas Thara, Nila, Arjun, Kannan y Sooraj, citadas en los ejemplos).
- Etiquetas inline de emoción y estilo: `[happy]`, `[very happy]`, `[sad]`, `[fearful]`, `[angry]`, `[surprised]`, `[narration]`, `[news]`, `[conversational]`, `[pause]`, `[long pause]`.
- Expansión automática de números, importes monetarios (₹), fechas y horas a palabras en malayalam.
- Segmentación automática de párrafos largos en frases y pausas de párrafo.
- Control de velocidad mediante parámetros `speed` (factor numérico) y `pace` (por ejemplo `fast`).
- Funcionamiento en CPU sin GPU, con inferencia offline tras la descarga inicial.
- Interfaz de línea de comandos (`mozhi-tts`) y API de Python (`mozhi_tts.load()`, `tts(...)`, `mozhi_tts.save(...)`).
- Demo web en Hugging Face Spaces que ejecuta el modelo en el dispositivo del usuario.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (es un modelo TTS).

## Casos de uso

- **Lectura de noticias y boletines en malayalam**: el modelo admite la etiqueta `[news]` y la alternancia de voces (por ejemplo Thara y Arjun en el ejemplo de la model card), lo que permite generar boletines con varios locutores a partir de un guion de líneas.
- **Audiolibros y cuentos infantiles**: con `[narration]`, `[fearful]`, `[happy]` y `[long pause]` se pueden narrar historias con cambios de tono; el ejemplo de la model card genera un cuento de cama de 12 frases en 68 s de audio en CPU.
- **Atención al cliente y mensajes de voz automatizados**: la expansión de números, fechas y horas a palabras en malayalam permite leer confirmaciones de pedidos, importes en rupias y horarios de atención sin preprocesado manual.
- **Anuncios públicos y avisos en transporte**: el control de velocidad (`speed=0.9`, `pace="fast"`) y la voz Kannan en el ejemplo de anuncio de tren permiten generar avisos de megafonía con dicción ajustable.
- **Accesibilidad para personas con discapacidad visual**: al funcionar en CPU y sin conexión, se puede integrar en lectores de pantalla o aplicaciones de escritorio que lean contenido en malayalam en equipos sin GPU.
- **Aplicaciones móviles o de escritorio offline**: el paquete pesa unos 365 MB tras la descarga y no requiere API key ni conexión, lo que facilita su inclusión en apps que deben funcionar sin red y sin coste por carácter.
- **Generación de contenido para redes y vídeo**: las etiquetas de emoción y las pausas permiten producir locuciones con matices (por ejemplo el ejemplo de llamada telefónica con `[conversational]` y `[angry]`) sin grabación humana.
- **Integración en pipelines de Python**: la API `load()` una sola vez y reutilización del objeto `tts` encaja en scripts de generación por lotes de audio a partir de ficheros de texto.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card se refieren a precisión de síntesis y velocidad de inferencia, no a benchmarks académicos estándar:

| Metrica | Mozhi-TTS v4 | Referencia |
|---|---|---|
| Errores de carácter en frases no vistas | 2,32 % | v3.5: 2,30 % |
| Errores de carácter en benchmark interno de 100 frases | 2,22 % | Grabaciones humanas: 2,89 % |
| Velocidad en CPU (Apple M3, 4 hilos) | 7,2× tiempo real | — |
| Tiempo hasta el primer audio | 0,57 s | — |
| Tamano de descarga | ~365 MB (una vez) | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo de síntesis de voz y no de un modelo de lenguaje.

## Requisitos de hardware

- **VRAM**: no aplica; el modelo está diseñado para ejecutarse en CPU sin GPU.
- **CPU**: la model card cita un Apple M3 con 4 hilos como referencia, con 7,2× tiempo real y 0,57 s hasta el primer audio.
- **GPU**: no se requieren ni se documentan GPU recomendadas (A100, H100, RTX 4090, etc. no aparecen en la información).
- **Consumer GPU**: no aplica; el caso de uso principal es CPU.
- **Almacenamiento**: descarga única de unos 365 MB (el repo de Hugging Face ocupa 0,3 GB); funciona offline después.
- **Despliegue**: paquete de Python `mozhi-tts` (instalación mediante `install.sh` o `pip`), línea de comandos `mozhi-tts`, y demo en Hugging Face Spaces que ejecuta el modelo en el dispositivo del usuario. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- **Latencia y throughput**: 0,57 s hasta el primer audio y 7,2× tiempo real en Apple M3 con 4 hilos; no se publican cifras para otras CPU.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos TTS comparables en malayalam (parámetros, contexto, rendimiento, licencia o disponibilidad). La model card únicamente compara con la versión anterior del propio modelo (v3.5), con 2,30 % de errores de carácter frente al 2,32 % de v4 en frases no vistas, y con grabaciones humanas de referencia (2,89 % en el benchmark de 100 frases).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mozhi-TTS v4 (`mozhi-tts`) | no disponible | no disponible | 2,22 % CER en benchmark interno; 7,2× tiempo real en CPU | MIT (paquete) / CC BY-SA 4.0 (modelo base) | Hugging Face, pip, CLI, Space |
| Mozhi-TTS v3.5 | no disponible | no disponible | 2,30 % CER en frases no vistas | no disponible | no disponible |
| Otros TTS en malayalam | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Idioma único**: el modelo solo soporta malayalam (y Manglish como forma de entrada); no se documenta soporte para otros idiomas.
- **Sesgos**: no se documentan sesgos conocidos en la información disponible.
- **Alucinación**: al ser un modelo TTS, el riesgo no es de alucinación de contenido, pero sí de errores de pronunciación o de expansión incorrecta de números, fechas y horas; la model card reporta un 2,22–2,32 % de errores de carácter, lo que implica que una pequeña fracción de la salida puede ser incorrecta.
- **Formato de entrada**: la model card recomienda una frase por idea terminada en `.`, `?` o `!`, sin puntuación decorativa y usando `[pause]` en lugar de puntos suspensivos; un formato deficiente puede degradar la calidad.
- **Licencias**: el paquete `mozhi-tts` es MIT, pero el modelo base `mozhi-tts-v1` figura con CC BY-SA 4.0 en el badge de la model card; conviene verificar las condiciones de atribución y compartir-igual para uso comercial del modelo.
- **Dependencia del modelo base**: el paquete es una capa de inferencia sobre `nuhmanpk/mozhi-tts-v1`; los cambios o retiradas del modelo base afectan al paquete.
- **Métricas limitadas**: las cifras de precisión provienen de un benchmark interno de 100 frases y de frases no vistas del propio autor, no de evaluaciones independientes.
- **Producción**: no se documentan pruebas de estrés, latencia en CPU de gama baja ni comportamiento con textos muy largos más allá de la segmentación automática en frases.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nuhmanpk/mozhi-tts
- Modelo base: https://huggingface.co/nuhmanpk/mozhi-tts-v1
- Demo web (Hugging Face Spaces): https://huggingface.co/spaces/nuhmanpk/mozhi-tts-web
- Guía de redacción de texto (`AGENTS.md`): https://huggingface.co/nuhmanpk/mozhi-tts/blob/main/AGENTS.md
- Script de instalación: https://huggingface.co/nuhmanpk/mozhi-tts/resolve/main/install.sh
- Licencia del paquete: https://huggingface.co/nuhmanpk/mozhi-tts/blob/main/LICENSE
- Licencia del modelo base: https://huggingface.co/nuhmanpk/mozhi-tts-v1/blob/main/LICENSE
- Ejemplos de audio: https://huggingface.co/nuhmanpk/mozhi-tts/resolve/main/samples/story_1min.wav, https://huggingface.co/nuhmanpk/mozhi-tts/resolve/main/samples/news_1min.wav, https://huggingface.co/nuhmanpk/mozhi-tts/resolve/main/samples/thara_script_0.wav, https://huggingface.co/nuhmanpk/mozhi-tts/resolve/main/samples/thara_script_1.wav, https://huggingface.co/nuhmanpk/mozhi-tts/resolve/main/samples/thara_script_2.wav
