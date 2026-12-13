# VanyaJ/deck2video-skill

## Resumen

Deck2Video v4.4 es una *agent skill* (no un modelo de lenguaje) publicada en Hugging Face por el usuario VanyaJ. Se trata de un paquete de herramientas y scripts que permite a un agente de código (orientado a Claude Code y Antigravity) convertir presentaciones PowerPoint (.pptx), documentos Word (.docx), Markdown o HTML en vídeos de presentación narrados en 1080p MP4, ejecutándose íntegramente en local. El repo pesa 6,9 GB porque incluye pesos ONNX del motor de síntesis de voz Supertonic-3, librerías JS de animación y ruedas de dependencias para instalación offline.

La propuesta central es el aislamiento total de red ("Zero-Egress"): desde la versión 4.2 el pipeline bloquea sockets a nivel de proceso, inyecta reglas de resolución DNS en Chromium headless y aplica Content-Security-Policy en el HTML generado, de modo que ni el guion ni los recursos salen de la máquina. Incluye un motor de pronunciación (G2P) con más de 220 entradas para expandir siglas, números y unidades en coreano, y soporte de narración en 35 idiomas mediante el flag `--lang`, con especial atención a coreano e inglés.

Es relevante para equipos que necesitan generar material audiovisual a partir de documentación interna sin enviar contenido confidencial a servicios en la nube, y para desarrolladores que construyen agentes con capacidad de producción multimedia determinista y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal único: pipeline de agente con motor TTS ONNX (Supertonic-3), renderizador Chromium headless, motor G2P en Python y librerías JS (Anime.js, GSAP) para animación |
| Parametros totales | No disponible (no se publican recuentos de parámetros del motor TTS) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos ONNX de Supertonic-3; no se documentan variantes cuantizadas) |
| Idiomas soportados | 35 idiomas vía `--lang`, con énfasis en coreano (`ko`) e inglés (`en`); entre ellos español, húngaro, chino, japonés, alemán, francés, italiano, mongol, ruso, vietnamita, tailandés y malasio |
| Licencia | MIT |
| Formato de pesos | ONNX (modelos Supertonic-3), más assets JS y JSON de pronunciación |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado desde cero, sino de una skill de agente que orquesta componentes. El núcleo de síntesis de voz es Supertonic-3, un TTS neuronal on-device distribuido como pesos ONNX y ejecutado con `onnxruntime` sobre CPU, sin requerir PyTorch ni GPU. El pipeline se compone de: un analizador de documentos (`--analyze`) que extrae estructura de PPTX/DOCX/MD/HTML; un motor de pronunciación (`pronunciation_engine.py`) que separa la cadena mostrada en subtítulos de la cadena fonética enviada al TTS; un renderizador basado en Chromium headless (`offline_renderer.py`) que compone escenas HTML/CSS/JS; y un motor de timeline determinista que sincroniza GSAP con Anime.js para animaciones seek-safe.

La innovación técnica principal es el aislamiento de red en cuatro capas: eliminación de `edge-tts` de dependencias y rutas por defecto, parcheo de `socket.connect`, `socket.create_connection`, `socket.sendto` y `socket.getaddrinfo` en `security_guard.py` para permitir solo loopback, flags de Chromium (`--host-resolver-rules`, `--disable-background-networking`, `--no-pings`) y CSP `connect-src 'none'` en el HTML exportado. El motor G2P incluye un léxico de más de 220 entradas con sintaxis inline `[mostrado|pronunciado]` y glosarios personalizados vía `--glossary`. No se documentan datos de entrenamiento ni procesos de RLHF/DPO, ya que la skill no entrena modelos propios.

## Capacidades

- Conversión de `.pptx`, `.docx`, `.md` y HTML a vídeo MP4 1080p con narración y subtítulos.
- Análisis previo del documento (`--analyze`) para proponer estilo, voz y modo de narración antes de renderizar.
- Síntesis de voz offline en CPU con Supertonic-3, con diez voces seleccionables.
- Expansión fonética de siglas, números, unidades y monedas (por ejemplo `2,189m` a "dos mil ciento ochenta y nueve metros", `98.5%` a "noventa y ocho coma cinco por ciento").
- Sintaxis inline de pronunciación `[mostrado|pronunciado]` y glosarios de empresa.
- Seis style packs curados, incluido `deepfact_docu` para documental y verificación de datos.
- Visualizaciones integradas: diagramas isométricos (Anatomy), diagramas de arquitectura multicapa (Archify) y gráficos SVG animados con Anime.js.
- Modos de salida sin voz (`--no-voice`) y sin subtítulos (`--no-subtitles`).
- Integración con agentes de código (Claude Code, Antigravity) como skill de flujo multi-paso.
- Soporte de puente DRM corporativo para procesar PPTX protegidos en entorno interno.
- Instalación offline mediante ruedas vendorizadas para Windows x64, macOS ARM64 y Linux x86_64 sobre Python 3.10 a 3.13.

## Casos de uso

