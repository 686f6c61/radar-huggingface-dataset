# xamjiang/GongShaHui

## Resumen

GongShaHui es un modelo de identificación de idioma hablado (spoken language identification) diseñado específicamente para el contexto lingüístico de Taiwán. Desarrollado por el usuario xamjiang, el modelo clasifica fragmentos de audio de hasta diez segundos en diez etiquetas: mandarín, taiwanés hokkien (taigi), inglés, japonés, coreano, indonesio, vietnamita, tailandés, filipino y "otro idioma". Su caso de uso principal son los sistemas de guiado público en espacios como estaciones o aeropuertos, donde un visitante pronuncia apenas una o dos palabras y el sistema debe seleccionar el modelo de reconocimiento de voz adecuado.

El modelo se construye sobre el codificador de `openai/whisper-large-v3-turbo` (que no se incluye en el repositorio y se descarga automáticamente en el primer uso), al que se añade un adaptador LoRA de rango 16 (47 MB) y una pequeña cabeza de clasificación (2,6 MB). El repositorio ocupa 0,1 GB. Está entrenado exclusivamente con datos de licencia abierta (Common Voice y FLEURS) y se distribuye bajo licencia Apache 2.0. La versión actual es v0.1, marcada como vista previa.

Su relevancia radica en que cubre una laguna que los modelos de identificación de idioma generalistas no resuelven: la distinción entre mandarín y taigi en enunciados muy cortos, y el reconocimiento de taigi hablado por personas mayores, un grupo demográfico ausente de los corpus de entrenamiento. Frente a alternativas como Whisper large-v3-turbo, MMS-LID, FireRedLID o VoxLingua107, el autor reporta mejoras sustanciales en recuperación macro sobre diez etiquetas en clips de 1-2 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de Whisper large-v3-turbo + adaptador LoRA (rango 16) + cabeza de clasificación |
| Parametros totales | No disponible (el adaptador LoRA ocupa 47 MB y la cabeza 2,6 MB; el codificador base no se incluye en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de contexto textual; el modelo procesa audio de hasta 10 segundos (el audio posterior se ignora) |
| Tipos de cuantizacion | No disponible (ejecución en float16 en CUDA; MLX en Apple Silicon) |
| Idiomas soportados | zh (mandarín), nan (taigi/hokkien), en, ja, ko, id, vi, th, tl y multilingüe (etiqueta "other") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA y cabeza de clasificación); el codificador base se descarga desde openai/whisper-large-v3-turbo |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador de `openai/whisper-large-v3-turbo` como extractor de características de audio, sobre el que se aplica un adaptador LoRA de rango 16 y una cabeza de clasificación lineal. El repositorio solo contiene el adaptador (47 MB) y la cabeza (2,6 MB); los pesos del codificador base (1,6 GB) se descargan automáticamente en el primer uso. El pipeline declarado es `audio-classification` y la librería es PyTorch, con soporte adicional para MLX en Apple Silicon.

El entrenamiento utiliza únicamente corpus de licencia abierta: Common Voice (CC0), FLEURS (CC BY 4.0) y el conjunto `adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-en-sample`. Los datos de entrenamiento no incluyen chino simplificado ni mandarín con acento continental. El modelo está calibrado en probabilidades con temperatura 0,70, con un error de calibración esperado (ECE) de 1,1% en enunciados completos y 3,6% en clips de 1-2 segundos. No se detalla el número total de tokens ni si se empleó RLHF o DPO.

## Capacidades

- Identificación de idioma hablado en diez etiquetas: mandarín, taigi, inglés, japonés, coreano, indonesio, vietnamita, tailandés, filipino y "otro".
- Clasificación de enunciados cortos (1-2 segundos), con una recuperación macro de 92,7% en diez etiquetas.
- Distinción específica entre mandarín y taigi, con una precisión equilibrada de 96,0% en clips de 1-2 segundos.
- Reconocimiento de taigi hablado por personas mayores, con una recuperación de 84,9% en clips de 1-2 segundos (el grupo demográfico no estaba en el entrenamiento).
- Robustez ante ruido, reverberación y compresión Opus: recuperación macro de 96,9% en diez etiquetas.
- Procesamiento por lotes: la función `predict` acepta una lista de arrays de audio.
- Ejecución en CUDA (PyTorch, float16) y en Apple Silicon mediante MLX.
- No dispone de tool calling, generación de texto, razonamiento ni capacidades de visión o audio generativo; es exclusivamente un clasificador de audio.

