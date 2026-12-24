# Tileward-Inc/Tileward-whisper-large-v3-turbo

## Resumen

Tileward-whisper-large-v3-turbo es una versión comprimida del modelo de reconocimiento automático del habla Whisper large-v3-turbo de OpenAI, distribuida por Tileward-Inc. El objetivo de la compresión es reducir el tamaño del fichero de pesos en un 65 % (factor de 2,9x), pasando de 1,62 GB a 0,56 GB, manteniendo una tasa de error de transcripción comparable al modelo original. Según la model card, en seis de los diez conjuntos de evaluación la tasa de error iguala a la de turbo y en los otros cuatro empeora entre 0,09 y 0,68 puntos.

El modelo es relevante para casos de uso donde el tamaño y el coste de despliegue importan tanto como la precisión, como la transcripción en dispositivos con recursos limitados, entornos on-premise o despliegues air-gapped. En una tarjeta de 20 GB permite 331 llamadas en vivo frente a las 301 del original, donde una llamada en vivo equivale a un segundo de audio transcrito por segundo.

La información disponible es escasa en cuanto a arquitectura interna, datos de entrenamiento y detalles de cuantización. Además, la model card indica explícitamente que los pesos no se publican en Hugging Face: el modelo se despliega a través de la plataforma de Tileward en cuenta propia, on-premise o air-gapped.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: Whisper large-v3-turbo, codificador-decodificador de OpenAI; el procedimiento de compresión de Tileward no se detalla) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Whisper large-v3-turbo usa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | No disponible (la model card indica "compressed by Tileward" sin detallar el método) |
| Idiomas soportados | No disponible en los metadatos; la evaluación menciona siete idiomas en FLEURS, entre ellos árabe, mandarín y japonés |
| Licencia | MIT |
| Formato de pesos | No disponible; los pesos no se publican en Hugging Face (la model card indica que se despliega con Tileward) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo de OpenAI: un modelo de reconocimiento automático del habla basado en encoder-decoder transformer, entrenado para transcribir audio en múltiples idiomas. La model card no describe cambios estructurales: la propuesta de Tileward es una compresión de pesos que reduce el fichero de 1,62 GB a 0,56 GB, sin reentrenar ni modificar la arquitectura, según se desprende de la descripción.

No se publican datos sobre el número de tokens de entrenamiento, composición del dataset, ni proceso de cuantización o compresión empleado. La evaluación se realizó sobre diez conjuntos de prueba: LibriSpeech test-clean y test-other, FLEURS en siete idiomas y 384 clips sintéticos de centro de llamadas. En seis de ellos la tasa de error es igual a la de turbo y en cuatro (test-other, árabe, mandarín y japonés) es entre 0,09 y 0,68 puntos superior.

## Capacidades

- Reconocimiento automático del habla en varios idiomas (el modelo base Whisper large-v3-turbo es multilingüe).
- Transcripción de audio a texto con una tasa de error cercana a la del modelo original en la mayoría de los conjuntos de evaluación.
- Ejecución en entornos con memoria limitada gracias la reducción del 65 % en el tamaño de los pesos.
- Despliegue en cuenta propia en la nube, on-premise o air-gapped a través de Tileward.
- Mayor capacidad de concurrencia: hasta 331 llamadas en vivo simultáneas en una tarjeta de 20 GB (frente a 301 del original).
- No se informan capacidades de traducción, diarización, marcas de tiempo ni tool calling en la información disponible.

## Casos de uso

