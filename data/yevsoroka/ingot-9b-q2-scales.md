# yevsoroka/ingot-9b-q2-scales

## Resumen

Ingot-9b-q2-scales es un repositorio de pesos ternarios (quantizacion extrema de 2 bits y 1,75 bits) derivados del modelo base Qwen/Qwen3.5-9B, publicado por el usuario yevsoroka bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un conjunto de candidatos de quantizacion ternaria generados mediante un proceso de ajuste de escalas (scale-only retune) sobre pesos previamente ternarizados del proyecto Ingot. El repositorio contiene varios checkpoints candidatos (s40, s20, vi-s40) en formato GGUF, cada uno con dos variantes de empaquetado: PQ2_0 (2 bits, ggml type 142) y PTQ1_0 (repack sin perdida de 1,75 bits, ggml type 143).

El modelo base declarado, Qwen3.5-9B, cuenta con 8.953.803.264 parametros segun los metadatos de safetensors, lo que lo situa en la categoria de modelos de ~9B. La propuesta de valor del repositorio es ofrecer una version del modelo con un peso total de aproximadamente 4,41 GB para el par de ficheros GGUF, lo que permite su despliegue en hardware muy limitado. El autor reporta mejoras de KL ponderada por dominio de entre el 5,61% y el 6,80% respecto a la version previa (Ingot-VII) en un holdout local de 800 prompts.

La relevancia actual del repositorio radica en su enfoque de quantizacion ternaria agresiva con evaluacion de divergencia KL por dominio, una practica poco comun en el ecosistema de modelos quantizados. Sin embargo, la informacion publica es escasa: no se detallan los datos de entrenamiento del modelo base, no hay benchmarks estandar y la model card se limita a describir el proceso de retune de escalas y los tamanos de fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-9B; no se detalla en la model card) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria: PQ2_0 (2 bits, ggml type 142) y PTQ1_0 (1,75 bits, ggml type 143) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen/Qwen3.5-9B, un transformer de ~9B parametros. La model card no describe la arquitectura interna del modelo base (numero de capas, dimensiones, tipo de atencion, etc.), por lo que estos datos deben consultarse en la ficha del modelo original. El repositorio en si no entrena un modelo nuevo: parte de pesos ternarios ya existentes del proyecto Ingot y aplica un ajuste exclusivo de escalas (scale-only retune) sin modificar los codigos ternarios. Los checkpoints candidatos corresponden a los pasos 20 y 40 de ese proceso de retune, mas un candidato anterior (vi-s40) de Ingot-VI.

El proceso de evaluacion reportado por el autor utiliza un holdout local de 800 prompts del "official-mix" (semilla hold-vii-1, 869.824 tokens) y mide la divergencia KL ponderada por dominio frente a Ingot-VII. Los resultados indican mejoras por dominio en terminal (-8,03%), swe (-7,14%), reasoning (-4,93%), math (-3,32%) y science (-0,40%) para el paso 40. No se especifica el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo RLHF/DPO. La innovacion tecnica destacable es el empaquetado PTQ1_0, descrito como un repack sin perdida de 1,75 bits de los mismos pesos ternarios, que reduce el tamano de 2,42 GB a 2,00 GB por fichero.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y matematicas: el autor reporta mejoras de KL en los dominios reasoning y math, lo que sugiere capacidad preservada en estas areas tras la ternarizacion.
- Codigo y tareas de terminal: mejoras reportadas en los dominios terminal y swe.
- Ciencia: dominio science evaluado con mejora marginal (-0,40%).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Compatibilidad con llama.cpp (libreria declarada).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware de gama baja: con un peso total de 4,41 GB para el par PQ2_0 + PTQ1_0, el modelo puede ejecutarse en equipos con 8 GB de RAM o VRAM, incluyendo mini-PC y portatiles sin GPU dedicada, usando llama.cpp.
- Inferencia en el borde (edge computing): la variante PTQ1_0 de 2,00 GB por fichero permite embeber el modelo en dispositivos con almacenamiento y memoria limitados, como Raspberry Pi de gama alta o moviles con suficiente RAM.
- Experimentacion con quantizacion ternaria: investigadores que estudian el impacto de la ternarizacion en modelos de ~9B pueden usar los checkpoints s20 y s40 para comparar la divergencia KL entre pasos de retune y variantes de empaquetado.
- Evaluacion de calidad por dominio: el holdout de 800 prompts y la metrica de KL ponderada por dominio permiten reproducir la evaluacion del autor y comparar con otras tecnicas de quantizacion.
- Prototipado rapido de asistentes conversacionales: al ser compatible con endpoints y llama.cpp, se puede integrar en servicios de chat para pruebas de concepto donde el coste de computo es critico.
- Fine-tuning ligero sobre pesos ternarios: aunque no se documenta, el formato GGUF y la licencia Apache 2.0 permiten experimentar con adaptadores sobre la version quantizada para tareas especificas.
- Educacion y divulgacion: el repositorio sirve como ejemplo practico de empaquetado ternario (PQ2_0 vs PTQ1_0) y de evaluacion mediante KL por dominio.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados son las metricas de divergencia KL ponderada por dominio sobre el holdout local del autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Modelo | KL ponderada por dominio | Versus Ingot-VII |
|---|---:|---:|
| Ingot VII, mismo draw | 0,11625 | — |
| step 20 | 0,10973 | -5,61% |
| step 40 | 0,10835 | -6,80% |

