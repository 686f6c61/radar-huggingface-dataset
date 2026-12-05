# Phonepadith/omniASR_CTC_300M_v2_Laos

## Resumen

omniASR_CTC_300M_v2_Laos es un modelo de reconocimiento automático del habla (ASR) especializado en lao (ພາສາລາວ), desarrollado por Phonepadith. Se trata de un ajuste fino del checkpoint CTC `omniASR_CTC_300M_v2` de Meta, perteneciente a la familia omnilingual ASR, un sistema diseñado para cubrir 1.668 idiomas. El modelo resuelve un problema concreto: el checkpoint base no era capaz de transcribir correctamente el lao escrito, ya que transcribía audio en lao a escritura tailandesa (60,39 % CER en cero disparo) y carecía de ocho marcas combinadas esenciales en su vocabulario de caracteres.

El ajuste fino corrige ambos problemas mediante la ampliación del vocabulario del tokenizador (de 10.288 a 10.298 entradas) y el entrenamiento supervisado sobre un corpus de lao. El resultado es un CER del 7,94 % sobre un conjunto de test reservado de 1.583 clips, una mejora sustancial frente al modelo base y competitiva con alternativas especializadas.

Con 325.993.146 parámetros y un tamaño de repositorio de 2,6 GB, el modelo se posiciona como una opción ligera y precisa para ASR en lao, un idioma con escasa representación en sistemas comerciales. Su relevancia radica en la combinación de un rendimiento puntero en la categoría con un coste computacional moderado y una receta de entrenamiento reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2 con cabeza CTC (Wav2Vec2ForCTC) |
| Parámetros totales | 325.993.146 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; ventana no especificada en la información) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | lao (lo) |
| Licencia | aidctech (license: other, license_name: aidctech) |
| Formato de pesos | safetensors |
| Modelo base | facebook/omniASR_CTC_300M_v2 |
| Frecuencia de muestreo | 16 kHz mono |
| Tamaño del repositorio | 2,6 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura wav2vec2, un transformer convolucional para audio con una cabeza de clasificación CTC (Connectionist Temporal Classification). La entrada es audio mono a 16 kHz, procesado por un codificador convolucional de características (congelado durante el ajuste fino) y una pila de capas transformer. La cabeza `lm_head` fue ampliada de 10.288 a 10.298 entradas para incorporar diez caracteres ausentes en el vocabulario original: ocho marcas combinadas del lao (MAI THO, MAI KAN, SARA I, NIGGAHITA, SARA U, SARA AM, SEMIVOWEL LO y SARA Y) más dos caracteres adicionales. Las filas nuevas se inicializaron con distribución normal N(0, 0,02) y sesgo −3,0, mientras que las filas entrenadas se copiaron del checkpoint base.

El ajuste fino se realizó durante 8 épocas (7.200 pasos del optimizador) con tamaño de lote efectivo de 32 (8 × 4 de acumulación de gradientes), tasa de aprendizaje de 1e-4 con schedule lineal y 500 pasos de calentamiento, precisión bf16 y checkpointing de gradientes. Se desactivaron deliberadamente SpecAugment y dropout (0,0): en pruebas controladas de sobreajuste con 4 clips, la combinación de bf16, SpecAugment, dropout y checkpointing de gradientes provocaba que CTC se estancara en la fase de todo-blanco (pérdida 3,34, sin decodificación), por lo que se optó por una receta sin regularización. La selección del checkpoint se hizo por mejor CER en validación. El entrenamiento completo requirió 5 h 45 m en una NVIDIA GB10 con un pico de 10,7 GB de memoria.

## Capacidades

- Reconocimiento automático del habla en lao, con salida en escritura lao nativa.
- Transcripción de audio mono a 16 kHz con decodificación CTC greedy.
- Manejo correcto de marcas combinadas del lao (tonos y signos vocálicos), que representan aproximadamente el 21,9 % del texto lao.
- Procesamiento por lotes con máscara de atención (`attention_mask`) para secuencias de distinta longitud.
- No soporta tool calling ni function calling (es un modelo puramente ASR).
- No dispone de modo de razonamiento ni capacidades de agente.
- Capacidad multilingüe limitada al lao; el modelo base cubría 1.668 idiomas, pero este ajuste está especializado en un único idioma.
- No soporta visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y actas en lao: el modelo convierte grabaciones de audio mono a 16 kHz en texto lao con un CER del 7,94 %, adecuado para generar actas automáticas en entornos administrativos y empresariales de Laos.
- Subtitulado automático de vídeo y audio: integrado en un pipeline de procesamiento multimedia, permite generar subtítulos en lao para contenido audiovisual, con la ventaja de que el modelo respeta las marcas de tono que otros sistemas eliminan.
- Digitalización de archivos orales: para bibliotecas y archivos históricos que conservan grabaciones en lao, el modelo permite convertir colecciones de audio en texto searchable, facilitando la preservación y el acceso.
- Atención al cliente en lao: desplegado detrás de un sistema de gestión de llamadas, transcribe las interacciones telefónicas para su análisis, clasificación y registro, con la ventaja de un modelo ligero (325 M de parámetros) que cabe en hardware modesto.
- Investigación lingüística del lao: permite a lingüistas transcribir corpus orales a gran escala para estudios fonéticos y morfológicos, con la garantía de que las marcas combinadas se preservan en la salida.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real de discursos y clases en lao, generando texto que puede mostrarse en pantalla o convertirse en subtítulos.
- Integración en asistentes de voz locales: al ser un modelo de 325 M de parámetros con un pico de 10,7 GB durante el entrenamiento, puede desplegarse en GPUs de consumo para aplicaciones de dictado y comandos de voz en lao.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | Parámetros | CER (%) |
|---|---|---|
| omniASR_CTC_300M_v2_Laos (este modelo, 8 épocas) | 325 M | 7,94 |
| Misma receta detenida a 4 épocas | 325 M | 8,17 |
| omniASR_CTC_300M_v2 antes del ajuste fino | 325 M | 60,39 |
| Typhoon FastConformer-T | 114 M | 8,44 |
| XLSR-53 | 317 M | 8,82 |
| Qwen3-ASR | 0,78 B | 11,47 |
| Whistle | 29 MB | 12,31 |

