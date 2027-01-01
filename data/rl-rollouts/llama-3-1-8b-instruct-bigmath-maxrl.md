# rl-rollouts/Llama-3.1-8B-Instruct-BigMath-MaxRL

## Resumen

Llama-3.1-8B-Instruct-BigMath-MaxRL es el checkpoint final (paso 2000) de un ajuste por refuerzo online con el algoritmo MaxRL sobre el modelo base meta-llama/Llama-3.1-8B-Instruct, entrenado en el conjunto de datos Big-Math. Lo publica la organizacion rl-rollouts como material reproducible del articulo *Reinforcement Learning Can Be Recovered From Its Own Rollouts* (2027, arXiv pendiente de asignacion).

El modelo resolve el problema de mejorar el razonamiento matematico de un instructivo de 8.030 millones de parametros mediante RL sin necesidad de datos externos de preferencias, empleando los propios rollouts del entrenamiento. Es relevante ahora porque acompana el checkpoint con el dataset completo de rollouts generados durante el run, lo que permite analizar el proceso de aprendizaje y reproducir el experimento.

Se exporto desde el checkpoint de entrenamiento de verl (ruta `global_step_2000/actor/huggingface`) en formato safetensors, con un tamano de repositorio de 16,1 GB. La arquitectura subyacente es la de Llama 3.1: transformer decoder-only denso de 8B parametros con contexto de 128 000 tokens (heredado del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1), con GQA y RoPE |
| Parametros totales | 8.030.261.248 (8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, apto para cuantizacion a 4/8 bits con herramientas estandar) |
| Idiomas soportados | No disponible (el modelo base Llama 3.1 soporta 8 idiomas oficiales; la model card no lo detalla) |
| Licencia | Llama 3.1 Community License (codigo `llama3.1`) |
| Formato de pesos | safetensors (exportacion Hugging Face de verl) |
| Pipeline | reinforcement-learning |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Paso de RL | 2000 (ultimo paso reportado en el articulo) |
| Algoritmo de RL | MaxRL (online) |
| Tamano del repositorio | 16,1 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con 32 capas, atencion por grupos de consultas (GQA), embeddings rotatorios (RoPE) y una ventana de contexto de 128 000 tokens. No se ha modificado la arquitectura; el proceso de RL solo ajusta los pesos.

El entrenamiento consistio en un run de RL online con el algoritmo MaxRL sobre el conjunto Big-Math, partiendo de `meta-llama/Llama-3.1-8B-Instruct`. El checkpoint publicado corresponde al paso 2000, exportado desde el trainer `verl` (subruta `global_step_2000/actor/huggingface`). La innovacion metodologica del articulo es que el RL se recupera a partir de sus propios rollouts, y la publicacion del dataset de rollouts (`rl-rollouts/Llama-3.1-8B-Instruct-BigMath-MaxRL-rollouts`) permite auditar el entrenamiento. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset Big-Math ni el uso de RLHF o DPO adicionales; tampoco se detallan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural, orientado a problemas matematicos por el ajuste con Big-Math.
- Razonamiento matematico de varios pasos (el especializacion principal del checkpoint).
- Generacion de codigo y soporte de function calling / tool calling heredados del modelo base Llama 3.1 Instruct.
- Capacidad multilingue heredada del modelo base (la model card no detalla idiomas).
- Modo instructivo con formato de chat de Llama 3.1 (etiquetas `start_header_id`, `end_header_id`, `eot_id`).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.

## Casos de uso

- **Resolucion de problemas matematicos en produccion educativa**: integracion en tutores automaticos de matemáticas que resuelven ejercicios de algebra, calculo y probabilidad paso a paso, aprovechando el ajuste especifico con Big-Math.
- **Generacion de datos sinteticos para entrenamiento**: el checkpoint puede generar soluciones matematicas etiquetadas para aumentar datasets de destilacion, dado que su especializacion reduce la tasa de errores aritmeticos frente al modelo base.
- **Investigacion sobre RL y rollouts**: analisis de la relacion entre el politique final y los rollouts publicados, replicando el experimento del articulo *Reinforcement Learning Can Be Recovered From Its Own Rollouts*.
- **Asistentes de codigo con razonamiento numerico**: escenarios donde el modelo debe calcular complejidades, formulas o transformadas antes de emitir codigo, apoyandose en tool calling heredado de Llama 3.1.
- **Atencion al cliente tecnica con ventana larga**: aprovechamiento de los 128 000 tokens de contexto del modelo base para conversaciones multi-turno extensas con documentacion adjunta.
- **Benchmarking de algoritmos de RL**: el checkpoint sirve como referencia fija (paso 2000) para comparar MaxRL con otros algoritmos de RL en el mismo modelo base y dataset.
- **Evaluacion de alineacion y robustez**: analisis de sesgos y alucinaciones tras RL frente al instructivo original de Llama 3.1, útil en estudios de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, GSM8K, HumanEval ni comparaciones numericas con otros modelos; solo referencia el articulo y el paso de entrenamiento. No se presentan cifras para no inventar datos.

