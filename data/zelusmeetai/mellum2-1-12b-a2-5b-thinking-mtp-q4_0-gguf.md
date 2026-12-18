# zelusmeetai/Mellum2.1-12B-A2.5B-Thinking-MTP-Q4_0-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Thinking-MTP-Q4_0-GGUF es una cuantización en formato GGUF del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP, publicada por el usuario zelusmeetai. Se trata de una conversión "pura" en Q4_0 de todos los pesos cuantizables, pensada para el backend Qualcomm Hexagon (NPU) de llama.cpp y para pruebas de auto-verificación en GPU, ya que los GGUF publicados originalmente mezclan otros tipos de cuantización.

El modelo base pertenece a la familia Mellum 2.1 de JetBrains, con 12B parámetros totales y 2.5B activos (arquitectura MoE), orientado a razonamiento con modo thinking y decodificación especulativa multi-token (MTP). Esta versión cuantizada a Q4_0 reduce el peso del repositorio a 7,1 GB, lo que facilita su despliegue en dispositivos con recursos limitados mediante llama.cpp.

La relevancia de esta ficha radica en que documenta una cuantización específica para hardware con requisitos de bloques Q4_0, bajo licencia Apache-2.0, y con soporte para inferencia on-device.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según el nombre del modelo base; detalles no disponibles) |
| Parametros totales | 12B (según el nombre del modelo base) |
| Parametros activos | 2.5B (según el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (pura, todos los bloques cuantizables) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP emplea una arquitectura de mezcla de expertos (MoE) con 12B parámetros totales y 2.5B activos por token. El sufijo "Thinking" indica soporte de modo de razonamiento extendido, y "MTP" hace referencia a multi-token prediction, una técnica de decodificación especulativa que permite predecir varios tokens por paso para acelerar la inferencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Esta cuantización concreta fue generada con `llama-quantize` de llama.cpp (release b13368) usando las opciones `--allow-requantize --pure`, a partir de la versión Q4_0 de bartowski/Mellum2.1-12B-A2.5B-Thinking-MTP-GGUF.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational" en los tags del repositorio).
- Modo de razonamiento extendido (thinking), según el nombre del modelo base.
- Decodificación especulativa multi-token (MTP) para acelerar la generación.
- Inferencia on-device mediante llama.cpp, incluyendo backend Qualcomm Hexagon (NPU).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia en dispositivos con NPU Qualcomm Hexagon: esta cuantización pura Q4_0 está diseñada específicamente para el backend Hexagon de llama.cpp, que requiere bloques Q4_0; se usaría para ejecutar el modelo en móviles o dispositivos edge con aceleración NPU.
- Pruebas de auto-verificación en GPU: el autor indica que esta versión sirve para su test de auto-verificación en GPU, por lo que es adecuada para validar pipelines de inferencia antes de desplegar en producción.
- Asistentes conversacionales locales: con 7,1 GB de pesos en Q4_0, el modelo cabe en equipos con 8-12 GB de VRAM o memoria unificada, permitiendo chatbots privados sin conexión a la nube.
- Razonamiento con modo thinking en entornos con restricciones de memoria: el modo de razonamiento del modelo base se mantiene en la cuantización, útil para tareas de análisis y resolución de problemas en hardware modesto.
- Prototipado rápido con llama.cpp: al ser un GGUF estándar, se puede cargar directamente en llama.cpp, Ollama o servidores compatibles para experimentar con el modelo sin convertir pesos.
- Evaluación comparativa de cuantizaciones: útil para comparar la calidad de Q4_0 pura frente a cuantizaciones mixtas del mismo modelo base en tareas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB para el archivo Q4_0 de 7,1 GB, más overhead de contexto KV cache (no disponible el valor exacto).
- GPU recomendadas: no disponible en la información proporcionada; el modelo está orientado a NPU Qualcomm Hexagon y a pruebas en GPU.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070), aunque no se confirma en la documentación.
- Opciones de despliegue: llama.cpp (incluido el backend Qualcomm Hexagon), y por extensión herramientas compatibles con GGUF como Ollama o servidores llama.cpp; compatibilidad con vLLM o TGI no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| zelusmeetai/Mellum2.1-12B-A2.5B-Thinking-MTP-Q4_0-GGUF | 12B totales / 2.5B activos (según nombre) | no disponible | Apache-2.0 | GGUF Q4_0 puro | Hugging Face |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP | 12B totales / 2.5B activos (según nombre) | no disponible | Apache-2.0 (según la model card citada) | no disponible | Hugging Face |
| bartowski/Mellum2.1-12B-A2.5B-Thinking-MTP-GGUF | 12B totales / 2.5B activos (según nombre) | no disponible | Apache-2.0 (según la model card citada) | GGUF (cuantización mixta) | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q4_0 introduce pérdida de precisión respecto al modelo base en punto flotante; la degradación exacta no está documentada.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día, por lo que no hay validación comunitaria ni evidencia de calidad en producción.
- El recuento de parámetros del nombre no está verificado; no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base JetBrains directamente en su repositorio.
- El modelo está orientado a hardware específico (NPU Qualcomm Hexagon) y a pruebas de GPU; su comportamiento en otros entornos no está documentado.
- No se han publicado benchmarks que permitan evaluar su rendimiento frente a otras cuantizaciones o modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/Mellum2.1-12B-A2.5B-Thinking-MTP-Q4_0-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP
- Cuantización de origen: https://huggingface.co/bartowski/Mellum2.1-12B-A2.5B-Thinking-MTP-GGUF
- llama.cpp (herramienta de cuantización): no se proporciona enlace en la información disponible.
