# Sariel00/Cecilia_srv

## Resumen

Cecilia es un sistema de inferencia local orientado a placas RK3588 (por ejemplo, NanoPC-T6 LTS) que empaqueta en un único repositorio de 17,4 GB un conjunto de modelos especializados para conversación de texto, comprensión de audio, reconocimiento automático del habla, síntesis de voz con clonación de timbre, OCR, visión, recuperación multimodal y animación facial. Lo desarrolla el usuario Sariel00 y se distribuye como un servicio con gateway HTTP compatible con la API de OpenAI (`/v1`), pensado para funcionar de forma totalmente offline sobre la NPU integrada (RKNPU) y la CPU de la placa.

No es un modelo único, sino una orquestación de modelos base de terceros: `inclusionAI/Ling-3.0-tiny` para texto, `inclusionAI/Ming-3.0-audio-tiny` para comprensión de audio, `ASLP-lab/M5-TTS-50M-VoiceClone` para clonación de voz, `google/embeddinggemma-2` para embeddings multimodales, `Cactus-Compute/mirage` y los modelos ONNX `PP-OCRv6_small_det` y `PP-OCRv6_small_rec` de PaddlePaddle para detección y reconocimiento de texto en imagen. El pipeline declarado en Hugging Face es `text-generation`, los idiomas soportados son chino e inglés, y la licencia es específica por componente.

Su relevancia actual reside en que demuestra un patrón de despliegue de IA generativa en el borde (edge) con NPU de bajo consumo, exponiendo interfaces estándar (chat completions con streaming SSE, embeddings, ASR y TTS) y añadiendo capas de agente, memoria entre sesiones y base de conocimiento local que normalmente se delegan a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multi-modelo: LLM de texto (Ling-3.0-tiny), modelo de audio (Ming-3.0-audio-tiny), TTS con clonación (M5-TTS-50M-VoiceClone), embeddings multimodales (embeddinggemma-2), OCR ONNX (PP-OCRv6 small det/rec) y módulos de animación |
| Parametros totales | No disponible (el repositorio agrega varios modelos; no se declara el total) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la model card menciona reutilización de prefijos de prompt y streaming, pero no cifra la ventana) |
| Tipos de cuantizacion | No disponible explícitamente; se mencionan formatos ONNX y ejecución sobre RKNPU/CPU con configuraciones de cuantización variables |
| Idiomas soportados | Chino (`zh`) e inglés (`en`) |
| Licencia | Específica por componente (`component-specific`): código y documentación Apache-2.0, backend NPU AGPL-3.0-only, pesos de Ling CC BY-NC 4.0, pesos de Ming Audio MIT |
| Formato de pesos | ONNX, formato personalizado (`custom-format`) para RKNPU, y pesos de los modelos base en sus formatos originales |

## Arquitectura y entrenamiento

Cecilia no entrena modelos propios: actúa como capa de integración y servicio sobre modelos preentrenados de terceros. El núcleo de texto es `inclusionAI/Ling-3.0-tiny`, un transformer de la familia Ling; la comprensión de audio recae en `inclusionAI/Ming-3.0-audio-tiny`, que permite preguntar sobre grabaciones y referenciar por ID varias grabaciones previamente codificadas. La síntesis de voz usa `ASLP-lab/M5-TTS-50M-VoiceClone` (50 millones de parámetros, clonación de timbre) junto con un módulo Hojo TTS, y devuelve audio PCM, Opus o MP3 con marcas de tiempo para subtítulos y visemas (Synsub). Los embeddings provienen de `google/embeddinggemma-2`, que codifica texto, imagen, audio y fotogramas de vídeo en un mismo espacio vectorial.

