# StanislawM/MiniCPM-o-5_5-Polish-TTS

## Resumen
MiniCPM-o 5.5 Polish TTS es una adaptación del módulo Talker `MiniCPMTTS` (~391,6 M de parámetros activos) del modelo multimodal `openbmb/MiniCPM-o-5_5`, orientada a la síntesis de voz en polaco. Lo publica el usuario StanislawM en Hugging Face como pesos cuantizados en formato GGUF, pensados para un reemplazo directo ("drop-in") en el ecosistema `llama.cpp-omni` sobre Apple Silicon o GPU.

El problema que resuelve es concreto: el modelo base apenas sintetiza polaco correctamente (CER de 91,59 % en el conjunto PL-Core), y esta adaptación reduce ese error a 9,93 % manteniendo la retención de inglés y chino. Resulta relevante porque demuestra que se puede especializar un módulo TTS de un modelo full-duplex sin degradar las capacidades multilingües del sistema completo, y con una cadena de datos íntegramente compatible con Apache-2.0.

La ficha describe únicamente la adaptación TTS; el LLM y el codificador `token2wav` originales se distribuyen por separado en `openbmb/MiniCPM-o-5_5-gguf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Módulo Talker TTS (`MiniCPMTTS`) del modelo multimodal MiniCPM-o 5.5, para inferencia full-duplex |
| Parametros totales | no disponible (la model card solo indica ~391,6 M de parámetros activos en el módulo Talker) |
| Parametros activos | ~391,6 M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (GGUF) en el repositorio; no se documentan otras variantes |
| Idiomas soportados | pl, en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`MiniCPM-o-5_5-tts-F16.gguf`, `MiniCPM-o-5_5-projector-F16.gguf`) |

## Arquitectura y entrenamiento
La adaptación sustituye dos artefactos del modelo base: el módulo TTS (`tts/MiniCPM-o-5_5-tts-F16.gguf`) y el proyector (`tts/MiniCPM-o-5_5-projector-F16.gguf`), que deben reemplazarse siempre en pareja junto con los pesos LLM y `token2wav-gguf` oficiales de `openbmb/MiniCPM-o-5_5-gguf`. El módulo Talker tiene ~391,6 M de parámetros activos y forma parte del pipeline full-duplex de MiniCPM-o, que permite entradas y salidas de voz simultáneas.

El ajuste fino se realizó exclusivamente con corpus compatibles con Apache-2.0: `espnet/yodas-granary` (CC-BY-3.0), `Common Voice 26 PL` (CC0-1.0), `ylacombe/cml-tts` (CC-BY-4.0) y `google/fleurs-r` (CC-BY-4.0), más anclas de retención en inglés y chino (`libritts_r_filtered`, `fleurs-r ZH` y `sn85-dub-train-zh-aishell3`, Apache-2.0). La evaluación se hizo con un verificador ASR externo (`CohereLabs/cohere-transcribe-2.0-nano`, 450 M) sobre el conjunto de test Głosinator sin fuga de datos. No se documenta en la información disponible si hubo RLHF, DPO ni detalles de la función de pérdida.

## Capacidades
- Síntesis de voz en polaco con cobertura de diacríticos y sibilantes (evaluada en el subconjunto PL-Hard25).
- Retención razonable de la síntesis en inglés y chino tras el ajuste.
- Streaming: evaluación específica de CER en modo streaming (PL-Hard15, 11,50 %).
- Integración en modo full-duplex dentro del pipeline MiniCPM-o, con reemplazo directo de pesos GGUF.
- Compatibilidad con `llama.cpp-omni` en Apple Silicon y GPU.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento: el artefacto es únicamente el módulo de voz.

## Casos de uso
- Asistentes de voz en polaco sobre Mac con Apple Silicon: sustituyendo los dos GGUF en una instalación existente de `llama.cpp-omni`, se obtiene síntesis en polaco con CER del 9,93 % sin cambiar el pipeline.
- Atención al cliente en polaco: el pipeline full-duplex de MiniCPM-o permite conversaciones de voz con interrupción simultánea, y el módulo TTS adaptado evita la degradación severa del modelo base en ese idioma.
- Lectura de contenidos en pantalla (accesibilidad): generación de voz para textos en polaco con diacríticos y sibilantes, cubriendo el caso de mayor error en el modelo base (PL-Hard25 pasa de 220,06 % a 19,77 % de WER).
- Sistemas de doblaje o locución de baja latencia en streaming: el modelo está evaluado en modo streaming (CER de 11,50 %), adecuado para producción de audio por fragmentos.
- Prototipado de agentes de voz multilingües pl/en/zh: permite atender usuarios polacos sin desplegar un TTS dedicado adicional, manteniendo el inglés y el chino dentro del mismo sistema.
- Investigación sobre especialización de módulos TTS: la cadena de datos totalmente abierta (CC0/CC-BY/Apache-2.0) y la metodología de retención de idiomas sirven como referencia reproducible para adaptar Talker a otros idiomas.

## Benchmarks y rendimiento

Evaluación con verificador ASR externo (`CohereLabs/cohere-transcribe-2.0-nano`, 450 M) sobre el test Głosinator sin fuga de datos:

| Conjunto | MiniCPM-o 5.5 base | Adaptación (f1_pilot_v1, paso 1077) |
|---|---|---|
| PL-Core CER / WER | 91,59 % / 162,95 % | 9,93 % / 16,91 % |
| PL-Hard25 CER / WER | 93,54 % / 220,06 % | 10,28 % / 19,77 % |
| PL-Hard15 streaming CER | no disponible | 11,50 % |
| Retención EN WER | 2,69 % | 2,09 % |
| Retención ZH CER | 0,58 % | 2,12 % |

## Requisitos de hardware
- El repositorio ocupa 8,4 GB en total, pero la información disponible no desglosa el tamaño de los dos GGUF por separado; solo se documenta el módulo Talker (~391,6 M de parámetros activos), lo que orienta a un consumo modesto para ese componente.
- VRAM/RAM estimada para inferencia: no disponible de forma desglosada; los pesos se publican en F16.
- Se indica compatibilidad con Apple Silicon y GPU, pero no se listan modelos concretos (A100, H100, RTX 4090, etc.).
- Debe desplegarse junto a los pesos LLM y `token2wav-gguf` oficiales de `openbmb/MiniCPM-o-5_5-gguf`, así que el requisito real lo marca el conjunto del sistema MiniCPM-o 5.5, no solo el módulo TTS.
- Opción de despliegue documentada: `llama.cpp-omni`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 Polish TTS (esta ficha) | Módulo TTS para MiniCPM-o 5.5 | ~391,6 M activos (Talker) | pl, en, zh | Apache-2.0 | Hugging Face, GGUF |
| `openbmb/MiniCPM-o-5_5` (base) | Modelo multimodal con TTS | no disponible | pl (degradado), en, zh | Apache-2.0 | Hugging Face |
| TTS dedicado en polaco (p. ej. pipelines estilo VITS o XTTS) | TTS independiente | no disponible | pl y otros | variable (normalmente copyleft o comercial restringido) | no disponible en la información recogida |

La comparativa con alternativas externas no puede cuantificarse: la información disponible solo documenta dentro del propio modelo base, donde la mejora en CER de polaco pasa de 91,59 % a 9,93 %.

## Limitaciones y advertencias
- El modelo es solo un módulo TTS: no funciona de forma aislada, requiere emparejarlo con los GGUF LLM y `token2wav` oficiales y reemplazar `tts-F16.gguf` y `projector-F16.gguf` conjuntamente.
- Retención de chino peor que el base: el CER en ZH sube de 0,58 % a 2,12 %. Si el uso principal es chino, esta adaptación introduce una regresión medible.
- Las métricas de calidad se basan en un verificador ASR (CER/WER) y no en evaluaciones MOS o de naturalidad percibida; no hay datos subjetivos de calidad de voz.
- En polaco aún se miden CER de ~10 % y WER de ~17 %, tasas relevantes para dominios con nombres propios, cifras o jerga técnica.
- Sesgos conocidos por género, acento o prosodia: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido textual, pero un TTS puede producir audios mal pronunciados en texto fuera de distribución.
- Licencia Apache-2.0 en pesos y datos de ajuste, por lo que el uso comercial es permisible; deben respetarse igualmente las atribuciones CC-BY de parte de los corpus (YODAS, CML-TTS, FLEURS).
- Es un repositorio recién creado (30/12/2026) con 0 descargas y 1 like; la información sobre validación en producción es escasa.

## Enlaces
- Hugging Face: https://huggingface.co/StanislawM/MiniCPM-o-5_5-Polish-TTS
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Pesos GGUF oficiales: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- Corpus de entrenamiento citados: `espnet/yodas-granary`, `Common Voice 26 PL`, `ylacombe/cml-tts`, `google/fleurs-r`, `libritts_r_filtered`, `sn85-dub-train-zh-aishell3`
- Verificador ASR utilizado: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
