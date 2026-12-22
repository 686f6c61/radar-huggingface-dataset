# qwen-ysbia/qwen3.5-4b-coder-gguf

## Resumen

Qwen3.5-4B Coder GGUF es un ajuste fino ligero del modelo base Qwen/Qwen3.5-4B, publicado por el usuario qwen-ysbia en Hugging Face. Se trata de una adaptación orientada a la generación de código, entrenada mediante LoRA de 16 bits con la librería Unsloth sobre un subconjunto de 3.000 ejemplos del dataset Magicoder-OSS-Instruct-75K más 12 semillas de preguntas y respuestas sobre código en chino. El resultado se distribuye en formato GGUF cuantizado en Q4_K_M, con un tamaño de archivo de 2,622 GB, pensado para ejecutarse localmente en herramientas como Ollama o LM Studio.

El modelo hereda la arquitectura y la ventana de contexto del Qwen3.5-4B original, aunque la model card no detalla explícitamente esos parámetros. Su relevancia radica en que demuestra un flujo de trabajo reproducible de ajuste fino de bajo coste (entrenado en una Tesla T4 gratuita de Google Colab en 80 minutos, con un pico de 11,03 GB de VRAM) y en que ofrece un asistente de código en chino e inglés ejecutable en hardware de consumo. No obstante, el propio autor lo describe como un experimento de aprendizaje y no como un modelo de nivel de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | No disponible (el nombre del modelo indica 4B, pero el recuento no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el entrenamiento usó secuencias de 2048 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (2,622 GB); no se distribuyen otras cuantizaciones |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-4B.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (vía unsloth/Qwen3.5-4B), un transformer de la familia Qwen3.5. El ajuste fino se realizó con LoRA de 16 bits (r=16) usando Unsloth, siguiendo la recomendación del propio proyecto de no emplear QLoRA de 4 bits en Qwen3.5. La configuración de entrenamiento fue: longitud de secuencia 2048, batch de 2 con acumulación de gradiente de 4, tasa de aprendizaje 2e-4 con decaimiento coseno, 1 época y 387 pasos. El entrenamiento se ejecutó en una Tesla T4 de Google Colab durante 80,0 minutos con un pico de 11,03 GB de VRAM.

Los datos de entrenamiento consistieron en 3.000 ejemplos aleatorios de ise-uiuc/Magicoder-OSS-Instruct-75K (licencia MIT) más 12 semillas originales de preguntas y respuestas sobre código en chino, repetidas 8 veces, para un total de 3.096 ejemplos en formato ChatML con cálculo de pérdida únicamente sobre la respuesta. La pérdida pasó de 0,454703 en el paso 10 a 0,267270 en el paso 380. El autor reporta que las respuestas a 4 preguntas de revisión de código en chino fueron correctas. La exportación a GGUF incluye solo el componente de texto (la exportación de mmproj falló, lo que no afecta al uso textual).

## Capacidades

- Generación de texto y asistencia en programación en chino e inglés, con respuestas en formato ChatML.
- Revisión y análisis de código (el autor verificó 4 casos de revisión de código en chino con resultados correctos).
- Generación de ejemplos de código completos y ejecutables, según el system prompt sugerido por el autor.
- Conversación multiturno compatible con endpoints y herramientas tipo Ollama y LM Studio.
- Capacidad de visión no disponible en este artefacto (la exportación de mmproj falló y el ajuste solo tocó la capa de lenguaje).
- No hay información sobre soporte de tool calling, function calling, modo de razonamiento extendido ni agentes multi-paso.

## Casos de uso

- Asistente de código local en chino: con el system prompt en chino que propone el autor, el modelo responde preguntas de programación y entrega ejemplos completos. Es adecuado porque el ajuste incluyó semillas en chino y el archivo Q4_K_M cabe en equipos con poca VRAM.
- Revisión de código en entornos de desarrollo: el autor validó respuestas de revisión de código en chino; puede usarse como revisor preliminar en editores o pre-commit hooks para detectar errores evidentes antes de la revisión humana.
- Prototipado con Ollama en estaciones de trabajo: la ejecución con `ollama run hf.co/qwen-ysbia/qwen3.5-4b-coder-gguf` permite disponer de un asistente de código sin conexión a servicios en la nube, útil en entornos con restricciones de red o de privacidad.
- Generación de fragmentos de código en inglés para tareas de script y utilidades: al estar entrenado mayoritariamente con datos en inglés de Magicoder, es razonable usarlo para completar funciones cortas y ejemplos de API.
- Evaluación y experimentación educativa: el flujo completo (LoRA con Unsloth, entrenamiento en T4, exportación a GGUF) sirve como caso práctico para aprender ajuste fino de modelos de código con recursos limitados.
- Integración en LM Studio para pruebas de prompting: permite comparar el comportamiento del ajuste frente al modelo base Qwen3.5-4B en tareas de código y medir el efecto del LoRA en un entorno gráfico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la evolución de la pérdida de entrenamiento (0,454703 en el paso 10 a 0,267270 en el paso 380) y una verificación cualitativa de 4 preguntas de revisión de código en chino.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 2,622 GB; con overhead de contexto y KV cache, se estima un uso en torno a 3-4 GB para secuencias moderadas (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó en una Tesla T4 (16 GB) y el modelo cabe holgadamente en ella.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, GTX 1650, RTX 3050, RTX 4060 y superiores).
- Opciones de despliegue: Ollama (comando directo desde Hugging Face o mediante Modelfile local), LM Studio y cualquier runtime compatible con GGUF (llama.cpp).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-ysbia/qwen3.5-4b-coder-gguf | No verificado (nombre indica 4B) | No disponible | Sin benchmarks publicados; pérdida 0,267 | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | No disponible | No disponible | No disponible en la información proporcionada | Apache 2.0 | Pesos originales en Hugging Face |
| ise-uiuc/Magicoder-OSS-Instruct-75K | No aplica (dataset) | No aplica | No aplica | MIT | Dataset en Hugging Face |

La comparativa se limita al modelo base y al dataset de entrenamiento, ya que la información disponible no incluye datos de rendimiento de alternativas de la misma categoría. No se dispone de cifras para comparar parámetros, contexto ni benchmarks frente a otros modelos de código de tamaño similar.

## Limitaciones y advertencias

- El autor indica explícitamente que es un ajuste fino ligero (1 época, unos 3.000 ejemplos) destinado a experimentación y aprendizaje, no a producción.
- Los datos de entrenamiento son mayoritariamente en inglés; el soporte de chino depende del system prompt y de 12 semillas, por lo que conviene indicar explícitamente «responde en chino».
- Riesgo de alucinación en código y APIs: no se han publicado evaluaciones cuantitativas que lo mitiguen.
- El contexto de entrenamiento fue de 2048 tokens; no hay información sobre el contexto máximo efectivo del modelo exportado.
- La exportación de mmproj falló, por lo que no hay capacidades de visión en este artefacto.
- Solo se distribuye la cuantización Q4_K_M; no hay versiones en otros formatos o precisiones.
- La model card contiene un enlace de GitHub con marcadores de posición (`<用户名>/<仓库名>`), por lo que el código de reproducción no está disponible.
- El repositorio tiene 136 descargas y 0 likes en el momento de la consulta, lo que refleja una adopción muy limitada.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara no tener afiliación ni respaldo de Alibaba Cloud / Qwen Team.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qwen-ysbia/qwen3.5-4b-coder-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Repositorio de código: no disponible (la model card contiene un enlace con marcadores de posición)
