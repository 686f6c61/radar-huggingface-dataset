# OpenVINO/Kokoro-82M-int4-gq-ov

## Resumen

Kokoro-82M-int4-gq-ov es la conversion a formato OpenVINO IR del modelo de sintesis de voz Kokoro-82M, desarrollado originalmente por hexgrad y empaquetado por el equipo OpenVINO de Intel. El modelo original es un sistema text-to-speech (TTS) de 82 millones de parametros, disenado para generar audio de voz de alta calidad con un coste computacional muy reducido. Esta variante aplica compresion de pesos a INT4 simetrico con cuantizacion por grupos, lo que reduce drasticamente el tamano del repo (0,1 GB) y permite ejecutar inferencia sobre la NPU integrada en los procesadores Intel Core Ultra Series 3 y Core Series 3.

La relevancia de esta ficha radica en que demuestra como un modelo TTS pequeno puede desplegarse en hardware de consumo con aceleracion NPU, sin GPU dedicada y con un runtime estandar (OpenVINO 2026.5.1 o superior). El modelo base Kokoro-82M es conocido en la comunidad por ofrecer una relacion calidad-tamano muy competitiva frente a sistemas TTS mucho mas grandes, y esta version cuantizada facilita su integracion en aplicaciones de escritorio, asistentes locales y pipelines de generacion de audio en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; arquitectura del modelo base Kokoro-82M no detallada en la informacion proporcionada) |
| Parametros totales | 82 millones (modelo base Kokoro-82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 simetrico (INT4_SYM), ratio 1.0, group_size 128, mediante NNCF |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Kokoro-82M ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el proceso de conversion y compresion: el modelo original se transforma a OpenVINO IR y se le aplica compresion de pesos con `nncf.compress_weights` en modo INT4_SYM con ratio 1.0 y group_size 128. Esta cuantizacion por grupos de 128 elementos busca mantener la fidelidad de la sintesis mientras reduce el peso del modelo a aproximadamente 0,1 GB.

El modelo esta optimizado especificamente para inferencia en NPU mediante el runtime OpenVINO 2026.5.1 y el pipeline `Text2SpeechPipeline` de OpenVINO GenAI. La inferencia requiere proporcionar un speaker embedding (por ejemplo, el archivo `voices/af_heart.bin` incluido en el repo) y un codigo de idioma (por ejemplo, `en-us`). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal en la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles.
- Generacion de audio en formato de onda (samplerate devuelto por el pipeline) que puede guardarse como WAV mediante `soundfile`.
- Soporte de multiples voces mediante speaker embeddings externos (el repo incluye al menos `af_heart.bin`).
- Ejecucion acelerada en NPU de Intel Core Ultra Series 3 y Core Series 3.
- Integracion con OpenVINO GenAI mediante `Text2SpeechPipeline`.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento, al tratarse de un modelo TTS puro.

## Casos de uso

- Asistentes de voz locales en PC: el modelo puede ejecutarse en la NPU integrada de portatiles con Intel Core Ultra Series 3, permitiendo sintesis de voz en tiempo real sin GPU dedicada ni conexion a la nube, lo que es adecuado para aplicaciones de privacidad y baja latencia.
- Lectura de notificaciones y accesibilidad: integracion en sistemas operativos o aplicaciones de escritorio para leer en voz alta correos, mensajes o contenido de pantalla, aprovechando el reducido tamano del modelo (0,1 GB) y su bajo consumo.
- Generacion de audio para contenidos: produccion de narraciones para videos, podcasts o audiolibros en ingles donde se requiera un modelo ligero que pueda ejecutarse en hardware de consumo.
- Prototipado de interfaces conversacionales: desarrollo de chatbots o asistentes con salida de voz en entornos de desarrollo sobre Windows con NPU Intel, usando OpenVINO GenAI como runtime.
- Sistemas embebidos y edge computing: despliegue en dispositivos con Intel Core Series 3 donde no hay GPU pero si NPU, para aplicaciones de kiosco, domotica o automocion.
- Pipelines de generacion de audio por lotes: sintesis de multiples fragmentos de texto en servidores o estaciones de trabajo con CPU/NPU Intel, aprovechando la cuantizacion INT4 para reducir el uso de memoria.
- Educacion y aprendizaje de idiomas: generacion de pronunciaciones en ingles con distintas voces (speaker embeddings) para aplicaciones de practica auditiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado a INT4 y pesar aproximadamente 0,1 GB en disco, el modelo cabe holgadamente en memoria de NPU o RAM del sistema; no se proporcionan cifras exactas de VRAM.
- GPU recomendadas: no se documentan GPU; el modelo esta optimizado para NPU de Intel Core Ultra Series 3 y Core Series 3.
- Cabe en consumer GPU: no se especifica; el enfoque principal es NPU integrada, no GPU dedicada.
- Opciones de despliegue: OpenVINO GenAI (`openvino-genai`) con `Text2SpeechPipeline` sobre dispositivo `"NPU"`; runtime OpenVINO 2026.5.1 como requisito base.
- Sistema operativo y drivers: Windows con Intel NPU Driver 32.0.100.4023 como requisito base.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kokoro-82M-int4-gq-ov | 82 M | no disponible | Apache 2.0 | OpenVINO IR (INT4) | Optimizado para NPU Intel; solo ingles |
| hexgrad/Kokoro-82M | 82 M | no disponible | Apache 2.0 | no disponible | Modelo base original sin cuantizar |
| Otros modelos TTS de 80-100 M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La unica comparativa directa disponible es con el modelo base Kokoro-82M, del que esta variante es una conversion cuantizada a INT4 y optimizada para NPU. No se proporcionan datos de benchmarks ni de otros modelos TTS comparables.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay soporte multilingue documentado.
- El modelo esta optimizado para NPU Intel Core Ultra Series 3 y Core Series 3; su funcionamiento en otras plataformas o con versiones anteriores de OpenVINO no esta garantizado.
- Requiere OpenVINO 2026.5.1 como version minima y, en Windows, el driver Intel NPU 32.0.100.4023 como requisito base.
- La cuantizacion INT4 puede introducir degradacion en la calidad de la sintesis respecto al modelo original en precision completa; no se proporcionan metricas de calidad (MOS u otras).
- El rendimiento puede variar segun la configuracion de runtime, plataforma y driver, tal como advierte la model card.
- No se documentan sesgos conocidos ni riesgo de alucinacion especifico en la informacion proporcionada; se remite a la model card del modelo original para limitaciones adicionales.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia y terminos del modelo base Kokoro-82M.
- Al ser un modelo TTS, no ofrece capacidades de razonamiento, codigo, vision ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/Kokoro-82M-int4-gq-ov
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Licencia del modelo base: https://huggingface.co/hexgrad/Kokoro-82M/blob/main/LICENSE
- Documentacion OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF (compresion de pesos): https://github.com/openvinotoolkit/nncf
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia con GenAI en NPU: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- OpenVINO Notebooks (ejemplos Kokoro-82M): https://openvinotoolkit.github.io/openvino_notebooks/?search=Kokoro-82M
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
