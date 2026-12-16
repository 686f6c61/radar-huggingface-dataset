# ProfDoof101/livecap-sherpa-onnx

## Resumen

`ProfDoof101/livecap-sherpa-onnx` no es un modelo de lenguaje, sino un repositorio espejo de artefactos de voz (síntesis de habla y detección de actividad vocal) que el proyecto livecap descarga en tiempo de ejecución. El autor, ProfDoof101, lo mantiene porque los assets de las releases de GitHub pueden sobrescribirse en el mismo sitio, mientras que livecap fija el SHA-256 de cada fichero y el commit del repositorio para garantizar reproducibilidad. El contenido se genera automáticamente con `tools/voice-catalog -- mirror` desde el repositorio `github.com/ProfDoof/livecap`.

El repositorio agrupa dos tipos de artefactos: `silero_vad.onnx`, el detector de actividad vocal Silero bajo licencia MIT, y un directorio `piper/` con voces Piper empaquetadas por sherpa-onnx junto con `espeak-ng-data`. Cada archivo de voz es un modelo TTS en formato ONNX con su propia model card y su propia licencia, de modo que la licencia global del repositorio es una agregación heterogénea ("several") que debe revisarse voz por voz.

Su relevancia práctica es acotada pero concreta: sirve como catálogo reproducible de voces TTS y VAD para aplicaciones de voz en local (asistentes, transcripción con segmentación, lectura de texto), con especial presencia de voces en catalán, checo, galés, danés, alemán, griego e inglés. El tamaño del repositorio es de 7,3 GB, con 60 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un transformer generativo: VAD neuronal (Silero VAD) y modelos TTS Piper (VITS) exportados a ONNX |
| Parametros totales | No disponible (no se publican recuentos por voz) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (TTS y VAD no tienen ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible; los ficheros se distribuyen ya en ONNX (Piper en variantes low, medium, x_low y high según la voz) |
| Idiomas soportados | Catalan (ES), checo, gales, danes, aleman, griego, ingles (GB y US); la lista completa de voces no esta disponible en la informacion proporcionada |
| Licencia | "several" (agregacion): Silero VAD MIT; cada voz Piper con su licencia propia (CC0-1.0, CC-BY, CC-BY-SA, CC-BY-NC-SA, Mycroft-non-commercial, public-domain) |
| Formato de pesos | ONNX (`.onnx`), con `espeak-ng-data` para la fonemizacion |
| Libreria / runtime | piper, sherpa-onnx |
| Tamano del repositorio | 7,3 GB |
| Pipeline declarado | text-to-speech |

## Arquitectura y entrenamiento

El repositorio no entrena nada: empaqueta artefactos de terceros. Por un lado incluye `silero_vad.onnx`, el detector de actividad vocal de Silero, que es una red neuronal ligera que clasifica tramas de audio como voz o no voz y se usa habitualmente para segmentar audio antes de ASR o para activar un asistente por voz. Por otro lado incluye las voces Piper, que son modelos VITS (texto a espectrograma y vocoder neuronal) exportados a ONNX y ejecutados por el runtime de Piper o por sherpa-onnx.

La innovacion relevante aquí no es algorítmica, sino de ingeniería de distribución: el catálogo se genera de forma determinista y se fija por hash SHA-256 y por commit, de modo que una aplicación puede verificar que la voz o el VAD descargado es exactamente el esperado. Además, las voces se empaquetan con `espeak-ng-data`, lo que permite fonemizar texto en los idiomas soportados sin depender de recursos externos. No se dispone de datos sobre tokens de entrenamiento, composición de datasets ni procesos de RLHF o DPO, porque cada voz proviene de un entrenamiento distinto y ajeno a este repositorio.

## Capacidades

- Sintesis de voz (text-to-speech) offline mediante voces Piper en formato ONNX, ejecutables con sherpa-onnx o con el runtime de Piper.
- Deteccion de actividad vocal (VAD) con Silero VAD para segmentar audio y filtrar silencios.
- Fonemizacion multilingue mediante `espeak-ng-data` incluido en los paquetes de voz.
- Varias calidades de voz por idioma: variantes `x_low`, `low`, `medium` y `high`, que permiten intercambiar calidad por velocidad y tamano.
- Voces especificas por variante dialectal: ingles de Reino Unido (alan, alba, aru, cori, northern_english_male, semaine, southern_english_female, vctk) e ingles de Estados Unidos (hfc_female, hfc_male, joe, kathleen), catalan de Espana (upc_ona, upc_pau), aleman (kerstin, pavoque, thorsten, thorsten_emotional), entre otras.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Lectura de texto en catalan para aplicaciones de accesibilidad: las voces `ca_ES-upc_ona-medium`, `ca_ES-upc_ona-x_low` y `ca_ES-upc_pau-x_low` permiten convertir notificaciones, articulos o menus en audio en catalan de Espana sin depender de servicios en la nube.
- Asistente de voz local con activacion por VAD: `silero_vad.onnx` segmenta el microfono y detecta cuando el usuario empieza y termina de hablar, evitando enviar silencio al reconocedor y reduciendo el consumo en dispositivos embebidos.
- Generacion de audiolibros o boletines en aleman: las voces `de_DE-thorsten-high`, `de_DE-thorsten-medium` y `de_DE-thorsten_emotional-medium` (todas CC0-1.0) permiten sintetizar contenido largo con calidad variable segun el presupuesto de computo.
- Doblaje o locucion en ingles britanico para prototipos: `en_GB-alba-medium`, `en_GB-aru-medium` y `en_GB-vctk-medium` (CC-BY-4.0) cubren distintos registros y permiten elegir timbre sin salir del ecosistema Piper.
- Segmentacion previa a transcripcion (ASR) en pipelines de audio: el VAD de Silero recorta silencios y divide grabaciones largas en turnos, lo que reduce el coste y mejora la precision de los sistemas de reconocimiento posteriores.
- Pruebas de regresion reproducibles en CI: al fijar livecap el SHA-256 de cada fichero y el commit del repositorio, un pipeline puede verificar que la voz o el VAD descargados no han cambiado entre ejecuciones, algo util en tests de audio.
- Sintesis de avisos para dispositivos sin conexion en checo, danes o griego: las voces `cs_CZ-jirka-low`, `da_DK-talesyntese-medium` y `el_GR-rapunzelina-low` permiten generar mensajes hablados en local en equipos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; el repositorio completo ocupa 7,3 GB en disco, pero cada voz individual es un fichero ONNX mucho menor que se carga bajo demanda.
- GPU recomendadas: no se especifican; los modelos Piper y Silero VAD estan disenados para ejecutarse en CPU, por lo que no requieren GPU dedicada.
- Cabe en GPU consumer: si, aunque es innecesario; el caso tipico es ejecucion en CPU, incluidos dispositivos embebidos y Raspberry Pi.
- Opciones de despliegue: sherpa-onnx (runtime nativo y bindings), Piper (runtime de referencia), y cualquier runtime capaz de ejecutar ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefactos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo / repositorio | Tipo | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `ProfDoof101/livecap-sherpa-onnx` | Espejo de voces Piper + Silero VAD | Catalan, checo, gales, danes, aleman, griego, ingles | Agregada ("several"), voz por voz | ONNX | Hugging Face, 60 descargas |
| `rhasspy/piper-voices` | Catalogo original de voces Piper | Multiples idiomas | Voz por voz (CC0, CC-BY, CC-BY-SA, etc.) | ONNX | Hugging Face |
| Silero VAD (release de sherpa-onnx) | Detector de actividad vocal | Independiente del idioma | MIT | ONNX | GitHub / Hugging Face |

La diferencia principal frente a `rhasspy/piper-voices` es que este repositorio es un espejo parcial y verificado por hash, orientado a un consumidor concreto (livecap), no un catalogo general. Frente al VAD original de Silero, el fichero aqui incluido es el mismo artefacto empaquetado en la release `asr-models` de sherpa-onnx. No se dispone de comparativas de calidad subjetiva (MOS) ni de benchmarks objetivos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier ficha que lo trate como LLM es incorrecta.
- Licencia agregada "several": la licencia global del repositorio no es uniforme. Algunas voces son CC0-1.0, pero otras son CC-BY-NC-SA-4.0 (por ejemplo `de_DE-pavoque-low`, `en_US-hfc_female-medium`, `en_US-hfc_male-medium`, `el_GR-rapunzelina-low`) o Mycroft-non-commercial (`en_GB-alan-low`, `en_GB-alan-medium`), lo que restringe el uso comercial. Ademas, una voz entrenada a partir de otra hereda la licencia de la original, segun indica la propia model card.
- Hay que revisar la model card de cada voz antes de usarla en produccion; la tabla del README solo cubre una parte del catalogo (la lista se corta en `en_US-kathleen-low`).
- El repositorio es un espejo mantenido por un tercero para un proyecto concreto; su disponibilidad a largo plazo depende de ProfDoof101 y de livecap.
- La calidad de sintesis varia por voz y por variante (`x_low`, `low`, `medium`, `high`); las variantes `x_low` sacrifican calidad por tamano y velocidad.
- No se dispone de informacion sobre sesgos, alucinacion (no aplica a TTS, pero si a posibles errores de pronunciacion) ni cobertura completa de idiomas.
- El VAD puede producir falsos positivos en audio con ruido de fondo o musica; conviene calibrar umbrales en el entorno real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ProfDoof101/livecap-sherpa-onnx
- Licencia y detalle de voces (README del repo): https://huggingface.co/ProfDoof101/livecap-sherpa-onnx/blob/main/README.md
- Proyecto livecap: https://github.com/ProfDoof/livecap
- Catalogo original de voces Piper: https://huggingface.co/rhasspy/piper-voices
- Model cards de ejemplo: https://huggingface.co/rhasspy/piper-voices/resolve/main/ca/ca_ES/upc_ona/medium/MODEL_CARD y https://huggingface.co/rhasspy/piper-voices/resolve/main/de/de_DE/thorsten/high/MODEL_CARD
