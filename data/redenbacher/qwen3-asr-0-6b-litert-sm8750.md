# redenbacher/qwen3-asr-0.6b-litert-sm8750

## Resumen

Qwen3-ASR 0.6B LiteRT SM8750 es una conversión del modelo de reconocimiento automático del habla Qwen3-ASR 0.6B (desarrollado por el equipo Qwen de Alibaba Cloud) a formato LiteRT/TFLite, compilada de forma anticipada (ahead-of-time) para ejecutarse íntegramente en la NPU Hexagon del SoC Qualcomm Snapdragon 8 Elite (SM8750). El autor de la conversión es el usuario de Hugging Face redenbacher, que parte del artefacto ya convertido por litert-community y aplica una serie de modificaciones en el grafo para hacerlo compatible con las restricciones numéricas de las NPU móviles.

El modelo resuelve la transcripción de audio a texto en dispositivos móviles sin depender de la nube, ejecutando todas las operaciones en la NPU mediante el runtime QNN de Qualcomm. Con 0,6 mil millones de parámetros, es lo bastante pequeño para caber en un dispositivo de gama alta y lo bastante capaz para tareas de dictado y subtitulado en tiempo casi real.

Su relevancia radica en que demuestra un pipeline completo de despliegue de un modelo ASR de la familia Qwen3 en hardware móvil especializado, con licencia Apache 2.0 y pesos en formato TFLite. El repositorio ocupa 1,9 GB y la fecha de creación indicada es diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (modelo base Qwen3-ASR 0.6B), grafo congelado en TFLite/LiteRT |
| Parámetros totales | 0,6 mil millones (según nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de 5 s en las pruebas del autor) |
| Tipos de cuantización | no disponible; el artefacto de referencia es `qwen3_asr_0.6b_5s_f32.tflite` (float32 en origen, cómputo interno en float16 en NPU) |
| Idiomas soportados | no disponible en la información proporcionada (el autor solo menciona una prueba con audio en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT), compilado para NPU Qualcomm SM8750 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-ASR 0.6B, un sistema de reconocimiento automático del habla de la familia Qwen3 con arquitectura encoder-decoder. La conversión a LiteRT conserva las dos firmas de inferencia originales, `encode` y `decode`, con los mismos tensores de entrada y salida. El autor no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que esos datos no están disponibles en la información proporcionada.

La innovación técnica de esta ficha está en la adaptación del grafo a las limitaciones de la NPU. Se aplicaron tres cambios: primero, 75 de las 113 capas de normalización RMS escalan su entrada por una potencia de dos (y ajustan epsilon en consecuencia) para evitar desbordamientos en float16, ya que los valores al cuadrado cerca de 5.800 superaban el máximo representable de 65.504; segundo, las cabezas key/value se replican concatenando dos copias en el eje de cabezas en lugar de usar `BROADCAST_TO`, reordenando las cabezas query en los pesos de `q_proj` y `o_proj` para mantener la coherencia; tercero, las tablas de seno y coseno de posición se incorporan como constantes en el fichero. La compilación se realizó con LiteRT 2.4.1 y su plugin de compilador Qualcomm, junto con QAIRT 2.52, apuntando a `soc_manufacturer=Qualcomm` y `soc_model=SM8750`, de modo que todas las operaciones se ejecutan en la NPU.

## Capacidades

- Transcripción de audio a texto (reconocimiento automático del habla) mediante las firmas `encode` y `decode`.
- Ejecución íntegra en NPU Hexagon del Snapdragon 8 Elite, sin cómputo en CPU o GPU para las operaciones del grafo.
- Procesamiento por ventanas de audio de 5 segundos, según las pruebas realizadas por el autor.
- Compatibilidad con el runtime QNN 2.52 de Qualcomm a través de `CompiledModel` de LiteRT.
- Idiomas: no disponible en la información proporcionada; solo se documenta una prueba con audio en inglés.
- Soporte de tool calling, agentes, visión, audio de entrada más allá de ASR, modo thinking o matemáticas: no disponible o no aplicable a este artefacto.

## Casos de uso

