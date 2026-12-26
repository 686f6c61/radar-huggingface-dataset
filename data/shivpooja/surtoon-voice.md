# shivpooja/surtoon-voice

## Resumen
Surtoon Voice Studio es un Space de Gradio publicado por el usuario shivpooja bajo el ID `shivpooja/surtoon-voice`. No es un modelo de pesos liberado como repositorio de checkpoint, sino una aplicación de estudio de voz que integra y orquesta varios modelos (Kokoro, voces Piper, OpenVoice V2, faster-whisper, Demucs y Helsinki) para ofrecer generación de voz, clonación, conversión de voz, dubbing y separación de pistas. El autor la presenta como una alternativa gratuita a ElevenLabs, con 145 voces (120 en hindi, 23 en inglés y 2 de Piper), etiquetas de emoción en el texto, efectos pregrabados y un servidor MCP para invocar las herramientas desde Claude.

La arquitectura subyacente no es una única red: la síntesis de habla recae en Kokoro y Piper, el convertidor de tono en OpenVoice V2, el reconocimiento de habla en faster-whisper, la separación de fuentes en Demucs y el alineado forzado de letras en Helsinki. El modelo card no ofrece especificaciones de parámetros, contexto ni licencia de un modelo único, sino la licencia MIT del propio proyecto y las licencias de sus componentes (Apache-2.0, MIT). La fecha de creación es 2026-12-23 y el registro acumula 0 descargas y 0 likes, por lo que se trata de una publicación muy reciente y sin tracción observada.

Es relevante ahora por dos motivos: primero, porque empaqueta un conjunto completo de tareas de audio (TTS, clonación, dubbing, subtítulos, separación) en una sola aplicación bajo MIT; segundo, porque expone todas esas funciones como servidor MCP, lo que permite que un agente de Claude las ejecute de forma programática. La cara negativa es que no se publican benchmarks ni métricas objetivas, y el propio autor advierte de que la clonación no alcanza la calidad profesional de ElevenLabs y de que la emoción se implementa mediante ajustes de velocidad, tono y ecualización, no mediante síntesis emocional real.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación de orquestación de modelos: Kokoro (TTS), voces Piper, OpenVoice V2 (conversión de tono), faster-whisper (ASR), Demucs (separación de fuentes), Helsinki (alineado forzado) |
| Parametros totales | No disponible: el repositorio no publica un checkpoint propio ni recuento de parámetros |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible: no es un modelo de lenguaje con ventana de contexto |
| Tipos de cuantizacion | No disponible: no se documentan cuantizaciones del modelo |
| Idiomas soportados | Hindi e inglés (dubbing Hindi ↔ inglés); no se documentan más idiomas |
| Licencia | MIT (proyecto); componentes: Kokoro Apache-2.0, OpenVoice V2 MIT (MyShell), faster-whisper MIT, Demucs MIT, voces Piper con sus licencias propias |
| Formato de pesos | No disponible: el Space descarga los modelos de sus fuentes originales en el primer uso |
| Plataforma | Gradio 6.34.0, Python 3.12, MCP sobre `gradio_api/mcp/` |
| Salida de audio | MP3 320 kbps, WAV, FLAC, OGG; 48 kHz en modo Studio Clear |
| Voces incluidas | 145 en total: 120 en hindi (54 femeninas, 66 masculinas), 23 en inglés y 2 de Piper |
| Efectos de voz | 37 efectos de voz; 32 efectos de sonido |
| Formatos de subtítulos | SRT, JSON, LRC |

## Arquitectura y entrenamiento
Surtoon Voice Studio no entrena una red «surtoon» propia. Lo que hace es combinar modelos preentrenados de terceros: Kokoro para la síntesis de voz, Piper para voces adicionales, OpenVoice V2 para la conversión de tono y la clonación instantánea, faster-whisper para la transcripción de audio y vídeo y Demucs para separar vocales y música. La capa de aplicación, escrita en Python y servida con Gradio 6.34.0, expone cada capacidad como una función de la interfaz y simultáneamente como herramienta MCP, de modo que un agente externo (Claude) puede invocarlas.

El punto más peculiar es la creación de las 120 voces en hindi. Según el model card, se partió de las 4 voces indias originales de Kokoro (2 femeninas y 2 masculinas) y se combinaron con otras 41 voces para generar mezclas nuevas. Cada mezcla se validó con Whisper para comprobar la inteligibilidad en hindi, y solo se conservaron las que se acercaban a la calidad de las voces nativas: 120 de las 168 candidatas. Las voces se nombraron y clasificaron según su tono y registro (graves, normales, ligeras, profundas, dulces). No se documenta ningún proceso de entrenamiento adicional, número de tokens, dataset ni etapa de RLHF o DPO; la «emoción» real de la aplicación equivale a un conjunto de ajustes de velocidad, tono y ecualización, y los 32 efectos de sonido están generados por código, no por un modelo generativo.