## Casos de uso

- Guiado público en estaciones y aeropuertos: el modelo recibe los primeros segundos de una frase del visitante y selecciona el modelo de ASR o el idioma de la interfaz. Su rendimiento en clips de 1-2 segundos (92,7% de recuperación macro) lo hace adecuado para este escenario, donde el usuario pronuncia apenas una o dos palabras.
- Enrutamiento de llamadas en centros de atención al cliente: al inicio de una llamada, el modelo clasifica el idioma del hablante para dirigir la llamada al agente o al flujo automatizado correspondiente, con especial utilidad en contextos con hablantes de taigi y mandarín.
- Transcripción de archivos de audio multilingües: antes de pasar el audio a un modelo de ASR, GongShaHui etiqueta cada segmento con su idioma, permitiendo seleccionar el modelo de reconocimiento adecuado por segmento.
- Análisis de contenido audiovisual para medios: clasificación automática de archivos de audio de archivo o televisión por idioma, útil para catalogar material en taigi, mandarín y otras lenguas presentes en Taiwán.
- Investigación sociolingüística: cuantificación de la presencia de taigi frente a mandarín en corpus de audio, con la ventaja de que el modelo reconoce taigi de hablantes mayores aunque no se entrenó con ellos.
- Moderación y cumplimiento en plataformas de audio: detección del idioma de grabaciones subidas por usuarios para aplicar políticas de contenido o activar flujos de revisión específicos por idioma.
- Sistemas de accesibilidad en dispositivos: integración en aplicaciones de traducción o asistencia en tiempo real que necesitan saber el idioma del hablante antes de invocar el motor de traducción, con latencia de aproximadamente 0,3 segundos por clip en un MacBook Air M2.

## Benchmarks y rendimiento

Los resultados proceden del `model-index` declarado por el autor (no verificados de forma independiente). Las métricas se expresan en porcentaje y los conjuntos de prueba excluyen a los hablantes de entrenamiento (8.678 segmentos de Common Voice + FLEURS y 1.477 segmentos de TaigiSpeech).

| Metrica | Dataset | Valor | Verificado |
|---|---|---|---|
| Recuperación macro, 10 etiquetas, enunciado completo | Common Voice + FLEURS, hablantes reservados | 98,2 | No |
| Recuperación macro, 10 etiquetas, clip de 1-2 s | Common Voice + FLEURS, hablantes reservados | 92,7 | No |
| Recuperación macro, 10 etiquetas, ruido + reverberación + Opus | Common Voice + FLEURS, hablantes reservados | 96,9 | No |
| Precisión equilibrada mandarín vs. taigi, enunciado completo | Common Voice + FLEURS, hablantes reservados | 96,2 | No |
| Precisión equilibrada mandarín vs. taigi, clip de 1-2 s | Common Voice + FLEURS, hablantes reservados | 96,0 | No |
| Recuperación de taigi, hablantes mayores, enunciado completo | TaigiSpeech | 97,8 | No |
| Recuperación de taigi, hablantes mayores, clip de 1-2 s | TaigiSpeech | 84,9 | No |
| Recuperación de taigi, hablantes mayores, ruido + reverberación + Opus | TaigiSpeech | 94,7 | No |