Todos los resultados se calcularon sobre el mismo conjunto de 1.583 clips reservados y con el mismo sistema de puntuación, lo que permite la comparación directa. El autor advierte que debe leerse el CER y no el WER, ya que el lao se escribe sin espacios entre palabras y el WER mide principalmente dónde decide romper el modelo, no si ha oído correctamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento alcanzó un pico de 10,7 GB en una NVIDIA GB10, por lo que la inferencia en bf16 debería requerir sustancialmente menos (estimación orientativa no confirmada por el autor).
- GPU recomendadas: NVIDIA GB10 (usada en el entrenamiento); cualquier GPU con soporte para bf16 y al menos 8 GB de VRAM debería ser suficiente para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090 y similares, aunque el dato exacto no está publicado.
- Opciones de despliegue: transformers (Wav2Vec2ForCTC + Wav2Vec2Processor), con soporte para `endpoints_compatible` según los tags del repositorio. No se mencionan vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.
- Nota importante para NVIDIA Blackwell (sm_120/sm_121) con cuDNN 9.25: wav2vec2 falla con `RuntimeError: GET was unable to find an engine to execute this computation`; se debe añadir `torch.backends.cudnn.enabled = False`.

## Comparativa con modelos similares

| Modelo | Parámetros | CER (%) | Licencia | Disponibilidad |
|---|---|---|---|---|
| omniASR_CTC_300M_v2_Laos | 325 M | 7,94 | aidctech | Hugging Face |
| Typhoon FastConformer-T | 114 M | 8,44 | no disponible | no disponible |
| XLSR-53 | 317 M | 8,82 | no disponible | no disponible |
| Qwen3-ASR | 0,78 B | 11,47 | no disponible | no disponible |
| Whistle | 29 MB | 12,31 | no disponible | no disponible |

Este modelo lidera la comparativa en CER sobre el conjunto de evaluación común, con la ventaja adicional de ser el único del que se detalla la receta completa de ajuste fino y el proceso de ampliación de vocabulario. Typhoon FastConformer-T es la alternativa más ligera (114 M) con un CER cercano (8,44 %), mientras que XLSR-53, con un tamaño similar (317 M), obtiene un CER ligeramente superior (8,82 %). Qwen3-ASR, pese a su mayor tamaño (0,78 B), queda por detrás en este conjunto de evaluación específico para lao.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en lao; no es multilingüe a pesar de que el modelo base cubría 1.668 idiomas.
- Riesgo de alucinación inherente a los sistemas CTC: puede emitir caracteres o secuencias plausibles en pasajes de audio ruidoso o con habla solapada.
- El CER del 7,94 % es un dato declarado por el autor y no verificado de forma independiente; la evaluación se realizó sobre un conjunto interno de 1.583 clips, no sobre un benchmark público estándar.
- La licencia `aidctech` (license: other) debe revisarse antes de cualquier uso comercial; no se especifican en la información disponible las restricciones concretas.
- El sistema de puntuación debe preservar todas las marcas combinadas: no debe usarse `whisper_normalizer.basic.BasicTextNormalizer`, que convierte cada marca Unicode en un espacio y elimina el 21,9 % del texto lao (marcas de tono y signos vocálicos), puntuando errores de tono como correctos.
- El modelo requiere entrada estrictamente mono a 16 kHz; audio con otra frecuencia o canales múltiples debe preprocesarse.
- En GPUs NVIDIA Blackwell (sm_120/sm_121) con cuDNN 9.25 es necesario desactivar cuDNN (`torch.backends.cudnn.enabled = False`) para evitar un error en tiempo de ejecución.
- La receta de entrenamiento desactiva SpecAugment y dropout; no se ha evaluado el comportamiento del modelo en dominios muy alejados del corpus de entrenamiento (ruido industrial, acentos regionales extremos, etc.).
- El modelo no soporta tool calling, agentes ni razonamiento multi-paso; es exclusivamente un transcriptor de audio a texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phonepadith/omniASR_CTC_300M_v2_Laos
- Modelo base: https://huggingface.co/facebook/omniASR_CTC_300M_v2
- Repositorio omnilingual ASR de Meta: https://github.com/facebookresearch/omnilingual-asr
- Licencia: https://huggingface.co/Phonepadith/omniASR_CTC_300M_v2_Laos/blob/main/LICENSE
