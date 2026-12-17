# soynade-research/Oolel-Speech-Bambara-v0

## Resumen

Oolel-Speech-Bambara-v0 es un modelo de voz a texto de extremo a extremo (speech LLM) para bambara, con transferencia zero-shot a diula, publicado por Soynade Research bajo licencia GNU AGPL-3.0. Combina un encoder acustico `facebook/omniASR-CTC-1B-v2` parcialmente ajustado con un backbone de lenguaje basado en Qwen3-8B (a traves de `soynade-research/wolof-bambara-multilingual-llm-v0`), lo que le permite transcribir, traducir y rechazar audio no vocal en un unico modelo.

El modelo resuelve tres problemas practicos poco cubiertos en lenguas mande: transcripcion con ortografia estandar de Mali (`ɛ, ɔ, ɲ, ŋ`), puntuacion y cambio de codigo bambara-frances; traduccion directa de voz a frances o ingles, incluyendo un modo Speech-CoT que genera transcripcion y traduccion en una sola pasada; y deteccion de audio no vocal con la etiqueta `<NO_SPEECH>` en lugar de alucinar texto sobre silencio, musica o ruido.

Su relevancia actual radica en que encabeza la MALIBA-AI Bambara ASR Leaderboard (puesto 1 de 55 modelos, con 43,93 % WER y 12,61 % CER en un conjunto legal fuera de dominio) y en que es uno de los pocos modelos abiertos con traduccion de voz integrada para lenguas de Africa Occidental. El repositorio ocupa 16,9 GB y el recuento de parametros no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech LLM extremo a extremo: encoder acustico `facebook/omniASR-CTC-1B-v2` (parcialmente ajustado) + backbone de lenguaje `soynade-research/wolof-bambara-multilingual-llm-v0` (basado en `Qwen/Qwen3-8B`) |
| Parametros totales | no disponible (recuento de parametros sin verificar; el encoder base declara 1B y el backbone deriva de Qwen3-8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (diseno orientado a segmentos de 2-18 segundos de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bambara (`bm`), diula (`dyu`, zero-shot), frances (`fr`), ingles (`en`) |
| Licencia | GNU AGPL-3.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un speech LLM que acopla un encoder acustico basado en `facebook/omniASR-CTC-1B-v2`, parcialmente ajustado, con un backbone de lenguaje derivado de Qwen3-8B a traves del modelo intermedio `soynade-research/wolof-bambara-multilingual-llm-v0`. El backbone fue entrenado previamente para wolof y bambara multilingue, lo que aporta cobertura de ortografia mande antes del ajuste de voz.

El ajuste se realizo sobre el dataset `soynade-research/Bambara-Speech-Translation-Data`. La model card no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Las innovaciones tecnicas declaradas son el modo Speech-CoT (generacion conjunta de transcripcion y traduccion en una sola pasada), la supresion de alucinaciones mediante la etiqueta `<NO_SPEECH>` entrenada explicitamente, y la transferencia zero-shot a diula sin datos de ajuste dedicados. Se recomienda `repetition_penalty=1.08` en audio ruidoso o espontaneo para evitar bucles de repeticion.

## Capacidades

- Transcripcion de voz en bambara con ortografia estandar de Mali (`ɛ, ɔ, ɲ, ŋ`) y puntuacion.
- Cambio de codigo bambara-frances de forma natural en la transcripcion.
- Traduccion directa de voz a frances y a ingles, en un paso o mediante Speech-CoT.
- Modo Speech-CoT: devuelve transcripcion y traduccion en una unica pasada con mayor precision.
- Deteccion de audio no vocal: emite `<NO_SPEECH>` ante silencio, musica o ruido de fondo (96,7 % de acierto en un conjunto de prueba dedicado).
- Transferencia zero-shot a diula (Costa de Marfil y Burkina Faso).
- Soporte de audio de 16 kHz mono, idealmente en segmentos de 2 a 18 segundos.
- No se documenta soporte de tool calling, function calling, agentes ni vision.

## Casos de uso

- Subtitulado de contenido audiovisual en bambara: el modelo genera transcripciones puntuadas y permite filtrar los segmentos `<NO_SPEECH>` en pipelines de subtitulado por lotes, evitando subtitulos inventados en pausas o musica.
- Traduccion de voz para medios y ONG: traduccion directa de entrevistas o comunicados hablados en bambara a frances o ingles, sin pasar por una etapa intermedia de texto.
- Accesibilidad y servicios publicos: transcripcion de avisos, consultas o mensajes de voz para personas con discapacidad auditiva o para digitalizar comunicaciones orales en Mali.
- Herramientas comunitarias de preservacion linguistica: recopilacion y transcripcion de corpus orales en bambara y diula para investigacion y archivo.
- Investigacion en ASR de bajos recursos: el modelo sirve como linea base abierta y reproducible (licencia AGPL-3.0, pesos safetensors) para comparar tecnicas de ajuste en lenguas mande.
- Traduccion de campo con cobertura de diula: atencion en contextos de Costa de Marfil y Burkina Faso mediante la transferencia zero-shot, aceptando mayor WER en audio ruidoso.
- Procesamiento por lotes de grabaciones largas: segmentacion previa con VAD en bloques de 5 a 15 segundos y ejecucion del modelo sobre cada bloque, con `repetition_penalty=1.08` en audio espontaneo.

## Benchmarks y rendimiento

Evaluacion ciega en la MALIBA-AI Bambara ASR Leaderboard (500 clips de estudio leidos de la Constitucion de Mali, conjunto legal formal fuera de dominio). Instantanea del 12 de diciembre de 2026:

| Puesto | Modelo | Licencia | WER ↓ | CER ↓ |
|---:|---|---|---:|---:|
| 1 | soynade-research/Oolel-Speech-Bambara-v0 | AGPL-3.0 | 43,93 % | 12,61 % |
| 2 | MALIBA-AI/bambara-asr-v3 | Open Source | 45,73 % | 13,45 % |
| 3 | djelia/asr-v2 | Propietaria | 47,50 % | 13,56 % |
| 4 | RobotsMali/soloba-ctc-0.6b-v3 | Open Source | 46,76 % | 16,02 % |
| 5 | djelia/asr-v1 | Propietaria | 48,56 % | 13,00 % |
| 24 | facebook/mms-1b-all | Open Source | 61,06 % | 14,71 % |
| 26 | meta/omniASR_LLM_7B | Open Source | 62,57 % | 15,08 % |

En un conjunto de prueba separado de audio no vocal (silencio, musica y ruido de fondo), el modelo emite correctamente `<NO_SPEECH>` en el 96,7 % de los clips. La model card advierte que el bambara escrito tiene variaciones legitimas de espaciado y ortografia (por ejemplo `b'a` frente a `bɛ a`), por lo que el WER estricto penaliza transcripciones que oyentes nativos consideran correctas; el CER y las metricas de traduccion reflejan mejor la calidad real. Hay resultados adicionales en `EVALUATION.md` para `nyana-eval`, `Kunkado`, `Bambara-Speech-Translation-Data`, diula zero-shot (`Koumankan4Dyula`), traduccion de voz (chrF++ y BLEU) y rechazo de no-voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio pesa 16,9 GB y el backbone deriva de Qwen3-8B, pero no se confirma el tamano efectivo ni las cuantizaciones soportadas.
- GPU recomendadas: no disponibles de forma explicita; por el tamano del backbone (familia Qwen3-8B) cabria esperar GPUs de 24 GB o superiores en precision completa, pero es una inferencia no confirmada por el autor.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: libreria `transformers` con el paquete `bambara_speech_translator` (`BambaraSpeechTranslator.from_pretrained`); la model card incluye la etiqueta `text-generation-inference` y `endpoints_compatible`. No se documentan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.
- Requisitos de audio: 16 kHz mono, segmentos de 2 a 18 segundos; para grabaciones largas, segmentar con VAD en bloques de 5 a 15 segundos.

## Comparativa con modelos similares

| Modelo | Licencia | WER (leaderboard) | CER (leaderboard) | Enfoque |
|---|---|---:|---:|---|
| Oolel-Speech-Bambara-v0 | AGPL-3.0 | 43,93 % | 12,61 % | Speech LLM con traduccion integrada y rechazo de no-voz |
| MALIBA-AI/bambara-asr-v3 | Open Source | 45,73 % | 13,45 % | ASR de bambara |
| djelia/asr-v2 | Propietaria | 47,50 % | 13,56 % | ASR de bambara |
| facebook/mms-1b-all | Open Source | 61,06 % | 14,71 % | ASR multilingue (1B) |
| meta/omniASR_LLM_7B | Open Source | 62,57 % | 15,08 % | Speech LLM multilingue (7B) |

Frente a los modelos puramente ASR de la comparativa, Oolel-Speech-Bambara-v0 anade traduccion directa de voz, Speech-CoT y deteccion de no-voz, a costa de una licencia AGPL-3.0 mas restrictiva que las alternativas open source. Los parametros y la longitud de contexto de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados de forma explicita; el entrenamiento se centra en bambara de Mali, con cobertura de diula solo zero-shot.
- Riesgo de alucinacion: mitigado con la etiqueta `<NO_SPEECH>` (96,7 % de acierto en el conjunto de no-voz), pero en audio ruidoso o espontaneo pueden aparecer bucles de repeticion; se recomienda `repetition_penalty=1.08`.
- Limitaciones de contexto e idioma: disenado para segmentos de hasta unos 18 segundos; el audio largo debe segmentarse con VAD. El WER en diula es alto en clips ruidosos y con convenciones ortograficas regionales de Costa de Marfil y Burkina Faso; hay datos dedicados de diula previstos para versiones futuras.
- Restricciones de licencia: GNU AGPL-3.0, con obligaciones de copyleft que afectan al uso comercial y a la distribucion de servicios derivados. Los componentes base (Qwen3-8B y omniASR-CTC-1B-v2) son Apache 2.0 y la atribucion se conserva en `NOTICE`.
- Caveats para produccion: no usar en entornos medicos, legales, financieros o de emergencia sin revision humana. El WER estricto penaliza variaciones ortograficas legitimas del bambara; evaluar con CER y metricas de traduccion.
- El recuento de parametros del repositorio no esta verificado; no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soynade-research/Oolel-Speech-Bambara-v0
- Modelo base de lenguaje: https://huggingface.co/soynade-research/wolof-bambara-multilingual-llm-v0
- Encoder acustico: https://huggingface.co/facebook/omniASR-CTC-1B-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/soynade-research/Bambara-Speech-Translation-Data
- MALIBA-AI Bambara ASR Leaderboard: https://huggingface.co/spaces/MALIBA-AI/bambara-asr-leaderboard
- Blog de lanzamiento: https://soynade.ai/research/oolel-bambara-speech-and-multilingual-llm
- Informe completo de benchmarks: EVALUATION.md (en el repositorio del modelo)
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.en.html