## Capacidades
- Texto a voz en hindi e inglés con 145 voces predefinidas y una salida de 48 kHz en modo Studio Clear.
- Etiquetas de emoción y pausa dentro del texto (`[sad]`, `[happy]`, `[angry]`, `[horror]`, `[whisper]`, `[laugh]`, `[pause 1.5]`, `[normal]`) traducidas a ajustes de sonido.
- Presets de estado de ánimo: triste, feliz, enfadado, romántico, miedo, entusiasmo, narrador, lento.
- Diseño de voz a partir de una descripción en lenguaje natural, que genera tres voces candidatas para guardar.
- Clonación instantánea de voz a partir de una grabación de 15 a 60 segundos.
- Conversión de voz (speech-to-speech): conserva el texto hablado pero cambia la voz.
- Diálogo con hasta 4 hablantes, cada uno con voz y ajustes independientes.
- Dubbing entre hindi e inglés con música de fondo preservada y edición de líneas.
- Reconocimiento de habla a texto con marca de tiempo por palabra y traducción al inglés.
- Generación de subtítulos SRT sincronizados y alineado forzado de letras de canciones en JSON, SRT y LRC.
- Separación de vocales y música en canciones y vídeos (Demucs).
- Mezcla con música de fondo que baja automáticamente durante la locución.
- 37 efectos de voz (fantasma, bruja, zombi, robot, vecino, alienígena, dibujos animados, ardilla, anciano, radio, teléfono, cueva, dios, etc.) y 32 efectos de sonido.
- Controles de tono, volumen, velocidad y pausa, más 9 deslizadores de diseño de voz (tamaño, reverb, eco, distorsión, trémolo, coro, robot, susurro, teléfono).
- Diccionario de pronunciación mediante pares «incorrecta = correcta».
- Exposición de todas las herramientas como servidor MCP para Claude.
- Historial de archivos generados dentro de la sesión.

## Casos de uso
- **Locución de vídeos cortos en hindi y inglés**: el usuario pega el guion, elige una de las 120 voces en hindi o 23 en inglés y obtiene un MP3 a 320 kbps con hasta 48 kHz, sin cuotas ni créditos. Es adecuado porque la aplicación cubre directamente síntesis y subtítulos en un único flujo.
- **Doblaje de vídeos entre hindi e inglés**: la herramienta de dubbing transcribe y traduce el audio, mantiene la música de fondo y permite editar líneas antes de regenerar la voz, lo que evita el corte entre pistas y la pista musical original.
- **Creación de audiolibros y narración larga**: con las etiquetas de pausa (`[pause 1.5]`) y los presets de narrador, se pueden introducir pausas y mantener un registro constante sin partir el texto en llamadas separadas.
- **Generación de contenido de terror o entretenimiento**: efectos como fantasma, bruja o zombi y 32 efectos de sonido permiten construir teasers y clips de audio sin herramientas de edición externas, algo aprovechable en podcast de ficción o ASMR.
- **Localización de vídeos con subtítulos**: la transcripción con marca de tiempo por palabra y la exportación SRT permiten subir a una plataforma vídeos con subtítulos sincronizados en inglés o hindi sin intervención manual.
- **Producción de anuncios con música de fondo y ducking**: se carga una pista musical y el modelo reduce su volumen mientras habla el locutor, de modo que una sola generación sustituye al montaje en un editor DAW.
- **Integración agéntica vía MCP**: conectando el enlace `/gradio_api/mcp/` a Claude, un agente puede encadenar transcripción, traducción y síntesis de voz para generar automáticamente una versión localizada de un guion.
- **Separación de pistas para remezclas o karaoke**: Demucs separa vocales y música de una canción o vídeo, útil para extraer instrumentales o limpiar una locución.
- **Alineado de karaoke con letras**: la herramienta de alineado forzado genera JSON, SRT o LRC con tiempos por palabra y por línea, aplicable a plataformas de karaoke o vídeos con letra.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El model card no incluye MMLU, HumanEval, GSM8K, MOS, WER ni latencias medidas. La única referencia cuantitativa es de proceso: de 168 voces candidatas en hindi se conservaron 120 tras la verificación de inteligibilidad con Whisper, el 71,4 %.

## Requisitos de hardware
- **VRAM estimada**: no disponible con exactitud; la aplicación no documenta el consumo. El pack de dependencias ronda los 3-4 GB y los modelos se descargan en el primer uso.
- **Despliegue en Hugging Face Spaces**: el autor indica que el entorno Gradio gratuito exige plan PRO (aproximadamente 9 USD al mes) y recomienda hardware CPU basic, sin GPU.
- **Ejecución local**: el repositorio incluye `start_windows.bat` para Windows y `start_mac.sh` para macOS; instalan automáticamente Python, ffmpeg y cloudflared si faltan. En la primera ejecución tarda entre 10 y 20 minutos; las siguientes, 1 o 2 minutos.
- **Despliegue 24 horas**: el autor documenta un paso a paso para Oracle Cloud en `ORACLE_SETUP.md`, sin especificar el tipo de instancia.
- **GPU dedicadas**: no se indica compatibilidad ni concreción con A100, H100, RTX 4090 u otras GPUs; el diseño está orientado a CPU.
- **Latencia y throughput**: no disponibles; no se publican mediciones.
- **Persistencia**: los Spaces en CPU basic se suspenden tras 48 horas sin uso y el disco se vacía al reiniciar; las voces clonadas deben volver a guardarse tras un reinicio.

