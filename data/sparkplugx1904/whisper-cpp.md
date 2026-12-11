# Sparkplugx1904/whisper.cpp

## Resumen

Este repositorio es una réplica del espacio oficial `ggerganov/whisper.cpp` en Hugging Face, que contiene los pesos de los modelos Whisper de OpenAI convertidos al formato ggml para su uso con la implementación en C/C++ `whisper.cpp`. No se trata de un modelo nuevo ni de un entrenamiento propio: es una redistribución de artefactos derivados de Whisper, empaquetados para inferencia eficiente en CPU y GPU de gama baja. El autor del repositorio es el usuario `Sparkplugx1904`, que actúa únicamente como publicador de los binarios.

Whisper es un modelo de reconocimiento automático del habla (ASR) basado en una arquitectura transformer encoder-decoder entrenada con supervisión débil sobre cientos de miles de horas de audio etiquetado. La familia cubre seis tamaños (tiny, base, small, medium, large-v1, large-v2, large-v3 y large-v3-turbo), con variantes monolingües en inglés (`.en`) y multilingües, además de cuantizaciones q5_0, q5_1 y q8_0 en formato ggml.

La relevancia de este repositorio es práctica: permite descargar los pesos ya convertidos y cuantizados para ejecutar transcripción de audio sin dependencias de Python ni de PyTorch, con requisitos de memoria muy bajos (desde 31 MiB para tiny-q5_1 hasta 2,9 GiB para large-v3 en fp16). Es útil para despliegues en dispositivos edge, aplicaciones de escritorio y pipelines de transcripción con latencia controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI), pesos en formato ggml |
| Parametros totales | No disponible en la informacion proporcionada (la familia Whisper va de ~39 M a ~1550 M según variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (estándar de Whisper); no disponible como contexto de texto |
| Tipos de cuantizacion | fp16 sin cuantizar, q5_0, q5_1, q8_0 (formato ggml) |
| Idiomas soportados | Multilingüe en variantes sin sufijo `.en`; solo inglés en variantes `.en`; lista concreta de idiomas no disponible |
| Licencia | MIT |
| Formato de pesos | ggml (binarios `.bin` para whisper.cpp) |
| Tamano del repo | 32,5 GB |
| Variantes incluidas | tiny, base, small, medium, large-v1, large-v2, large-v3, large-v3-turbo (con y sin `.en`, y con cuantizaciones) |

## Arquitectura y entrenamiento

Los pesos corresponden a los modelos Whisper originales de OpenAI, que emplean una arquitectura transformer encoder-decoder con atención estándar. El encoder procesa espectrogramas mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva, con tokens especiales para detección de idioma, marcas de tiempo y transcripción. La conversión a ggml no altera la arquitectura, solo el formato de almacenamiento y el motor de inferencia.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento original, número de tokens, composición del corpus ni procesos de RLHF o DPO. Esos datos pertenecen a la documentación de OpenAI sobre Whisper y no se reproducen en esta model card. La innovación técnica relevante aquí es la propia conversión a ggml y las cuantizaciones q5_0, q5_1 y q8_0, que reducen el tamaño entre 3 y 5 veces respecto a fp16 con pérdida de precisión limitada, permitiendo ejecución en CPU con `whisper.cpp`.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en segmentos de hasta 30 segundos.
- Detección automática de idioma en las variantes multilingües.
- Generación de marcas de tiempo a nivel de segmento y de palabra (según opciones de `whisper.cpp`).
- Traducción de voz a texto en inglés desde otros idiomas (capacidad heredada de Whisper).
- Variantes monolingües `.en` optimizadas para inglés con mayor precisión en ese idioma.
- Variante `large-v3-turbo` con decoder reducido para menor latencia.
- No soporta tool calling, function calling ni razonamiento multi-step: es un modelo puramente ASR.
- No soporta visión, audio nativo más allá de la entrada de espectrograma, ni modo "thinking".

## Casos de uso

- Transcripción en tiempo real en aplicaciones de escritorio: con `large-v3-turbo-q5_0` (547 MiB) se puede transcribir audio en streaming en un portátil sin GPU dedicada, usando `whisper.cpp` con backend CPU o Metal.
- Subtitulado automático de vídeo: la generación de marcas de tiempo permite producir ficheros SRT/VTT directamente; `small` o `medium` ofrecen un equilibrio razonable entre calidad y velocidad para este flujo.
- Asistentes de voz en dispositivos edge: `tiny-q5_1` (31 MiB) cabe en microcontroladores con suficiente RAM y permite comandos de voz offline sin conexión.
- Pipelines de transcripción por lotes en servidores sin GPU: `large-v3-q5_0` (1,1 GiB) procesa horas de audio en CPU con un consumo de memoria contenido, adecuado para archivística o análisis de reuniones.
- Aplicaciones de accesibilidad: dictado por voz en tiempo real en sistemas operativos de escritorio, con la variante `.en` para inglés o multilingüe para otros idiomas.
- Investigación en ASR: uso como línea base reproducible en formato ggml para comparar cuantizaciones o medir latencia en distintos hardware sin depender de PyTorch.
- Transcripción de llamadas o atención al cliente: procesamiento offline de grabaciones con `medium` para obtener texto y marcas de tiempo, preservando la privacidad al no enviar audio a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tamaños en disco y hashes SHA de cada variante, sin métricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (según tamaño en disco del fichero ggml, más overhead de runtime):
  - tiny: 75 MiB (fp16), 31-42 MiB cuantizado.
  - base: 142 MiB, 57-78 MiB cuantizado.
  - small: 466 MiB, 181-252 MiB cuantizado.
  - medium: 1,5 GiB, 514-785 MiB cuantizado.
  - large-v1/v2/v3: 2,9 GiB, 1,1-1,5 GiB cuantizado.
  - large-v3-turbo: 1,5 GiB, 547-834 MiB cuantizado.
- GPU recomendadas: cualquier GPU con backend soportado por `whisper.cpp` (CUDA, Metal, Vulkan, OpenCL). Para `large-v3` en fp16 se recomienda al menos 4 GB de VRAM; para cuantizado q5_0 basta con 2 GB.
- Cabe en GPU de consumo: sí, todas las variantes caben en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.). Las variantes tiny y base funcionan incluso en iGPU.
- Opciones de despliegue: `whisper.cpp` (principal), bindings de Python (`whisper-cpp-python`), integraciones en aplicaciones como `whisper.cpp` server, y conversión a otros formatos si se requiere. No está pensado para vLLM ni TGI, que no soportan este formato.
- Latencia y throughput: no disponibles en la información proporcionada; dependen fuertemente del hardware y del tamaño del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Whisper (este repo, ggml) | ~39 M a ~1550 M según variante | 30 s por segmento | q5_0, q5_1, q8_0 | MIT | ggml |
| Whisper original (OpenAI) | mismos tamaños | 30 s | no nativa (fp16/fp32) | MIT | PyTorch/safetensors |
| faster-whisper (CTranslate2) | mismos tamaños | 30 s | int8, int8_float16, float16 | MIT | CTranslate2 |
| wav2vec 2.0 (Meta) | ~95 M a ~317 M | variable, no fija a 30 s | no nativa | MIT (mayoría de variantes) | PyTorch |

