# staccs/Qwen2.5-72B-Instruct-lecore-GGUF

## Resumen

Qwen2.5-72B-Instruct-lecore-GGUF es una distribución cuantizada en formato GGUF del modelo Qwen2.5-72B-Instruct, publicado por el usuario staccs. El modelo base lo desarrolla el equipo Qwen de Alibaba y es un transformer denso de 72.706 millones de parámetros orientado a generación de texto conversacional. Esta ficha describe la variante GGUF, pensada para su ejecución en llama.cpp, Ollama y LM Studio.

La aportación específica de esta derivada no es un reentrenamiento, sino una asignación de cuantización por tensor denominada leCore: cada capa lineal recibe el tipo K-quant de GGUF que corresponde a la anchura de bits medida para ella (2 a Q2_K, 3 a Q3_K, 4 a Q4_K, 8 a Q8_0), en lugar de aplicar un único esquema uniforme. El resultado es un fichero `lecore-mix` de 31,00 GB que, según el autor, está pensado para encajar en equipos con 36 GB de memoria unificada.

Es relevante ahora porque permite ejecutar localmente un modelo de 72B en hardware de consumo alto o en estaciones de trabajo modestas, a costa de una pérdida de precisión que el autor documenta con mediciones parciales. El repositorio incluye además elementos promocionales ajenos al modelo (Qwencoin, Leanify/1, proxies y servicios alojados) que conviene tratar con cautela y que no forman parte del modelo en sí.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-72B-Instruct) |
| Parámetros totales | 72.706.203.648 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens en el ejemplo de `llama-server` de la model card; el contexto nativo del modelo base no se detalla en la información disponible |
| Tipos de cuantización | Q4_K_M (estándar) y `lecore-mix` (mezcla por tensor con Q2_K, Q3_K, Q4_K y Q8_0) |
| Idiomas soportados | en (según los metadatos del repositorio) |
| Licencia | other (Qwen License Agreement del modelo base, con sus términos de uso comercial) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 72.706 millones de parámetros. Esta distribución no modifica los pesos en términos de entrenamiento: el autor indica explícitamente "solo se hizo cuantización, sin reentrenamiento" y "0 bits base modificados". Por tanto, no hay información sobre composición del dataset, número de tokens de entrenamiento, RLHF o DPO en la información proporcionada; esos detalles corresponden a la model card original de Qwen2.5-72B-Instruct, que no se incluye aquí.

La innovación técnica de esta derivada es la asignación leCore de anchuras de bits por tensor, basada en una medición de daño por divergencia KL. El fichero `lecore-mix` se cuantiza desde los pesos bf16 originales con K-quants de llama.cpp, y la anchura de cada tensor sigue esa asignación medida. El autor advierte de que algunas anchuras no son múltiplos de 256, por lo que llama.cpp puede recurrir a un tipo compatible para esos tensores, y de que los números del GGUF son cercanos pero no idénticos a los del export MLX. El repositorio incluye además referencias a circuitos denominados Leanify/1 y Qwencoin incrustados en los pesos, sin que se documente su efecto sobre la inferencia.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Instruct.
- Razonamiento y matemáticas: el autor reporta GSM8K sobre subconjunto (ver sección de benchmarks).
- Generación de código: capacidad esperable del modelo base Qwen2.5-72B-Instruct, aunque no se documenta benchmark de código en esta ficha.
- Soporte de plantilla de chat Jinja (`--jinja` en el ejemplo de llama-server), necesaria para el formato conversacional.
- Ejecución local en llama.cpp, Ollama y LM Studio.
- Capacidades multilingües: los metadatos solo declaran inglés; no se confirma soporte de otros idiomas en esta distribución.
- Tool calling, function calling, modo thinking, visión o audio: no disponible en la información proporcionada para esta derivada.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con el fichero `lecore-mix` (31,00 GB) y 39 GiB o más de RAM/VRAM, se puede servir un modelo de 72B en local mediante llama-server con plantilla Jinja para conversaciones multi-turno.
- Despliegue en Mac de 36 GB: el autor indica que en un Mac de 36 GB el fichero que encaja es `lecore-mix`, lo que permite usar un 72B en hardware Apple Silicon de gama alta.
- Prototipado con Ollama: el comando `ollama run hf.co/staccs/Qwen2.5-72B-Instruct-lecore-GGUF:Q4_K_M` permite levantar el modelo sin gestionar ficheros manualmente, útil para pruebas de prompts y evaluación rápida.
- Integración en LM Studio: el buscador de modelos de LM Studio permite seleccionar el fichero adecuado al hardware, lo que facilita entornos de escritorio para investigación sin infraestructura de servidor.
- Evaluación de cuantización: el par de ficheros (Q4_K_M estándar de 47,42 GB frente a `lecore-mix` de 31,00 GB) permite comparar en el mismo hardware el efecto de una asignación por tensor frente a una cuantización uniforme.
- Generación de texto por lotes en pipelines de CI o scripts: `llama-cli -hf ... -p "..." -n 256` sirve para tareas de generación acotada sin levantar un servidor.
- Servicio local con API compatible: el ejemplo `llama-server` expone un endpoint local que se puede consumir desde aplicaciones propias, siempre que el hardware cumpla los requisitos de memoria.

