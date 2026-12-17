# Xylolabs/Qwen3-4B-Thinking-2507-NVFP4

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-NVFP4 es una cuantizacion en formato NVFP4 (W4A16) del modelo Qwen/Qwen3-4B-Thinking-2507, publicada por Xylolabs. Se trata de un checkpoint de generacion de texto derivado de la familia Qwen3, en su variante "Thinking" con fecha 2507, orientada a tareas de razonamiento. El autor mantiene los embeddings (`embed_tokens`/`lm_head`) atados y las layer norms en BF16, mientras que el resto de pesos se almacenan en NVFP4 mediante ModelOpt.

El modelo base Qwen3-4B-Thinking-2507 pertenece a la serie Qwen3 de Alibaba, con 4.000 millones de parametros y modo de razonamiento extendido (etiquetas think). Esta version cuantizada reduce el peso del repositorio a 2,822 GB en un unico shard, lo que facilita su despliegue en GPUs con soporte nativo de NVFP4 (arquitecturas Blackwell y posteriores de NVIDIA) y en entornos con memoria limitada.

Su relevancia actual radica en que permite ejecutar un modelo de razonamiento de 4B con una perdida de fidelidad medida muy baja frente al BF16 original (KL de 0,0219 en WikiText-2 y 94,04 % de acuerdo top-1), manteniendo la licencia Apache 2.0 del modelo original. No obstante, el formato NVFP4 restringe el hardware compatible, por lo que su uso practico depende de disponer de GPUs NVIDIA con soporte para ese tipo de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, variante Thinking); cuantizacion NVFP4 W4A16 con ModelOpt |
| Parametros totales | 4B (modelo base Qwen3-4B-Thinking-2507; recuento no verificado en esta ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16); embeddings y layer norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 2,822 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3 en su variante Thinking 2507, disenado para generar cadenas de razonamiento antes de la respuesta final (etiquetas think). La model card no detalla la arquitectura interna ni los datos de entrenamiento del modelo original; esa informacion debe consultarse en la ficha de Qwen/Qwen3-4B-Thinking-2507.

La aportacion de Xylolabs es exclusivamente de cuantizacion: aplica el esquema W4A16_NVFP4 de ModelOpt sobre la revision `768f209d9e` del modelo base, manteniendo `embed_tokens` y `lm_head` atados y las layer norms en BF16. No se indica que se haya realizado ningun ajuste fino adicional ni entrenamiento posterior a la cuantizacion. La evaluacion de fidelidad se realizo en NVIDIA H200 con PyTorch y `transformers 5.27.0`, comparando frente al BF16 original en WikiText-2, conversacion y texto reservado.

## Capacidades

- Generacion de texto en modo conversacional, con pipeline `text-generation`.
- Razonamiento extendido mediante etiquetas think (heredado del modelo base Thinking 2507).
- Razonamiento multi-paso y resolucion de problemas, segun la naturaleza del modelo base.
- Compatibilidad con `transformers` y con `text-generation-inference` (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; el modelo es solo de texto.

## Casos de uso

- Razonamiento asistido en entornos con VRAM limitada: el checkpoint ocupa 2,822 GB en un solo shard, por lo que puede cargarse en GPUs con soporte NVFP4 y poca memoria, manteniendo el modo Thinking para tareas de analisis.
- Generacion de codigo y explicaciones tecnicas: el modelo base Qwen3-4B-Thinking-2507 esta orientado a razonamiento; la version cuantizada conserva un 94 % de acuerdo top-1 frente a BF16, adecuado para asistencia de codigo en desarrollo local.
- Prototipado de agentes conversacionales: al ser compatible con `text-generation-inference` y `transformers`, puede integrarse en pipelines conversacionales multi-turno siempre que el contexto lo permita (longitud de contexto no disponible).
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, utiles para estudiar el impacto de NVFP4 frente a BF16 en tareas de razonamiento.
- Despliegue en servidores con GPUs Blackwell: NVFP4 es un formato nativo de las arquitecturas mas recientes de NVIDIA, por lo que este checkpoint aprovecha aceleracion hardware en inferencia.
- Educacion e investigacion: permite experimentar con modelos de razonamiento de 4B en entornos academicos con recursos moderados, bajo licencia Apache 2.0.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al BF16 original, medidas en NVIDIA H200 con PyTorch y `transformers 5.27.0` (W4A16):

| Metrica | Xylolabs NVFP4 (2,822 GB) | BF16 (referencia) |
|---|---|---|
| WikiText-2 KL | 0,021887 | 0 (referencia) |
| WikiText-2 top-1 | 94,04 % | 100 % |
| Chat KL | 0,037057 | 0 (referencia) |
| Chat top-1 | 93,97 % | 100 % |
| Held-out KL | 0,021861 | 0 (referencia) |
| Held-out top-1 | 94,03 % | 100 % |
| Answer check | 16/40 | 16/40 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Para detalles completos, el repositorio remite a `BENCHMARKS.md` y `accuracy-by-size.csv`.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 2,822 GB en pesos; a ello hay que sumar la memoria de activaciones y KV cache, no cuantificada en la informacion disponible.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de la model card) y, en general, GPUs NVIDIA con soporte nativo de NVFP4 (arquitecturas Blackwell y posteriores).
- GPU consumer: no disponible; la compatibilidad con GPUs consumer depende del soporte de NVFP4 en el hardware y en las librerias de inferencia, dato no confirmado en la informacion proporcionada.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-NVFP4 | 4B | no disponible | safetensors NVFP4 (2,822 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-4B-Thinking-2507 | 4B | no disponible | no disponible | Apache 2.0 (heredada) | no disponible |

La comparativa se limita al modelo base y a la propia cuantizacion, ya que la informacion proporcionada no incluye datos de otras alternativas cuantizadas ni de modelos de la misma categoria.

## Limitaciones y advertencias

- Formato NVFP4: requiere hardware NVIDIA con soporte nativo de NVFP4; en GPUs sin ese soporte la inferencia puede no ser posible o requerir conversion.
- Perdida de fidelidad: aunque baja, existe divergencia frente a BF16 (KL de 0,0219 en WikiText-2 y 94,04 % de acuerdo top-1); en tareas sensibles a la precision conviene validar frente al modelo original.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben evaluarse los del modelo base Qwen3-4B-Thinking-2507.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modo Thinking puede generar cadenas de razonamiento largas que no siempre son correctas.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base y los avisos `LICENSE` y `NOTICE` del repositorio.
- Caveat de produccion: el recuento de parametros no esta verificado y el modelo tiene un numero bajo de descargas (84) y 0 likes, por lo que su adopcion en produccion es limitada y conviene realizar pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-NVFP4/blob/main/accuracy-by-size.csv
