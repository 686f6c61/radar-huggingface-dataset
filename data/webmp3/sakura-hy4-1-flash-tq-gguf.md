# webmp3/Sakura-Hy4.1-flash-TQ-GGUF

## Resumen

Sakura Hy4.1-flash TQK7 es una cuantización experimental en formato GGUF del modelo Tencent Hy4.1-flash, una arquitectura Mixture-of-Experts (MoE) de 155.577.737.805 parámetros en el backbone con unos 11,3B de parámetros activos por token en tarea de texto. La publicación corre a cargo del usuario comunitario webmp3 y no es un lanzamiento oficial de Tencent. Su propósito es comprimir el modelo base en un único fichero de 39,9 GB (37,2 GiB) para poder ejecutarlo en máquinas con aproximadamente 40 GiB de memoria de GPU, como un AMD Strix Halo de 64 GB con 40 GiB asignados a la GPU.

La cuantización se aplica solo a los expertos: estos se almacenan en códigos trellis a 1,875 bits por peso (formato TQK7), mientras que el resto de tensores se mantiene en precisión Q5_K/Q6_K equivalente a los ficheros Q5_K_M del autor. El resultado es un modelo solo de texto, orientado a inferencia conversacional en memoria ajustada, con soporte de etiquetas think y esfuerzo de razonamiento configurable entre `high` y `no_think`.

Es relevante porque demuestra una vía de compresión agresiva (rotación Hadamard normalizada en bloques de 128 más codificación trellis) para modelos MoE de gran tamaño, aunque con limitaciones importantes: requiere un parche específico de llama.cpp que añade el tipo TQK7, un fichero externo de tabla n-gram compartida de 35,6 GB que permanece en SSD, y la calidad del codificador propio no está medida más allá de cuatro prompts cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (42 capas: 1 densa y 41 MoE); atención sparse y sliding-window con proporción 1:3 |
| Parametros totales | 155.577.737.805 en el backbone (más 63,5B en la tabla n-gram del modelo original) |
| Parametros activos | 11,3B por token (texto) |
| Longitud de contexto | Hasta 1M tokens en el modelo original; los ficheros cuantizados se documentan para 32k y 64k de contexto |
| Tipos de cuantizacion | TQK7 (códigos trellis, 1,875 bits por peso) en los expertos (gate, up, down); Q5_K y Q6_K en el resto de tensores |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Tencent Hy License (other); pesos modificados respecto al original |
| Formato de pesos | GGUF (un único fichero de 39,9 GB / 37,2 GiB); tabla n-gram separada NGRAM-IQ4_NL de 35,6 GB |
| Expertos | 512 por capa, 16 activos, más 1 compartido |
| Tamaño del repositorio | 39,9 GB |

## Arquitectura y entrenamiento

El modelo base Tencent Hy4.1-flash emplea una arquitectura MoE con 42 capas, de las cuales 41 son de tipo mixture of experts y una es densa. Cada capa MoE consta de 512 expertos, de los que 16 permanecen activos más uno compartido, lo que da los 11,3B parámetros activos por token frente a los 155,5B del backbone completo. La atención combina capas sparse y de ventana deslizante en proporción 1:3. El modelo original soporta contextos de hasta 1M tokens y acepta imágenes, si bien esta cuantización elimina esa capacidad al no incluir proyector visual.

La metodología de cuantización es el elemento diferenciador de este fichero. Los expertos (gate, up y down) se rotan con una transformada de Hadamard normalizada en bloques de 128 y se codifican después con códigos trellis a 1,875 bits por peso, con un error relativo cuadrático documentado de 0,107 en cada uno de los tres conjuntos. El formato, el codebook y los kernels proceden del proyecto de AgentionAI (licencia MIT), pero el codificador es propio del autor, por lo que la calidad puede diferir de los ficheros Gyro de AgentionAI. El resto de tensores usa la matriz de importancia de Xylolabs del modelo predecesor Hy4-flash, manteniéndose en Q5_K y Q6_K. No consta información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo RLHF o DPO).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con esfuerzo configurable mediante la clave `reasoning_effort` del template de chat: `high` (por defecto) o `no_think`; el modelo usa etiquetas think internamente.
- Conocimiento general y razonamiento de nivel alto en el modelo base (los benchmarks documentados corresponden al modelo sin cuantizar).
- Matemáticas y comprensión lectora en cinco idiomas en el modelo base (Belebele, INCLUDE).
- Uso de ordenador (computer use) en el modelo instruct original: 74,9 % de éxito de tarea en OSWorld 2.1.
- Generación de código en el modelo base (MBPP-plus: 73,7).
- Servidor compatible con la API de OpenAI a través de llama-server en `http://127.0.0.1:8080/v1`.
- Capacidad de visión: no disponible en esta cuantización (solo texto, sin proyector visual).
- Soporte de tool calling: no verificado; el autor indica que no se ha medido.
- Contexto largo: el modelo base llega a 1M tokens, pero esta cuantización solo se documenta y dimensiona para 32k y 64k.