La comparación con `faster-whisper` es la más directa: ambos ofrecen los mismos pesos con distintos motores de inferencia; `whisper.cpp` prioriza portabilidad y ausencia de dependencias, mientras que `faster-whisper` suele ofrecer mayor throughput en GPU. `wav2vec 2.0` es una alternativa ASR pero con enfoque y ecosistema distintos.

## Limitaciones y advertencias

- Este repositorio es una réplica no oficial del espacio de `ggerganov`; conviene verificar los hashes SHA contra el repositorio original antes de usarlos en producción.
- Whisper puede alucinar texto en segmentos con silencio, ruido o música, especialmente en las variantes más pequeñas.
- La ventana de audio está fijada a 30 segundos por segmento; audios más largos requieren segmentación externa (gestionada por `whisper.cpp`, pero con posibles errores en los cortes).
- Las variantes `.en` solo transcriben inglés; usar una variante multilingüe es obligatorio para otros idiomas.
- La calidad cae en idiomas con pocos recursos y en audio con acento marcado, ruido de fondo o solapamiento de hablantes.
- Las cuantizaciones q5_0/q5_1 introducen pérdida de precisión frente a fp16; para máxima calidad usar los pesos sin cuantizar.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los términos del modelo Whisper original de OpenAI, ya que este repositorio solo redistribuye la conversión.
- No hay garantía de mantenimiento ni actualizaciones por parte del autor de esta réplica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sparkplugx1904/whisper.cpp
- Repositorio oficial de pesos ggml: https://huggingface.co/ggerganov/whisper.cpp
- Proyecto whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Modelos en whisper.cpp: https://github.com/ggerganov/whisper.cpp/tree/master/models
- Whisper original de OpenAI: https://github.com/openai/whisper
