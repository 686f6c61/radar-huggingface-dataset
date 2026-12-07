# sanggusti/dev-gsm8k-su-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-su-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de investigación publicado por el usuario sanggusti en Hugging Face. Se trata de un ajuste fino mediante DPO (Direct Preference Optimization) sobre una base Qwen 3.5 de aproximadamente 2.000 millones de parametros, segun se deduce del identificador del modelo y del recuento real de pesos en safetensors (1.881.825.088 parametros). El nombre del checkpoint codifica el experimento: dataset GSM8K en su variante "su", perdida DPO con funcion sigmoide, tasa de aprendizaje 5e-6, 3 epocas, semilla 01a y un prefijo "pref-r1".

El modelo no es un lanzamiento de produccion ni cuenta con model card sustantiva: la tarjeta ha sido generada automaticamente y todos los campos relevantes (autor, licencia, idiomas, datos de entrenamiento, evaluacion) aparecen como "[More Information Needed]". Por tanto, su interes es fundamentalmente experimental: permite a investigadores reproducir o inspeccionar una configuracion concreta de DPO sobre un modelo pequeno orientado a razonamiento matematico (GSM8K), y sirve como artefacto de comparacion frente a otras variantes del mismo autor.

La relevancia actual es limitada para uso general, pero el checkpoint es util como referencia tecnica en estudios de alineacion con preferencias sobre modelos de ~2B, donde el coste de entrenamiento e inferencia es bajo y el ajuste DPO puede analizarse con detalle. No hay informacion publicada sobre el proceso de entrenamiento, los datos de preferencia ni los resultados obtenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 (transformer decoder-only, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 3,9 GB |
| Metodo de ajuste | DPO (Direct Preference Optimization) con perdida sigmoide |
| Dataset de referencia | GSM8K (variante "su") |
| Hiperparametros en el nombre | lr=5e-6, epochs=3, seed=01a |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen 3.5 en su variante de texto (`qwen3_5_text`), un transformer decoder-only de aproximadamente 1,88 mil millones de parametros. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion (estandar o con variantes como GQA/MLA), tokenizador ni longitud de contexto nativa, ya que la model card no los detalla.

El entrenamiento consistio en un ajuste fino con DPO, segun los tags `trl` y `dpo` y el propio nombre del checkpoint. El identificador sugiere el uso de la implementacion de TRL con una variante de perdida sigmoide (la formulacion estandar de DPO), tasa de aprendizaje 5e-6, 3 epocas y semilla 01a. El dataset de referencia es GSM8K en una variante etiquetada como "su", presumiblemente un subconjunto o reformulacion de problemas aritmeticos de primaria. No hay informacion sobre el dataset de preferencias, el modelo de referencia (reference model), la composicion del par de respuestas o si hubo etapas previas de SFT. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`).
- Razonamiento aritmetico y resolucion de problemas tipo GSM8K, presumiblemente reforzado por el ajuste DPO.
- Ajuste orientado a preferencias, lo que en teoria favorece respuestas mas alineadas con el criterio del anotador, aunque no se documenta la naturaleza de dichas preferencias.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion en alineacion con preferencias: el checkpoint permite reproducir y analizar el efecto de DPO con perdida sigmoide a lr=5e-6 y 3 epocas sobre un modelo de ~2B, comparando frente a otras variantes del mismo autor.
- Evaluacion de razonamiento aritmetico: util para medir la mejora en GSM8K tras el ajuste DPO frente al modelo base, siempre que se disponga de la linea base Qwen 3.5 de 2B.
- Ablaciones de hiperparametros: el nombre codifica lr, epocas y semilla, lo que facilita comparaciones controladas entre checkpoints de la misma familia.
- Prototipado de asistentes conversacionales ligeros: al ser un modelo de ~1,88B, puede desplegarse en entornos con recursos limitados para pruebas de concepto de chat.
- Generacion de datos sinteticos de matematicas: puede emplearse para producir soluciones candidatas a problemas GSM8K en pipelines de destilacion o aumento de datos, con validacion posterior.
- Docencia y experimentacion: sirve como ejemplo practico de un pipeline DPO completo con TRL sobre un modelo pequeno, adecuado para cursos de fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para pesos, mas cache KV y overhead, en torno a 5-6 GB en la practica.
- VRAM estimada en cuantizacion 8 bits: ~2 GB para pesos; en 4 bits: ~1 GB para pesos (cuantizaciones no publicadas, requeriria conversion propia).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) para bf16; GPUs de datacenter (A100, H100) innecesarias salvo para lotes grandes.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: transformers (nativo), vLLM y TGI para servido con throughput alto, llama.cpp/Ollama si se convierte a GGUF (no publicado).
- Latencia y throughput estimados: no disponibles; al ser un modelo de ~2B, se espera un throughput alto en GPUs modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-su-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1 | ~1,88 B | no disponible | no disponible | Hugging Face (0 descargas) | Checkpoint experimental DPO |
| Qwen 2.5 1.5B Instruct | ~1,5 B | 32k (segun model card oficial) | Apache 2.0 (variante base) | Hugging Face | Alternativa pequena con licencia permisiva |
| Qwen 2.5 3B Instruct | ~3 B | 32k (segun model card oficial) | Qwen License | Hugging Face | Misma familia, mayor capacidad |
| SmolLM2 1.7B Instruct | ~1,7 B | 8k (segun model card oficial) | Apache 2.0 | Hugging Face | Alternativa ligera para chat |

La comparacion con Qwen 3.5 de 2B no es posible con datos publicos en la informacion proporcionada; los modelos citados sirven como referencia de categoria (modelos pequenos de ~1,5-3B), no como equivalencia exacta.

## Limitaciones y advertencias

- Model card practicamente vacia: sin informacion sobre datos de entrenamiento, evaluacion, sesgos o uso previsto.
- Licencia no declarada: no se puede asumir uso comercial; contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinacion: inherente a modelos de ~2B, especialmente en razonamiento aritmetico fuera de la distribucion de GSM8K.
- Idiomas no declarados: no se garantiza un comportamiento multilingue correcto.
- Contexto desconocido: no se puede planificar su uso en conversaciones largas sin verificar la ventana real.
- Checkpoint experimental con 0 descargas y 0 likes: sin validacion por la comunidad.
- Posible sobreajuste al dataset de preferencias de GSM8K, con degradacion en tareas generales.
- No hay garantia de que el ajuste DPO haya mejorado el rendimiento respecto al modelo base; sin benchmarks publicados, debe evaluarse antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-su-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Paper de DPO (referencia en tags): https://arxiv.org/abs/2305.18290
- Paper de TRL (referencia en tags): https://arxiv.org/abs/1910.09700 (cita de Lacoste et al. en la model card; no es el paper de TRL)
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Repositorio TRL: https://github.com/huggingface/trl
- Calculadora de impacto ambiental citada: https://mlco2.github.io/impact