## Casos de uso

- Asistente conversacional local en estación de trabajo con 40-48 GB de memoria de GPU: el modelo cabe en 37,2 GiB de pesos más 0,6 GiB de caché de contexto a 32k, lo que permite atender conversaciones multi-turno en inglés y chino sin salida a servicios en la nube.
- Despliegue en AMD Strix Halo de 64 GB: es el hardware para el que se construyó el fichero, asignando 40 GiB a la GPU; adecuado para entornos de desarrollo donde se prioriza memoria sobre rendimiento máximo.
- Nodos con 2× GPU de 24 GB: la documentación indica que con 48 GB totales funciona con margen para más contexto, por lo que sirve para replicar el MoE en clústeres modestos.
- Inferencia con API OpenAI-compatible: mediante llama-server se expone `/v1`, lo que permite sustituir un endpoint de un proveedor por un servidor local en aplicaciones existentes que consuman chat completions.
- Modo de razonamiento controlado: con `reasoning_effort: no_think` se reduce el coste de tokens en tareas simples (extracción, clasificación, reformulación) y con `high` se emplea en tareas que requieren pasos intermedios.
- Experimentación con cuantizaciones trellis: útil para investigadores que quieran evaluar la pérdida de calidad de TQK7 frente a Q5_K_M o Q4, siempre que dispongan del parche de llama.cpp b13683.
- Ajuste de contexto según memoria: 32k con 37,8 GiB o 64k con 38,4 GiB (sin búferes de cómputo), lo que permite elegir el tamaño de ventana en función de la RAM disponible.

## Benchmarks y rendimiento

Los datos publicados por Tencent describen el modelo original sin cuantizar, no estos ficheros. El autor no ha medido la degradación introducida por la cuantización.

Uso de ordenador (modelo instruct, mayor es mejor):

| Benchmark | Hy4.1 flash | Hy4 flash |
|---|---:|---:|
| OSWorld 2.1, éxito de tarea | 74,9 % | 68,1 % |

Modelo base preentrenado, few-shot (mayor es mejor):

| Área | Benchmark | Hy4.1 flash Base | Hy4 Base | Hy3 preview Base | DeepSeek-V4-flash-Base | DeepSeek-V4-Pro-Base |
|---|---|---:|---:|---:|---:|---:|
| Conocimiento | MMLU | 88,7 | 91,6 | 87,5 | 89,7 | 91,1 |
| Conocimiento | MMLU-Pro | 71,1 | 73,9 | 65,8 | 68,6 | 73,4 |
| Conocimiento | SuperGPQA | 57,8 | 62,7 | 52,3 | 52,5 | 54,8 |
| Conocimiento | SimpleQA | 37,5 | 57,2 | 26,4 | 31,3 | 52,1 |
| Razonamiento | HellaSwag (subconjunto) | 85,2 | 87,1 | 85,7 | 85,1 | 86,8 |
| Razonamiento | ARC-Challenge | 95,0 | 97,3 | 96,0 | 97,3 | 97,0 |
| Razonamiento | KOR-Bench | 54,7 | 57,6 | 54,6 | 53,4 | 55,4 |
| Matemáticas | U-MATH | 69,8 | 71,6 | 60,9 | 57,4 | 64,8 |
| Matemáticas | OCW Courses | 64,0 | 66,7 | 62,6 | 63,3 | 68,2 |
| Código | MBPP-plus | 73,7 | 74,0 | 77,4 | 76,8 | 79,1 |
| Idiomas | Belebele (5 idiomas, incl. alemán) | 93,8 | 95,0 | 94,2 | 94,4 | 95,2 |
| Idiomas | INCLUDE | 82,8 | 88,1 | 84,3 | 84,0 | 84,3 |

Estas filas corresponden al modelo base antes de entrenamiento por instrucciones, por lo que no reflejan el rendimiento del modelo de chat. Tencent advierte de que el modelo base a veces omite el formato de respuesta esperado, lo que puede distorsionar las puntuaciones. No hay resultados medidos de KL divergence, benchmarks, tool calling ni contexto largo para los ficheros cuantizados.

## Requisitos de hardware