- Transcripción de llamadas de centro de llamadas: el modelo se evaluó específicamente sobre 384 clips sintéticos de centro de llamadas, por lo que es adecuado para transcripción automatizada de audio telefónico con un coste de memoria reducido.
- Despliegue en dispositivos con recursos limitados: al ocupar 0,56 GB de pesos, puede ejecutarse en tarjetas con menos VRAM que el original, lo que facilita su integración en edge computing o hardware con memoria restringida.
- Entornos air-gapped u on-premise: la distribución a través de Tileward permite ejecutar la transcripción en infraestructura propia sin conexión externa, útil para organizaciones con requisitos de confidencialidad.
- Servicios de transcripción de alto volumen: las 331 llamadas en vivo por tarjeta de 20 GB permiten atender múltiples flujos de audio simultáneos en servicios de subtitulado o análisis de audio.
- Accesibilidad y generación de subtítulos: la reducción de tamaño reduce el coste de infraestructura para transcribir contenido audiovisual de forma masiva.
- Investigación en procesamiento de habla: al ser una versión MIT derivada de un modelo abierto, puede utilizarse como base para experimentos de reconocimiento del habla en lenguas europeas y otros idiomas.

## Benchmarks y rendimiento

La model card no publica una tabla de métricas numéricas por conjunto de pruebas. Los datos disponibles se limitan a la comparación cualitativa y a la tabla de eficiencia:

| Metrica | Whisper large-v3-turbo (original) | Tileward Whisper large-v3-turbo |
|---|---|---|
| Tamano del fichero | 1,62 GB | 0,56 GB (65 % menor, 2,9x) |
| Llamadas en vivo en una tarjeta de 20 GB | 301 | 331 |
| Tasa de error en 6 de 10 conjuntos | Referencia | Igual que turbo |
| Tasa de error en 4 de 10 conjuntos | Referencia | +0,09 a +0,68 puntos |

Los cuatro conjuntos donde empeora son LibriSpeech test-other, FLEURS en árabe, mandarín y japonés. Una llamada en vivo se define como un segundo de audio transcrito por segundo. No se han publicado resultados de benchmarks estándar (WER por conjunto, MMLU u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de pesos es de 0,56 GB, por lo que la inferencia puede caber en tarjetas consumer con poca memoria (por ejemplo, RTX 3060 o superiores), aunque no se dan cifras exactas.
- La model card cita una única referencia de rendimiento: 331 llamadas en vivo simultáneas en una tarjeta de 20 GB, lo que corresponde a una GPU de gama profesional (por ejemplo, RTX A4000 o L4, sin confirmación del modelo exacto).
- Opciones de despliegue: la model card indica despliegue mediante Tileward en cuenta propia en la nube, on-premise o air-gapped. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles salvo la cifra de llamadas en vivo por tarjeta mencionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openai/whisper-large-v3-turbo | No disponible | No disponible | 1,62 GB | MIT | Hugging Face |
| Tileward-whisper-large-v3-turbo | No disponible | No disponible | 0,56 GB | MIT | Solo mediante Tileward |
| openai/whisper-large-v3 | No disponible | No disponible | No disponible (el artículo de Tileward indica reducción del 68 % frente a large-v3) | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables (por ejemplo, distil-whisper) en la información proporcionada.

## Limitaciones y advertencias

- Degradación de precisión en cuatro de los diez conjuntos evaluados: LibriSpeech test-other, árabe, mandarín y japonés, con un aumento de la tasa de error de entre 0,09 y 0,68 puntos frente a turbo.
- Los pesos no se publican en Hugging Face: el modelo no es descargable directamente desde el repositorio y depende del servicio de Tileward para su despliegue.
- No se detalla el método de cuantización o compresión, lo que dificulta evaluar su impacto en dominios no cubiertos por la evaluación.
- Riesgo de alucinación propio de los modelos Whisper: la model card no aborda este aspecto, por lo que se debe considerar como un caveat de producción.
- Licencia MIT: permite uso comercial sin restricciones conocidas, pero el acceso a los pesos está condicionado por el canal de distribución de Tileward.
- Idiomas soportados no especificados en los metadatos; aunque se evalúa en siete idiomas, no se confirma la lista completa.
- No se informan sesgos conocidos por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Web de Tileward: https://tileward.com
- Investigación: https://tileward.com/research/a-smaller-speech-recogniser/
- Investigación general: https://tileward.com/research/
- Despliegue: https://tileward.com
