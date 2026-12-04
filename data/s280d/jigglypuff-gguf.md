# S280D/jigglypuff-gguf

## Resumen

jigglypuff-gguf es una conversión al formato GGUF de un modelo de la familia Qwen3.5, publicada por el usuario S280D en Hugging Face. Según los ficheros incluidos en el repositorio, el modelo base es Qwen3.5-4B, un transformer denso de aproximadamente 4.330 millones de parámetros (4,3B) orientado a tareas conversacionales y con capacidades de visión y lenguaje (vision-language model), según indican las etiquetas de la model card. La conversión se ha realizado con la herramienta Unsloth y está pensada para su uso con llama.cpp.

El repositorio contiene dos artefactos: los pesos en BF16 del proyector multimodal (`Qwen3.5-4B.BF16-mmproj.gguf`) y una cuantización Q4_K_M del modelo principal (`Qwen3.5-4B.Q4_K_M.gguf`). El tamaño total del repositorio es de 3,5 GB, coherente con un modelo de 4,3B de parámetros cuantizado a 4 bits más el proyector de visión en BF16. La model card es mínima: no incluye información sobre el entrenamiento, los datos utilizados, los idiomas soportados ni la licencia.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: se trata de una conversión comunitaria sin métricas publicadas, sin licencia declarada y con cero descargas en el momento de la consulta. No obstante, el interés técnico reside en que permite ejecutar un modelo multimodal de ~4B en hardware de consumo mediante llama.cpp, con soporte de plantilla de chat Jinja (`--jinja`) y una CLI específica para modelos multimodales (`llama-mtmd-cli`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), con proyector multimodal para visión |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M y BF16 (proyector mmproj) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas de la model card, que identifican el modelo como perteneciente a la familia Qwen3.5 con capacidades de visión y lenguaje. Por el nombre de los ficheros, el modelo base es Qwen3.5-4B, un transformer denso de 4,3B de parámetros. La presencia de un fichero `mmproj` (proyector multimodal) confirma que el modelo incorpora un codificador visual conectado al modelo de lenguaje mediante un proyector, lo que habilita la entrada de imágenes junto con texto.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni innovaciones técnicas específicas (atención lineal, decodificación especulativa, etc.). La única información técnica verificable es el proceso de conversión: los pesos se han transformado a GGUF mediante Unsloth, una herramienta habitualmente empleada para generar cuantizaciones compatibles con llama.cpp. No se documenta ninguna modificación de los pesos ni fine-tuning adicional por parte del autor de la conversión.

## Capacidades

- Generación de texto y conversación multi-turno, según la etiqueta `conversational` del repositorio.
- Procesamiento de imágenes junto con texto (vision-language model), gracias al proyector multimodal incluido en el repositorio.
- Ejecución local mediante llama.cpp, con soporte de plantilla de chat Jinja a través del flag `--jinja`.
- Uso con la CLI multimodal `llama-mtmd-cli` para entradas que combinan imagen y texto.
- Compatibilidad declarada con endpoints (`endpoints_compatible`), lo que sugiere integración con servicios de inferencia compatibles con la API de llama.cpp.
- No se documentan capacidades específicas de tool calling, razonamiento multi-paso, modo thinking, audio ni matemáticas avanzadas.

## Casos de uso

- Inferencia local de un modelo multimodal en equipos de desarrollo: con 4,3B de parámetros en Q4_K_M, el modelo cabe en GPUs de consumo y permite probar flujos de visión-lenguaje sin depender de servicios en la nube, usando `llama-mtmd-cli`.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` y el soporte de plantilla Jinja permiten desplegar un chatbot básico con llama.cpp y una plantilla de chat compatible, útil para validar interfaces antes de invertir en modelos mayores.
- Descripción y análisis de imágenes en local: el proyector multimodal permite pasar una imagen junto a una pregunta de texto para obtener descripciones o respuestas sobre su contenido, adecuado para pruebas de concepto de OCR ligero o catalogación de imágenes.
- Evaluación comparativa de cuantizaciones: al incluir BF16 del proyector y Q4_K_M del modelo principal, sirve para medir la pérdida de calidad de la cuantización de 4 bits frente al modelo original en tareas de visión y texto.
- Integración en pipelines de llama.cpp: al ser un GGUF estándar, puede cargarse con `llama-cli` o con servidores compatibles con endpoints, lo que facilita su inclusión en scripts de automatización y pruebas de regresión.
- Docencia y experimentación con modelos pequeños: un modelo de 4,3B cuantizado es manejable en portátiles con GPU modesta, lo que lo hace útil para demostraciones de arquitecturas multimodales en cursos o laboratorios.
- Base para fine-tuning posterior: al ser una conversión GGUF, no es directamente entrenable, pero el modelo base Qwen3.5-4B puede servir como punto de partida para ajustes con LoRA antes de volver a convertir a GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M de un modelo de 4,3B ocupa aproximadamente 2,5-3 GB, a lo que se suma el proyector mmproj en BF16 (varios cientos de MB). En total, se puede estimar un consumo de 3-4 GB de VRAM para el modelo completo en Q4_K_M con visión.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para margen suficiente; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 funcionarían sin problema.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 6 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), servidores compatibles con endpoints de llama.cpp, y potencialmente Ollama si se importa el GGUF. No se documenta soporte para vLLM o TGI en la información proporcionada.
- Latencia y throughput: no disponibles. Al ser un modelo de 4,3B en Q4_K_M, se espera una latencia baja en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| jigglypuff-gguf (Qwen3.5-4B) | ~4,3B | No disponible | Sí (mmproj) | No disponible | GGUF |
| Qwen2.5-VL-3B | ~3,8B | 32k (típico en la familia) | Sí | Apache 2.0 (habitual en Qwen) | Safetensors, GGUF |
| Llama 3.2 3B Vision | ~3,2B | 128k | Sí | Llama 3.2 Community License | Safetensors, GGUF |
| Phi-3.5-vision | ~4,2B | 128k | Sí | MIT | Safetensors |

Nota: los datos de los modelos comparables corresponden a sus especificaciones públicas habituales; no se dispone de benchmarks del modelo de esta ficha para comparar rendimiento. La comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del modelo ni del repositorio, lo que impide confirmar si el uso comercial está permitido. Es imprescindible contactar con el autor o consultar el modelo base Qwen3.5-4B antes de usarlo en producción.
- Sin benchmarks ni evaluación publicada: no hay métricas de calidad, lo que hace arriesgado asumir un rendimiento concreto en tareas reales.
- Repositorio con cero descargas y sin validación comunitaria: no hay evidencia de que la conversión GGUF funcione correctamente en todas las configuraciones de llama.cpp.
- Idiomas no documentados: se desconoce el soporte multilingüe real; no se debe asumir un buen rendimiento en castellano sin probarlo.
- Riesgo de alucinación: como todo modelo de lenguaje de 4B, es propenso a generar información incorrecta, especialmente en tareas de razonamiento o datos factuales.
- Contexto no disponible: se desconoce la ventana de contexto, lo que limita el diseño de aplicaciones con documentos largos.
- Modelo cuantizado a 4 bits: Q4_K_M introduce pérdida de precisión respecto al BF16 original, especialmente en tareas de visión y matemáticas.
- Conversión comunitaria: no es una publicación oficial de Alibaba/Qwen; la calidad de la conversión no está garantizada por el equipo original.
- Fecha de creación futura (2026-12-04): el metadato del repositorio indica una fecha posterior a la actual, lo que sugiere posibles inconsistencias en los metadatos o un repositorio de prueba.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/S280D/jigglypuff-gguf
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