La model card incluye además una comparativa frente a MMS-LID, FireRedLID, Whisper large-v3-turbo y VoxLingua107. Los datos destacados por el autor son: en clips de 1-2 segundos con diez etiquetas, GongShaHui obtiene 92,7% frente al 78,0% de Whisper large-v3-turbo (el mejor de los otros); en precisión equilibrada mandarín-taigi en clips de 1-2 segundos, 96,0% frente al 89,5% de FireRedLID; y en taigi de hablantes mayores en clips de 1-2 segundos, 84,9% frente al 72,1% de FireRedLID. El autor señala también los puntos débiles: mandarín en enunciado completo (94,3% frente al 97,8% de Whisper), "otro idioma" en enunciado completo (97,7% frente al 99,4% de FireRedLID) y filipino en clips de 1-2 segundos (78,0% frente al 84,3% de Whisper large-v3-turbo).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el codificador base de Whisper large-v3-turbo ocupa 1,6 GB en disco y se ejecuta en float16 en CUDA, por lo que se necesita espacio suficiente para cargar el codificador más el adaptador y la cabeza.
- GPU recomendadas: no se especifican modelos concretos; el autor indica ejecución en GPU NVIDIA con CUDA (PyTorch, float16) y también en CPU.
- Apple Silicon: soporte mediante MLX; el autor reporta aproximadamente 0,3 segundos por clip en un MacBook Air M2.
- Cabe en GPU de consumo: no se detalla, pero el tamaño del codificador (1,6 GB) sugiere que puede ejecutarse en GPUs de consumo con VRAM suficiente; el dato concreto no está disponible.
- Opciones de despliegue: PyTorch con CUDA, CPU y MLX en Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de audio de este tipo).
- Latencia y throughput: aproximadamente 0,3 segundos por clip en MacBook Air M2; no se proporcionan cifras para CUDA ni CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Rendimiento (10 etiquetas, 1-2 s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GongShaHui | Codificador Whisper large-v3-turbo + LoRA r16 + cabeza | Hasta 10 s | 92,7% (recuperación macro) | Apache 2.0 | Hugging Face |
| Whisper large-v3-turbo | No disponible | No disponible | 78,0% | No disponible en la informacion | Hugging Face (openai/whisper-large-v3-turbo) |
| FireRedLID | No disponible | No disponible | 67,5% | No disponible en la informacion | No disponible en la informacion |
| MMS-LID | No disponible | No disponible | 71,8% | No disponible en la informacion | No disponible en la informacion |
| VoxLingua107 | No disponible | No disponible | 63,9% | No disponible en la informacion | No disponible en la informacion |

Los datos de rendimiento de los modelos comparados proceden de la comparativa publicada en la model card de GongShaHui. Whisper y VoxLingua107 no disponen de etiqueta de taigi, por lo que su recuperación en esa clase es cero y su media sobre diez etiquetas queda limitada.

## Limitaciones y advertencias

- Rendimiento inferior en mandarín con enunciado completo: 94,3% frente al 97,8% de Whisper large-v3-turbo.
- Rendimiento inferior en la etiqueta "otro idioma" con enunciado completo: 97,7% frente al 99,4% de FireRedLID.
- Rendimiento inferior en filipino con clips de 1-2 segundos: 78,0% frente al 84,3% de Whisper large-v3-turbo.
- La precisión cae rápidamente con audio muy corto: recuperación macro de 89,0% a 1 segundo y 72,6% a 0,5 segundos. El autor recomienda reutilizar el idioma de la frase anterior en esos casos.
- La calibración de probabilidades empeora en taigi de hablantes mayores con clips de 1-2 segundos (ECE de 8,4% frente a 1,1% en enunciados completos).
- Los datos de entrenamiento no incluyen chino simplificado ni mandarín con acento continental, lo que puede afectar al rendimiento con hablantes de esas variedades.
- El modelo es una vista previa (v0.1) y los resultados de benchmarks están declarados por el autor, no verificados de forma independiente.
- Solo procesa los primeros 10 segundos de audio; el resto se ignora. Se recomienda recortar el silencio inicial.
- Es un clasificador de idioma, no un modelo generativo: no produce transcripciones ni texto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los corpus de entrenamiento (Common Voice CC0, FLEURS CC BY 4.0) si se redistribuye el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/xamjiang/GongShaHui
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 15.0: https://huggingface.co/datasets/fsicoli/common_voice_15_0
- Dataset Taiwan-Tongues-ASR-CE-dataset-en-sample: https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-en-sample
- Dataset TaigiSpeech: https://huggingface.co/datasets/TaigiSpeech/TaigiSpeech