## Requisitos de hardware

- **VRAM en BF16/FP16**: aproximadamente 16 GB solo para pesos; con overhead de inferencia (KV cache y activaciones) entre 18 y 24 GB.
- **VRAM con cuantizacion 8 bits**: aproximadamente 8-9 GB.
- **VRAM con cuantizacion 4 bits (GPTQ/AWQ/GGUF Q4)**: aproximadamente 5-6 GB.
- **GPU recomendadas**: A100 40/80 GB o H100 para throughput alto; RTX 4090 (24 GB) y L40S (48 GB) para inferencia BF16 sin problemas.
- **Cabe en consumer GPU**: si, en RTX 3090, RTX 4090, RTX 4080 y similares con 16 GB o mas en cuantizacion 4/8 bits; en 12 GB con GPTQ/AWQ 4 bits.
- **Opciones de despliegue**: vLLM, TGI, llama.cpp, Ollama, Transformers con `AutoModelForCausalLM`.
- **Latencia y throughput**: no disponible; no hay datos medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-BigMath-MaxRL | 8B | 128 000 | RL MaxRL sobre Big-Math (paso 2000) | Llama 3.1 Community License | Hugging Face, safetensors |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128 000 | Instruct + RLHF de Meta | Llama 3.1 Community License | Hugging Face, safetensors |
| Qwen2.5-7B-Instruct | ~7,6B | 128 000 | SFT + RL | Apache 2.0 | Hugging Face, safetensors |

La comparativa de rendimiento numerico no esta disponible: la model card no publica benchmarks frente a ninguno de estos modelos. La diferenciacion principal del checkpoint es el ajuste especifico con MaxRL/Big-Math y la publicacion de los rollouts asociados.

## Limitaciones y advertencias

- **Sesgos**: hereda los sesgos del modelo base Llama 3.1; el ajuste con Big-Math puede intensificar sesgos en respuestas matematicas y en formatos de solucion poco representados en el conjunto.
- **Alucinacion**: el ajuste con RL no elimina el riesgo de alucinacion en problemas fuera del dominio matematico o de longitudes atipicas; conviene validar respuestas numericas.
- **Sobreespecializacion**: el checkpoint puede degradar ligeramente capacidades generales fuera de matemáticas respecto al Llama-3.1-8B-Instruct original; no hay evaluaciones publicadas que lo confirmen.
- **Idiomas**: no se documentan los idiomas soportados; el modelo base declara 8 idiomas oficiales, pero el idioma del corpus Big-Math no se detalla.
- **Contexto**: aunque el modelo base admite 128 000 tokens, el RL se realizo sobre problemas de Big-Math con contextos cortos; el rendimiento en secuencias largas no esta validado tras el ajuste.
- **Licencia**: es la Llama 3.1 Community License, con restricciones para empresas con mas de 700 millones de usuarios mensuales; debe cumplirse la politica de uso aceptable de Llama (`llama.meta.com/llama3_1/use-policy`).
- **Caveat de produccion**: los metadatos del Hub muestran 0 descargas y 0 likes a fecha de creacion; se trata de un checkpoint de investigacion (paso 2000 de un run), no de un modelo optimizado para produccion. No hay garantia de estabilidad en tareas fuera del dominio.
- **Dependencia de `verl`**: los pesos provienen de una exportacion de trainer de RL; conviene verificar compatibilidad de la tokenizacion y plantilla de chat de Llama 3.1.

## Enlaces

- Hugging Face: https://huggingface.co/rl-rollouts/Llama-3.1-8B-Instruct-BigMath-MaxRL
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de rollouts del run: https://huggingface.co/datasets/rl-rollouts/Llama-3.1-8B-Instruct-BigMath-MaxRL-rollouts
- Licencia de Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
- Politica de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
- Articulo asociado (cita): *Reinforcement Learning Can Be Recovered From Its Own Rollouts*, 2027; arXiv ID pendiente de asignacion en la informacion proporcionada.
