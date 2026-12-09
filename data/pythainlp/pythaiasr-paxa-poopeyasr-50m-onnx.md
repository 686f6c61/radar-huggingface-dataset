# pythainlp/pythaiasr-paxa-poopeyasr-50m-onnx

## Resumen

pythaiasr-paxa-poopeyasr-50m-onnx es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) paxalabs/paxa-poopeyasr-50m, publicada por el equipo de PyThaiASR (pythainlp). El modelo original lo desarrolla PaxaLabs y está orientado específicamente al tailandés, con soporte para inglés, code-switching tailandés-inglés y el dialecto isan. Esta versión ONNX añade cuantizaciones INT8 e INT4 que reducen el tamaño de los pesos de aproximadamente 185 MB en FP32 a 47 MB en INT8 y 31 MB en INT4, lo que facilita el despliegue en entornos con recursos limitados mediante onnxruntime.

El modelo resuelve el problema de la transcripción de voz en tailandés en escenarios de producción donde no se dispone de GPU o donde el coste de inferencia debe minimizarse. Es relevante ahora porque la combinación de un modelo compacto de 50 millones de parámetros con cuantización agresiva permite ejecutar ASR en CPU, dispositivos embebidos o navegador, manteniendo capacidades avanzadas como marcas de tiempo a nivel de sílaba y streaming en vivo.

La arquitectura subyacente no se detalla en la información disponible; el repositorio se organiza en varios grafos ONNX especializados (front, pos, cut, frame_encoder, syllable_reader) que sugieren un pipeline modular de procesamiento de audio. La licencia es CC-BY-SA 4.0, lo que permite uso comercial con atribución y compartir bajo la misma licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline modular ONNX con grafos front, pos, cut, frame_encoder y syllable_reader) |
| Parámetros totales | ~50M (según el nombre del modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantización | FP32, INT8 (dinámica), INT4 (MatMulNBits) |
| Idiomas soportados | tailandés, inglés, code-switching tailandés-inglés, isan |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | ONNX (front.fp32.onnx, pos.fp32.onnx, cut.fp32.onnx, frame_encoder.*.onnx, syllable_reader.*.onnx) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base paxalabs/paxa-poopeyasr-50m. La exportación ONNX se descompone en cinco grafos: front (aproximadamente 1,5 MB), pos (1,1 MB), cut (5,0 MB), frame_encoder y syllable_reader (185 MB en FP32 cada par). Esta separación sugiere un pipeline con etapas diferenciadas de preprocesado, segmentación y codificación/decodificación de frames y sílabas, aunque no se especifican los detalles de cada componente.

No se dispone de información sobre el número de tokens de audio utilizados en el entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia cuantización INT4 mediante MatMulNBits y la capacidad de streaming en vivo con marcas de tiempo a nivel de sílaba.

## Capacidades

- Reconocimiento automático del habla (ASR) en tailandés e inglés, incluyendo code-switching entre ambos idiomas.
- Soporte del dialecto isan.
- Transcripción de clips completos (modo offline).
- Streaming en vivo de audio con transcripción incremental.
- Generación de marcas de tiempo a nivel de sílaba (syllable-level timestamps).
- Ejecución mediante onnxruntime en FP32, INT8 e INT4.
- Integración con la librería PyThaiASR mediante una API simple (`asr()`).
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y entrevistas en tailandés: el modelo procesa clips completos en modo offline y devuelve texto con marcas de tiempo por sílaba, lo que facilita la alineación con grabaciones y la generación de subtítulos.
- Subtitulado automático de vídeo: las marcas de tiempo a nivel de sílaba permiten sincronizar subtítulos con precisión en contenido en tailandés o con code-switching tailandés-inglés.
- Asistentes de voz en dispositivos embebidos: la versión INT4 de 31 MB cabe en dispositivos con memoria muy limitada y puede ejecutarse en CPU mediante onnxruntime, habilitando dictado o comandos de voz locales.
- Transcripción en streaming para atención al cliente: el modo de streaming en vivo permite transcribir llamadas en tiempo real, útil para agentes que necesitan texto inmediato de la conversación.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: la cuantización INT8 reduce el coste computacional y de memoria, permitiendo procesar grandes volúmenes de audio en infraestructura CPU estándar.
- Aplicaciones web del lado del cliente: al ser ONNX y tener un tamaño reducido en INT4, puede desplegarse en el navegador mediante onnxruntime-web para dictado o búsqueda por voz sin enviar audio a un servidor.
- Investigación en lingüística del tailandés y del isan: la salida con marcas de tiempo por sílaba y el soporte de dialectos facilitan estudios fonéticos y análisis de corpus orales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecución en CPU mediante onnxruntime, aunque puede ejecutarse en GPU si onnxruntime lo soporta.
- Memoria aproximada de pesos: ~185 MB en FP32, ~47 MB en INT8, ~31 MB en INT4 (más los grafos auxiliares front, pos y cut, que suman unos 7,6 MB en FP32).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna podría ejecutarlo, pero no hay datos de rendimiento GPU publicados.
- ¿Cabe en GPU consumer? Sí, por tamaño de pesos, aunque no se documenta el rendimiento.
- Opciones de despliegue: onnxruntime (principal), librería PyThaiASR. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo ASR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede mencionar que el modelo base paxalabs/paxa-poopeyasr-50m es el referente directo, del cual esta versión es una exportación cuantizada. No se dispone de datos de benchmarks ni de otros modelos ASR tailandeses comparables en la información disponible.

## Limitaciones y advertencias

- La información sobre sesgos del modelo no está disponible; como todo sistema ASR, puede presentar peor rendimiento en acentos, ruido de fondo o hablantes no representados en el entrenamiento.
- Riesgo de alucinación en la transcripción: los modelos ASR pueden generar texto plausible pero incorrecto en segmentos de audio ambiguos o con ruido.
- El soporte de idiomas se limita a tailandés, inglés, code-switching tailandés-inglés e isan; no se documentan otros idiomas.
- La licencia CC-BY-SA 4.0 permite uso comercial pero exige atribución y que las obras derivadas se compartan bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No se documentan limitaciones específicas de contexto o duración máxima de audio; el modo offline procesa clips completos, pero se desconoce el límite práctico.
- La cuantización INT4 puede degradar la precisión de transcripción respecto a FP32; no se han publicado métricas comparativas de WER entre precisiones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pythainlp/pythaiasr-paxa-poopeyasr-50m-onnx
- Modelo base: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- Repositorio upstream: https://github.com/paxalabs/paxa-poopeyasr
- Librería PyThaiASR: https://github.com/pythainlp/pythaiasr