En el plano de ejecución, el sistema separa un proceso de inferencia en C++ que invoca RKNPU y CPU mediante IPC local de un gateway en Python, de modo que la inferencia en placa no requiere PyTorch. Los modelos se cargan y descargan bajo demanda mediante CLI (`./cecilia model init`, `./cecilia model loaded`), lo que reduce el consumo de memoria al activar solo los módulos necesarios (por ejemplo, SBF para subtítulos o M5 para lectura en voz alta). Sobre el LLM se aplican adaptadores LoRA, incluido un LoRA JEV para decisión textual (elección única, verdadero/falso, escalas y opción múltiple con probabilidades de candidatos). No se han publicado datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en chino e inglés con respuesta en streaming (SSE) o completa, y reutilización de prefijos de prompt repetidos.
- Comprensión de audio: preguntas sobre grabaciones, conversación de texto independiente y referencia a múltiples grabaciones precodificadas por ID en una misma petición.
- Reconocimiento automático del habla (ASR) sobre audio completo o en transmisión continua, con resultados normales o detallados y marcas de tiempo.
- Síntesis de voz con clonación de timbre mediante registro de voces de referencia, con salida PCM, Opus o MP3 y subtítulos, visemas y marcas de activación alineados al audio emitido.
- Decisión textual JEV: obtención de probabilidades de candidatos en preguntas de opción única, verdadero/falso, escalas y opción múltiple, también como apoyo a la selección de herramientas.
- Recuperación multimodal: búsqueda de imágenes o audio por texto y de contenido similar por audio dentro de un espacio vectorial común.
- Visión y OCR: extracción de texto chino e inglés de imágenes y páginas escaneadas, localización de objetos, generación de máscaras y descripción de escenas.
- Agente con llamadas a herramientas, MCP, Skills, delegación de tareas y gestión de sesiones (varias ventanas compartiendo sesión principal o sesiones separadas).
- Memoria entre sesiones con marcado manual de conflictos o sustituciones para evitar recuperar registros obsoletos.
- Base de conocimiento local con citas de texto original y organización tipo Wiki en tiempo ocioso.
- Animación: coordenadas esqueléticas Core27 para el personaje Ardy y curvas de expresión ARKit con rotaciones de cabeza y ojos generadas a partir de instrucciones en inglés.
- Interfaz compatible con OpenAI (`/v1`) para chat, transcripción, síntesis y embeddings, con control de flujos interrumpibles.

## Casos de uso

- Terminal de voz de escritorio: el micrófono de la placa envía la pregunta a Ming, la respuesta de texto pasa a Hojo o M5 para sintetizarla, y todo el ciclo (grabación, diálogo y timbre de referencia) permanece en el dispositivo sin salida a la nube.
- Subtitulado y doblaje local: SBF genera transcripciones con marcas de tiempo y Synsub devuelve subtítulos y visemas sincronizados con el número real de muestras reproducidas, lo que mantiene la alineación aunque la red entregue paquetes a ritmo irregular.
- Asistente documental en el borde: se fotografía una placa de identificación o se sube un manual en PDF, el servicio de visión y OCR extrae el texto chino e inglés y el agente lo indexa en la base de conocimiento para consultas posteriores con cita de la fuente.
- Atención al usuario en entornos sin conectividad: el agente mantiene conversaciones multi-turno con memoria entre sesiones, de modo que puede recordar preferencias del usuario y evitar repetir información ya dada.
- Automatización de tareas con herramientas: el agente invoca herramientas internas, servidores MCP o Skills externos para consultar datos, ejecutar acciones o delegar subtareas, usando JEV para elegir entre candidatos cuando la decisión es discreta.
- Búsqueda multimodal en archivo local: embeddinggemma-2 permite localizar fotografías o grabaciones mediante consultas de texto, o encontrar contenido similar a partir de un fragmento de audio, sin depender de servicios de búsqueda remotos.
- Personaje animado interactivo: las instrucciones en inglés generan curvas de expresión facial ARKit y rotaciones de cabeza y ojos, mientras Ardy reproduce animaciones esqueléticas Core27 sincronizadas con la voz sintetizada.
- Digitalización de documentos escaneados: PP-OCRv6 en formato ONNX realiza detección y reconocimiento de texto sobre páginas escaneadas en la propia NPU, apto para digitalizar formularios o manuales sin enviar imágenes a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a un documento `benchmark.md` con mediciones de placa (latencia del primer token, velocidad de generación sostenida, uso de recursos y comparativas de precisión según condiciones de prueba), pero no se incluyen cifras en el material proporcionado, por lo que no se reproducen valores concretos.

## Requisitos de hardware

- Plataforma objetivo: placas con SoC RK3588 y acelerador RKNPU, como la NanoPC-T6 LTS; también se mencionan variantes M6 en la documentación de despliegue.
- VRAM o memoria: no disponible como cifra concreta; el repositorio completo ocupa 17,4 GB en disco y los modelos se cargan y descargan bajo demanda para limitar el consumo simultáneo.
- GPU recomendadas: no aplica; el diseño prioriza la NPU integrada y la CPU de la placa. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el objetivo declarado es inferencia en el borde sin PyTorch en placa.
- Opciones de despliegue: instalación mediante `deploy/install.sh` sobre SSH con rsync y Git LFS; gateway HTTP en el puerto 9091 con API compatible con OpenAI (`/v1`), panel web en `/panel`, CLI `./cecilia` para gestión de servicios y modelos, y sistema de unidades systemd de usuario. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en el material proporcionado; la model card indica que varían según placa, longitud de contexto y cuantización, y remite a `benchmark.md`.