- Memoria de GPU: 32 GB no es suficiente (los pesos solos ocupan 37,2 GiB); 40 GiB es ajustado; 48 GB (una tarjeta o 2× 24 GB) funciona con margen para más contexto.
- Desglose de memoria: a 32k de contexto, 37,2 GiB de pesos más 0,6 GiB de caché suman 37,8 GiB; a 64k, 38,4 GiB. A esto se añaden búferes de cómputo de unos cientos de MB hasta aproximadamente 2 GB.
- AMD Strix Halo con 64 GB: el caso para el que se diseñó el fichero, asignando unos 40 GiB a la GPU.
- GPU recomendadas: no disponible; el autor no ha probado estas máquinas ni medido velocidad.
- Fichero auxiliar: tabla n-gram compartida de 35,6 GB (NGRAM-IQ4_NL) que permanece en SSD.
- Despliegue: requiere el parche de llama.cpp b13683 que añade el tipo trellis TQK7 (repositorio sakura-cloud-builds, rama tq-runtime, con instrucciones de compilación para CPU y Vulkan). No carga en llama.cpp upstream, LM Studio ni Ollama.
- Llamada de referencia: `llama-server -m Sakura-Hy4.1-flash-TQK7-40GB.gguf --ple Sakura-Hy4.1-flash-NGRAM-IQ4_NL.gguf -ngl 999 -fa on --jinja -c 32768 -np 1 --temp 0.9 --top-p 1.0`.
- Latencia y throughput: no medidos.
- Alternativa: con más memoria, los ficheros estándar de Sakura-Hy4.1-flash-GGUF desde Q2_K (56,8 GB) son la opción recomendada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Sakura Hy4.1-flash TQK7 (este) | 155,5B backbone / 11,3B activos | 32k-64k documentado (1M en el original) | Tencent Hy License | GGUF comunitario, requiere parche de llama.cpp |
| Sakura Hy4.1-flash GGUF estándar (webmp3) | 155,5B backbone / 11,3B activos | No disponible en la información | Tencent Hy License | GGUF desde Q2_K (56,8 GB) en adelante |
| Tencent Hy4.1-flash (original) | 155,5B backbone / 11,3B activos | Hasta 1M | Tencent Hy License | Pesos oficiales de Tencent; incluye visión y capas draft DFly2.1 |
| DeepSeek-V4-flash-Base | No disponible | No disponible | No disponible | Solo datos de benchmark comparativo |
| DeepSeek-V4-Pro-Base | No disponible | No disponible | No disponible | Solo datos de benchmark comparativo |

En rendimiento, según los benchmarks del modelo base publicados por Tencent, Hy4.1-flash Base queda por detrás de Hy4 Base en casi todas las áreas salvo OCW Courses y MBPP-plus, y por detrás de DeepSeek-V4-Pro-Base en MMLU-Pro, SuperGPQA, SimpleQA, MBPP-plus, Belebele y OCW Courses; frente a DeepSeek-V4-flash-Base gana en MMLU (88,7 frente a 89,7 no; queda por debajo), SuperGPQA (57,8 frente a 52,5), SimpleQA (37,5 frente a 31,3) y U-MATH (69,8 frente a 57,4). En uso de ordenador, el instruct Hy4.1 flash anota 74,9 % en OSWorld 2.1 frente al 68,1 % de Hy4 flash.

## Limitaciones y advertencias

- La cuantización degrada la calidad: el autor advierte explícitamente de que a este tamaño se debe esperar una calidad claramente inferior a Q4 o superior; no ha medido cuánto.
- No hay mediciones de benchmarks, KL divergence, tool calling, contexto largo ni inferencia en GPU real; solo se probaron 3 de 4 prompts cortos (inglés, alemán, conteo y Python) en CPU antes de subir el fichero.
- El codificador trellis es propio y no el de producción de AgentionAI, por lo que la calidad puede diferir de los ficheros Gyro.
- Solo texto: no hay proyector visual aunque el modelo original acepta imágenes.
- No incluye las capas draft DFly2.1 del original para generación rápida.
- No es un lanzamiento oficial de Tencent; es una publicación comunitaria independiente.
- No carga en llama.cpp upstream, LM Studio ni Ollama: requiere un parche específico (b13683).
- Necesita un fichero n-gram adicional de 35,6 GB en SSD, lo que complica despliegues y empaquetados.
- Licencia Tencent Hy License: los pesos están modificados respecto al original; conviene revisar los términos para uso comercial.
- Idiomas limitados a inglés y chino; el multilingüismo del modelo base (Belebele en 5 idiomas) no está verificado en esta cuantización.
- Riesgo de alucinación no evaluado en este fichero; los benchmarks del modelo base muestran SimpleQA bajo (37,5), lo que sugiere fiabilidad limitada en conocimiento factual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/webmp3/Sakura-Hy4.1-flash-TQ-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Ficheros GGUF estándar de Sakura: https://huggingface.co/webmp3/Sakura-Hy4.1-flash-GGUF (incluye la tabla NGRAM-IQ4_NL)
- Parche y compilación de llama.cpp (rama tq-runtime): https://github.com/gtotaro86-ai/sakura-cloud-builds/tree/tq-runtime/tq-runtime
- Código de AgentionAI (formato trellis, MIT): https://github.com/agentionai/llama.cpp
- Matriz de importancia de Xylolabs: https://huggingface.co/Xylolabs/Hy4-flash-GGUF
- Licencia: LICENSE incluido en el repositorio del modelo
