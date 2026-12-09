# sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r8` es un ajuste fino (SFT) de un modelo base de la familia Qwen 3.5, concretamente una variante de aproximadamente 1.880 millones de parametros (1,88 B), publicado por el usuario sanggusti en el Hub de Hugging Face. El nombre del repositorio sugiere que el entrenamiento se ha realizado sobre el conjunto de datos GSM8K en ingles, con una configuracion de "language medium" y un rango de LoRA de 8 (r8), lo que apunta a un ajuste fino supervisado mediante TRL sobre dicho benchmark de razonamiento matematico.

El modelo se distribuye en formato safetensors y es compatible con la libreria transformers, con la etiqueta de arquitectura `qwen3_5_text`, lo que indica que se trata de un transformer de texto puro (sin componentes multimodales) derivado de la arquitectura Qwen 3.5. El repositorio ocupa 3,9 GB y presenta pesos en precision completa o media (probablemente bf16/fp16), aunque no se especifica la cuantizacion en la informacion disponible.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo de investigacion de nicho, sin descargas ni likes en el momento de la consulta, con una model card autogenerada y sin datos publicados sobre entrenamiento, evaluacion o licencia. Resulta util como ejemplo de ajuste fino de bajo rango sobre un modelo pequeno para tareas de aritmetica y razonamiento, pero no debe considerarse un modelo listo para produccion sin una evaluacion adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta `qwen3_5_text`), texto puro |
| Parametros totales | 1.881.825.088 (1,88 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, probablemente bf16/fp16) |
| Idiomas soportados | No disponible (el nombre sugiere entrenamiento en ingles sobre GSM8K) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen 3.5, segun la etiqueta `qwen3_5_text` del repositorio. El modelo tiene 1.881.825.088 parametros, lo que lo situa en la categoria de modelos pequenos (por debajo de 2 B), adecuados para inferencia en hardware de consumo. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni sobre la longitud de contexto nativa del modelo base.

En cuanto al entrenamiento, el nombre del repositorio indica un ajuste fino supervisado (SFT) con TRL sobre el dataset GSM8K en ingles, con un rango de LoRA de 8 (`r8`) y una configuracion etiquetada como "language medium". No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, la presencia de RLHF/DPO ni hiperparametros concretos (learning rate, epochs, batch size). La model card es una plantilla autogenerada sin contenido sustantivo. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto autoregresiva en ingles (presumiblemente, dado el dataset de entrenamiento), con enfasis en razonamiento aritmetico de tipo GSM8K.
- Resolucion de problemas matematicos de nivel escolar primario, entrenado explicitamente sobre el conjunto GSM8K.
- Formato conversacional (`conversational` en los tags), lo que sugiere plantillas de chat compatibles con TRL/transformers.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento en GSM8K implica razonamiento de cadena de pasos, pero no se documenta soporte de agentes.
- Capacidades multilingues: no disponibles; el nombre indica "en" (ingles).
- Capacidades especiales (thinking mode, vision, audio): no disponibles; la etiqueta `qwen3_5_text` descarta vision/audio.

## Casos de uso

- Evaluacion de ajuste fino con LoRA: el modelo sirve como referencia para estudiar como un SFT de rango 8 sobre GSM8K afecta al rendimiento aritmetico de un modelo base de ~2 B, util en experimentos academicos de eficiencia de ajuste.
- Generacion de soluciones paso a paso para problemas de aritmetica escolar: adecuado para prototipos de tutoria automatica en ingles, siempre que se valide la calidad de las soluciones generadas.
- Benchmarking interno de modelos pequenos: puede emplearse como linea base en comparativas de razonamiento matematico dentro de un pipeline de evaluacion propio.
- Investigacion sobre sobreajuste a benchmarks: al estar entrenado especificamente sobre GSM8K, permite estudiar el fenomeno de contaminacion y sobreajuste a conjuntos de evaluacion.
- Prototipado rapido en entornos con recursos limitados: con 1,88 B de parametros, cabe en GPUs de consumo y permite iterar rapidamente en experimentos de generacion de texto.
- Docencia y formacion: util como ejemplo practico de como se documenta (o no) un ajuste fino en el Hub, y de las carencias habituales en model cards autogeneradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion con datos y el repositorio no aporta metricas de GSM8K, MMLU, HumanEval ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 5-7 GB en funcion de la longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); A100/H100 no son necesarias pero validas para despliegue por lotes.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 8 GB o mas en bf16, y en GPUs con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (libreria nativa), vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r8 | 1,88 B | No disponible | No disponible | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 (segun documentacion publica) | Hugging Face, ampliamente usado |
| Qwen2.5-Math-1.5B | 1,54 B | 4.096 tokens (segun documentacion publica) | Apache 2.0 (segun documentacion publica) | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,71 B | 8.192 tokens (segun documentacion publica) | Apache 2.0 (segun documentacion publica) | Hugging Face |

Nota: los datos de los modelos comparativos provienen de documentacion publica de sus respectivos autores y pueden variar; se incluyen como referencia orientativa. No se dispone de datos de rendimiento del modelo objeto de esta ficha para una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card es una plantilla autogenerada sin informacion sobre sesgos, riesgos, datos de entrenamiento ni evaluacion; no hay garantias documentadas sobre el comportamiento del modelo.
- Riesgo elevado de alucinacion y de sobreajuste a GSM8K: al haberse entrenado especificamente sobre ese benchmark, puede memorizar patrones y fallar en problemas aritmeticos fuera de distribucion.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue en produccion.
- Idiomas no documentados: el nombre sugiere ingles, pero no hay confirmacion; el rendimiento en castellano es incierto.
- Longitud de contexto no documentada: no se puede planificar su uso en conversaciones multi-turno largas sin medir empiricamente el limite.
- Modelo de investigacion sin descargas ni validacion de la comunidad: no hay evidencia externa de calidad ni de estabilidad.
- Posible contaminacion del conjunto de evaluacion si se compara con GSM8K, dado que el entrenamiento se realizo sobre ese mismo dataset.
- No se proporcionan pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio, lo que limita el despliegue en hardware muy restringido sin conversion manual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r8
- Paper de referencia sobre emisiones de carbono (Lacoste et al., 2019), citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental ML CO2 Impact: https://mlco2.github.io/impact
- Documentacion de TRL (libreria de ajuste fino citada en los tags): https://huggingface.co/docs/trl
- Documentacion de transformers: https://huggingface.co/docs/transformers
