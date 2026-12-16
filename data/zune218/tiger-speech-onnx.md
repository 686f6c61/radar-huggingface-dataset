# zune218/tiger-speech-onnx

## Resumen

`zune218/tiger-speech-onnx` es la exportación a formato ONNX de TIGER-speech, un modelo ligero de separación de fuentes de voz para dos hablantes desarrollado originalmente por JusperLee y presentado en ICLR 2025. El modelo original solo distribuía pesos en `safetensors`; esta versión los convierte a ONNX (opset 17) sin reentrenar ni modificar los pesos, con una diferencia máxima absoluta de 3,59e-05 frente al modelo PyTorch sobre una entrada de prueba.

La relevancia de esta ficha radica en que permite ejecutar la separación de voz en entornos donde no hay PyTorch disponible, como aplicaciones de escritorio, móviles o pipelines de inferencia en C++/Rust con ONNX Runtime. El archivo pesa 44.315.200 bytes (aproximadamente 42,3 MiB) y opera sobre ventanas fijas de 4 segundos a 16 kHz en el dominio STFT (ventana 640, hop 160, 401 frames), con STFT e iSTFT realizados fuera del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TIGER (modelo de separación de voz, ICLR 2025); detalles internos no disponibles en la información proporcionada |
| Parametros totales | No disponible (el archivo ONNX ocupa 44.315.200 bytes; el número de parámetros no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 4 segundos a 16 kHz (401 frames STFT, ventana 640, hop 160) |
| Tipos de cuantizacion | No disponible (el tag indica `base_model:quantized:JusperLee/TIGER-speech`, pero no se detalla el esquema de cuantización) |
| Idiomas soportados | No disponible (es un modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), archivo único `tiger-speech.onnx` |

## Arquitectura y entrenamiento

TIGER es un modelo de separación de voz para dos hablantes presentado en ICLR 2025. La información disponible no detalla la arquitectura interna (tipo de bloques, mecanismos de atención o capas recurrentes), el número de parámetros ni la composición del dataset de entrenamiento. Se sabe que el modelo opera en el dominio STFT: la entrada se transforma con ventana de 640 muestras y hop de 160 a 16 kHz, generando 401 frames por ventana de 4 segundos, y la STFT/iSTFT se ejecuta fuera del grafo ONNX.

La exportación a ONNX (opset 17) se realizó sin reentrenar ni modificar los pesos originales. La fidelidad numérica frente al modelo PyTorch es alta: la diferencia máxima absoluta medida sobre una entrada de prueba es de 3,59e-05. No se dispone de información sobre si el entrenamiento original incluyó técnicas como RLHF, DPO o decodificación especulativa (no aplicables en un modelo de separación de audio).

## Capacidades

- Separación de voz de dos hablantes en audio a 16 kHz.
- Procesamiento por ventanas fijas de 4 segundos (401 frames STFT, ventana 640, hop 160).
- Ejecución mediante ONNX Runtime en múltiples plataformas (CPU, GPU, móvil, embebido) sin dependencia de PyTorch.
- STFT e iSTFT deben implementarse fuera del modelo (no están incluidas en el grafo ONNX).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto (es un modelo de audio).
- No se indica soporte de vision, audio generativo ni modo thinking.

## Casos de uso

- **Transcripción de reuniones con múltiples hablantes**: el modelo separa dos voces superpuestas antes de pasar el audio a un sistema ASR, mejorando la precisión de la transcripción en grabaciones donde dos personas hablan a la vez. La ventana fija de 4 segundos encaja con el procesamiento por chunks típico de pipelines ASR.
- **Edición de pódcasts y entrevistas**: permite aislar la voz de cada participante a partir de una mezcla mono, facilitando la limpieza de ruido cruzado y el reequilibrado de niveles por hablante.
- **Aplicaciones móviles y de escritorio sin PyTorch**: al estar en ONNX, puede integrarse en apps nativas (iOS, Android, Windows) mediante ONNX Runtime, reduciendo el tamaño de despliegue frente a un entorno PyTorch completo.
- **Pipelines de inferencia en C++ o Rust**: el formato ONNX permite cargar el modelo en servicios de backend ligeros con ONNX Runtime, útil en entornos de producción donde no se quiere arrastrar dependencias de Python.
- **Preprocesado para diarización**: la salida de dos pistas separadas puede alimentar un sistema de diarización o de identificación de hablante, simplificando la asignación de turnos.
- **Prototipado en notebooks y entornos edge**: el archivo único de ~42 MiB y la licencia Apache 2.0 facilitan pruebas rápidas en dispositivos con recursos limitados, siempre que se implemente la STFT/iSTFT fuera del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la diferencia máxima absoluta de 3,59e-05 frente al modelo PyTorch original sobre una entrada de prueba, lo que valida la fidelidad de la exportación pero no el rendimiento de separación (SDR, SI-SNR, etc.).

## Requisitos de hardware

- **VRAM estimada**: el archivo ONNX ocupa 44.315.200 bytes (~42,3 MiB); la VRAM necesaria para inferencia depende del runtime y del tamaño de batch, pero el modelo es lo suficientemente pequeño para ejecutarse en CPU.
- **GPU recomendadas**: no se especifican; por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU moderna es suficiente. No se requiere A100 ni H100.
- **Cabe en GPU consumer**: sí, con amplio margen, dado el tamaño del archivo.
- **Opciones de despliegue**: ONNX Runtime (CPU, CUDA, TensorRT, CoreML, DirectML), posible conversión adicional a otros formatos compatibles con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de separación de audio).
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zune218/tiger-speech-onnx | No disponible (archivo 42,3 MiB) | Ventana fija 4 s a 16 kHz | No disponible | Apache 2.0 | Hugging Face (ONNX) |
| JusperLee/TIGER-speech (original) | No disponible | Ventana fija 4 s a 16 kHz | No disponible en esta ficha | Apache 2.0 | Hugging Face (safetensors) |
| Otros modelos de separación de voz (p. ej. SepFormer, MossFormer) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

