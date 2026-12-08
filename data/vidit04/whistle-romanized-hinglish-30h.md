# vidit04/whistle-romanized-hinglish-30h

## Resumen

Whistle Romanized Hinglish · 30h es una adaptación LoRA del modelo de reconocimiento automático del habla Cactus Whistle, desarrollada por el usuario vidit04. Su objetivo es transcribir habla con code-switching hindi-inglés (hinglish) generando la parte hindi en escritura latina romanizada, en minúsculas y sin puntuación, mientras conserva las palabras inglesas tal cual se pronuncian. El modelo no traduce: reproduce el habla en el estilo romanizado aprendido durante el entrenamiento.

La adaptación se entrenó sobre aproximadamente 30 horas de audio de clases técnicas en hindi-inglés del corpus MUCS, mediante una LoRA nativa con cuantización consciente (quantization-aware LoRA) sobre el modelo base Cactus-Compute/whistle. El resultado se distribuye en formato `.cact`, propietario del runtime Cactus, y no como checkpoint de Transformers, lo que condiciona por completo su despliegue.

Su relevancia es doble: por un lado aborda un nicho poco cubierto como es la transcripción romanizada de hinglish orientada a dispositivos; por otro, los datos publicados muestran una mejora drástica en hindi-inglés frente al modelo base, pero también un retroceso claro en inglés puro. Se trata, por tanto, de una especialización experimental con un compromiso medible, no de una mejora general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptación LoRA sobre Cactus-Compute/whistle (arquitectura del modelo base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el helper de inferencia admite clips de hasta 30 segundos) |
| Tipos de cuantizacion | Cuantización nativa integrada en el entrenamiento LoRA (quantization-aware); formatos adicionales no disponibles |
| Idiomas soportados | Hindi e inglés (hinglish); requiere etiqueta de idioma `en` en la inferencia |
| Licencia | no disponible |
| Formato de pesos | `.cact` (runtime Cactus); no es un checkpoint `AutoModel` de Transformers |

## Arquitectura y entrenamiento

El modelo es una adaptación nativa mediante LoRA sobre Cactus-Compute/whistle, un modelo de reconocimiento del habla del ecosistema Cactus orientado a inferencia en dispositivo. La adaptación emplea LoRA con cuantización consciente, de modo que los pesos resultantes se integran directamente en el formato `.cact` que consume el runtime Cactus. No se dispone de información sobre la arquitectura interna del modelo base (número de parámetros, tipo de encoder/decoder, mecanismo de atención).

El entrenamiento utilizó aproximadamente 30 horas de audio de clases técnicas en hindi-inglés procedentes del corpus MUCS, con el objetivo de que la salida escrita sea hindi romanizado en minúsculas, sin puntuación, preservando los términos ingleses. Un detalle crítico del diseño es que el romanizado hindi y el hinglish se entrenaron bajo la etiqueta de idioma inglesa de Whistle, por lo que es obligatorio pasar `language="en"` en la inferencia; usar la etiqueta `hi` produciría un comportamiento fuera de la distribución de entrenamiento. No se documenta el uso de RLHF, DPO ni otras etapas de alineación.

## Capacidades

- Transcripción de voz a texto con code-switching hindi-inglés, escribiendo el hindi en caracteres latinos romanizados.
- Preservación de palabras y expresiones inglesas dentro del enunciado, sin traducirlas.
- Salida en estilo normalizado: minúsculas y sin puntuación, siguiendo la convención del corpus de entrenamiento.
- Procesamiento de audio mono a 16 kHz; el helper `inference.py` incluido remuestrea y convierte a mono automáticamente.
- Soporte de clips de hasta 30 segundos mediante el script auxiliar de inferencia.
- Ejecución en dispositivo a través del runtime Cactus, con telemetría desactivable mediante variable de entorno.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR ni modo de razonamiento.

## Casos de uso

- Transcripción de clases y seminarios técnicos en hinglish: el modelo está entrenado específicamente sobre este dominio (clases técnicas hindi-inglés), por lo que es adecuado para generar apuntes en romanizado de conferencias donde se mezclan términos técnicos ingleses con explicaciones en hindi.
- Subtitulado de vídeos educativos para audiencias del sur de Asia: la salida romanizada en minúsculas y sin puntuación encaja con formatos de subtítulos simples y facilita la revisión manual posterior.
- Generación de notas de reuniones con equipos indios: al conservar los términos ingleses y romanizar el hindi, el texto resultante es legible para perfiles que no leen devanagari pero entienden hinglish hablado.
- Prototipado de asistentes de voz en dispositivo: al ejecutarse mediante el runtime Cactus con pesos `.cact` cuantizados, permite integrar ASR local en aplicaciones móviles o embebidas sin depender de la nube.
- Investigación sobre romanización y code-switching: sirve como punto de partida reproducible (LoRA sobre un base público) para estudiar políticas de romanización y estilos de salida en ASR multilingüe.
- Etiquetado y preanotación de corpus de habla hinglish: puede generar transcripciones iniciales en romanizado que después se corrigen manualmente, reduciendo el coste de anotación frente a transcribir desde cero.

## Benchmarks y rendimiento

