# openamer-max/openamer-max-watch-adapter

## Resumen

OpenAmer-Max-Watch es un adaptador LoRA de rango 128 entrenado sobre el modelo base Qwen3-0.6B, desarrollado por Amer Sacirovic bajo el paraguas del proyecto OpenAmer. Su propósito es dotar a un modelo de apenas 600 millones de parámetros de la capacidad de responder preguntas sobre el producto OpenAmer (un asistente de escritorio local con 126 herramientas) en alemán y bosnio. El adaptador no es autónomo: debe fusionarse con la base Qwen3-0.6B y, opcionalmente, convertirse a GGUF para su uso con Ollama.

El modelo resuelve un problema muy concreto: servir como motor de un asistente de escritorio "local-first" que funciona sin nube ni API keys. Con 161 millones de parámetros entrenables sobre los 0.6B de la base, el adaptador se centra en un dominio estrecho (preguntas de producto) y no pretende competir en capacidades generales. De hecho, la propia model card reconoce que en tareas frescas la base sin entrenar supera ligeramente al adaptador (13/20 frente a 12/20).

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso de ajuste fino de dominio muy acotado sobre un modelo diminuto; por otro, sirve como ejemplo de las limitaciones de este enfoque, ya que el adaptador mejora drásticamente en su conjunto de evaluación específico (45/45) pero no generaliza mejor que la base en tareas nuevas. La licencia Apache-2.0 facilita su reutilización comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-0.6B |
| Parametros totales | 0,6B (base) + 161M entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B; no especificada en la model card) |
| Tipos de cuantizacion | GGUF Q8_0 disponible (639 MB); el adaptador puede fusionarse y cuantizarse a otros formatos |
| Idiomas soportados | alemán (de), bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF Q8_0 en repo separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 con alpha 256 y dropout 0,05, aplicado sobre los módulos de atención y MLP del transformer Qwen3-0.6B: q, k, v, o, gate, up y down. Esto supone 161 millones de parámetros entrenables sobre un modelo base de 0,6B. El entrenamiento se realizó durante 3 épocas con una tasa de aprendizaje de 1,8e-4 y scheduler cosine, sobre un conjunto de 2.993 ejemplos en formato JSONL (`datasets/train_watch_v23.jsonl`).

No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset más allá de que está orientado a preguntas sobre el producto OpenAmer. No se menciona RLHF ni DPO. La model card indica que el adaptador debe fusionarse con la base (`merge_and_unload`) y que, para Qwen3, es obligatorio desactivar el modo de razonamiento (`enable_thinking=False`) durante la generación, ya que de lo contrario el modelo consume todos los tokens en un bloque de pensamiento y no responde.

## Capacidades

- Generación de texto conversacional en alemán y bosnio, orientada a preguntas sobre el producto OpenAmer.
- Respuesta a preguntas frecuentes sobre el asistente de escritorio (instalación, funcionamiento local, ausencia de nube y API keys).
- Conversación multi-turno básica mediante plantilla de chat de Qwen3.
- Soporte de tool calling: no disponible de forma explícita en el adaptador; depende de las capacidades de la base Qwen3-0.6B.
- Razonamiento multi-paso y modo "thinking": desaconsejado; la model card exige desactivar el bloque de razonamiento (etiquetas think) para que el modelo responda.
- Capacidades multilingües: limitadas a alemán y bosnio según la model card; no se documentan otros idiomas.
- Sin capacidades de visión, audio ni generación de código destacadas.

## Casos de uso

- Asistente de escritorio local para preguntas de producto: el adaptador se integra en la aplicación OpenAmer para Windows y responde consultas sobre instalación, funcionamiento y filosofía del producto sin conexión a internet, aprovechando que corre sobre Ollama con el GGUF Q8_0.
- Soporte de primera línea en alemán y bosnio: puede gestionar preguntas frecuentes de usuarios de estas comunidades lingüísticas en un entorno sin nube, adecuado para despliegues con requisitos de privacidad.
- Base para ajuste fino de dominio en modelos pequeños: sirve como ejemplo reproducible de cómo un LoRA de rango 128 sobre un modelo de 0,6B puede especializarse en un corpus de 2.993 ejemplos, útil para equipos que quieran replicar el enfoque con sus propios datos.
- Prototipado rápido de asistentes conversacionales: al caber en cualquier GPU de consumo y ejecutarse con Ollama, permite iterar sobre flujos conversacionales sin infraestructura dedicada.
- Evaluación de regresiones en pipelines de ajuste fino: el conjunto de 45 preguntas congeladas actúa como test de regresión tras cada reentrenamiento, un patrón útil para equipos que mantienen adaptadores de dominio.
- Despliegue en entornos con hardware muy limitado: el GGUF Q8_0 de 639 MB puede ejecutarse en CPU o en GPUs integradas, lo que lo hace viable para quioscos, portátiles antiguos o dispositivos edge.
- Documentación multilingüe asistida: puede redactar respuestas breves en alemán y bosnio sobre el producto para guías de usuario o páginas de ayuda, siempre con revisión humana.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la evaluación interna del autor con `tools/measure_adapter.py`, sobre tres conjuntos de prompts:

| Conjunto | Casos | Adaptador | Base Qwen3-0.6B |
|---|---|---|---|
| Preguntas de producto (congelado) | 45 | 45/45 (100,0 %) | no disponible |
| Tareas generales | 20 | 17/20 (85,0 %) | no disponible |
| Tareas frescas (nunca vistas en entrenamiento) | 20 | 12/20 (60,0 %) | 13/20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La propia model card advierte que el conjunto de 45 preguntas es un mecanismo de protección contra regresiones, no una prueba de capacidad, y que en tareas frescas la base sin entrenar supera ligeramente al adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 2 GB en FP16 para el modelo fusionado (0,6B); el GGUF Q8_0 ocupa 639 MB en disco y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM, e incluso en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: Ollama (`ollama run amersacirovic/openamer-max-watch`), llama.cpp con el GGUF, transformers + PEFT para el adaptador sin fusionar, y vLLM o TGI tras fusionar y convertir.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenAmer-Max-Watch (este) | 0,6B + LoRA 161M | no disponible | Apache-2.0 | Hugging Face (adaptador y GGUF) | Especializado en dominio OpenAmer, alemán y bosnio |
| Qwen3-0.6B (base) | 0,6B | no disponible | Apache-2.0 | Hugging Face | Modelo generalista; supera al adaptador en tareas frescas (13/20 frente a 12/20) |
| Qwen3-1.7B | 1,7B | no disponible | Apache-2.0 | Hugging Face | Alternativa de mayor tamaño de la misma familia, con más capacidad general |
| SmolLM2-360M-Instruct | 0,36B | no disponible | Apache-2.0 | Hugging Face | Modelo pequeño generalista para comparación de tamaño similar |

No se dispone de datos de benchmarks comparativos estándar entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador no es ejecutable por sí solo: requiere fusionarse con Qwen3-0.6B y, para Ollama, convertirse a GGUF.
- En tareas frescas generaliza peor que la base sin entrenar (12/20 frente a 13/20), lo que indica sobreajuste al dominio de preguntas de producto.
- El conjunto de evaluación de 45 preguntas es un test de regresión, no una medida de capacidad; el 100 % no debe interpretarse como rendimiento general.
- Es obligatorio desactivar el modo de razonamiento (`enable_thinking=False`) en Qwen3; de lo contrario el modelo no responde.
- Idiomas limitados a alemán y bosnio según la model card; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinación inherente a un modelo de 0,6B, especialmente fuera de su dominio de entrenamiento.
- No se documentan sesgos específicos, pero al ser un ajuste sobre un corpus pequeño y de un solo autor, es probable que herede sesgos de la base y del dataset.
- La licencia Apache-2.0 permite uso comercial, pero la model card incluye enlaces de descarga de un ejecutable de Windows alojado en GitHub; conviene verificar su procedencia antes de desplegarlo en producción.
- El repositorio tiene muy poca tracción (89 descargas, 0 likes) y un único autor; no hay validación independiente de los resultados.
- No se especifica la longitud de contexto efectiva del adaptador; se hereda de la base, pero no está confirmada en la documentación.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/openamer-max/openamer-max-watch-adapter
- GGUF Q8_0 en Hugging Face: https://huggingface.co/openamer-max/openamer-max-watch
- Repositorio de modelos y herramientas: https://github.com/openamer-max/models
- Repositorio del proyecto OpenAmer: https://github.com/openamer/openamer
- Descarga del instalador para Windows: https://github.com/openamer/openamer/releases/download/v261127/OpenAmer-Setup-261127-win-x64.exe
- Página de donaciones PayPal: https://www.paypal.com/qrcodes/p2pqrc/BVZD4HRJ9G6YG
- Grupo de Facebook: https://www.facebook.com/groups/1862788325147358/
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