- Dictado offline en aplicaciones móviles: integración del modelo TFLite en una app Android que transcriba voz a texto sin conexión, aprovechando que toda la inferencia ocurre en la NPU del Snapdragon 8 Elite y no requiere enviar audio a servidores externos.
- Subtitulado en tiempo casi real de grabaciones cortas: con ventanas de 5 s y un tiempo de carga más transcripción de unos 26 s para un clip de 74 s en un Galaxy Z Fold7, resulta adecuado para procesar notas de voz o fragmentos de reuniones en el propio dispositivo.
- Asistentes de voz embebidos: el modelo puede alimentar la capa de reconocimiento de un asistente local que después pase el texto a un LLM también on-device, manteniendo la privacidad del audio.
- Accesibilidad: transcripción de conversaciones para personas con discapacidad auditiva en entornos sin conectividad, usando un teléfono de gama alta con SM8750.
- Procesamiento por lotes en el dispositivo: transcripción de una cola de clips de audio cortos almacenados localmente, reutilizando el modelo cargado para amortizar el coste de inicialización.
- Prototipado e investigación en ASR móvil: base para experimentos de despliegue en NPU, comparación de latencia frente a variantes en CPU/GPU y estudio de las modificaciones numéricas necesarias para float16.
- Aplicaciones de campo sin red: herramientas de registro de entrevistas o informes por voz en entornos remotos donde no hay cobertura de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una medición de latencia: en un Galaxy Z Fold7, la carga del modelo más la transcripción de un clip de 74 s en inglés tardó aproximadamente 26 s. También indica que, en PC, el grafo modificado produce los mismos tokens que el original en las cuatro ventanas de prueba de 5 s verificadas.

## Requisitos de hardware

- SoC objetivo: Qualcomm Snapdragon 8 Elite (SM8750), con NPU Hexagon y runtime QNN 2.52.
- El artefacto está compilado ahead-of-time para esa NPU concreta; no es portable a otros SoC sin recompilación.
- VRAM: no aplica; el modelo se ejecuta en la NPU del dispositivo móvil. El repositorio ocupa 1,9 GB.
- GPU de escritorio: no disponible para este artefacto; el autor menciona ejecución en PC solo como verificación de equivalencia de tokens, no como destino de despliegue.
- Cabe en consumer GPU: no disponible; el formato TFLite compilado para NPU Qualcomm no está pensado para GPUs de escritorio.
- Opciones de despliegue: LiteRT `CompiledModel` con el runtime QNN de Qualcomm en el dispositivo; no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia: aproximadamente 26 s para cargar el modelo y transcribir 74 s de audio en un Galaxy Z Fold7. Throughput sostenido: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| redenbacher/qwen3-asr-0.6b-litert-sm8750 | 0,6 B | no disponible | TFLite compilado para NPU SM8750 | Apache 2.0 | Hugging Face |
| litert-community/Qwen3-ASR-0.6B | 0,6 B | no disponible | TFLite (`qwen3_asr_0.6b_5s_f32.tflite`) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ASR-0.6B | 0,6 B | no disponible | safetensors (modelo original) | Apache 2.0 | Hugging Face |

La diferencia principal frente a las otras dos variantes es el destino de ejecución: esta versión está compilada específicamente para la NPU del SM8750, mientras que la de litert-community es el artefacto intermedio y la de Qwen es el modelo original en formato PyTorch/safetensors. No se dispone de datos de benchmarks para comparar calidad entre las tres.

## Limitaciones y advertencias

- El artefacto está compilado para un único SoC (SM8750); no funcionará en otras NPU Qualcomm ni en otros dispositivos sin recompilación con el toolchain correspondiente.
- Las modificaciones numéricas para float16 (escalado en normas RMS, reordenación de cabezas, tablas de posición constantes) pueden introducir diferencias sutiles frente al modelo original fuera de las ventanas de prueba verificadas; el autor solo comprobó equivalencia de tokens en cuatro ventanas de 5 s.
- Idiomas soportados no documentados; la única prueba reportada es en inglés, por lo que el comportamiento multilingüe no está validado en esta conversión.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución a Qwen (Alibaba Cloud) y a litert-community según los términos de la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria ni reportes de uso en producción.
- No se documentan requisitos de memoria en el dispositivo, versiones mínimas de Android ni del runtime QNN más allá de la 2.52.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/redenbacher/qwen3-asr-0.6b-litert-sm8750
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Conversión de referencia de litert-community: https://huggingface.co/litert-community/Qwen3-ASR-0.6B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