## Benchmarks y rendimiento

El autor reporta mediciones con lm-eval-harness 0.4.9 sobre los pesos enviados, de-cuantizados a bf16 en GPU. MMLU se evalúa en 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K en 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo esperado de ±2 a 4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (pesos MLX; el GGUF lecore-mix usa los mismos bits por tensor) | 82,1 % | 83,0 % | 75,0 % |
| 3-bit affine estándar, grupo 64 (simulado) | 84,0 % | 92,0 % | 76,0 % |

El autor indica que solo reporta números medidos y que no ejecutó benchmarks de tareas downstream. No hay comparación con el modelo base en bf16 ni con otras cuantizaciones en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima según el autor: 55 GiB o más para Q4_K_M (44,16 GiB de fichero) y 39 GiB o más para `lecore-mix` (28,87 GiB según la tabla de la model card; el listado de ficheros indica 31,00 GB, discrepancia no aclarada).
- GPU recomendadas: no disponible de forma explícita; por tamaño, Q4_K_M requiere GPUs de 80 GB (A100, H100) o configuraciones multi-GPU, mientras que `lecore-mix` puede caber en GPUs de 48 GB con margen limitado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en ninguna de las dos variantes; el autor apunta a Mac de 36 GB para `lecore-mix`.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama y LM Studio.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-72B-Instruct-lecore-GGUF (esta ficha) | 72,7B | 65.536 en el ejemplo de llama-server | GGUF (Q4_K_M, lecore-mix) | Qwen License Agreement | Hugging Face, 2.218 descargas |
| Qwen/Qwen2.5-72B-Instruct (base) | 72,7B | no disponible en esta información | safetensors | Qwen License Agreement | Hugging Face (modelo oficial) |
| Qwen2.5-72B-Instruct-lecore-mlx (misma serie) | 72,7B | no disponible | MLX | Qwen License Agreement | Hugging Face, 26,81 GB |

No se dispone de datos de benchmarks del modelo base en bf16 dentro de la información proporcionada, por lo que no es posible cuantificar la pérdida frente al original.

## Limitaciones y advertencias

- La licencia es "other": se hereda el Qwen License Agreement del modelo base, con sus términos de uso comercial; conviene revisarlos antes de un despliegue en producción.
- El autor solo declara inglés en los metadatos; el soporte multilingüe del modelo base no está confirmado en esta distribución.
- Los benchmarks son sobre subconjuntos (10 preguntas por materia en MMLU, 100 problemas en GSM8K) y el propio autor advierte de ±2 a 4 puntos de ruido; no hay benchmarks downstream.
- La cuantización introduce pérdida de precisión: en los datos del autor, `lecore-mix` obtiene 82,1 % en MMLU frente al 84,0 % de un 3-bit affine simulado, y 83,0 % frente a 92,0 % en GSM8K strict, aunque la comparación es entre esquemas distintos y no con el modelo original.
- Algunas anchuras de tensor no son múltiplos de 256 y llama.cpp puede sustituir el tipo por uno compatible, lo que puede alterar el comportamiento previsto de la asignación por tensor.
- El repositorio incluye componentes promocionales y de infraestructura (Qwencoin, Leanify/1, proxies, servicios alojados en aichat.fyi, scripts de instalación remotos) que no forman parte del modelo; no se debe ejecutar `curl | sh` ni proxies de terceros sin revisar el código.
- Riesgo de alucinación y sesgos: no documentados en esta información; son los inherentes al modelo base Qwen2.5-72B-Instruct.
- El repositorio tiene 0 likes y 2.218 descargas; es una derivada de terceros, no una publicación oficial de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen2.5-72B-Instruct-lecore-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct/blob/main/LICENSE
- Export MLX de la misma serie: https://huggingface.co/staccs/Qwen2.5-72B-Instruct-lecore-mlx
- Variante HRR: https://huggingface.co/staccs/Qwen2.5-72B-Instruct-lecore-hrr
- Colección Qwencoin Universal Models: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Leanify: https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04
- Leanify-1-Kernel: https://huggingface.co/staccs/Leanify-1-Kernel
- Repositorio Qwencoin (GitHub): https://github.com/staccDOTsol/qwencoin
- Chat alojado (servicio de terceros): https://aichat.fyi/?model=staccs/Qwen2.5-72B-Instruct-lecore-GGUF
