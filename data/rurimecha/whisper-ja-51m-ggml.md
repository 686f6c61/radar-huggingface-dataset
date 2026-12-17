# rurimecha/whisper-ja-51M-ggml

## Resumen

Whisper JA 51M GGML Q4_0 es una cuantización comunitaria en formato GGML del modelo efwkjn/whisper-ja-51M, una adaptación al japonés de la arquitectura Whisper de OpenAI orientada a reconocimiento automático del habla (ASR). El modelo realiza transcripción de voz en japonés a texto en japonés y ha sido convertido y cuantizado a Q4_0 por el usuario rurimecha para su uso con decodificadores compatibles con whisper.cpp.

Con aproximadamente 51 millones de parámetros, es un modelo muy ligero pensado para ejecutarse en hardware modesto, incluso en CPU, con un fichero de pesos de 46.923.710 bytes. Su relevancia radica en ofrecer una alternativa compacta y de bajo coste para transcripción en japonés en entornos con recursos limitados, aunque requiere un decodificador que respete el mapeo de vocabulario específico del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | ~51M (según el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s típica de Whisper) |
| Tipos de cuantizacion | GGML Q4_0 |
| Idiomas soportados | japonés (ja) |
| Licencia | no disponible |
| Formato de pesos | GGML (.bin) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper de OpenAI, un transformer encoder-decoder diseñado para reconocimiento automático del habla. El modelo original efwkjn/whisper-ja-51M fue ajustado (finetune) para japonés, y esta versión es una conversión y cuantización a GGML Q4_0 realizada por la comunidad.

Un detalle técnico destacable es que el vocabulario original de 10.240 tokens fue remapeado a los 51.866 IDs de token de Whisper. Los 41.626 tokens de texto no utilizados quedan marcados como `[RURI_MASKED]` antes del token 50257, y el decodificador debe suprimirlos; un cargador genérico que ignore estas marcas puede producir texto incorrecto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en japonés: convierte audio en japonés a texto en japonés.
- Entrada de audio a 16 kHz mono, con idioma `ja` y tarea `transcribe`.
- Generación de subtítulos en japonés a partir de voz.
- No soporta otros idiomas distintos del japonés.
- No dispone de tool calling, capacidades de agente, visión ni audio más allá de la transcripción.
- No se ha documentado modo de razonamiento ni capacidades multimodales adicionales.

## Casos de uso

- Subtitulado automático de vídeo en japonés: el modelo transcribe pistas de audio a 16 kHz mono y genera subtítulos en japonés, adecuado por su bajo coste computacional para procesar grandes volúmenes de contenido.
- Transcripción de reuniones en japonés: puede ejecutarse en CPU o GPU modesta para convertir grabaciones de reuniones en texto, gracias a sus ~51M de parámetros y su formato GGML optimizado para inferencia ligera.
- Integración en aplicaciones de escritorio o móviles: el tamaño reducido del fichero (46,9 MB) permite empaquetar el modelo en aplicaciones locales con whisper.cpp sin depender de servicios en la nube.
- Procesamiento por lotes en servidores sin GPU: al ser un modelo cuantizado Q4_0, puede desplegarse en entornos de solo CPU para transcripción masiva de archivos de audio en japonés.
- Accesibilidad y dictado por voz: sirve como motor de dictado local en japonés para herramientas de accesibilidad o edición de texto.
- Archivado y búsqueda de contenido audiovisual: transcripción de archivos históricos en japonés para indexación y búsqueda textual, aprovechando la ligereza del modelo para procesar grandes colecciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero cuantizado Q4_0 ocupa 46,9 MB, por lo que la inferencia cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: whisper.cpp con un decodificador compatible que soporte el mapeo de vocabulario y la supresión de tokens `[RURI_MASKED]`; no se indica compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| rurimecha/whisper-ja-51M-ggml | ~51M | no disponible | ja | no disponible | GGML Q4_0 |
| efwkjn/whisper-ja-51M (base) | ~51M | no disponible | ja | no disponible | no disponible |
| Whisper small (OpenAI) | ~244M | 30 s audio | multilingüe | MIT (según OpenAI) | múltiples |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés; no es válido para otros idiomas.
- Requiere un decodificador que suprima los 41.626 tokens `[RURI_MASKED]` antes del token 50257; un cargador genérico puede generar texto incorrecto.
- La licencia no está disponible, por lo que el uso comercial presenta incertidumbre legal.
- Riesgo de alucinación y errores de transcripción inherente a modelos ASR pequeños (~51M de parámetros).
- No se han publicado benchmarks que permitan evaluar su precisión frente a alternativas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.
- El remapeo de vocabulario introduce una dependencia específica del decodificador que complica su integración en pipelines estándar.

## Enlaces

- Hugging Face: https://huggingface.co/rurimecha/whisper-ja-51M-ggml
- Modelo base: https://huggingface.co/efwkjn/whisper-ja-51M
- Revisión del modelo base: https://huggingface.co/efwkjn/whisper-ja-51M/tree/5b78f64cae04aa14d2be83e8ef5acc64e084657d