La única comparativa directa disponible es frente al modelo original `JusperLee/TIGER-speech`, del que esta ficha es una exportación ONNX sin cambios en los pesos. No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- **Ventana fija de 4 segundos**: el modelo no procesa audio de duración arbitraria de forma nativa; es necesario trocear la señal en ventanas de 4 segundos y gestionar los solapamientos o transiciones.
- **STFT/iSTFT externas**: el grafo ONNX no incluye las transformadas; el integrador debe implementarlas con los parámetros exactos (ventana 640, hop 160, 401 frames a 16 kHz) para que la salida sea correcta.
- **Solo dos hablantes**: no está diseñado para separar más de dos voces simultáneas.
- **Frecuencia de muestreo fija a 16 kHz**: audio a otras frecuencias debe remuestrearse antes de la inferencia.
- **Riesgo de artefactos y alucinaciones de audio**: como todo modelo de separación, puede introducir artefactos o distorsión en pasajes con solapamiento severo o ruido de fondo; no se han publicado métricas de calidad en esta ficha.
- **Licencia Apache 2.0**: permite uso comercial con atribución, pero se recomienda revisar el archivo `LICENSE` del repositorio y respetar la atribución al trabajo original de JusperLee y contribuidores.
- **Repositorio con 0 descargas y 0 likes**: no hay evidencia de uso en producción ni validación comunitaria de esta exportación concreta.
- **Cuantización**: el tag indica `base_model:quantized:JusperLee/TIGER-speech`, pero no se detalla el esquema de cuantización aplicado, lo que impide evaluar posibles pérdidas de precisión adicionales.
- **Sin benchmarks publicados**: no hay datos de SDR/SI-SNR que permitan comparar el rendimiento de separación con otras alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zune218/tiger-speech-onnx
- Modelo base original: https://huggingface.co/JusperLee/TIGER-speech
- Paper TIGER (ICLR 2025): no disponible en la información proporcionada
- Repositorio de código original: no disponible en la información proporcionada
- Demos: no disponibles en la información proporcionada
