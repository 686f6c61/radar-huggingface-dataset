# vinayapathak/spum

## Resumen

Spum Intelligence no es un modelo fundacional entrenado por su autor, sino un paquete de distribucion de software y artefactos de inferencia local publicado por Neuroscape Imaging Private Limited bajo el identificador `vinayapathak/spum`. El repositorio, de 0,4 GB, agrupa binarios firmados y notarizados para macOS (Apple silicon) y Ubuntu x86_64, junto con dos paquetes de modelos de voz empaquetados en ONNX: `whisper-base-en` (reconocimiento de voz en ingles, conversion int8 de OpenAI Whisper base.en) y `kokoro-en-v1-int8` (sintesis de voz en ingles, Kokoro 1.0 int8 con tres voces verificadas). El autor declara explicitamente que Neuroscape no ha entrenado los modelos upstream.

El objetivo del proyecto es llevar inferencia al ordenador situado junto al instrumento de laboratorio, sin dependencia de APIs remotas ni runtime de Python. La propuesta incluye una CLI (`spum`), una app de barra de menus para macOS, un paquete `.deb` para Ubuntu con ventana GTK, ejecucion remota por SSH y un modulo de calculo numerico determinista (`spum calculate`) orientado a expresiones de fluorescencia, SNR y rendimiento de matrices de microcamaras.

Es relevante ahora por su enfoque de empaquetado reproducible y verificable (hashes SHA256, notarizacion de Apple, comprobaciones funcionales registradas), no por capacidades de modelo novedosas: los pesos subyacentes son Whisper base.en y Kokoro 1.0, ambos ya conocidos. Cualquier evaluacion debe tratar el repositorio como una distribucion de artefactos con licencias separadas por componente, no como un modelo con una unica licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no describe la arquitectura de los modelos; `whisper-base-en` deriva de OpenAI Whisper base.en y `kokoro-en-v1-int8` de Kokoro 1.0) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se declara un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ONNX) para ambos paquetes de voz |
| Idiomas soportados | Ingles (`en`) unicamente; el pack de reconocimiento es solo en ingles |
| Licencia | `spum-artifact-licenses` (licencia de artefactos, con licencias separadas por modelo descritas en `LICENSES.md`); no es una licencia unica para todo el repositorio |
| Formato de pesos | ONNX (int8); el repositorio contiene ademas binarios `.tar.gz`, `.dmg` y `.deb` |
| Tamano del repositorio | 0,4 GB |
| Tarea declarada (pipeline) | text-to-speech (con reconocimiento de voz incluido como paquete adicional) |
| Plataformas | macOS arm64 (firmado y notarizado), Ubuntu 22.04 x86_64 (probado), archivo portable Linux x86_64 |
| Runtime | Nativo, sin Python; CPU y CUDA en Ubuntu, runtime nativo de voz en macOS |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura propia ni proceso de entrenamiento. Los dos modelos de voz son conversiones a ONNX int8 de modelos preentrenados de terceros: OpenAI Whisper base.en para reconocimiento y Kokoro 1.0 para sintesis. La model card indica que Neuroscape no reclama haber entrenado los modelos fundacionales upstream, y que los pesos de Maya (usados en la comparativa de voz) no se incluyen y se ejecutan mediante un worker remoto configurado aparte.

La innovacion tecnica del paquete no esta en los modelos sino en la infraestructura: runtime nativo sin Python, firma Developer ID y notarizacion de Apple, paquete Debian probado en Ubuntu 22.04 con GUI GTK, verificacion de integridad por SHA256, ejecucion remota sobre SSH con known hosts verificados (`spum remote --host HOST --engine PATH -- COMMAND ARGS`) y un parser numerico determinista para calculos de laboratorio. La sintesis produce WAV mono a 24 kHz y comprueba la cobertura de pronunciacion antes de generar audio. Las transcripciones usan temporizacion por ventana de reconocimiento, no alineamiento a nivel de palabra.

## Capacidades

- Reconocimiento de voz en ingles mediante `whisper-base-en` (Whisper base.en int8), con salida JSON y fichero de transcripcion (`spum transcribe recording.wav --json --output transcript.json`).
- Sintesis de voz en ingles mediante `kokoro-en-v1-int8`, con tres voces expuestas: `af_heart`, `af_alloy` y `am_adam`; salida WAV mono 24 kHz.
- Calculo numerico determinista (`spum calculate`): expresiones numericas, SNR de fluorescencia y throughput de matrices de microcamaras, con revision de entradas y unidades y registro de auditoria.
- Renderizado de ecuaciones con MathJax offline en la app de macOS.
- Ejecucion remota de motores existentes por SSH sobre red privada.
- Continuacion musical piano/MIDI bajo el nombre Spum Afterglow (CLI `spum music`).
- Gestion de modelos: catalogo, descarga y verificacion (`spum models catalog`, `download`, `verify`).
- Entrada de imagen: solo en macOS (no disponible en la release de Ubuntu).
- No soporta tool calling, function calling ni razonamiento multi-paso de un LLM; no hay modo thinking, vision general ni audio bidireccional mas alla de ASR/TTS.
- No se usa microfono, API remota de voz ni clonacion de voz.

## Casos de uso

