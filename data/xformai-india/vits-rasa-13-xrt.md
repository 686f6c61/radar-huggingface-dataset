# XformAI-india/vits-rasa-13-xrt

## Resumen

vits-rasa-13-xrt es un paquete de pesos cuantizados del modelo de síntesis de voz ai4bharat/vits_rasa_13, publicado por XformAI-india para su propio runtime de inferencia denominado XRT (formato de fichero `.xrt`). El modelo base es un sistema VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) de AI4Bharat que cubre trece lenguas de la India con un único modelo de voz. Este repositorio no contiene pesos nuevos entrenados desde cero, sino conversiones del modelo base a distintas anchuras de bits para despliegue en dispositivos móviles.

La relevancia del paquete es práctica: ofrece seis variantes de cuantización (16, 8, 6, 5, 4 y 3 bits) con ficheros de entre 40,9 MB y 62,6 MB, pensadas para ejecutarse en teléfonos Android de gama media. El autor documenta una prueba de inteligibilidad sobre cuatro frases en bengalí y mediciones de velocidad en un SoC MediaTek Dimensity 1200, lo que permite al desarrollador elegir el compromiso entre tamaño, fidelidad espectral y velocidad de reproducción.

El repositorio es pequeño (0,3 GB) y no incluye información sobre el entrenamiento original, los idiomas exactos cubiertos ni los datos del modelo base más allá de su identificador. La licencia declarada es CC-BY-4.0, heredada del modelo base según indica la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end, modelo base ai4bharat/vits_rasa_13) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada de texto, no contexto conversacional) |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits (formato `.xrt` para el runtime XRT) |
| Idiomas soportados | trece lenguas de la India (el autor no enumera cuáles) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.xrt` (runtime XformAI); no se distribuyen safetensors ni GGUF en este repo |

Detalle de los ficheros publicados:

| Fichero | Bits | Tamano | Palabras oidas distinto (4 frases bengali) | Espectro distinto del pack de 16 bits | Velocidad en Dimensity 1200 (veces mas rapido que la reproduccion) |
|---|---|---|---|---|---|
| vits-rasa-13-f16.xrt | 16 | 62,6 MB | 0 de 28 | - | 1,3 |
| vits-rasa-13-q8.xrt | 8 | 48,2 MB | 1 de 28 | 3-4% | 2,0 |
| vits-rasa-13-q6.xrt | 6 | 46,4 MB | 0 de 28 | 3-4% | 2,0 |
| vits-rasa-13-q5.xrt | 5 | 44,5 MB | 0 de 28 | 6-7% | 1,9 |
| vits-rasa-13-q4.xrt | 4 | 42,7 MB | 0 de 28 | 10-12% | 1,9 |
| vits-rasa-13-q3.xrt | 3 | 40,9 MB | 0 de 28 | 39-44% | 2,0 |

## Arquitectura y entrenamiento

El modelo base ai4bharat/vits_rasa_13 emplea la arquitectura VITS, un sistema de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con pérdidas de reconstrucción espectral y de duración. VITS genera waveforms directamente a partir de texto sin necesidad de un vocoder separado en la fase de inferencia. El repositorio XRT no aporta detalles adicionales sobre la arquitectura interna del modelo base.

En cuanto al proceso de cuantización, el autor indica que los packs de 6, 5, 4 y 3 bits se generaron a partir de los valores del pack de 16 bits (no del de 8 bits), y que solo las 88 matrices grandes se almacenan a la anchura reducida; por eso los ficheros apenas difieren en tamaño entre variantes. No se documentan los datos de entrenamiento del modelo original (número de tokens, composición del corpus, horas de audio por idioma) ni si hubo ajuste fino posterior. Tampoco se describe el funcionamiento interno del runtime XRT más allá del formato de fichero.

## Capacidades

- Síntesis de voz (text-to-speech) en trece lenguas de la India con un único modelo de voz.
- Generación de audio directamente desde texto mediante la arquitectura VITS del modelo base.
- Despliegue en dispositivos móviles: los packs de 40-63 MB están pensados para ejecutarse en teléfonos Android de gama media (probado en Dimensity 1200).
- Reproducción más rápida que tiempo real en el dispositivo de prueba: entre 1,3 y 2,0 veces la velocidad de reproducción según el pack.
- Selección de compromiso calidad/tamaño mediante seis anchuras de bits documentadas.
- No se documentan capacidades de clonación de voz, control de estilo, emoción, tool calling ni procesamiento multimodal.

## Casos de uso

- Lectura de noticias y artículos en lenguas indias dentro de aplicaciones móviles: el pack de 8 bits (48,2 MB) es el que el autor usa en su aplicación y ofrece reproducción al doble de velocidad que tiempo real en un Dimensity 1200, suficiente para lectura por voz en primer plano.
- Accesibilidad para personas con discapacidad visual: un TTS de 40-63 MB puede integrarse en lectores de pantalla Android sin requerir conexión a un servidor, cubriendo trece lenguas con un solo modelo.
- Asistentes de voz sin conexión en zonas con conectividad limitada: el tamaño reducido y la inferencia local permiten respuestas habladas en tiempo real sin depender de la nube.
- Aprendizaje de idiomas: reproducción de frases en lenguas indias para prácticas de pronunciación, usando el pack de 16 bits (62,6 MB) cuando la fidelidad es prioritaria y el de 4 bits (42,7 MB) cuando prima el tamaño.
- Navegación y avisos por voz en aplicaciones de transporte o mapas: el pack de 6 bits (46,4 MB) mantiene inteligibilidad completa en la prueba de reconocimiento (0 de 28 palabras mal oídas) con una desviación espectral del 3-4 %.
- Audiolibros y contenido pregrabado generado en lote: el pack de 5 bits (44,5 MB) ofrece un equilibrio razonable (6-7 % de desviación espectral) para generar audio fuera de línea en servidor antes de distribuirlo.
- Prototipado rápido de interfaces de voz en lenguas indias: el pack de 16 bits sirve como referencia de calidad para comparar contra las variantes cuantizadas antes de decidir el despliegue final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MOS, MCD, WER sobre corpus completos) en la información disponible. El autor solo aporta las siguientes mediciones internas:

| Metrica | Resultado |
|---|---|
| Inteligibilidad (4 frases bengalí, reconocedor ASR) | 0 de 28 palabras mal oídas en los packs de 16, 6, 5, 4 y 3 bits; 1 de 28 en el de 8 bits |
| Desviación espectral respecto al pack de 16 bits | 3-4 % (8 y 6 bits), 6-7 % (5 bits), 10-12 % (4 bits), 39-44 % (3 bits) |
| Velocidad en MediaTek Dimensity 1200 | 1,3x (16 bits), 1,9-2,0x (resto de packs) respecto a la velocidad de reproducción |

## Requisitos de hardware

- Almacenamiento: entre 40,9 MB (3 bits) y 62,6 MB (16 bits) por pack; el repositorio completo ocupa 0,3 GB.
- RAM/VRAM: no se especifica el consumo en memoria en inferencia; por el tamaño de los ficheros, cabe holgadamente en la memoria de cualquier teléfono Android moderno.
- GPU recomendadas: el autor solo documenta ejecución en CPU de un MediaTek Dimensity 1200 (SoC móvil). No se proporcionan datos para A100, H100, RTX 4090 ni otras GPU de escritorio o servidor.
- Cabe en GPU de consumo: sí, por tamaño de pesos, aunque no se documenta soporte para CUDA ni para GPUs de escritorio.
- Opciones de despliegue: exclusivamente el runtime XRT de XformAI (formato `.xrt`). No se distribuyen pesos en safetensors, GGUF ni otros formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: en el Dimensity 1200, factor de 1,3 a 2,0 veces la velocidad de reproducción según el pack; no hay datos de latencia absoluta ni de throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-rasa-13-xrt (este) | TTS VITS cuantizado | 13 lenguas de la India | 40,9-62,6 MB por pack | CC-BY-4.0 | `.xrt` (runtime XRT) |
| ai4bharat/vits_rasa_13 | TTS VITS original | 13 lenguas de la India | no disponible | no disponible en esta ficha | pesos originales del modelo base |
| Alternativas TTS multilingues indias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de calidad.

## Limitaciones y advertencias

- El pack de 3 bits presenta una desviación espectral del 39-44 % respecto al de 16 bits; el propio autor advierte que debe escucharse antes de usarlo.
- La evaluación de inteligibilidad se limita a cuatro frases en bengalí y un único reconocedor ASR; no cubre las trece lenguas ni otros acentos.
- No se enumeran las trece lenguas cubiertas ni se aportan muestras de audio por idioma.
- El modelo solo es utilizable con el runtime XRT de XformAI; no hay conversión documentada a formatos estándar (ONNX, GGUF, safetensors).
- No se documentan sesgos, comportamiento en textos fuera de dominio ni robustez ante números, siglas o puntuación.
- Riesgo de alucinación no aplica en el sentido habitual de los LLM, pero sí existe riesgo de pronunciación incorrecta en palabras desconocidas o préstamos lingüísticos.
- La licencia CC-BY-4.0 permite uso comercial con atribución; sin embargo, la licencia del modelo base no se detalla en este repositorio y conviene verificarla antes de producción.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin validación externa de la comunidad.
- Las fechas de creación (2026-12-01) y de generación de los packs (2026-12-05) figuran en el futuro respecto a la fecha habitual de consulta; conviene verificar la integridad del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/vits-rasa-13-xrt
- Modelo base: https://huggingface.co/ai4bharat/vits_rasa_13
- No se han encontrado en la búsqueda web papers, blogs, repositorios de código ni demos adicionales asociados a este modelo.
