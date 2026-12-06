# OceanLabs/Coral-2-3B-fast

## Resumen

Coral-2-3B-fast es una adaptación publicada por OceanLabs del modelo de decisión d1-3B de Liquid AI. No es un modelo generativo al uso: recibe un estado (texto, JSON, imágenes o una mezcla) junto con un conjunto de preguntas tipadas y devuelve respuestas calibradas en una sola pasada hacia delante, sin generar tokens de salida. Está construido sobre LFM2.5-VL-3B, un modelo visión-lenguaje de propósito general de 3,1B de parámetros, tras un post-entrenamiento específico para toma de decisiones.

La relevancia del modelo está en su enfoque "system-one": sustituye tareas de clasificación, enrutado, moderación o evaluación que normalmente se resuelven con un LLM generativo (y sus costes de latencia y tokens) por una inferencia única y determinista. Según la model card, alcanza 48,57 en el Decision Index 0.2.1, por delante de modelos de 4B y 9B y de Decider 35B-A3B (47,11), y registra 8 ms por decisión en una RTX 4090.

OceanLabs solo ha modificado el código de inferencia y la documentación; los pesos y el tokenizador son los originales de LiquidAI/d1-3B, incluidos sin cambios en el repositorio. Conviene tenerlo en cuenta al evaluar benchmarks y cifras de rendimiento: proceden del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5-VL (transformer visión-lenguaje con encoder SigLIP2 NaFlex shape-optimized de 400M), post-entrenado como modelo de decisión |
| Parametros totales | 3.123.483.888 (3,12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | safetensors (repo de 6,3 GB, requiere `trust_remote_code=True`) |
| Vocabulario | 128.000 tokens |
| Pipeline | text-classification |
| Modelo base | LiquidAI/d1-3B (a su vez sobre LFM2.5-VL-3B) |

## Arquitectura y entrenamiento

El modelo parte de LFM2.5-VL-3B, un vision-language model de 3,1B de parámetros con un encoder visual SigLIP2 NaFlex de 400M y un vocabulario de 128.000 tokens. Sobre esa base, Liquid AI aplicó un post-entrenamiento orientado a producir decisiones calibradas y tipadas en un único forward pass: el estado de entrada (texto, JSON, imagen o combinación) se codifica una sola vez y se comparte entre todas las preguntas, de modo que el coste no crece linealmente con el número de preguntas formuladas.

Las preguntas se estructuran con tipos explícitos (por ejemplo, noul para sí/no, choice para elegir entre opciones nombradas y score para puntuar según criterios), lo que permite obtener salidas tipadas y calibradas sin decodificación autoregresiva. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; esa información no está disponible. OceanLabs no ha reentrenado el modelo: su aportación se limita al código de inferencia y la documentación, con los pesos originales intactos.

## Capacidades

- Toma de decisiones en una sola pasada: devuelve respuestas tipadas (sí/no, elección entre opciones, puntuación) con cero tokens de salida.
- Entrada multimodal: acepta texto, JSON, imágenes o combinaciones de ellos como estado.
- Preguntas múltiples sobre un mismo estado, reutilizando la codificación del contexto.
- Procesamiento por lotes sin padding mediante `system_one_batch`.
- Calibración de confianza en las respuestas, orientada a umbrales operativos.
- Soporte de 16 idiomas, incluidos español, inglés, francés, alemán, árabe, chino, japonés y coreano.
- No es un modelo conversacional: no genera texto libre ni mantiene diálogo multi-turno.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Enrutado y triaje de tickets: clasificar cada solicitud entrante en equipos (facturación, técnico, fraude) con preguntas de tipo choice en una sola inferencia, lo que permite procesar colas de miles de tickets con latencia de milisegundos.
- Moderación de contenido: evaluar texto o imágenes con preguntas de tipo noul y umbrales de calibración para decidir si un contenido requiere revisión humana.
- Clasificación de intención y temática: etiquetar consultas de usuario en pipelines de atención al cliente sin coste de generación de tokens.
- Reranking y evaluación LLM-as-a-judge: puntuar pares pregunta-respuesta con preguntas de tipo score, aprovechando la calibración para ordenar candidatos.
- Guardarraíles de agentes: comprobar en cada paso si una acción propuesta cumple políticas definidas (por ejemplo, si implica un reembolso o una operación destructiva) antes de ejecutarla.
- Inspección visual automatizada: usar la imagen como estado completo para contar objetos, verificar presencia de elementos o validar condiciones en control de calidad, con el encoder SigLIP2.
- Extracción y validación de datos: verificar si un JSON extraído contiene los campos requeridos o si los valores son coherentes, como paso de control en pipelines de extracción.

## Benchmarks y rendimiento

| Benchmark | Coral-2-3B-fast / d1-3B | Referencia |
|---|---|---|
| Decision Index 0.2.1 | 48,57 | Decider 35B-A3B: 47,11; modelos de 4B y 9B: por debajo |
| Media en 11 benchmarks de imagen públicos | 74,1 | LFM2.5-VL-3B: 73,9 |
| Latencia por decisión (RTX 4090) | 8 ms | no disponible |
| Latencia por decisión (AMD MI325X) | 9 ms | no disponible |
| Latencia por decisión (Apple M5 Pro) | 30 ms | no disponible |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje general, algo coherente con la naturaleza no generativa del modelo.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los 3,12B de parámetros ocupan aproximadamente 6,3 GB de pesos, por lo que se recomienda al menos 8 GB de VRAM para inferencia.
- GPU recomendadas: NVIDIA RTX 4090 (8 ms por decisión según la model card), AMD MI325X (9 ms) y Apple M5 Pro vía MPS (30 ms).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM; en CPU se indica float32 como dtype.
- Opciones de despliegue: `transformers>=5.14` con `trust_remote_code=True`, torch, torchvision y pillow. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no se publica una cifra de decisiones por segundo, pero el procesamiento por lotes sin padding permite agrupar múltiples peticiones en una sola pasada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decision Index 0.2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coral-2-3B-fast (d1-3B) | 3,12B | 32.768 | 48,57 | lfm1.0 | Hugging Face |
| Decider 35B-A3B | no disponible | no disponible | 47,11 | no disponible | no disponible |
| LFM2.5-VL-3B | 3,1B | no disponible | no aplica (modelo base) | lfm1.0 | Hugging Face |

La comparativa con modelos generativos de propósito general no resulta directa, ya que Coral-2-3B-fast no produce texto libre. Frente a Decider 35B-A3B, el modelo de OceanLabs obtiene mejor puntuación en el Decision Index con un orden de magnitud menos de parámetros.

## Limitaciones y advertencias

- No es un modelo de chat ni genera texto: solo responde a preguntas tipadas predefinidas; no sirve para generación libre, resumen ni redacción.
- Riesgo de calibración deficiente fuera de distribución: las respuestas calibradas pueden perder fiabilidad si el estado de entrada difiere del dominio de entrenamiento.
- Sesgos: la model card no documenta análisis de sesgos; al heredar los pesos de LFM2.5-VL-3B, puede reproducir los sesgos del corpus original.
- Idiomas: aunque se listan 16 idiomas, no se publican evaluaciones por idioma que permitan garantizar el mismo rendimiento en todos ellos.
- Licencia: LFM Open License v1.0, con condiciones específicas para uso comercial que deben revisarse antes de desplegar en producción.
- Dependencia de código remoto: requiere `trust_remote_code=True` y `transformers>=5.14`, lo que implica ejecutar código del repositorio y limita la portabilidad a otros runtimes.
- Mantenimiento: OceanLabs solo modifica el código de inferencia; las mejoras y correcciones de los pesos dependen de Liquid AI.
- Adopción muy baja en el momento de la ficha (77 descargas, 1 like), lo que reduce la validación comunitaria disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OceanLabs/Coral-2-3B-fast
- Modelo base d1-3B: https://huggingface.co/LiquidAI/d1-3B
- Modelo base de visión: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Blog de Liquid AI sobre open d1: https://www.liquid.ai/blog/open-d1
- Playground de LFM: https://playground.liquid.ai/
- Documentación de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Demos Open d1 Arcade: https://huggingface.co/spaces/LiquidAI/system-one-arcade
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Paper de referencia: arxiv:2511.23404
