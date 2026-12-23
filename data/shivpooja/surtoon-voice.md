# shivpooja/surtoon-voice

## Resumen
Surtoon Voice Studio es una aplicación Gradio de código abierto (licencia MIT) desarrollada por el usuario shivpooja, orientada a la generación y transformación de voz en hindi e inglés. No se trata de un modelo único, sino de un pipeline que orquesta varios modelos: Kokoro para síntesis de voz, voces de Piper, el convertidor de tono OpenVoice V2, faster-whisper para reconocimiento de voz, Demucs para separación de pistas y los modelos de traducción opus-mt de Helsinki-NLP. La aplicación expone más de 140 voces (120 en hindi derivadas de mezclas de voces de Kokoro, 23 en inglés y 2 de Piper) con mastering a 48 kHz.

El proyecto resuelve un problema práctico: ofrecer un estudio de voz gratuito sin créditos ni límites, con funcionalidades que en servicios comerciales como ElevenLabs están detrás de planes de pago: etiquetas de emoción, clonación instantánea de voz, cambio de voz, doblaje hindi-inglés, subtítulos SRT, alineación de letras y separación de voces. Además, expone todas las herramientas mediante un servidor MCP, lo que permite que un asistente como Claude las invoque directamente.

Su relevancia actual radica en que demuestra cómo combinar modelos abiertos pequeños y especializados (TTS, ASR, separación de fuentes, traducción) en un producto funcional que se ejecuta en CPU básica y en un portátil, sin depender de infraestructura de GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline multi-modelo (no es un único modelo): Kokoro (TTS), Piper (TTS), OpenVoice V2 (conversión de tono), faster-whisper (ASR), Demucs (separación de fuentes), Helsinki-NLP opus-mt en-hi/hi-en (traducción) |
| Parámetros totales | No disponible (depende de cada componente del pipeline) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Hindi e inglés (120 voces hindi, 23 inglés, 2 Piper) |
| Licencia | MIT (componentes: Kokoro Apache-2.0, OpenVoice V2 MIT, faster-whisper MIT, Demucs MIT, opus-mt Apache-2.0, voces Piper con sus licencias) |
| Formato de pesos | No disponible (descarga automática en primera ejecución; ~3-4 GB de dependencias y modelos) |

## Arquitectura y entrenamiento
El proyecto no entrena un modelo propio de extremo a extremo, sino que ensambla componentes abiertos ya entrenados. La síntesis se apoya en Kokoro, del que se toman 4 voces nativas en hindi (2 femeninas y 2 masculinas) que se combinan con 41 voces adicionales para generar mezclas. Cada mezcla se validó con Whisper para comprobar la inteligibilidad del hindi y se conservaron 120 de las 168 candidatas, etiquetadas por tono y pitch (grave, normal, ligera, profunda, dulce).

Las etiquetas de emoción (`[sad]`, `[happy]`, `[angry]`, `[horror]`, `[whisper]`, `[laugh]`, `[pause 1.5]`, `[normal]`) no provienen de un modelo emocional entrenado, sino de ajustes de velocidad, pitch y ecualización aplicados sobre la salida del TTS. Los 32 efectos de sonido (whoosh, riser, impact, boom, trueno, lluvia, latido, puerta, drone de terror, glitch, etc.) se generan por código, no mediante un modelo generativo. La clonación de voz y el cambio de voz utilizan OpenVoice V2 como convertidor de tono. El doblaje combina ASR (faster-whisper), traducción automática (opus-mt) y resíntesis, con la posibilidad de editar las líneas antes de generar el audio final.

## Capacidades
- Síntesis de voz (texto a voz) en hindi e inglés con 145 voces seleccionables.
- Etiquetas de emoción embebidas en el texto y selección de estado de ánimo (triste, feliz, enfadado, romántico, miedo, entusiasmo, narrador, suave).
- 37 efectos de voz (fantasma, bruja, zombi, robot, alien, dibujo animado, ardilla, niño, anciano, radio, teléfono, cueva, etc.).
- Diseño de voz mediante descripción en lenguaje natural ("bruja aterradora", "dibujo animado divertido") que fija efecto, estado de ánimo y género automáticamente.
- Controles finos de pitch, volumen, velocidad, pausa y un diseñador de voz con sliders (tamaño, reverb, eco, distorsión, trémolo, coro, robot, susurro, teléfono).
- Exportación en MP3 320 kbps, WAV, FLAC y OGG.
- Música de fondo con atenuación automática (ducking) mientras habla la voz.
- Generación de subtítulos SRT con marcas de tiempo.
- Corrección de pronunciación mediante pares "incorrecto = correcto".
- Diálogos de hasta 4 hablantes con voces distintas.
- Clonación instantánea de voz a partir de una grabación de 15-60 segundos.
- Cambio de voz (speech-to-speech) conservando el texto de la grabación.
- Reconocimiento de voz (speech-to-text) con marcas de tiempo y traducción al inglés.
- Diseño de 3 voces nuevas a partir de una descripción, guardables con nombre.
- Doblaje hindi ↔ inglés conservando la música de fondo y con edición de líneas.
- 32 efectos de sonido (SFX).
- Alineación de letras de canciones con salida en JSON, SRT y LRC.
- Separación de voces y música (voice isolator).
- Historial de archivos generados.
- Exposición de todas las herramientas mediante servidor MCP para invocación desde Claude.