- Comunicación interna corporativa: convertir decks de estrategia en vídeos narrados sin que el contenido salga de la red corporativa, aprovechando el modo Zero-Egress y el puente DRM para ficheros protegidos.
- Formación y onboarding: transformar manuales en `.docx` o Markdown en píldoras de vídeo con subtítulos, usando `--analyze` para elegir estilo y voz según el tono del material.
- Briefings técnicos: generar diagramas de arquitectura animados con Archify a partir de especificaciones JSON y exportarlos como vídeo para revisiones asíncronas.
- Localización de material formativo: producir la misma presentación en varios de los 35 idiomas con `--lang`, manteniendo el léxico de pronunciación por idioma.
- Documental y fact-checking: usar el style pack `deepfact_docu` con mapas de sección transversal y mapas de verificación para piezas de divulgación científica.
- Automatización en CI/CD documental: invocar la skill desde un agente para regenerar vídeos cuando cambian los decks fuente, con salida determinista y sin dependencias de red.
- Marketing de producto interno: crear demos animadas de funcionalidades a partir de HTML existente, con captions tipo karaoke sincronizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- CPU: la síntesis TTS corre en CPU con `onnxruntime`, sin GPU ni PyTorch; el autor indica "CPU de portátil de oficina" como objetivo.
- RAM: no disponible de forma explícita; el repo completo ocupa 6,9 GB, por lo que conviene reservar espacio en disco para pesos ONNX, ruedas y assets.
- GPU: no requerida para TTS; el renderizado usa Chromium headless acelerado o por software.
- GPU recomendadas: no aplica; no se documenta uso de A100, H100 ni RTX 4090.
- Compatibilidad de consumo: funciona en equipos de oficina sin GPU dedicada.
- Sistemas operativos verificados: Windows x64, macOS ARM64 y Linux x86_64 con Python 3.10, 3.11, 3.12 y 3.13.
- Despliegue: ejecución local mediante scripts Python (`produce_deck_video.py`), instalación offline desde `offline_vendor/wheels/`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI al no ser un LLM.
- Latencia y throughput: no disponibles; el autor afirma "ultrarrápido" en CPU pero sin cifras publicadas.

## Comparativa con modelos similares

| Herramienta | Tipo | Ejecución | Idiomas | Licencia | Enfoque de privacidad |
|---|---|---|---|---|---|
| Deck2Video v4.4 | Skill de agente + TTS ONNX | Local, CPU | 35 | MIT | Zero-Egress con bloqueo de sockets y CSP |
| edge-tts | TTS en la nube | Remoto | Amplio | No disponible en la información | Requiere red; el autor lo eliminó por defecto |
| Piper TTS | TTS neuronal local | Local, CPU | Varios | MIT (según proyecto upstream) | Local, sin capa de bloqueo de red documentada |
| Coqui TTS | TTS neuronal | Local, CPU/GPU | Varios | MPL-2.0 (según proyecto upstream) | Local, sin pipeline de vídeo integrado |

No se dispone de datos de rendimiento comparativo entre estas herramientas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre ni razona; cualquier expectativa de uso como LLM es incorrecta.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni comunidad que valide su funcionamiento.
- La calidad del TTS depende de Supertonic-3; no se publican métricas objetivas (MOS, WER) ni comparativas con otros motores.
- El soporte de 35 idiomas se anuncia, pero solo coreano e inglés figuran como idiomas declarados en los metadatos; el resto no está verificado de forma independiente.
- El motor de pronunciación está optimizado para coreano; la cobertura para español u otros idiomas puede ser limitada.
- El aislamiento de red se apoya en parcheo de sockets en Python y flags de Chromium; no es un sandbox a nivel de sistema operativo y podría eludirse con código nativo o procesos externos.
- Requiere un navegador Chromium/Chrome/Edge instalado localmente para el renderizado headless.
- El puente DRM corporativo se menciona pero no se detalla su implementación ni sus requisitos legales; su uso puede estar sujeto a las políticas de la organización.
- Licencia MIT permite uso comercial, pero las dependencias vendorizadas (Anime.js MIT, Archify Apache-2.0/MIT, Anatomy MIT) deben revisarse individualmente.
- Riesgo de alucinación no aplica al no ser un modelo generativo de texto, pero el análisis de documentos puede malinterpretar estructuras complejas de PPTX.
- No se documentan sesgos; al ser una herramienta de transformación, los sesgos provendrían del contenido de origen y de las voces TTS.

## Enlaces

- Hugging Face: https://huggingface.co/VanyaJ/deck2video-skill
- Supertonic (TTS upstream): no disponible en la información proporcionada
- Anatomy (`wheresryan22/anatomy`): no disponible enlace directo en la información proporcionada
- Archify (`tt-a1i/archify`): no disponible enlace directo en la información proporcionada
- Anime.js: no disponible enlace directo en la información proporcionada
- Claude Code: no disponible enlace directo en la información proporcionada
- Antigravity: no disponible enlace directo en la información proporcionada
