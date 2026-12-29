# vladb991/voxtral-mini-4b-realtime-iphone

## Resumen

`vladb991/voxtral-mini-4b-realtime-iphone` es una variante derivada (finetune) del modelo de reconocimiento automático del habla `mistralai/Voxtral-Mini-4B-Realtime-2602`, publicada por el usuario vladb991 en Hugging Face. Se trata de un modelo de ASR en streaming orientado a la transcripción de audio en tiempo real, adaptado para ejecutarse en entornos Apple mediante Metal y empaquetado para dispositivos iOS. El repositorio ocupa 1,5 GB, lo que indica pesos podados y cuantizados respecto al modelo base de 4B parámetros.

La relevancia de esta ficha radica en que el modelo base proviene de Mistral AI y está diseñado específicamente para ASR en streaming de baja latencia, una categoría con pocas opciones open source de calidad comparable. Esta variante concreta añade optimizaciones de despliegue en iPhone, pero es un artefacto de terceros con un solo "like" y cero descargas, por lo que debe tratarse como una publicación experimental y no como un lanzamiento oficial.

La licencia declarada es Apache 2.0, aunque el acceso al repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de `mistralai/Voxtral-Mini-4B-Realtime-2602`; tarea de automatic-speech-recognition en streaming) |
| Parametros totales | no disponible (el identificador sugiere ~4B en el modelo base; el repo ocupa 1,5 GB tras poda y cuantizacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona pesos "quantized", sin indicar el esquema) |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 1,5 GB; runtime orientado a Metal/iOS) |

## Arquitectura y entrenamiento

No se dispone de la model card extendida ni de documentación técnica en la información proporcionada. El modelo es un finetune del checkpoint `mistralai/Voxtral-Mini-4B-Realtime-2602`, que por su nomenclatura corresponde a la familia Voxtral de Mistral AI para ASR en tiempo real, con un tamaño de referencia de 4B parámetros. La variante publicada por vladb991 está etiquetada como "pruned" y "quantized", y se orienta a ejecución con Metal (Apple) y despliegue en iOS, lo que implica recortes de tamaño respecto al original.

La información disponible no permite confirmar detalles de arquitectura, composición del dataset de entrenamiento, número de tokens, técnicas de alineación (RLHF, DPO) ni si el finetune se realizó sobre datos de alemán o si simplemente hereda ese idioma del checkpoint base. Todos estos extremos deben verificarse en la model card del repo original de Mistral una vez aceptadas las condiciones de acceso.

## Capacidades

- Reconocimiento automático del habla (ASR) en modo streaming, según los tags `automatic-speech-recognition` y `streaming`.
- Transcripción en alemán (`de`), único idioma declarado.
- Ejecución optimizada para hardware Apple mediante Metal y empaquetado para entorno iOS.
- Inferencia en dispositivo con pesos podados y cuantizados, reduciendo el requisito de memoria respecto al modelo de 4B completo.
- Cuantización y poda aplicadas sobre el checkpoint base `Voxtral-Mini-4B-Realtime-2602`.
- No se indican capacidades de traducción, diarización de hablantes, tool calling, razonamiento o visión en la información proporcionada.

## Casos de uso

- Transcripción en directo en dispositivos iPhone: el modelo, con empaquetado iOS y ejecución Metal, permitiría capturar audio del micrófono y generar texto incremental sin enviar datos a servidores, lo que resulta adecuado para aplicación de notas de voz con privacidad por diseño.
- Subtitulado local de contenido audiovisual en alemán: la naturaleza en streaming del modelo base lo hace apto para generar subtítulos al vuelo a partir de un flujo de audio, integrándolo en aplicaciones de accesibilidad sin backend cloud.
- Asistentes de voz offline en alemán: al ejecutarse en dispositivo, se puede incrustar en apps de notas, recordatorios o dictado para dictar texto en tiempo real sin latencia de red.
- Preprocesado de audio en pipelines móviles: captura de llamadas o reuniones en un iPhone con transcripción local que luego se sube sincronizada a un servidor, reduciendo ancho de banda y coste de cómputo remoto.
- Prototipado de ASR en Metal: sirve como referencia para desarrolladores que quieran portar el checkpoint Voxtral a otros dispositivos Apple (Mac con Apple Silicon) usando el mismo flujo de cuantización y poda.
- Pruebas de ASR de baja latencia en investigación: al ser un finetune cuantizado del checkpoint base, permite experimentar con presupuestos de memoria reducidos para evaluar el impacto de la cuantización en la precisión de transcripción en alemán, aunque no se publican métricas.
- Aplicaciones de dictado en entornos con conectividad intermitente: al no depender de red, es desplegable en contextos de campo donde la transcripción debe ejecutarse localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,5 GB en disco; el consumo real de memoria en inferencia no está documentado.
- GPU/SoC recomendados: hardware Apple con soporte Metal, en particular dispositivos iPhone modernos con Neural Engine y GPU integrada, según los tags `metal` e `ios`.
- Compatibilidad con GPU de consumo: no está confirmada para GPUs NVIDIA/AMD; el empaquetado está orientado a Apple.
- Opciones de despliegue: no se especifican servidores de inferencia estándar (vLLM, TGI, llama.cpp, Ollama) en la información proporcionada; el tag `ios` y `metal` sugiere runtime propio sobre Core ML o Metal.
- Latencia y throughput: no disponibles; el nombre "realtime" indica que el modelo base está diseñado para streaming de baja latencia, pero no se aportan cifras para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vladb991/voxtral-mini-4b-realtime-iphone | no disponible (base ~4B) | no disponible | no disponible | Apache 2.0 | Gated, 0 descargas |
| mistralai/Voxtral-Mini-4B-Realtime-2602 (base) | ~4B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Checkpoint oficial de Mistral en HF |
| Otros modelos ASR streaming open source (p.ej. Whisper en variantes de streaming) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, dado que la información proporcionada no detalla alternativas concretas con cifras verificables.

## Limitaciones y advertencias

- Artefacto de terceros: la publicación corresponde a un usuario individual (vladb991), no a Mistral AI, con 0 descargas y 1 "like"; debe validarse antes de producción.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que puede limitar la automatización de pipelines de descarga y despliegue.
- Idioma único: solo alemán (`de`); no apto para transcripción en castellano ni otros idiomas sin verificación previa.
- No hay documentación de arquitectura, entrenamiento, dataset ni métricas de precisión para la variante podada y cuantizada, por lo que el impacto en WER de la cuantización es desconocido.
- Riesgo de alucinación y errores de transcripción típico de modelos ASR, mayor en audio con ruido, acentos o solapamiento de hablantes; no hay evaluaciones publicadas que lo cuantifiquen.
- Poda y cuantización pueden degradar el rendimiento respecto al modelo base; la magnitud no está documentada.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado conviene verificar que la licencia del checkpoint base (`mistralai/Voxtral-Mini-4B-Realtime-2602`) sea compatible antes de explotaciones comerciales.
- Ausencia de benchmarks y de soporte de runtimes estándar (vLLM, llama.cpp) complica la integración en infraestructura existente.

## Enlaces

- Hugging Face: https://huggingface.co/vladb991/voxtral-mini-4b-realtime-iphone
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
