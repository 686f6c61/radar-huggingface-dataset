# Tiendat88/PhoWhisper-medium-mlx-4bit

## Resumen

PhoWhisper-medium-mlx-4bit es una cuantización de 4 bits en formato MLX del modelo vinai/PhoWhisper-medium, un sistema de reconocimiento automático del habla (ASR) especializado en vietnamita. La conversión la ha realizado el usuario de la comunidad Tiendat88 y no está afiliada a VinAI, el desarrollador original del modelo base. El objetivo es permitir la inferencia en chips de Apple (Apple Silicon) mediante la librería mlx-whisper, reduciendo el peso del modelo a 436 MB.

El modelo resuelve la transcripción de audio en vietnamita en equipos Mac con memoria unificada, donde las versiones de 16 bits (1,52 GB) o 8 bits (814 MB) pueden resultar demasiado grandes para flujos de trabajo locales. La cuantización de 4 bits mantiene un WER (Word Error Rate) de 11,78 % en FLEURS vi y 8,45 % en Common Voice 17 vi, con una pérdida mínima respecto a la versión de 16 bits (11,64 % y 8,09 % respectivamente), según las mediciones del autor.

Es relevante porque demuestra que es posible ejecutar un modelo Whisper medium especializado en un idioma concreto en hardware de consumo Apple con un consumo de memoria máximo de 1,4 GB, facilitando aplicaciones de transcripción local sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) cuantizado en MLX |
| Parametros totales | No disponible (el modelo base PhoWhisper-medium deriva de Whisper medium; el número exacto de parámetros no se indica en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de Whisper medium, no especificada en la información) |
| Tipos de cuantizacion | 4-bit (capas Linear y Embedding cuantizadas con group_size=64; el resto en 16-bit) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | BSD 3-Clause |
| Formato de pesos | MLX (formato nativo de Apple MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantización de 4 bits de vinai/PhoWhisper-medium, que a su vez es una adaptación de Whisper medium al vietnamita. La arquitectura subyacente es la de Whisper: un transformer encoder-decoder diseñado para reconocimiento automático del habla. La cuantización aplica 4 bits a las capas Linear y Embedding con un tamaño de grupo de 64, manteniendo el resto de capas en 16 bits. El resultado es un repositorio de 0,4 GB (436 MB según la model card).

No se proporcionan detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información disponible. La model card indica que la conversión es comunitaria y no está afiliada a VinAI. Se recomienda citar el artículo original de PhoWhisper (ICLR 2024 Tiny Papers track) al utilizar el modelo.

## Capacidades

- Reconocimiento automático del habla en vietnamita.
- Transcripción de audio a texto con la opción de desactivar marcas de tiempo (`without_timestamps=True`), recomendada para modelos PhoWhisper pequeños.
- Ejecución local en Apple Silicon mediante mlx-whisper.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio más allá de ASR, ni modo de pensamiento.

## Casos de uso

- Transcripción local de reuniones en vietnamita en un Mac: el modelo permite convertir audio a texto sin enviar datos a la nube, con un consumo máximo de 1,4 GB de memoria, adecuado para equipos con memoria unificada limitada.
- Subtitulado de vídeos en vietnamita: aunque se recomienda desactivar las marcas de tiempo por la tendencia a omitir o repetir texto en modelos PhoWhisper pequeños, puede usarse para generar transcripciones que luego se alinean con herramientas externas.
- Procesamiento de notas de voz en aplicaciones móviles o de escritorio para Mac: la cuantización de 4 bits reduce el peso a 436 MB, facilitando la integración en apps locales.
- Análisis de llamadas o entrevistas en vietnamita: el modelo puede transcribir audio grabado para posterior análisis de texto, aunque no se ha evaluado con audio telefónico ni ruidoso.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en vietnamita, ejecutándose localmente en hardware Apple.
- Investigación en ASR para vietnamita: como punto de partida ligero para experimentos con modelos Whisper cuantizados en MLX, con métricas de WER documentadas en FLEURS y Common Voice 17.

## Benchmarks y rendimiento

Los datos de evaluación proporcionados por el autor (WER en %, menor es mejor; 300 clips aleatorios del conjunto de test por cada set):

| Modelo | Tamano | FLEURS vi | Common Voice 17 vi | Memoria pico |
|---|---|---|---|---|
| Original (PyTorch) | – | 11,29 | 8,09 | – |
| 16-bit (MLX, sin cuantizar) | 1,52 GB | 11,64 | 8,09 | 2,2 GB |
| 8-bit (MLX) | 814 MB | 11,63 | 8,09 | 1,8 GB |
| 4-bit (MLX) | 436 MB | 11,78 | 8,45 | 1,4 GB |

Diferencias de WER respecto a 16-bit (intervalo de confianza del 95 % con bootstrap pareado):

| Modelo | FLEURS vi | Common Voice 17 vi |
|---|---|---|
| 8-bit | -0,16 … +0,14 | +0,00 … +0,00 |
| 4-bit | -0,21 … +0,49 | -0,31 … +1,06 |

Método de medida: greedy (`temperature=0`), `language="vi"`, `without_timestamps=True`; sin puntuación, en minúsculas y con colocación unificada de tonos. La model card señala que el modelo escribe los números con letras mientras que las referencias de FLEURS usan dígitos, lo que infla el WER de FLEURS.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 1,4 GB de memoria pico según la model card (para la versión de 4 bits).
- GPU recomendadas: chips de Apple Silicon (serie M) mediante MLX; no se especifican modelos concretos de GPU NVIDIA o AMD.
- Cabe en hardware de consumo Apple con memoria unificada; no se indica compatibilidad con GPU de consumo NVIDIA/AMD en la información disponible.
- Opciones de despliegue: mlx-whisper (requiere ffmpeg). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto (audio) | WER FLEURS vi | WER CV17 vi | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PhoWhisper-medium-mlx-4bit (este) | 436 MB | No disponible | 11,78 | 8,45 | BSD 3-Clause | Hugging Face (comunidad) |
| PhoWhisper-medium-mlx-8bit | 814 MB | No disponible | 11,63 | 8,09 | BSD 3-Clause | Hugging Face (comunidad) |
| PhoWhisper-medium (original PyTorch) | No disponible | No disponible | 11,29 | 8,09 | BSD 3-Clause | Hugging Face (vinai) |
| PhoWhisper-medium-mlx-16bit | 1,52 GB | No disponible | 11,64 | 8,09 | BSD 3-Clause | Hugging Face (comunidad) |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: la model card advierte que los modelos PhoWhisper pequeños tienden a omitir o repetir texto cuando se solicitan marcas de tiempo; se recomienda `without_timestamps=True`.
- Limitaciones de contexto o idioma: el modelo solo soporta vietnamita. No se ha evaluado con audio largo, ruidoso, con solapamiento de hablantes ni llamadas telefónicas.
- Restricciones de licencia: BSD 3-Clause, con copyright de VinAI (2024). La conversión es comunitaria y no está afiliada a VinAI; se debe citar el artículo original de PhoWhisper.
- Caveats para producción: el rendimiento en condiciones reales (ruido, múltiples hablantes, audio telefónico) no está validado; el formato MLX limita el despliegue a hardware Apple; la cuantización de 4 bits introduce una degradación mínima pero medible en Common Voice 17 (diferencia de +0,36 puntos de WER respecto a 16-bit, con IC 95 % de -0,31 a +1,06).

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/PhoWhisper-medium-mlx-4bit
- Modelo base: https://huggingface.co/vinai/PhoWhisper-medium
- Versión 8-bit: https://huggingface.co/Tiendat88/PhoWhisper-medium-mlx-8bit
- mlx-whisper (PyPI): https://pypi.org/project/mlx-whisper/
- Artículo PhoWhisper (ICLR 2024 Tiny Papers track): no se proporciona URL directa en la información disponible; la referencia bibliográfica es Le, Nguyen y Nguyen (2024), "PhoWhisper: Automatic Speech Recognition for Vietnamese".
