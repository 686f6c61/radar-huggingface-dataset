# tensorwire/Qwen3.5-27B-int5k32

## Resumen

Qwen3.5-27B-int5k32 es una cuantización de 5 bits del modelo Qwen/Qwen3.5-27B, realizada por Tensorwire. Se trata de una conversión del modelo original de Qwen (Alibaba Cloud) a un formato de pesos propio denominado int5k32, con el objetivo de reducir el espacio de almacenamiento de 27.000 millones de parámetros a un conjunto de 21,66 GB. El modelo base es multimodal (pipeline image-text-to-text) y está orientado a tareas de conversación con entrada de imagen y texto.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una reempaquetado y cuantización de un modelo existente. El formato int5k32 es específico del motor Tensorwire: los ficheros `.safetensors` son legibles por cualquier lector de safetensors, pero ni transformers ni vLLM pueden cargar este layout como modelo. Para usar el modelo en esos frameworks hay que recurrir al repositorio original de Qwen.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 31 de diciembre de 2026. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-27B; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible (el nombre indica 27B, pero la model card no verifica el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5 bits por peso, con estructura de bloques tipo Q5_K), FP16, FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout propio de Tensorwire, un fichero por capa: L00000.safetensors a L00063.safetensors, mas skeleton.safetensors y vision.safetensors) |

Datos adicionales del repositorio: 64 capas en ficheros separados, 497 tensores en int5k32 (17,62 GB), 495 en F16 (3,47 GB) y 192 en F32 (0,01 GB). Tamano total del repo: 21,66 GB. El modelo base referenciado es Qwen/Qwen3.5-27B en la revision `fc05daec18b0a78c049392ed2e771dde82bdf654`.

## Arquitectura y entrenamiento

La model card de esta cuantización no describe la arquitectura del modelo base ni su proceso de entrenamiento. Lo único que se indica es que el modelo original es Qwen/Qwen3.5-27B y que la cuantización afecta a las capas lineales y a la cabeza de salida del modelo de texto, que pasan a int5k32. La embedding, las normas de atención y MLP y la torre de visión se mantienen en FP16, y cuatro tensores pequeños de cada capa de atención lineal se conservan en FP32.

El formato int5k32 divide cada fila de una matriz de pesos en grupos de 256 pesos, y cada grupo en 8 bloques de 32. Cada peso es un entero de 5 bits; cada bloque tiene una escala de 6 bits y un mínimo de 6 bits, y cada grupo tiene dos factores FP16 para ellos, lo que da 5,5 bits por peso. La estructura de bloques es la de Q5_K de llama.cpp, pero el orden de los bytes es propio de Tensorwire. Se eliminó la capa draft del original (`mtp.*`), aunque `config.json` sigue nombrando `mtp_num_hidden_layers`. No hay información sobre datos de entrenamiento, tokens, RLHF/DPO ni innovaciones técnicas del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text).
- Procesamiento de imagen y texto combinados (torre de visión incluida en `vision.safetensors`).
- Capacidades de razonamiento, código y matemáticas: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Asistente multimodal de conversación: el modelo acepta imagen y texto, por lo que puede usarse en aplicaciones de chat que reciben capturas, fotos o diagramas y responden en lenguaje natural. Es adecuado porque el pipeline declarado es image-text-to-text y la torre de visión está incluida en el repositorio.
- Despliegue en entornos con memoria limitada: al estar cuantizado a 5 bits (5,5 bits por peso), el conjunto ocupa 21,66 GB frente al tamaño del modelo original en BF16, lo que permite alojarlo en GPUs con menos VRAM si se usa el motor Tensorwire.
- Evaluación de cuantizaciones: investigadores que comparan la degradación de calidad de int5k32 frente al modelo original pueden usar este repositorio como punto de partida, ya que incluye `MANIFEST.md5` para verificar la integridad de los ficheros.
- Integración en pipelines propios de Tensorwire: el formato está pensado para el motor Tensorwire (versión posterior a 1.0.3), por lo que encaja en flujos de trabajo que ya usan ese motor.
- Archivado y distribución de modelos cuantizados: la estructura de un fichero por capa y el manifiesto MD5 facilitan la verificación y el almacenamiento por partes.
- Prototipado de aplicaciones de visión y lenguaje: para pruebas con entrada de imagen y texto en las que no se requiera el modelo original a plena precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones del modelo original pertenecen a los pesos originales en el software del fabricante, no a esta forma cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 21,66 GB en disco; la VRAM necesaria dependerá del motor Tensorwire y de la longitud de contexto, que no se especifican.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar a partir de la información proporcionada.
- Opciones de despliegue: exclusivamente el motor Tensorwire (versión posterior a 1.0.3). No es compatible con llama.cpp (no es GGUF), ni con transformers ni vLLM para cargar este layout. Para esos frameworks hay que usar el repositorio original Qwen/Qwen3.5-27B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| tensorwire/Qwen3.5-27B-int5k32 | no disponible (nombre indica 27B) | no disponible | safetensors, layout Tensorwire | Apache-2.0 | Solo motor Tensorwire |
| Qwen/Qwen3.5-27B (original) | no disponible | no disponible | safetensors estándar | Apache-2.0 | transformers, vLLM, llama.cpp (según formato) |
| Otras cuantizaciones GGUF de Qwen3.5-27B | no disponible | no disponible | GGUF | Apache-2.0 | llama.cpp, Ollama |

La comparativa se limita a señalar que el modelo original y las cuantizaciones GGUF estándar son las alternativas naturales; no se dispone de datos de rendimiento ni de especificaciones detalladas de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los pesos de 5 bits son cercanos a los originales, pero no iguales; las respuestas pueden diferir de las del modelo original.
- Los ficheros requieren el motor Tensorwire; transformers y vLLM no pueden cargar este layout como modelo.
- Tensorwire 1.0.3 y versiones anteriores no cargan este conjunto; se necesita una versión posterior.
- Faltan `preprocessor_config.json` y `video_preprocessor_config.json` del fabricante; el motor Tensorwire no los lee y mantiene su propia configuración de imagen.
- Se eliminó la capa draft (`mtp.*`) del original, aunque `config.json` sigue nombrando `mtp_num_hidden_layers`.
- Los valores BF16 de los tensores FP16 se truncaron a FP16; los valores muy pequeños pierden bits en este paso.
- Los benchmarks del modelo original no aplican a esta forma cuantizada.
- Las limitaciones, riesgos y consejos de uso de la model card original también aplican aquí.
- La cuantización es trabajo de Tensorwire y Qwen no la ha revisado.
- Sesgos conocidos, riesgo de alucinación y restricciones de idioma: no disponibles en la información proporcionada.
- Restricciones de licencia para uso comercial: Apache-2.0, sin restricciones adicionales indicadas en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tensorwire/Qwen3.5-27B-int5k32
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Revision del modelo base: `fc05daec18b0a78c049392ed2e771dde82bdf654`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