Desglose por dominio del step 40 frente a Ingot-VII:

| Dominio | Variacion |
|---|---:|
| terminal | -8,03% |
| swe | -7,14% |
| reasoning | -4,93% |
| math | -3,32% |
| science | -0,40% |

El autor indica explicitamente que este holdout no es una evaluacion en cadena (chain eval) y que no ha sido enviado a Ingot.

## Requisitos de hardware

- VRAM/RAM estimada: el par PQ2_0 + PTQ1_0 ocupa 4,41 GB en disco; la variante PTQ1_0 sola ocupa 2,00 GB y la PQ2_0 sola 2,42 GB. Para inferencia en llama.cpp se necesita ademas memoria para el contexto y los buffers de computo, por lo que se recomienda al menos 4-6 GB de RAM/VRAM para la variante PTQ1_0 y 6-8 GB para la PQ2_0.
- GPU recomendadas: no se especifican en la model card. Por tamano, cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB), asi como en GPUs de datacenter (A100, H100) aunque estarian sobredimensionadas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con 6 GB o mas de VRAM, y en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp (libreria declarada), y por compatibilidad de formato GGUF, teoricamente Ollama y otros runners basados en llama.cpp. vLLM y TGI no soportan GGUF ternario de forma nativa segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Ingot-9b-q2-scales (este) | 8,95B | no disponible | Ternaria 2 bits / 1,75 bits | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-9B (base) | 8,95B | no disponible | Original (BF16/FP16) | no disponible | safetensors |
| Ingot-VII (referencia del autor) | no disponible | no disponible | Ternaria | no disponible | GGUF |

La comparativa con alternativas de la misma categoria (modelos ternarios de ~9B) no esta disponible en la informacion proporcionada. El unico punto de comparacion directo es Ingot-VII, usado como baseline en la evaluacion de KL del autor, y el modelo base Qwen3.5-9B, del que no se detallan especificaciones en esta ficha.

## Limitaciones y advertencias

- La quantizacion ternaria de 2 bits y 1,75 bits implica una perdida de calidad significativa frente al modelo base en BF16; el autor solo reporta mejoras relativas frente a Ingot-VII, no frente al original.
- El holdout de evaluacion es local, de 800 prompts y 869.824 tokens, y el propio autor advierte que no es una chain eval ni ha sido validado por Ingot. Los resultados no son comparables con benchmarks publicos.
- No se dispone de informacion sobre sesgos del modelo base ni del proceso de ternarizacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la quantizacion agresiva puede incrementarlo.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingue.
- Longitud de contexto: no disponible; no se puede planificar su uso en tareas de contexto largo sin consultar la ficha de Qwen3.5-9B.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener sus propias restricciones que deben verificarse en su ficha original.
- El repositorio contiene multiples candidatos (s20, s40, vi-s40) sin una recomendacion clara de cual usar en produccion; el autor sugiere que s40 es el mas fuerte, pero no hay garantia de estabilidad.
- El tag "endpoints_compatible" sugiere compatibilidad con la infraestructura de Hugging Face, pero no se detalla el nivel de soporte.
- No hay informacion sobre el proceso de entrenamiento del modelo base, lo que impide evaluar la procedencia y calidad de los datos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yevsoroka/ingot-9b-q2-scales
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de trabajo y checkpoints: https://huggingface.co/datasets/yevsoroka/ingot-9b-work
