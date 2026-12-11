# zelusmeetai/Nanbeige4.3-3B-Q4_0-GGUF

## Resumen

Nanbeige4.3-3B-Q4_0-GGUF es una cuantización en formato GGUF del modelo Nanbeige4.3-3B, publicada por el usuario zelusmeetai. Se trata de una conversión pura a Q4_0 realizada con `llama-quantize` de llama.cpp (release b13042) a partir del GGUF Q8_0 oficial del modelo base. El objetivo declarado es disponer de pesos de bloque exclusivamente Q4_0, requisito del backend Qualcomm Hexagon (NPU) de llama.cpp y de las pruebas de autodiagnóstico en GPU del autor, ya que los GGUF publicados originalmente mezclan otros tipos de cuantización.

El modelo base Nanbeige4.3-3B pertenece a la familia Nanbeige y cuenta con 4.169.800.704 parámetros reales según los safetensors del repositorio original, pese a la denominación comercial "3B". Es un modelo conversacional orientado a generación de texto, con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que el artefacto publicado es una cuantización de un tercero, no el modelo original: el repositorio solo documenta el proceso de cuantización, el tamaño del fichero y su hash SHA-256, pero no aporta información sobre arquitectura, entrenamiento, idiomas ni benchmarks del modelo base. Todo lo relativo al comportamiento del modelo debe contrastarse con la model card del repositorio oficial de Nanbeige.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige4.3-3B; detalles no incluidos en la informacion proporcionada) |
| Parametros totales | 4.169.800.704 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (fichero publicado); el repositorio base ofrece Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Nanbeige4.3-3B-Q4_0.gguf`, 2.349.955.680 bytes) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Nanbeige4.3-3B en la documentación proporcionada: no se especifica si es un transformer denso, un modelo MoE, híbrido o SSM, ni se detallan el número de capas, dimensiones ocultas, mecanismo de atención o vocabulario. Tampoco hay datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicaron fases de RLHF, DPO o ajuste supervisado.

Lo único documentado es el proceso de cuantización: se parte del fichero `Nanbeige4.3-3B-Q8_0.gguf` del repositorio Nanbeige/Nanbeige4.3-3B-GGUF (commit `fe50591c889c2beeb957f0bc39a9bec23783846f`, SHA-256 `ce7e36fe9782fbe45d960d3dcca0fce46026b7cffdc7c209ddb8b10b75aad097`) y se ejecuta `llama-quantize --allow-requantize --pure Nanbeige4.3-3B-Q8_0.gguf Nanbeige4.3-3B-Q4_0.gguf Q4_0` con llama.cpp b13042. El resultado es un GGUF de 2.349.955.680 bytes con SHA-256 `7f5cb2a1071b1d4b1a6a2bed458249bfb09eee0089feb1f0d877495bf2c3f44f`. La doble cuantización (Q8_0 a Q4_0) implica una pérdida adicional de precisión respecto a una conversión directa desde los pesos originales en safetensors.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del repositorio y la naturaleza del modelo base indican uso para diálogo multi-turno, aunque no se detallan capacidades específicas.
- Razonamiento y matemáticas: no disponible en la información proporcionada.
- Generación de código: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Inferencia en NPU Qualcomm Hexagon: el fichero está pensado específicamente para el backend Hexagon de llama.cpp, que exige pesos de bloque Q4_0; se usaría para desplegar el modelo en dispositivos con SoC Snapdragon dentro de flujos on-device.
- Pruebas de autodiagnóstico en GPU: el autor menciona que sus pruebas de GPU requieren Q4_0 puro, por lo que este GGUF sirve como artefacto de validación de kernels y de comparación de precisión frente al Q8_0.
- Despliegue en dispositivos de borde con poca memoria: con 2,3 GB de fichero, cabe en equipos con 4 GB de RAM o VRAM dedicada, lo que permite ejecutar un modelo de 4.169 millones de parámetros en hardware de gama baja.
- Prototipado rápido con llama.cpp u Ollama: al ser un GGUF estándar, se puede cargar con `llama-cli`, `llama-server` o importar en Ollama para experimentar con el modelo base sin descargar los pesos completos.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad entre Q8_0 y Q4_0 puro en tareas conversacionales, como paso previo a decidir el formato de producción.
- Aplicaciones conversacionales offline: al no requerir conexión, encaja en asistentes locales de escritorio o integrados en aplicaciones móviles donde la privacidad impide enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de MMLU, HumanEval, GSM8K ni de perplejidad, y tampoco se aportan comparaciones con el Q8_0 de origen.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con el fichero Q4_0 de 2,3 GB, incluyendo overhead de contexto y buffers de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; para el backend Hexagon se requiere un SoC Qualcomm Snapdragon compatible con el backend NPU de llama.cpp.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; también en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama tras importación del GGUF, y cualquier runtime compatible con GGUF Q4_0. vLLM y TGI no soportan GGUF de forma nativa en todos los casos, por lo que no se recomiendan como primera opción.
- Latencia y throughput: no disponibles; dependen del hardware y del backend (CPU, CUDA, Hexagon).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Q4_0-GGUF (este) | 4.169.800.704 | no disponible | Q4_0 puro | Apache 2.0 | Hugging Face, 2 descargas |
| Nanbeige4.3-3B-GGUF (oficial) | 4.169.800.704 | no disponible | Q8_0 y otras mezcladas | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B (safetensors) | 4.169.800.704 | no disponible | BF16/FP16 original | Apache 2.0 | Hugging Face |

No se dispone de información suficiente para comparar con modelos de otros autores de tamaño similar (por ejemplo, familias de 3-4B parámetros), ya que no se han proporcionado datos de rendimiento del modelo base.

## Limitaciones y advertencias

- El repositorio no documenta sesgos conocidos del modelo base; deben consultarse en la model card oficial de Nanbeige.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para esta cuantización.
- La cuantización Q4_0 pura, además de ser una doble cuantización desde Q8_0, introduce una pérdida de precisión mayor que otras recetas mixtas (por ejemplo Q4_K_M); se espera degradación en tareas sensibles a la precisión numérica.
- No se declaran idiomas soportados; el rendimiento en castellano es desconocido y debe validarse empíricamente.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones largas ni de documentos extensos.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar el aviso de licencia y el fichero LICENSE; el repositorio incluye el texto canónico de Apache 2.0.
- Repositorio de terceros con 2 descargas y 0 likes: no hay garantía de mantenimiento, actualización ni soporte; para producción conviene verificar el hash SHA-256 y considerar reconstruir la cuantización desde los pesos oficiales.
- El autor no proporciona información sobre el pipeline ni sobre la tokenización; la integración debe probarse con el tokenizador incluido en el propio GGUF.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/zelusmeetai/Nanbeige4.3-3B-Q4_0-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF oficial del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Commit del GGUF Q8_0 de origen: `fe50591c889c2beeb957f0bc39a9bec23783846f`
- llama.cpp (herramienta de cuantización, release b13042): https://github.com/ggml-org/llama.cpp
