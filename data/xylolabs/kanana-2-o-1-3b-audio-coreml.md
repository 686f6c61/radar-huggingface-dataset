# Xylolabs/kanana-2-o-1.3b-audio-CoreML

## Resumen
kanana-2-o-1.3b-audio-CoreML es la conversión a Core ML de la torre de audio del modelo kanana-2-o-1.3b de Kakao, empaquetada por Xylolabs para ejecutarse en el Apple Neural Engine. No es un modelo de texto completo: incluye únicamente el codificador de audio y el proyector, que transforman hasta 30 segundos de voz en coreano o inglés en los embeddings que consume el decodificador de texto original de Kakao. Los pesos se almacenan en int8 (118 MB) y las activaciones en FP16.

El paquete resuelve el problema de ejecutar reconocimiento de voz local en Macs con Apple Silicon sin depender de la nube, manteniendo la precisión del modelo original con diferencias de error de entre -0,09 y +0,10 puntos porcentuales en los cuatro conjuntos de evaluación publicados. En un Mac mini con M4, una ventana de 30 segundos se procesa en 44 ms.

Es relevante porque demuestra una ruta viable para inferencia de ASR en el Neural Engine con una degradación mínima de precisión respecto al modelo FP32, y porque el decodificador de texto sigue siendo el original de Kakao (descarga de 3,1 GB) instalado aparte con PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio y proyector del modelo kanana-2-o-1.3b convertidos a Core ML (la arquitectura interna del codificador no se detalla) |
| Parametros totales | No disponible de forma explicita; el modelo base es de 1,3b y el paquete pesa 118 MB en int8 |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | Ventana fija de 3.000 frames mel (30 segundos de audio) |
| Tipos de cuantizacion | Pesos int8, activaciones FP16 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (otra) |
| Formato de pesos | Paquete Core ML (.mlpackage/.mlmodelc), repo de 0,1 GB |

## Arquitectura y entrenamiento
El paquete contiene solo la torre de audio del modelo kanana-2-o-1.3b de Kakao, es decir, el codificador de audio y el proyector, convertidos a Core ML para el Apple Neural Engine. La entrada se fija a una ventana de 3.000 frames mel (30 segundos) y la salida es un vector de 1.280 dimensiones por cada 80 ms de audio. Los pesos están cuantizados a int8 y las activaciones se mantienen en FP16.

No se proporciona información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre técnicas de entrenamiento del codificador de audio. La modificación realizada por Xylolabs consiste en la conversión a Core ML, la eliminación del decodificador de texto y la cuantización a int8.

## Capacidades
- Reconocimiento automático de voz (ASR) en coreano e inglés para clips de hasta 30 segundos.
- Extracción de embeddings de audio: una fila de 1.280 números por cada 80 ms de audio, lista para alimentar el decodificador de texto original de Kakao.
- Transcripción completa cuando se combina con el decodificador de texto de kakaocorp/kanana-2-o-1.3b (instalado aparte con PyTorch).
- Ejecución en el Apple Neural Engine mediante Core ML, con arranque en frío de unos 17 segundos y arranques posteriores de unos 6 segundos (incluido Python).
- No incluye generación de texto ni razonamiento por sí solo: esas funciones dependen del decodificador externo.

## Casos de uso
- Transcripción local en macOS: usar kanana_audio.py transcribe para convertir grabaciones de voz en coreano o inglés en texto sin salir del Mac, aprovechando el Neural Engine y la ventana de 30 segundos.
- Pipeline de subtitulado en tiempo casi real: dividir audio en ventanas de hasta 30 segundos, extraer embeddings con el paquete Core ML (44 ms por ventana en M4) y decodificar con el modelo de Kakao para generar subtítulos.
- Asistentes de voz integrados en aplicaciones de escritorio para Apple Silicon: el modelo corre en el Neural Engine y libera GPU/CPU para el resto de la aplicación.
- Indexación y búsqueda de audio: almacenar los embeddings de 1.280 dimensiones por frame de 80 ms y hacer búsqueda por similitud o recuperación semántica sobre archivos de voz.
- Prototipado de sistemas biométricos o de análisis de voz que requieran representaciones densas del audio en local, sin subir datos a servicios externos.
- Evaluación comparativa de codificadores de audio: usar los embeddings como entrada a clasificadores ligeros para tareas de detección de idioma o clasificación de segmentos.

## Benchmarks y rendimiento
Resultados publicados por el autor, con el decodificador de texto original detrás de ambas torres (menor es mejor):

| Conjunto de test | Medida | Original FP32 | Este paquete | Diferencia |
|---|---|---:|---:|---:|
| FLEURS Korean, 382 clips | CER | 4,31% | 4,41% | +0,10 [-0,01, +0,21] |
| Zeroth-Korean, 457 clips | CER | 5,49% | 5,40% | -0,09 [-0,18, -0,01] |
| FLEURS English, 647 clips | WER | 7,52% | 7,47% | -0,04 [-0,26, +0,17] |
| LibriSpeech test-clean, 2.611 clips | WER | 2,56% | 2,54% | -0,02 [-0,08, +0,03] |

Los 4.097 clips son de hasta 30 segundos. Entre corchetes se indica el intervalo de confianza del 95% de la diferencia en puntos. Latencia publicada: 44 ms por ventana de 30 segundos en un Mac mini con M4.

## Requisitos de hardware
- Apple Silicon con macOS 15 o superior y el Apple Neural Engine; el paquete está diseñado para ejecutarse en Neural Engine, no en GPU genérica.
- Tamaño en disco del paquete: 118 MB (pesos int8) dentro de un repo de 0,1 GB.
- Para la transcripción completa se necesita además PyTorch y el decodificador de Kakao, con una descarga de 3,1 GB.
- Latencia: 44 ms por ventana de 30 segundos en Mac mini M4; arranque en frío de unos 17 segundos y arranques posteriores de unos 6 segundos.
- Despliegue: Core ML (coremltools 9.0), con dependencias soundfile y soxr para el preprocesado de audio; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un paquete Core ML.

## Comparativa con modelos similares
No se han publicado comparativas con modelos comparables en la información disponible.

## Limitaciones y advertencias
- No es un modelo completo: solo contiene el codificador de audio y el proyector; sin el decodificador de texto de kakaocorp/kanana-2-o-1.3b no produce transcripciones.
- Ventana fija de 30 segundos: los audios más largos deben segmentarse externamente.
- Idiomas limitados a coreano e inglés; no hay soporte declarado para castellano.
- La licencia Kanana Open License Agreement exige cumplir la legislación y las Guidelines For Responsible AI de Kakao (sección 2.2), y esa condición se transmite con el modelo. Ofrecer el modelo mediante API, integración en sistemas o embebido en dispositivos requiere una licencia separada de Kakao (sección 4).
- La cuantización int8 introduce diferencias de precisión de hasta +0,10 puntos en CER en FLEURS Korean; el intervalo de confianza incluye el cero, pero conviene validar en el dominio de producción.
- Riesgo de alucinación y errores propios del decodificador de texto original, no evaluado en esta ficha.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-audio-CoreML
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Licencia: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/blob/main/LICENSE
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-audio-coreml/
- Guidelines For Responsible AI de Kakao: https://www.kakaocorp.com/page/detail/11462?lang=ENG
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
