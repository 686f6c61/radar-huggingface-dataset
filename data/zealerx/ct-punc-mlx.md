# zealerx/ct-punc-mlx

## Resumen

CT-Punc for MLX es una conversión al framework MLX del modelo de restauración de puntuación CT-Transformer de FunASR, desarrollado originalmente por Alibaba DAMO Academy. El modelo resuelve una tarea concreta de procesamiento del habla: insertar signos de puntuación en transcripciones de audio en chino que carecen de ellos, una fase habitual en los pipelines de ASR (reconocimiento automático del habla) antes de tareas posteriores como traducción, resumen o análisis.

La aportación de esta versión, publicada por el usuario zealerx, es la reimplementación del codificador SAN-M en MLX para ejecutarse de forma nativa en Apple Silicon sin depender de PyTorch, mientras que el manejo de texto se mantiene en Python con las rutinas propias de FunASR. El resultado es un modelo de clasificación de tokens (token-classification) que predice etiquetas de puntuación sobre cada token de entrada.

El repositorio ocupa 1,1 GB y está pensado para desarrolladores que despliegan pipelines de voz en Macs con chip Apple. No es un modelo generativo ni un LLM: es un componente especializado y ligero dentro de una cadena de procesamiento de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CT-Transformer con codificador SAN-M (reimplementado en MLX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (la model card solo menciona chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (pesos propios del framework; tamano del repo 1,1 GB) |

## Arquitectura y entrenamiento

El modelo original es un CT-Transformer de FunASR que emplea un codificador SAN-M (Self-Attention Network con mejoras) para la clasificación de tokens orientada a restaurar puntuación. Esta versión MLX mantiene la lógica de tratamiento de texto en Python mediante las utilidades de FunASR y sustituye el codificador por una implementación en MLX, lo que permite ejecutar la inferencia sin PyTorch en hardware Apple Silicon.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron técnicas de ajuste como RLHF o DPO; estos detalles corresponden al modelo base funasr/ct-punc y no se detallan en la información proporcionada. La model card sí documenta un control de paridad: sobre 40 frases de transcripción, el texto puntuado es idéntico al de FunASR y el codificador presenta una diferencia máxima de 5,3e-6, lo que indica una conversión numéricamente fiel.

## Capacidades

- Restauración de puntuación en texto chino sin puntuar, típicamente salidas de ASR.
- Clasificación de tokens: asigna etiquetas de puntuación a cada posición de la secuencia.
- Ejecución nativa en Apple Silicon mediante MLX, sin dependencia de PyTorch.
- Integración con el ecosistema speech-mlx para pipelines de voz.
- Soporte de procesamiento de texto en Python con las rutinas de FunASR.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento extendido; es un componente especializado de puntuación.

## Casos de uso

- Postprocesado de transcripciones ASR en chino: tras generar texto sin puntuar con un modelo de reconocimiento, CT-Punc inserta comas, puntos y signos de interrogación para hacer la salida legible y apta para publicación.
- Subtitulado automático: en pipelines de generación de subtítulos para vídeo en chino, el modelo añade puntuación a los segmentos transcritos, mejorando la sincronización y legibilidad antes de exportar a SRT o VTT.
- Preprocesado para traducción automática: los sistemas de traducción rinden mejor con puntuación; este modelo segmenta y puntúa el texto chino antes de enviarlo a un motor de traducción.
- Resumen y análisis de reuniones: las actas transcritas de reuniones en chino se puntúan para facilitar la extracción de frases, la segmentación por oraciones y el resumen automático posterior.
- Indexación y búsqueda sobre audio: al puntuar las transcripciones se pueden dividir en oraciones y alimentar índices de búsqueda o sistemas de recuperación de información con unidades lingüísticas coherentes.
- Transcripción en local sobre Mac: al ejecutarse en MLX sin PyTorch, encaja en aplicaciones de escritorio para macOS que procesan audio en el propio dispositivo, preservando la privacidad y evitando dependencias pesadas.
- Preparación de corpus para modelos de lenguaje: la puntuación correcta de transcripciones mejora la calidad de los datos de entrenamiento o ajuste fino de modelos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una prueba de paridad: texto puntuado idéntico a FunASR en 40 frases de transcripción y diferencia máxima del codificador de 5,3e-6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,1 GB, por lo que la huella en memoria es moderada.
- GPU recomendadas: el modelo está diseñado para Apple Silicon (MLX); no se especifican GPU NVIDIA.
- Cabe en equipos consumer Apple: sí, al estar orientado a chips Apple Silicon (series M).
- Opciones de despliegue: MLX a través de la librería speech-mlx (`pip install "speech-mlx[...]"`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Framework | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zealerx/ct-punc-mlx | Restauración de puntuación | MLX (Apple Silicon) | Chino | Apache 2.0 | Hugging Face |
| funasr/ct-punc | Restauración de puntuación | PyTorch (FunASR) | Chino | Apache 2.0 (modelo base) | Hugging Face |
| Otros modelos de puntuación multilingües | Restauración de puntuación | Variable | Multilingüe | Variable | no disponible en la informacion |

La comparación directa más relevante es con el modelo base funasr/ct-punc, del que esta versión es una conversión con paridad numérica documentada pero con dependencia de MLX en lugar de PyTorch.

## Limitaciones y advertencias

- Especializado exclusivamente en puntuación de texto chino; no es un modelo generativo ni un LLM.
- No se documentan sesgos específicos, pero al derivar de un corpus de ASR chino puede reflejar los sesgos de dominio de dicho corpus.
- Riesgo de errores en la puntuación cuando la entrada difiere del estilo de transcripción con el que fue entrenado (texto formal, jerga, mezcla de idiomas).
- La ventana de contexto no está documentada; secuencias muy largas pueden requerir segmentación previa.
- La licencia Apache 2.0 permite uso comercial, pero la model card indica que se aplica la licencia del modelo original; conviene verificar el archivo de licencia incluido en el repositorio.
- Dependencia del ecosistema speech-mlx y de hardware Apple Silicon; no está pensado para despliegue en GPU NVIDIA ni en servidores x86 convencionales.
- Al ser una conversión, su mantenimiento depende del proyecto speech-mlx y de la paridad con futuras versiones de FunASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zealerx/ct-punc-mlx
- Modelo base: https://huggingface.co/funasr/ct-punc
- Repositorio speech-mlx: https://github.com/xiaozealer/speech-mlx
- Documentación de paridad: https://github.com/xiaozealer/speech-mlx/blob/main/docs/PARITY.md
