# Xylolabs/Qwen3-4B-Thinking-2507-NVFP4

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint de pesos comprimidos con el formato NVFP4 (FP4 de NVIDIA con escala por bloque) generado con ModelOpt en la modalidad W4A16, es decir, pesos a 4 bits y activaciones en 16 bits. El objetivo es reducir el peso en disco y la memoria de inferencia manteniendo la mayor fidelidad posible respecto al modelo original en BF16.

El modelo base Qwen3-4B-Thinking-2507 pertenece a la familia Qwen3 y esta disenado para razonamiento explicito con modo thinking, con 4.022 millones de parametros y una ventana de contexto larga. Esta version cuantizada ocupa 2,822 GB en un unico shard, frente al peso en BF16 del original, y mantiene `embed_tokens`/`lm_head` atados y las layer norms en BF16 para preservar estabilidad numerica.

Su relevancia practica es que permite desplegar un modelo de razonamiento de 4B en GPUs con poca VRAM o en entornos donde el formato NVFP4 esta soportado por hardware (arquitecturas Blackwell de NVIDIA) y por el stack de transformers reciente. La model card reporta una divergencia KL muy baja frente a BF16 y una tasa de coincidencia top-1 superior al 93,9 % en tres conjuntos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), pesos cuantizados NVFP4 W4A16 con ModelOpt |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Thinking-2507) |
| Tipos de cuantizacion | NVFP4 (W4A16); pesos a 4 bits, activaciones BF16/FP16; layer norms y embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 2,822 GB), compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Thinking-2507 original: un transformer decoder-only denso de aproximadamente 4.000 millones de parametros, con atencion por cabezas y capas totalmente conectadas tipo SwiGLU. El modelo base esta entrenado para generar cadenas de razonamiento antes de la respuesta final, con etiquetas think que delimitan el bloque de pensamiento. Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento con ModelOpt en formato NVFP4, que usa bloques de escala de 16 elementos y una escala global FP32 por tensor, y conserva en BF16 los tensores mas sensibles (`embed_tokens`, `lm_head` atado y layer norms).

La model card indica que la cuantizacion se midio en una NVIDIA H200 con PyTorch y `transformers 5.27.0` en modo W4A16. No se detalla la composicion del dataset de calibracion ni el numero de tokens usados para el ajuste de escalas, por lo que ese dato no esta disponible. La innovacion tecnica principal es el propio formato NVFP4, que reduce el peso a 4 bits por parametro manteniendo alta fidelidad de distribucion, y la decision de dejar en BF16 las capas de normalizacion y los embeddings para evitar degradacion.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking (etiquetas think).
- Razonamiento matematico y resolucion de problemas paso a paso.
- Generacion y explicacion de codigo.
- Conversacion multi-turno (pipeline text-generation, tag conversational).
- Soporte de tool calling / function calling heredado del modelo base Qwen3.
- Capacidades multilingues heredadas del modelo base (idiomas concretos no disponibles en la informacion proporcionada).
- Compatible con text-generation-inference y endpoints compatibles segun los tags del repo.
- No incluye vision ni audio: es un modelo puramente de texto.

## Casos de uso

- Razonamiento asistido en local: desplegar el modelo en una GPU de gama media o en una estacion con poca VRAM para tareas de analisis paso a paso, aprovechando el modo thinking y el peso reducido de 2,822 GB.
- Generacion de codigo en pipelines de CI/CD: integrar el modelo como asistente de revision de parches o generacion de tests, con tool calling para consultar repositorios o ejecutar linters.
- Agentes de multiples pasos: usar el modo thinking para planificar subtareas y el soporte de function calling para orquestar herramientas en flujos de automatizacion.
- Atencion al cliente con contexto largo: conversaciones multi-turno donde el modelo mantiene el hilo y razona sobre el historial, siempre que la ventana de contexto del modelo base lo permita.
- Tutoria y explicaciones educativas: generar explicaciones razonadas de problemas de matematicas o fisica mostrando el proceso, util en plataformas de aprendizaje.
- Prototipado rapido en investigacion: evaluar el comportamiento de un modelo de razonamiento de 4B en entornos con restricciones de memoria antes de escalar a modelos mayores.
- Despliegue en infraestructura NVIDIA Blackwell: aprovechar el soporte nativo de NVFP4 para reducir el coste de memoria y aumentar el throughput por GPU.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con PyTorch y transformers 5.27.0 (W4A16):

| Conjunto | KL | Top-1 | Comprobacion de respuesta |
|---|---:|---:|---:|
| WikiText-2 | 0,021887 | 94,04 % | no aplica |
| Chat | 0,037057 | 93,97 % | no aplica |
| Held-out text | 0,021861 | 94,03 % | no aplica |
| Answer check | no aplica | no aplica | 16/40 (BF16 16/40; 0 regresiones, 1 casi empate) |

No se han publicado en la informacion disponible resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) para esta version cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB solo para pesos en NVFP4; con activaciones y cache KV conviene reservar entre 4 y 6 GB segun longitud de contexto y batch.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones), GPUs Blackwell con soporte NVFP4 nativo; en arquitecturas anteriores el formato puede no tener aceleracion hardware y requerir emulacion.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM que soporten el formato o lo emulen via transformers; el modelo base en BF16 requiere bastante mas memoria.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference segun los tags; no se confirma soporte de llama.cpp, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-NVFP4 | 4.022 M | no disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4.022 M | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 4.022 M | no disponible | 4-8 bits | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo checkpoint, ya que la informacion proporcionada no incluye datos de modelos alternativos de la misma categoria. No se dispone de resultados de benchmarks de capacidad para comparar rendimiento entre variantes.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una divergencia pequena pero no nula respecto a BF16 (KL de hasta 0,037 en chat); en tareas de alta precision puede haber degradacion sutil.
- El soporte de NVFP4 depende del hardware y del stack: en GPUs sin aceleracion nativa el rendimiento puede ser inferior al esperado o requerir emulacion.
- Riesgo de alucinacion inherente al modelo base Qwen3-4B-Thinking-2507, especialmente en dominios especializados.
- El modo thinking genera cadenas de razonamiento largas, lo que incrementa el consumo de tokens y la latencia frente a modelos no thinking.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el NOTICE y la licencia del modelo base para cumplir todas las condiciones.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de herramientas Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
