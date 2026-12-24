# TOWIN-AI/DeepSeek-R1-Distill-Qwen-14B-heretic-FP16-uncensored

## Resumen

`TOWIN-AI/DeepSeek-R1-Distill-Qwen-14B-heretic-FP16-uncensored` es una variante abliterada y descensurada del modelo de razonamiento DeepSeek-R1-Distill-Qwen-14B, destilado por DeepSeek sobre la arquitectura Qwen2. El autor, TOWIN-AI, aplica abliteration (ortogonalizacion de pesos para eliminar las direcciones que provocan rechazos) con el objetivo de conservar el razonamiento del modelo original minimizando las negativas ante temas sensibles.

El checkpoint tiene 14.770.033.664 parametros (~14,77 B), 48 capas ocultas, 40 cabezas de atencion, GQA con 8 cabezas KV, `hidden_size` 5120, `intermediate_size` 13824 y un vocabulario de 152.064 tokens. El contexto maximo declarado es de 131.072 tokens (128 K) con `rope_theta` 1.000.000,0, lo que habilita tareas de razonamiento y documentos extensos.

Es relevante en investigacion de robustez, red-teaming y analisis de comportamiento de modelos sin censura, no como sustituto de un modelo moderado en produccion. El repo ocupa 29,6 GB y se distribuye en 6 shards safetensors. Nota importante: pese al sufijo `FP16` del nombre, el `config.json` declara `dtype` bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 14.770.033.664 (~14,77 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128 K) |
| Tipos de cuantizacion | no disponible (solo pesos bfloat16 publicados; admite conversion a GGUF/AWQ/GPTQ con herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | mit |
| Formato de pesos | safetensors (6 shards, `model-00001-of-00006.safetensors` a `model-00006-of-00006.safetensors`) |

Detalles adicionales de configuracion: 48 capas ocultas, 40 cabezas de atencion, 8 cabezas KV, `hidden_size` 5120, `intermediate_size` 13824, `vocab_size` 152.064, `rope_theta` 1.000.000,0, `dtype` bfloat16, tamano en disco ~29,54 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de Qwen2 (`Qwen2ForCausalLM`) con Grouped Query Attention (40 cabezas de consulta y 8 cabezas KV), 48 capas y 5120 dimensiones ocultas. El checkpoint es un destilado de DeepSeek-R1 sobre Qwen-14B: DeepSeek genero datos de razonamiento trazado con su modelo R1 y los destilo en este backbone Qwen2, de modo que el modelo emite cadenas de razonamiento prolongadas antes de la respuesta final.

Sobre esa base, TOWIN-AI aplica abliteration: se identifican las direcciones de activacion asociadas a la generacion de rechazos y se ortogonalizan los pesos correspondientes, eliminando el comportamiento de negativa sin reentrenar el modelo completo del rango de razonamiento. El autor no publica en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si la variante abliterada se sometio a ajuste posterior con RLHF o DPO; esos datos deben considerarse no disponibles. La model card cita como herramental la comunidad de abliteration (proyectos heretic / abliterator).

## Capacidades

- Generacion de texto con modo de razonamiento explicito: el tokenizador incluye los tokens 151648 y 151649 para delimitar los bloques de razonamiento (etiquetas think), con temperatura recomendada de 0,6 y `top_p` 0,95.
- Razonamiento multi-paso, matematicas y problemas de logica, heredados del proceso de destilacion de DeepSeek-R1.
- Generacion de codigo y explicaciones tecnicas, con soporte de conversaciones de multiples turnos mediante los tokens de chat 151644 (`<｜User｜>`), 151645 (`<｜Assistant｜>`) y 151647 (`<|EOT|>`).
- Contexto largo de hasta 131.072 tokens, adecuado para analisis de documentos extensos.
- Comportamiento descensurado: responde a peticiones que el modelo original rechazaria.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni ejecucion de agentes; deben considerarse no disponibles.
- Idiomas soportados: no disponible (no hay listado explicito en la model card).

## Casos de uso

- Red-teaming y evaluacion de seguridad: usar el modelo como objetivo para generar respuestas que el modelo base rechaza, midiendo la eficacia de filtros y clasificadores de moderacion propios frente a un atacante descensurado.
- Investigacion sobre abliteration: comparar las activaciones y las tasas de rechazo de esta variante con el DeepSeek-R1-Distill-Qwen-14B original para estudiar como interviene la ortogonalizacion de pesos en capacidades y sesgos.
- Analisis de robustez de pipelines de moderacion: someter a prueba un sistema de salvaguardas con prompts adversarios generados por este checkpoint sin la barrera de negativa del modelo base.
- Evaluacion academica de comportamiento de modelos: estudiar la deriva de conocimiento y de calidad de razonamiento entre el destilado original y la version abliterada sobre los mismos benchmarks.
- Investigacion sobre sesgos: generar respuestas en dominios sensibles para analizar estereotipos y sesgos sin las limitaciones de rechazo del modelo original.
- Entornos de laboratorio con moderacion externa: prototipos de asistentes especializados en dominios delicados (por ejemplo, seguridad ofensiva autorizada) dentro de un entorno controlado con supervision humana y filtros de entrada y salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible ni para esta variante abliterada ni para el modelo base dentro de la model card consultada.

## Requisitos de hardware

- VRAM en bfloat16: el modelo pesa 29,6 GB en disco; en inferencia en bfloat16 se necesitan aproximadamente 30 GB solo para pesos, mas la cache KV. En la practica, se requiere hardware de 40-80 GB si se pretende aprovechar el contexto de 128 K.
- Cuantizaciones: con GGUF Q8_0 (~15-16 GB) o Q4_K_M (~9 GB) puede caber en GPU de consumo de 16-24 GB; no se publican cuantizaciones oficiales en el repo y habria que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB y H100 80 GB para bfloat16 a contexto completo; H100 80 GB o A100 80 GB si se usa Tensor Parallelism. En GPU de consumo, RTX 4090 (24 GB) solo con cuantizacion Q4/Q5 y contexto reducido; RTX 3090 (24 GB) en las mismas condiciones.
- Cabe en consumer GPU: si, con cuantizacion, en RTX 4090, RTX 3090 y A5000; en bfloat16 no cabe en tarjetas de 24 GB.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`, `device_map="auto"`, `torch_dtype=torch.bfloat16`), text-generation-inference (etiquetado `text-generation-inference` y `endpoints_compatible` en el Hub), vLLM y llama.cpp/Ollama previa conversion a GGUF. No hay cuantizaciones oficiales publicadas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| TOWIN-AI/DeepSeek-R1-Distill-Qwen-14B-heretic-FP16-uncensored | 14,77 B | 131.072 | MIT | Publicado (bfloat16, 29,6 GB) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | 14,77 B | 131.072 | MIT (con base Qwen2.5 Apache 2.0) | Publicado |
| Qwen2.5-14B-Instruct | 14,77 B | 131.072 | Apache 2.0 | Publicado |
| DeepSeek-R1-Distill-Qwen-32B | ~32 B | 131.072 | MIT | Publicado |

La diferenica clave frente al modelo base es el comportamiento descensurado y la perdida potencial de rechazos seguros; frente a Qwen2.5-14B-Instruct, esta variante incorpora razonamiento por destilacion de R1, pero carece de las salvaguardas del modelo original. La version de 32 B ofrece mas capacidad de razonamiento a cambio de un coste de inferencia aproximadamente doble.

## Limitaciones y advertencias

- Modelo descensurado por abliteration: puede generar contenido peligroso, ofensivo, ilegal, violento, sexual, discriminatorio o enganoso que el modelo original rechazaria.
- El autor declina expresamente responsabilidad por el uso y las salidas; el modelo se distribuye "tal cual", sin garantias.
- No apto para uso en produccion sin filtros y moderacion adicionales; el propio autor lo desaconseja en productos comerciales, servicios publicos o sistemas de cara al usuario sin salvaguardas.
- Riesgo de alucinacion y de razonamiento erroneo en areas sensibles: el modo de razonamiento emite cadenas extensas que no deben tomarse como garantia de veracidad.
- Sesgos: no se documentan mediciones de sesgo; la eliminacion de rechazos puede ampliar la exposicion a sesgos de genero, raza y otros.
- Idiomas soportados: no disponibles en la informacion publicada.
- La nomenclatura `FP16` del nombre no coincide con el dtype real (bfloat16); debe cargarse con `torch_dtype=torch.bfloat16` para evitar conversiones innecesarias.
- Licencia: MIT sobre el destilado, pero el modelo base derivado de Qwen2.5 esta bajo Apache 2.0; conviene revisar y respetar ambas condiciones.
- No se ha publicado ningun resultado de benchmarks que valide la preservacion del rendimiento del modelo original tras la abliteration.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TOWIN-AI/DeepSeek-R1-Distill-Qwen-14B-heretic-FP16-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Proyectos de abliteration citados por el autor: heretic / abliterator (sin enlaces concretos en la informacion disponible).
