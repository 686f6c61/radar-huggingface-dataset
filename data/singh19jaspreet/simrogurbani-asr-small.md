# singh19jaspreet/simrogurbani-asr-small

## Resumen

simrogurbani-asr-small es un ajuste fino de openai/whisper-small para reconocimiento automático del habla (ASR) de Gurbani en escritura Gurmukhi, etiquetado con el código de idioma `pa` (punjabi) y la tarea `transcribe`. Lo publica el usuario singh19jaspreet en Hugging Face y está pensado para transcribir recitaciones y cantos de versos Gurbani, un dominio muy específico que los modelos Whisper genéricos suelen cubrir con errores.

El modelo parte de la arquitectura Whisper small de OpenAI (transformer encoder-decoder con unos 241,7 millones de parámetros) y solo se han ajustado las dos últimas capas del decoder, manteniendo congelados el encoder y el resto de capas. El entrenamiento se realizó con un conjunto muy reducido: 63 clips de audio de 16 kHz mono PCM16 que cubren 6 versos Gurbani en distintos patrones de recitación y canto.

Su relevancia es limitada pero concreta: ofrece una base ligera y desplegable en hardware modesto para transcripción de Gurbani, aunque el tamaño del dataset de ajuste y la ausencia de benchmarks publicados aconsejan tratarlo como un prototipo experimental más que como un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 241.734.912 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper small trabaja con ventanas de audio de 30 s) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion posterior a fp16/int8 mediante herramientas estándar) |
| Idiomas soportados | `pa` (punjabi, escritura Gurmukhi) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper small de OpenAI: un encoder y un decoder de tipo transformer diseñados para transcripción de audio, con normalización de audio a 16 kHz y ventanas de 30 segundos. El ajuste fino se limitó a las dos últimas capas del decoder (`model.model.decoder.layers[-2:]`), dejando congelados el encoder y las capas restantes del decoder. Esta estrategia reduce el coste computacional del ajuste y conserva las representaciones acústicas aprendidas por el modelo base.

Los datos de entrenamiento consisten en 63 clips de audio etiquetados de 16 kHz mono PCM16 que cubren 6 versos Gurbani grabados con múltiples patrones de recitación y canto. No se documenta el número de tokens, la composición completa del dataset ni si se aplicó RLHF, DPO u otras técnicas de alineación. Tampoco se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Transcripción automática de voz (ASR) en escritura Gurmukhi para el idioma `pa`.
- Especialización en recitaciones y cantos de versos Gurbani, con distintos patrones de entonación.
- Funciona con el pipeline `automatic-speech-recognition` de Transformers, configurando `language="pa"` y `task="transcribe"`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documentan capacidades de visión, audio más allá de la transcripción ni traducción.
- Capacidad multilingüe limitada al código `pa`; no hay evidencia de otros idiomas.

## Casos de uso

- Transcripción de recitaciones de Gurbani en grabaciones de 16 kHz: el modelo está ajustado específicamente para este dominio y puede transcribir versos en Gurmukhi con el pipeline estándar de Whisper, configurando `language="pa"` y `task="transcribe"`.
- Digitalización de material religioso en audio: útil para convertir grabaciones de recitaciones o cantos en texto editable y buscable, siempre que el audio se ajuste al formato de entrenamiento (16 kHz mono PCM16).
- Prototipado de aplicaciones de estudio de Gurbani: al ser un modelo de 241,7 M de parámetros puede ejecutarse en portátiles o GPUs de consumo para experimentar con transcripción y búsqueda de versos.
- Investigación sobre ASR de bajo recurso: sirve como caso de estudio de ajuste fino parcial (solo dos capas del decoder) con un dataset muy pequeño (63 clips) para evaluar hasta qué punto se puede adaptar un modelo Whisper genérico a un dominio especializado.
- Integración en pipelines de transcripción offline: al caber en hardware modesto, puede desplegarse en entornos sin conexión para transcribir audio de forma local.
- Evaluación comparativa de estrategias de fine-tuning: útil como referencia para comparar ajustes parciales frente a ajustes completos de Whisper small en dominios con pocos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en fp16 para los 241,7 M de parámetros, más el overhead de activaciones y el búfer de audio; aproximadamente 0,5 GB en int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y también en Apple Silicon mediante MPS (el ejemplo de la model card selecciona `mps`, `cuda` o `cpu` automáticamente).
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer actuales y en CPU.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de Transformers; compatible con servidores de inferencia que soporten Whisper (por ejemplo, implementaciones basadas en Hugging Face Transformers). No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simrogurbani-asr-small | 241,7 M | Ventanas de 30 s (Whisper small) | `pa` | No disponible | Hugging Face |
| openai/whisper-small | 241,7 M | Ventanas de 30 s | Multilingüe (incluye `pa`) | MIT (según el modelo base) | Hugging Face |
| openai/whisper-medium | 769 M | Ventanas de 30 s | Multilingüe (incluye `pa`) | MIT (según el modelo base) | Hugging Face |

La comparativa se limita al modelo base y a una variante de mayor tamaño de la misma familia, ya que no se dispone de información sobre otros ajustes específicos de Gurbani. simrogurbani-asr-small se diferencia de openai/whisper-small por su especialización en Gurbani y por un ajuste parcial de solo dos capas del decoder, pero no hay benchmarks que permitan cuantificar la mejora frente al modelo base.

## Limitaciones y advertencias

- Entrenado con solo 63 clips y 6 versos Gurbani: la cobertura léxica y acústica es muy reducida, con alto riesgo de sobreajuste y de errores fuera de esos versos o patrones de recitación.
- Riesgo de alucinación en pasajes ambiguos o con ruido, comportamiento conocido en modelos Whisper cuando el audio no se ajusta al dominio de entrenamiento.
- Formato de audio restringido en entrenamiento (16 kHz mono PCM16); otros formatos o frecuencias de muestreo pueden degradar el rendimiento.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base (openai/whisper-small) y contactar con el autor antes de usarlo en producción.
- Solo se documenta el idioma `pa`; no hay evidencia de soporte para otros idiomas ni de traducción.
- No hay benchmarks publicados que permitan comparar su calidad frente a Whisper small o medium en Gurbani.
- El ajuste parcial de solo dos capas del decoder puede limitar la adaptación a dominios muy alejados del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/singh19jaspreet/simrogurbani-asr-small
- Modelo base: https://huggingface.co/openai/whisper-small