## Casos de uso
- Creación de audiolibros y narraciones en hindi: el modelo ofrece 120 voces hindi etiquetadas por tono y género, con control de velocidad y pausa, adecuado para narrar capítulos largos con una voz coherente.
- Doblaje de vídeos hindi ↔ inglés: el pipeline integra ASR, traducción opus-mt y resíntesis conservando la música de fondo, lo que permite localizar contenido divulgativo o educativo sin herramientas de pago.
- Producción de contenido para redes sociales: la generación de SRT con marcas de tiempo y la exportación en MP3/WAV/FLAC permiten obtener vídeo con subtítulos sincronizados y audio listo para publicar.
- Prototipado de asistentes de voz en hindi: el servidor MCP permite que Claude orqueste la generación de locuciones bajo demanda, útil para pruebas de concepto de interfaces conversacionales.
- Accesibilidad y lectura de documentos: la función de speech-to-text con marcas de tiempo y la síntesis con voces claras permiten convertir texto en audio y transcribir grabaciones para personas con discapacidad visual o auditiva.
- Postproducción de audio: la separación de voces y música (Demucs) y el cambio de voz (OpenVoice V2) permiten limpiar pistas y sustituir la voz de una grabación manteniendo el texto original.
- Generación de efectos de sonido para vídeo y juegos: los 32 SFX predefinidos (whoosh, impact, trueno, drone de terror, glitch) cubren necesidades básicas de ambientación sin depender de bancos de sonido.
- Karaoke y alineación de letras: la alineación forzada con salida LRC permite sincronizar letras con una canción para vídeos o reproductores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que, de 168 mezclas de voces hindi generadas, 120 superaron una comprobación de inteligibilidad con Whisper, pero no se aportan métricas objetivas (MOS, WER, latencia o throughput).

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el proyecto está pensado para ejecutarse en CPU básica de Hugging Face Spaces y en portátiles.
- GPU recomendadas: no se especifican; el diseño prioriza CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna, aunque no se documenta.
- Opciones de despliegue: Hugging Face Spaces con SDK Gradio (requiere plan PRO, ~9 USD/mes), ejecución local en Windows mediante `start_windows.bat` y en macOS mediante `start_mac.sh`, con túnel gratuito de Cloudflare para exponer el servidor MCP.
- Latencia y throughput: no disponibles. La model card indica que la primera ejecución local descarga ~3-4 GB y tarda 10-20 minutos en configurarse; las ejecuciones posteriores arrancan en 1-2 minutos. En Spaces, el primer build tarda 5-10 minutos.
- Nota: los Spaces de CPU básica se suspenden tras 48 horas sin uso y tardan ~1 minuto en reactivarse; el disco se limpia en cada reinicio, por lo que las voces clonadas guardadas se pierden.

## Comparativa con modelos similares

| Aspecto | Surtoon Voice Studio | ElevenLabs | Kokoro (TTS base) |
|---|---|---|---|
| Tipo | Pipeline multi-modelo con interfaz Gradio y MCP | Servicio comercial de TTS y clonación | Modelo TTS abierto |
| Voces | 145 (120 hindi, 23 inglés, 2 Piper) | Biblioteca comercial amplia | 4 voces hindi nativas |
| Clonación de voz | Instantánea con 15-60 s de audio (OpenVoice V2) | Clonación profesional | No incluida |
| Emociones | Ajustes de velocidad, pitch y EQ | Etiquetas de audio v3 | No incluidas |
| Doblaje | Hindi ↔ inglés con música de fondo | Dubbing Studio | No incluido |
| Licencia | MIT (componentes con licencias abiertas) | Propietaria, por suscripción | Apache-2.0 |
| Ejecución local | Sí (Windows y macOS) | No | Sí |
| Coste | Gratuito (salvo PRO de HF Spaces si se usa en la nube) | Pago por uso/suscripción | Gratuito |

## Limitaciones y advertencias
- No genera música ni canciones con IA; la función de alineación de letras solo sincroniza letras sobre un audio existente.
- La clonación de voz no alcanza la calidad de servicios comerciales como ElevenLabs.
- Las emociones son ajustes de velocidad, pitch y EQ, no emoción "actuada" real; los 32 efectos de sonido están predefinidos por código y no se generan por prompt.
- El doblaje solo cubre hindi ↔ inglés (o resíntesis en el mismo idioma); la traducción es automática y conviene revisar las líneas tras "Transcribe + Translate".
- Solo se deben clonar voces propias o con permiso explícito; el proyecto no incluye mecanismos de verificación de consentimiento.
- En Hugging Face Spaces, el uso requiere plan PRO y los Spaces de CPU básica se suspenden tras 48 horas de inactividad.
- Las voces clonadas guardadas se pierden al reiniciar el Space porque el disco se limpia.
- Al ejecutarse en local con túnel de Cloudflare, el servicio solo está disponible mientras el equipo está encendido y la ventana abierta; el enlace cambia en cada arranque.
- No se han publicado métricas objetivas de calidad (MOS, WER) ni datos de sesgo lingüístico o de pronunciación más allá de la validación con Whisper de las mezclas hindi.
- Los idiomas soportados se limitan a hindi e inglés; no hay información sobre otros idiomas.
- La licencia MIT del proyecto no exime de cumplir las licencias de los componentes subyacentes (Apache-2.0, MIT) ni las de las voces Piper utilizadas.

## Enlaces
- Hugging Face: https://huggingface.co/shivpooja/surtoon-voice
- Kokoro (Apache-2.0): no se proporciona URL en la información disponible
- OpenVoice V2 (MIT, MyShell): no se proporciona URL en la información disponible
- faster-whisper (MIT): no se proporciona URL en la información disponible
- Demucs (MIT): no se proporciona URL en la información disponible
- Helsinki-NLP opus-mt en-hi / hi-en (Apache-2.0): no se proporciona URL en la información disponible
- Piper voices: no se proporciona URL en la información disponible
