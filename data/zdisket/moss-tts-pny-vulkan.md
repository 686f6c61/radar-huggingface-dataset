# ZDisket/moss-tts-pny-vulkan

## Resumen

moss-tts-pny-vulkan es un conjunto de pesos pre-exportados para MOSS-TTS, un sistema de síntesis de voz (text-to-speech) ajustado mediante fine-tuning, empaquetado específicamente para inferencia en GPU mediante Vulkan y en CPU mediante instrucciones SIMD nativas. El autor del repositorio es el usuario ZDisket, que publica los artefactos ya convertidos en lugar del modelo original, de modo que puedan ejecutarse con el binario `moss-tts` sin necesidad de un stack de Python ni de frameworks de aprendizaje profundo en tiempo de ejecución.

El paquete incluye el backbone de MOSS-TTS en dos precisiones (FP16 e INT8 por fila), el decodificador del códec de audio de MOSS, un vocoder iSTFTNet2 que convierte de 50 Hz a 48 kHz y el tokenizador de texto con la tabla de hablantes. El objetivo es ofrecer una ruta de despliegue ligera y portable para síntesis de voz de alta frecuencia de muestreo, orientada a equipos donde no se dispone de CUDA o donde se prefiere una dependencia mínima.

La información publicada es escasa: no se detallan la licencia, los idiomas soportados, el número de parámetros del modelo base ni resultados de evaluación. Los datos disponibles se limitan a la lista de ficheros, sus tamaños y un ejemplo de invocación de la herramienta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MOSS-TTS (backbone de síntesis de voz) con decodificador de códec de audio y vocoder iSTFTNet2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (5,6 GB) e INT8 por fila (2,8 GB) para el backbone; codec 1,6 GB; vocoder 121 MB |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | binarios propietarios del runtime (`tts-f16.bin`, `tts-int8.bin`, `codec.bin`, `vocoder.bin`, `tokenizer.bin`) con ficheros `.tsv` asociados |
| Frecuencia de muestreo de salida | 48 kHz (vocoder iSTFTNet2, 50 Hz a 48 kHz) |
| Backends de ejecucion | Vulkan (GPU) y SIMD nativo (CPU) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del backbone MOSS-TTS más allá de su nombre y de que se trata de un modelo ajustado (fine-tuned). Se sabe que el pipeline completo consta de tres etapas: un backbone que genera representaciones de audio, un decodificador de códec de audio de MOSS (1,6 GB) y un vocoder iSTFTNet2 (121 MB) que eleva la señal de 50 Hz a 48 kHz. El vocoder iSTFTNet2 es una variante de iSTFTNet, un modelo generativo que combina estimación espectral con transformada inversa de Fourier de corto plazo, lo que explica la salida a 48 kHz.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre el proceso de fine-tuning aplicado. Tampoco se detalla si el backbone emplea atención completa, atención lineal u otra variante. La innovación destacable del paquete es de despliegue, no de modelado: la exportación a binarios propios con cuantización INT8 por fila y la doble ruta Vulkan/CPU SIMD permiten ejecutar el sistema sin CUDA y con un consumo de memoria reducido (2,8 GB en INT8 para el backbone).

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) con salida a 48 kHz.
- Selección de hablante mediante la tabla de hablantes incluida en `tokenizer.bin`.
- Ejecución en GPU a través de Vulkan, lo que permite usar tarjetas de distintos fabricantes.
- Ejecución en CPU mediante instrucciones SIMD nativas, sin necesidad de GPU.
- Dos niveles de precisión intercambiables (FP16 e INT8) para ajustar memoria y calidad.
- No se documentan capacidades de clonación de voz, control de emociones, multilingüismo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Síntesis de voz en equipos sin CUDA: al ejecutarse sobre Vulkan o CPU SIMD, el modelo puede desplegarse en estaciones de trabajo con GPU de otros fabricantes o en servidores sin acelerador dedicado, manteniendo una salida a 48 kHz.
- Generación de audio para aplicaciones de escritorio: el binario `moss-tts` y los ficheros en `assets/` permiten integrar la síntesis en herramientas nativas sin arrastrar un entorno Python completo.
- Lectura de textos largos en sistemas embebidos o de recursos limitados: la variante INT8 del backbone (2,8 GB) reduce el requisito de memoria frente a FP16 (5,6 GB), lo que facilita su uso en máquinas con RAM o VRAM moderadas.
- Prototipado rápido de interfaces de voz: el ejemplo de invocación por línea de comandos (`--text ... --output out.wav`) permite generar muestras en segundos para validar guiones y voces antes de integrar un servicio completo.
- Producción de audiolibros o contenido narrado: la frecuencia de muestreo de 48 kHz del vocoder iSTFTNet2 es adecuada para material que se distribuirá en vídeo o podcast, donde se espera audio de calidad.
- Pruebas de accesibilidad en aplicaciones: la posibilidad de elegir hablante desde la tabla incluida permite generar avisos hablados con distintas voces en entornos de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para el backbone: 5,6 GB en FP16 y 2,8 GB en INT8, a los que se suman 1,6 GB del decodificador de códec y 121 MB del vocoder.
- Consumo total aproximado: en torno a 7,3 GB en FP16 y 4,5 GB en INT8, sin contar el overhead del runtime.
- GPU recomendadas: no disponible; el backend Vulkan es compatible con GPUs de distintos fabricantes, pero el autor no especifica modelos concretos (A100, H100, RTX 4090 u otros).
- CPU: la ruta SIMD nativa permite inferencia sin GPU; no se indica el conjunto de instrucciones mínimo (AVX2, AVX-512, NEON, etc.).
- Despliegue: binario `moss-tts` con los ficheros en un directorio `assets/`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información publicada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación rigurosa con otros sistemas TTS.

## Limitaciones y advertencias

- La licencia no está indicada, por lo que no puede confirmarse si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en producción.
- No se declaran los idiomas soportados; la calidad en castellano es desconocida y no hay muestras publicadas.
- No se documenta el proceso de entrenamiento ni el dataset, lo que impide evaluar sesgos de voz, acento o género.
- Al ser un modelo generativo de audio, existe riesgo de artefactos, pronunciaciones incorrectas y alucinaciones en la prosodia, especialmente con texto fuera de dominio.
- Los pesos están en un formato binario propio del runtime `moss-tts`; no son compatibles directamente con safetensors, GGUF ni con frameworks estándar como PyTorch o ONNX.
- El repositorio no tiene descargas ni valoraciones, y su fecha de creación es reciente; no hay evidencia de validación por parte de la comunidad.
- No se especifican los requisitos mínimos de CPU (conjunto de instrucciones SIMD) ni de driver Vulkan, lo que puede provocar fallos en equipos antiguos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ZDisket/moss-tts-pny-vulkan
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
