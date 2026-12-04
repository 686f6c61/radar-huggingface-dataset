# sensenova/SenseNova-RoboRSI-9B-GGUF

## Resumen

SenseNova-RoboRSI-9B es un modelo multimodal de tipo image-text-to-text desarrollado por SenseNova (equipo de investigación de SenseTime) y orientado a robótica. A partir de observaciones de cámara, el modelo planifica manipulaciones robóticas y predice objetivos de pinza (gripper targets). Esta ficha cubre la variante GGUF, publicada bajo licencia Apache 2.0, que permite ejecutar el modelo con llama.cpp en hardware local.

El modelo base cuenta con 8.953.803.264 parámetros (aproximadamente 9 mil millones), lo que lo sitúa en la gama media de modelos multimodales y lo hace viable en GPUs de consumo cuando se cuantiza. La variante GGUF incluye cuatro niveles de cuantización (Q4_K_M, Q5_K_M, Q8_0 y BF16) más un proyector visual F16 compartido de 0,92 GB, con un tamaño total de repositorio de 40,5 GB.

Su relevancia actual radica en que traslada un modelo de robótica multimodal a un formato de inferencia ligero y ampliamente soportado (llama.cpp), con endpoint compatible con la API de OpenAI, lo que facilita su integración en prototipos y pipelines de robótica sin depender de infraestructura propietaria. El contexto de servicio documentado es de 32.768 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; transformer con proyector visual, detalles no especificados) |
| Parámetros totales | 8.953.803.264 (aprox. 9B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de servicio de la model card) |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q8_0, BF16; proyector visual F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj F16 para entrada de imagen) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base SenseNova-RoboRSI-9B: no se especifica si emplea un transformer denso, un esquema híbrido o mecanismos de atención particulares. Lo que sí se documenta es su naturaleza multimodal: procesa observaciones de cámara (entrada de imagen) junto con instrucciones de texto para generar planes de manipulación robótica y predicciones de objetivos de pinza. El paquete GGUF separa los pesos del modelo de lenguaje del proyector visual, que se distribuye como un fichero F16 independiente de 0,92 GB compatible con las cuatro cuantizaciones.

Tampoco se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. La model card menciona una evaluación RoboDojo y una demostración en la ficha del modelo original, pero no reproduce cifras ni detalles del proceso de entrenamiento.

## Capacidades

- Comprensión de imágenes: procesa fotogramas de cámara como entrada junto con texto.
- Planificación de manipulación robótica: genera planes de acción a partir de la escena observada.
- Predicción de objetivos de pinza (gripper targets) para tareas de agarre.
- Respuesta a preguntas espaciales sobre la escena (por ejemplo, qué objeto está más cerca de la pinza y cómo está posicionado).
- Conversación multimodal multi-turno (tag conversational).
- Compatibilidad con endpoints estilo API de OpenAI mediante llama-server.
- Modo de razonamiento conmutable (el ejemplo de servicio usa la opción `--reasoning off`, lo que implica que existe un modo de razonamiento activable).

No se documentan en la información disponible capacidades de generación de código, matemáticas avanzadas, tool calling genérico, audio ni otros idiomas distintos del inglés (los ejemplos están en inglés).

## Casos de uso

- Planificación de agarre en laboratorio: se envía un fotograma de la cámara del robot y una pregunta sobre la posición relativa de los objetos respecto a la pinza; el modelo devuelve una descripción que alimenta el módulo de control. Adecuado por su capacidad específica de predicción de gripper targets.
- Prototipado de robótica de bajo coste: con la cuantización Q4_K_M (5,68 GB) el modelo cabe en una GPU de consumo, lo que permite iterar en estaciones de trabajo sin clúster.
- Investigación en manipulación con datasets propios: el formato GGUF y llama.cpp facilitan ejecutar el modelo en local junto a scripts de evaluación propios, sin depender de servicios en la nube.
- Integración en pipelines con API compatible: al exponer un endpoint `/v1/chat/completions`, se puede conectar a orquestadores existentes que ya hablan el protocolo de OpenAI.
- Asistencia visual a operadores: responder preguntas en lenguaje natural sobre lo que ve la cámara de un robot (por ejemplo, identificación de objetos cercanos al efector).
- Evaluación comparativa de cuantizaciones: al ofrecer Q4_K_M, Q5_K_M, Q8_0 y BF16 con el mismo proyector, permite medir el impacto de la cuantización en la calidad de las predicciones robóticas.
- Despliegue en entornos con requisitos de privacidad: la inferencia local evita enviar imágenes de la planta o del laboratorio a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la evaluación RoboDojo y a una demostración en la ficha del modelo original, pero no reproduce cifras.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q4_K_M: 5,68 GB de pesos + 0,92 GB del proyector F16.
  - Q5_K_M: 6,49 GB + 0,92 GB.
  - Q8_0: 9,53 GB + 0,92 GB.
  - BF16: 17,92 GB + 0,92 GB.
- GPU recomendadas: no se especifican en la información disponible. El ejemplo oficial usa CUDA con `--gpu-layers 99` y `--flash-attn on`, lo que implica descarga completa en GPU.
- GPU de consumo: las variantes Q4_K_M y Q5_K_M son compatibles con GPUs de consumo con 8-12 GB de VRAM; Q8_0 requiere aproximadamente 11-12 GB; BF16 requiere GPUs de 24 GB o superiores (por ejemplo, RTX 3090/4090).
- Opciones de despliegue: llama.cpp (build b12767 o posterior) mediante `llama-server`. No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles. El ejemplo oficial sirve una petición a la vez (`--parallel 1`) con contexto de 32.768 tokens.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (robótica multimodal image-text-to-text de ~9B) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está orientado a robótica y planificación de manipulación; su rendimiento en tareas generales de texto no está documentado.
- Idiomas: no se especifican los idiomas soportados; los ejemplos de la model card están en inglés, por lo que el soporte de castellano no está garantizado.
- Alucinación: al ser un modelo de predicción visual-espacial, puede generar descripciones de la escena o posiciones de pinza incorrectas; en aplicaciones reales requiere validación o salvaguardas físicas.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Contexto: el ejemplo de servicio fija 32.768 tokens; no se confirma que el modelo base soporte ventanas mayores.
- Licencia: Apache 2.0 permite uso comercial, pero la información disponible no incluye avisos adicionales sobre datos de entrenamiento o restricciones de uso en robótica real.
- Producción: el ejemplo oficial configura `--parallel 1` (una petición simultánea), lo que limita el throughput; no se documentan guías de escalado.
- Repositorio reciente y con pocas descargas (5 descargas, 0 likes en el momento de la consulta): menor validación comunitaria y menos reportes de casos reales.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/sensenova/SenseNova-RoboRSI-9B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/sensenova/SenseNova-RoboRSI-9B
- Release de llama.cpp b12767: https://github.com/ggml-org/llama.cpp/releases/tag/b12767
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