## Comparativa con modelos similares
| Aspecto | Surtoon Voice Studio | ElevenLabs | Kokoro + Piper (stack manual) |
|---|---|---|---|
| Tipo | Aplicación que integra varios modelos | Plataforma comercial SaaS | Modelos TTS de código abierto por separado |
| Voces | 145 (120 hindi, 23 inglés, 2 Piper) | Biblioteca comercial amplia | Kokoro: 4 voces hindi; Piper: voces por idioma |
| Idiomas | Hindi e inglés | Decenas de idiomas | Depende del modelo seleccionado |
| Contexto | No aplica | No aplica | No aplica |
| Licencia | MIT en el proyecto; componentes Apache-2.0/MIT | Propietaria, suscripción | Apache-2.0 / licencias por voz |
| Coste | Gratuito, salvo el PRO de Spaces si se usa allí | Pago por crédito o plan | Gratuito |
| Clonación | Básica, por conversión de tono (OpenVoice V2) | Clonación instantánea de calidad profesional según el autor | No integrada en Kokoro |
| Emoción | Ajustes de velocidad, tono y ecualización | Etiquetas de audio en modelos recientes | Limitada |
| Dubbing, subtítulos y separación | Incluidos en la misma aplicación | Dubbing Studio disponible en planes | Requiere combinación manual con Whisper y Demucs |
| Integración con agentes | Servidor MCP para Claude | API REST comercial | Requiere desarrollo propio |

## Limitaciones y advertencias
- **No es un modelo propio**: el repositorio no publica pesos ni arquitectura de un modelo «surtoon»; es una aplicación sobre Kokoro, Piper, OpenVoice V2, faster-whisper, Demucs y Helsinki. Cualquier evaluación de rendimiento depende de esos modelos y no de un artefacto nuevo.
- **Sin benchmarks**: no hay MOS, WER, latencias ni comparaciones objetivas; las afirmaciones de calidad del model card proceden del autor.
- **Emoción simplificada**: el propio autor advierte de que la emoción equivale a velocidad, tono y ecualización, no a actuación emocional real.
- **Efectos deterministas**: los 32 efectos de sonido están generados por código, no por un modelo de audio generativo, y no se pueden ampliar sin tocar el código.
- **Clonación de baja fidelidad**: el autor indica que no alcanza la clonación profesional; además, las voces clonadas se pierden al reiniciar el Space porque el disco se vacía.
- **Idiomas restringidos**: el dubbing solo funciona en hindi e inglés; no se documentan más idiomas y la traducción es automática, por lo que el autor recomienda revisar las líneas generadas.
- **Alucinaciones y errores de transcripción**: la transcripción con faster-whisper y la traducción automática pueden contener errores, especialmente con nombre propios o audio con ruido; conviene verificarlas antes de publicar.
- **Disponibilidad de hardware**: en Hugging Face, Gradio Spaces requiere plan PRO según el autor; en CPU basic la aplicación se suspende tras 48 horas sin uso.
- **Uso local**: el acceso desde Claude exige que el portátil esté encendido y la ventana activa, y el enlace del túnel de Cloudflare cambia en cada arranque, obligando a actualizar el conector.
- **Licencias de componentes**: aunque el proyecto es MIT, cada modelo heredado conserva su licencia (Apache-2.0 en Kokoro, MIT en OpenVoice V2, demucs, faster-whisper); hay que revisar las licencias de las voces Piper y de las grabaciones usadas para clonar.
- **Ética y legalidad**: el autor indica que solo deben clonarse voces propias o con permiso; no hay filtros técnicos que lo impidan.
- **Sin datos de popularidad ni uso**: 0 descargas y 0 likes; la aplicación es recién creada (2026-12-23) y su mantenimiento a medio plazo no está garantizado.

## Enlaces
- [Modelo y Space en Hugging Face](https://huggingface.co/shivpooja/surtoon-voice)
- Enlace MCP del Space: `https://<usuario>-<nombre-del-space>.hf.space/gradio_api/mcp/` (el nombre exacto depende del despliegue del autor)
- Documentación de despliegue en Oracle Cloud: archivo `ORACLE_SETUP.md` incluido en el repositorio
- Scripts de arranque local: `start_windows.bat` y `start_mac.sh` incluidos en el repositorio
- Dependencias citadas: Kokoro (Apache-2.0), voces Piper, OpenVoice V2 de MyShell (MIT), faster-whisper (MIT), Demucs (MIT) y Helsinki (alineado forzado)
- No se han encontrado en la información proporcionada papers, blogs, demos ni repositorios adicionales enlazados por el autor