- Transcripcion de notas de laboratorio en ingles: `spum transcribe` convierte grabaciones WAV en JSON con marcas temporales por ventana, adecuado para documentar sesiones junto al instrumento sin enviar audio a la nube.
- Dictado de resultados experimentales en un equipo aislado: el runtime nativo sin Python y la inferencia local en CPU o CUDA permiten operar en redes privadas o air-gapped donde no se permite una API remota.
- Avisos hablados en estaciones de instrumentacion: `spum speak --text "The scanner is ready." --voice af_heart` genera WAV mono 24 kHz para mensajes de estado del equipo.
- Calculo reproducible de metricas de imagen: `spum calculate` evalua expresiones de SNR de fluorescencia y throughput de matrices de microcamaras con registro de auditoria, util para verificar calculos antes de publicarlos.
- Despliegue en escritorios Ubuntu de laboratorio: el `.deb` con GUI GTK y soporte CPU/CUDA se instala con `apt` y ofrece controles de voz en ingles sin dependencias Python.
- Ejecucion de motores pesados en un servidor remoto: `spum remote` lanza un motor existente sobre SSH con known hosts verificados, manteniendo los datos en la red privada configurada.
- Generacion de material musical o de continuacion MIDI: el CLI `spum music` (Spum Afterglow) sirve para prototipos de continuacion de piano en el mismo entorno local.
- Integracion en pipelines de verificacion: los hashes SHA256 y las comprobaciones funcionales registradas permiten validar artefactos antes de desplegarlos en estaciones de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER) en la informacion disponible. La unica evaluacion declarada son comprobaciones funcionales: tres grabaciones de referencia con 77 palabras normalizadas y 3 diferencias de palabra, y tres frases sintetizadas que produjeron audio finito y no silencioso, recuperadas por roundtrip ASR. La propia model card advierte que estas pruebas no constituyen un benchmark de precision general ni un estudio perceptivo independiente, y que no establecen validez clinica ni diagnostico. Tambien se mencionan 62 comprobaciones numericas en macOS y Ubuntu, arranque del paquete/GUI en Ubuntu, inferencia CUDA en H200, firma Developer ID y notarizacion de Apple.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano de los modelos (Whisper base.en int8 y Kokoro 1.0 int8) la huella es reducida, pero el repositorio no publica cifras.
- GPU: se reporta inferencia CUDA probada en NVIDIA H200; en Ubuntu se soporta CPU y CUDA.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU consumer; no disponible.
- macOS: releases para Apple silicon (arm64) con runtime nativo de voz y app notarizada; la entrada de imagen es exclusiva de macOS.
- Ubuntu: paquete `.deb` x86_64 probado en Ubuntu 22.04, con ventana GTK y controles de voz en ingles.
- Despliegue: CLI nativa (`spum`), instalador `curl -fsSL https://spum.si/install.sh | sh`, Homebrew (`brew install vinayapathak/spum/spum`) y paquete `.deb`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spum (`whisper-base-en` + `kokoro-en-v1-int8`) | No disponible | No disponible | ASR + TTS en ingles, empaquetado local | `spum-artifact-licenses` con licencias por componente | macOS arm64 y Ubuntu x86_64, binarios firmados |
| OpenAI Whisper base.en | No disponible en la informacion | No disponible | ASR multilingue (base.en solo ingles) | Licencia MIT (upstream, segun conocimiento general; no verificada en la informacion) | Pesos abiertos en multiples formatos |
| Kokoro 1.0 | No disponible en la informacion | No disponible | TTS | Licencia upstream (no verificada en la informacion) | Pesos abiertos |
| eSpeak NG | No disponible | No aplica | TTS | No disponible en la informacion | Incluido en la comparativa de voz de Spum |

La comparativa de voz publicada por Spum incluye parametros, audio y comprobaciones ASR frente a Maya, Kokoro y eSpeak NG, pero los datos concretos no se reproducen en la informacion disponible.

## Limitaciones y advertencias

- El pack de reconocimiento es exclusivamente en ingles; no hay soporte multilingue declarado.
- Las comprobaciones funcionales son minimas (77 palabras, 3 frases) y no validan precision general, WER ni calidad perceptiva.
- La model card advierte que las demostraciones no establecen validez de transcripcion clinica ni diagnostico.
- Las transcripciones usan temporizacion por ventana de reconocimiento, no alineamiento por palabra, lo que limita casos que requieran marcas precisas.
- La licencia `spum-artifact-licenses` no es una licencia unica: cada modelo tiene su propia licencia en `LICENSES.md`; es necesario revisarla antes de uso comercial.
- No hay clonacion de voz, microfono ni API remota de voz; la sintesis se limita a tres voces fijas.
- La entrada de imagen es solo macOS; no hay app iPhone publicada ni probada fisicamente.
- La ejecucion remota requiere known hosts verificados y una red privada configurada; no es inferencia en el Mac.
- Los pesos de Maya no se incluyen y requieren un worker remoto separado; no se reclama backend nativo ni aceleracion de kernel para Maya.
- Riesgo de sesgos y alucinacion: no evaluado en la informacion disponible; al tratarse de ASR/TTS, el riesgo principal es error de transcripcion y pronunciacion, no generacion factual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vinayapathak/spum
- Licencias de artefactos: https://huggingface.co/vinayapathak/spum/blob/main/LICENSES.md
- Sitio web: https://spum.si/
- Documentacion: https://spum.si/spum/docs/
- Guia de voz: https://spum.si/spum/docs/speech/
- Whitepaper: https://spum.si/spum/whitepaper/spum-whitepaper.pdf
- Guia de Ubuntu: https://spum.si/spum/docs/ubuntu/
- Comprobaciones de release Linux: https://huggingface.co/vinayapathak/spum/blob/main/LINUX_TEST_RESULTS.json
- Hashes SHA256: https://huggingface.co/vinayapathak/spum/blob/main/SHA256SUMS.txt
- Ejemplo de razonamiento: https://spum.si/spum/reasoning/
- Benchmarks de voz y muestras ciegas: https://spum.si/spum/voice-benchmarks/
- Guia de matematicas: https://spum.si/spum/docs/maths/
- Guia de SSH: https://spum.si/spum/docs/reasoning/
- Instalador: https://spum.si/install.sh