Resultados publicados por el autor en `benchmarks/results.json`, con subconjuntos de 100 clips por evaluación y los mismos audios para las tres pipelines. WER y CER en porcentaje; menor es mejor.

| Subconjunto | Metrica | Este modelo | Whistle original | Whisper-base + LIPI |
|---|---|---:|---:|---:|
| MUCS held-out hindi-inglés | WER | 37,90 | 93,43 | 128,69 |
| MUCS held-out hindi-inglés | CER | 22,84 | 53,00 | 101,20 |
| FLEURS hindi (`hi_in`) | WER | 65,58 | 98,67 | 112,70 |
| FLEURS hindi (`hi_in`) | CER | 25,96 | 49,77 | 69,76 |
| FLEURS inglés (`en_us`) | WER | 29,16 | 12,65 | 11,45 |
| FLEURS inglés (`en_us`) | CER | 14,38 | 5,64 | 5,04 |

El autor advierte de que son mediciones sobre subconjuntos filtrados (clips de 0,5 a 30 segundos, audio mono a 16 kHz, Whisper con faster-whisper CPU int8), no puntuaciones oficiales de leaderboard. Los resultados de Whisper en hindi son anómalamente altos y el propio autor recomienda inspeccionar las predicciones antes de extraer conclusiones generales. El WER puede superar el 100 % cuando abundan las inserciones.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,3 GB, lo que sugiere un modelo compacto apto para inferencia en dispositivo, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible. El diseño apunta a ejecución en dispositivo (on-device) mediante el runtime Cactus, no a despliegue en GPU de servidor.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras tarjetas consumer; el runtime objetivo es Cactus, no vLLM ni llama.cpp.
- Opciones de despliegue: exclusivamente el runtime Cactus (`cactus-compute==4.3.1`) cargando el archivo `hinglish.cact`. No es compatible con vLLM, TGI, llama.cpp, Ollama ni `AutoModel` de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Whistle Romanized Hinglish · 30h | no disponible | no disponible (clips de hasta 30 s con el helper) | LoRA de ASR para hinglish romanizado | no disponible | `.cact` (Cactus) |
| Cactus-Compute/whistle (base) | no disponible | no disponible | ASR generalista del ecosistema Cactus | no disponible | `.cact` (Cactus) |
| Whisper-base + LIPI | ~74 M (Whisper-base) | 30 s por ventana | ASR multilingüe con romanización posterior | MIT (Whisper) | Transformers / faster-whisper |

Frente al modelo base, esta adaptación mejora de forma sustancial el hindi-inglés y el hindi en los subconjuntos evaluados, pero empeora el inglés puro (WER 29,16 % frente a 12,65 %). Frente a Whisper-base con romanización LIPI, la comparación directa es difícil porque la pipeline de Whisper obtiene resultados anómalos en hindi y su licencia y formato de despliegue son completamente distintos.

## Limitaciones y advertencias

- Regresión en inglés: el WER en FLEURS inglés sube del 12,65 % del base al 29,16 %, por lo que no es recomendable como ASR generalista en inglés.
- Etiqueta de idioma obligatoria: debe usarse `language="en"`; el romanizado hindi se entrenó bajo esa etiqueta y usar `hi` rompe el comportamiento esperado.
- Dominio restringido: entrenado sobre clases técnicas en hinglish; el rendimiento en conversación coloquial, otros acentos o ruido ambiental no está evaluado.
- Estilo de salida fijo: minúsculas y sin puntuación; no produce devanagari ni mayúsculas, lo que puede requerir postprocesado.
- Duración de audio: el ejemplo rápido asume clips cortos; el helper admite hasta 30 segundos, sin información sobre audio más largo.
- Riesgo de alucinación y errores de inserción: el propio autor señala que el WER puede superar el 100 % por inserciones y que las métricas provienen de subconjuntos filtrados, no de benchmarks oficiales.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que verificar la licencia del modelo base Cactus-Compute/whistle antes de producción.
- Dependencia de runtime: requiere `cactus-compute==4.3.1` y el formato `.cact`; no se integra en ecosistemas estándar de inferencia.
- Sesgos: no documentados; al entrenar sobre un corpus académico concreto, el vocabulario y los sesgos de ese dominio pueden filtrarse en las transcripciones.
- Madurez: 0 descargas y 1 like en el momento de la consulta; es un artefacto experimental sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vidit04/whistle-romanized-hinglish-30h
- Modelo base Cactus-Compute/whistle: https://huggingface.co/Cactus-Compute/whistle
- Resultados de benchmark (`results.json`): https://huggingface.co/vidit04/whistle-romanized-hinglish-30h/blob/main/benchmarks/results.json
- Protocolo de evaluación (`protocol.json`): https://huggingface.co/vidit04/whistle-romanized-hinglish-30h/blob/main/benchmarks/protocol.json
- Estado de benchmarks (`benchmark_status.json`): https://huggingface.co/vidit04/whistle-romanized-hinglish-30h/blob/main/benchmarks/benchmark_status.json
- Script de inferencia (`inference.py`): https://huggingface.co/vidit04/whistle-romanized-hinglish-30h/blob/main/inference.py
