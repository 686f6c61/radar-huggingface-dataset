# Xylolabs/Qwen3-4B-Base-GGUF

## Resumen

Qwen3-4B-Base-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen3-4B-Base, publicada por Xylolabs. Se trata de una conversión de los pesos originales en BF16 a formato GGUF para su ejecución con llama.cpp, orientada a inferencia local y despliegue ligero. El modelo subyacente pertenece a la familia Qwen3 del equipo Qwen (Alibaba), con 4.022.468.096 parámetros totales y una arquitectura transformer densa.

La relevancia de esta publicación reside en su empaquetado práctico: un único fichero Q4_K_M de 2,497 GB que permite ejecutar un modelo de 4B parámetros en GPUs de consumo con 32K de contexto. El repositorio incluye además una tabla de precisión comparativa entre cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M) medida con divergencia KL sobre WikiText-2 y un conjunto held-out, lo que facilita la elección del compromiso tamaño-calidad.

Es importante señalar que se trata de un modelo base, no ajustado por instrucciones: no incorpora plantilla de chat ni alineamiento conversacional, y su uso previsto es la continuación de texto y el ajuste fino posterior. La licencia Apache 2.0 del modelo original se mantiene en esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K (según tabla de hardware del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (publicado: Q4_K_M) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (origen BF16) |

## Arquitectura y entrenamiento

El modelo base subyacente es Qwen3-4B-Base, un transformer denso de 4.022 millones de parámetros desarrollado por el equipo Qwen. La model card de esta conversión no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados; esa información corresponde al informe técnico original de Qwen3 (arXiv:2505.09388), que se cita como referencia. Tampoco se documenta en esta ficha el uso de RLHF o DPO, algo esperable en variantes instruct pero no en un modelo base.

La aportación técnica de esta publicación es la conversión y cuantización a GGUF con llama.cpp. El autor reporta métricas de fidelidad frente a los pesos de referencia en BF16: divergencia KL y precisión top-1 sobre WikiText-2 y un conjunto held-out, lo que permite cuantificar la pérdida de calidad de cada nivel de cuantización. El repositorio usa una build concreta de llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8) y recomienda esa versión o posterior.

## Capacidades

- Generación de texto y continuación de secuencias: es un modelo base, por lo que su interfaz natural es la compleción de un prefijo, no el diálogo.
- Razonamiento y conocimiento general heredados del entrenamiento de Qwen3-4B-Base.
- Capacidad multilingüe limitada según la model card a inglés y coreano.
- Punto de partida para ajuste fino supervisado y posteriores alineamientos.
- No incorpora tool calling ni function calling de serie (requiere ajuste).
- No dispone de modo de razonamiento explícito ni etiquetas think en esta variante base.
- Sin capacidades de visión ni audio.

## Casos de uso

- Generación de texto por compleción local: usar `llama-completion` con un prefijo en `prompt.txt` para tareas de escritura asistida, resumen o reescritura en máquinas sin GPU de datacenter, gracias al fichero Q4_K_M de 2,5 GB.
- Base para ajuste fino específico de dominio: al ser un modelo base Apache 2.0, se puede reentrenar o aplicar LoRA para clasificación, extracción de entidades o generación de informes en un dominio concreto.
- Prototipado de pipelines de NLP en portátiles y estaciones de trabajo: el tamaño reducido permite iterar rápidamente con llama.cpp sin depender de servicios en la nube.
- Evaluación de cuantizaciones: la tabla de KL y top-1 del repositorio sirve para estudiar el impacto de Q3_K_M frente a Q8_0 en una tarea downstream antes de fijar el formato de producción.
- Generación de datos sintéticos para entrenamiento: un modelo base de 4B puede producir corpus de texto para destilación o aumento de datos en inglés y coreano.
- Despliegue en entornos con recursos limitados (edge, DGX Spark, Mac con memoria unificada): la tabla de hardware del autor cubre desde RTX 3090 hasta B300, con contexto de 32K en todos los casos.
- Investigación educativa: reproducir experimentos de continuación de texto y medir perplejidad con un modelo abierto y ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| llama.cpp Q8_0 | 4,280 GB | 0,001474 | 97,863% | 0,001120 | 97,941% |
| llama.cpp Q6_K | 3,306 GB | 0,005868 | 95,662% | 0,004784 | 96,206% |
| llama.cpp Q5_K_M | 2,890 GB | 0,011391 | 94,338% | 0,011788 | 94,451% |
| Q4_K_M | 2,497 GB | 0,040775 | 90,588% | 0,036195 | 90,882% |
| llama.cpp Q3_K_M | 2,076 GB | 0,146550 | 81,848% | 0,144953 | 82,245% |

La degradación es notable al bajar de Q4_K_M a Q3_K_M (top-1 cae más de 8 puntos), mientras que Q5_K_M y Q6_K mantienen una fidelidad alta con incrementos moderados de tamaño.

## Requisitos de hardware

- VRAM estimada: unos 2,5 GB para el fichero Q4_K_M, más overhead de contexto KV; con 32K de contexto el consumo adicional depende de la configuración de llama.cpp.
- GPU recomendadas según el autor: RTX 4090 y RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256 y 512 GB unificadas), B300 (288 GB).
- Cabe holgadamente en GPUs de consumo; con 2,5 GB de pesos, incluso tarjetas de 8-12 GB pueden ejecutarlo con contexto amplio.
- Opciones de despliegue: llama.cpp (build indicada o posterior), y por compatibilidad de formato, herramientas que consuman GGUF como Ollama o llama-cpp-python.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-GGUF | 4,02B | 32K | Apache 2.0 | GGUF (Q4_K_M) | Modelo base, cuantización con métricas KL publicadas |
| Qwen/Qwen3-4B-Base (original) | 4,02B | 32K | Apache 2.0 | safetensors (BF16) | Pesos de referencia, requiere más VRAM |
| Qwen3-4B (instruct) | 4,02B | 32K | Apache 2.0 | safetensors / GGUF | Variante alineada para diálogo y tool calling |
| Otras cuantizaciones GGUF de Qwen3-4B-Base | 4,02B | 32K | Apache 2.0 | GGUF | Publicadas por otros autores (p. ej. mradermacher, según el propio repositorio) |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene formato conversacional de forma fiable sin ajuste previo.
- Riesgo de alucinación y de continuaciones incoherentes en prompts ambiguos, inherente a los modelos base.
- Idiomas declarados limitados a inglés y coreano; el rendimiento en castellano no está garantizado.
- La cuantización Q4_K_M introduce una pérdida medible (top-1 ~90,6% frente a ~97,9% de Q8_0); para tareas sensibles a la precisión conviene usar Q6_K o Q8_0.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo original y citar el informe técnico de Qwen3 en publicaciones derivadas.
- El repositorio depende de una build concreta de llama.cpp; versiones antiguas pueden no cargar el fichero correctamente.
- No hay garantías de soporte ni mantenimiento por parte de Xylolabs más allá de las actualizaciones registradas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B-Base
- Informe técnico Qwen3: https://arxiv.org/abs/2505.09388
- Build de llama.cpp recomendada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Licencia en el repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-Base-GGUF/blob/main/LICENSE