## Comparativa con modelos similares

| Aspecto | Cecilia (Sariel00) | Ling-3.0-tiny (inclusionAI) | Ming-3.0-audio-tiny (inclusionAI) | M5-TTS-50M-VoiceClone (ASLP-lab) |
|---|---|---|---|---|
| Tipo | Sistema multi-modelo con gateway y agente | LLM de texto | Modelo de audio | TTS con clonación de voz |
| Parámetros | No disponible (agregado) | No disponible | No disponible | 50 M |
| Contexto | No disponible | No disponible | No disponible | No disponible |
| Idiomas | zh, en | No disponible | No disponible | No disponible |
| Licencia | Específica por componente | CC BY-NC 4.0 | MIT | No disponible |
| Formato | ONNX, formato personalizado RKNPU | No disponible | No disponible | No disponible |
| Ejecución en NPU RK3588 | Sí, objetivo principal | No documentado en el material | No documentado en el material | No documentado en el material |

Cecilia se distingue de sus modelos base por añadir orquestación, agente con herramientas, memoria, base de conocimiento, OCR, visión, embeddings y animación sobre un único punto de acceso HTTP. Los modelos base son componentes internos y no ofrecen por sí solos esas capacidades de sistema. No se dispone de comparativas de rendimiento frente a alternativas equivalentes de despliegue en el borde.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al heredar pesos de modelos de terceros (Ling, Ming, embeddinggemma-2), los sesgos de esos modelos se trasladan al sistema.
- Riesgo de alucinación: no se cuantifica; el sistema mitiga parcialmente mediante citas de la base de conocimiento y marcado de memoria obsoleta, pero no se garantiza corrección factual.
- Idiomas: solo chino e inglés; no hay soporte declarado de español.
- Restricciones de licencia: los pesos de Ling usan CC BY-NC 4.0, lo que excluye el uso comercial de ese componente; el backend NPU es AGPL-3.0-only, con obligaciones de copyleft; el código propio es Apache-2.0. Cualquier uso comercial requiere revisar la licencia componente por componente.
- Seguridad de red: el gateway y el panel de administración no tienen autenticación integrada y, en la instalación LTS, escuchan por defecto en la red local; el diseño asume un único usuario de confianza.
- Memoria compartida: todas las ventanas bajo un mismo agente comparten memoria entre sesiones, lo que puede filtrar contexto entre usuarios si no se separan agentes.
- Dependencias de plataforma: la inferencia en placa depende de RKNPU con acceso DRM y de permisos de sudo para la instalación; no se documenta funcionamiento fuera de RK3588.
- Carga de módulos: las capacidades de visión, OCR, ASR y TTS requieren cargar servicios adicionales; sin ellos, las peticiones correspondientes no están disponibles.
- Datos de rendimiento ausentes: no hay cifras públicas de latencia, throughput ni precisión en el material proporcionado, lo que impide validar afirmaciones de rendimiento sin ejecutar las pruebas de placa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sariel00/Cecilia_srv
- Licencia de modelos: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/models/README.md
- Modelo base de texto: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Modelo base de audio: https://huggingface.co/inclusionAI/Ming-3.0-audio-tiny
- Modelo base de TTS: https://huggingface.co/ASLP-lab/M5-TTS-50M-VoiceClone
- Modelo base de embeddings: https://huggingface.co/google/embeddinggemma-2
- Modelo base adicional: https://huggingface.co/Cactus-Compute/mirage
- OCR detección: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- OCR reconocimiento: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- Documentación interna referenciada en la model card (rutas relativas al repositorio): `docs/SYSTEM.md`, `docs/AGENT.md`, `docs/LLM.md`, `docs/ASR.md`, `docs/TTS.md`, `docs/ANIMATION.md`, `docs/EMBEDDING.md`, `docs/FILES.md`, `docs/VISION.md`, `docs/KNOWLEDGE.md`, `docs/STORAGE.md`, `benchmark.md`, `LICENSE`, `runtime/NOTICES.md`, `runtime/backend/THIRD_PARTY_NOTICES.md`
