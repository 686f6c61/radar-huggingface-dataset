# shionari/all-public

## Resumen

`shionari/all-public` es un repositorio publicado en Hugging Face por el usuario shionari que contiene pesos en formato GGUF, presumiblemente orientados a inferencia con llama.cpp y herramientas derivadas (Ollama, LM Studio, etc.). El único dato estructural fiable que expone el Hub es el recuento de parámetros a partir de los metadatos de pesos: 12.820.073.036 parámetros totales, es decir, aproximadamente 12,8 mil millones. No se especifica qué modelo base subyace, ni la arquitectura concreta, ni el proceso de entrenamiento.

La relevancia del repositorio es limitada y debe interpretarse con cautela: no declara licencia, no declara idiomas, no declara pipeline y no incluye model card con información técnica. El tamaño del repositorio (1131 GB) sugiere que alberga múltiples ficheros GGUF con distintos niveles de cuantización, posiblemente varias variantes o versiones del mismo modelo, lo que explicaría un volumen muy superior al de un único conjunto de pesos de 12,8B parámetros.

En el momento de redactar esta ficha no hay información pública que permita atribuir el modelo a un desarrollador concreto, identificar su arquitectura o verificar sus capacidades. Cualquier evaluación de producción debería hacerse tras inspeccionar los ficheros GGUF y sus metadatos internos, no a partir de la información del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 12.820.073.036 (según metadatos del Hub) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene ficheros GGUF; niveles concretos sin especificar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo. El recuento de parámetros (12,8B) es compatible con familias transformer densas de tamaño medio, pero no se confirma ni el tipo de atención, ni el uso de MoE, ni variantes híbridas. Tampoco se documenta la longitud de contexto nativa ni el tokenizador.

No hay datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron fases de alineación (RLHF, DPO, SFT). El repositorio se limita a distribuir pesos cuantizados en GGUF, sin model card técnica ni referencias a un paper o blog de origen.

## Capacidades

- Generación de texto: no verificable a partir de la información disponible.
- Razonamiento y matemáticas: no verificable.
- Generación de código: no verificable.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

La única capacidad confirmada por los metadatos es la de servir pesos en formato GGUF para inferencia local con llama.cpp y compatibles.

## Casos de uso

- Inferencia local en estaciones de trabajo: al estar en GGUF, el modelo puede cargarse con llama.cpp o herramientas compatibles en equipos con CPU y GPU consumer, siempre que se elija una cuantización adecuada a la VRAM disponible.
- Experimentación y evaluación interna: útil como base para comparar calidad frente a otros modelos de ~12-13B en tareas de generación, una vez validado el modelo subyacente.
- Despliegue en entornos sin conectividad: los ficheros GGUF permiten ejecución totalmente offline en portátiles o servidores aislados.
- Prototipado rápido con Ollama o LM Studio: la disponibilidad en GGUF facilita la prueba inmediata sin pipelines de conversión.
- Fine-tuning posterior: los pesos podrían servir de punto de partida para ajuste, aunque requeriría convertir GGUF a otro formato (por ejemplo, safetensors) y verificar la licencia, actualmente no declarada.
- Pruebas de rendimiento en hardware modesto: útil para medir throughput y latencia de un modelo de ~12,8B en GPUs consumer antes de comprometerse con un modelo mayor.

En todos los casos, la ausencia de licencia y de documentación técnica obliga a validar el origen y las condiciones de uso antes de cualquier despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión al desconocerse la arquitectura y el contexto. Como referencia orientativa para un modelo denso de ~12,8B en GGUF, una cuantización Q4_K_M suele requerir del orden de 7-8 GB de VRAM, Q5_K_M en torno a 9-10 GB y Q8_0 alrededor de 13-14 GB; estas cifras son estimaciones genéricas, no datos del repositorio.
- GPU recomendadas: no disponibles. Por tamaño, cabría esperar funcionamiento en RTX 3060 12 GB, RTX 4070/4080, RTX 4090 y GPUs de datacenter (A100, H100) con holgura, sujeto a verificación.
- Cabe en GPU consumer: probablemente sí en modelos con 12 GB o más de VRAM usando cuantizaciones de 4-5 bits, pendiente de confirmar.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No es posible establecer una comparativa fiable porque se desconoce el modelo base. A modo de referencia de categoría (modelos densos de ~12-13B con pesos abiertos), podrían considerarse alternativas como Mistral NeMo 12B, Gemma 2 9B o Qwen2.5 14B, pero la comparación carece de sentido sin confirmar arquitectura, contexto y licencia del modelo evaluado.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shionari/all-public | ~12,8B | no disponible | no disponible | GGUF en Hub |
| Mistral NeMo 12B | 12B | 128k | Apache 2.0 | safetensors y GGUF |
| Gemma 2 9B | 9B | 8k | Gemma Terms | safetensors y GGUF |
| Qwen2.5 14B | 14B | 128k | Apache 2.0 (mayoría de variantes) | safetensors y GGUF |

Los datos de los modelos de comparación corresponden a sus fichas públicas y no se han verificado contra este repositorio.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribución. Es un bloqueo crítico para producción.
- Ausencia de model card: sin información sobre entrenamiento, sesgos, idiomas o alineación, no es posible evaluar riesgos de forma rigurosa.
- Origen del modelo desconocido: no se identifica el modelo base ni el proceso de cuantización, lo que impide verificar integridad y procedencia.
- Riesgo de alucinación: no evaluable sin benchmarks ni pruebas propias.
- Sesgos: no documentados.
- Limitaciones de contexto e idioma: desconocidas.
- Tamaño del repositorio (1131 GB) sugiere múltiples ficheros; conviene revisar cada GGUF antes de descargar para evitar consumos de almacenamiento innecesarios.
- Reputación del autor: sin likes ni documentación, la trazabilidad es baja; se recomienda inspeccionar los metadatos internos del GGUF (arquitectura, tokenizador, contexto) antes de confiar en el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shionari/all-public
- No se han encontrado papers, blogs, repositorios de código ni demos asociados en la información disponible.
