# rasyosef/Llama-3.2-1B-Instruct-DSpark

## Resumen

Llama-3.2-1B-Instruct-DSpark es un modelo borrador (draft model) para decodificación especulativa, desarrollado por el usuario rasyosef y publicado en Hugging Face. No es un modelo de lenguaje autónomo: su función es proponer tokens que un verificador, en este caso unsloth/Llama-3.2-1B-Instruct, valida en una sola pasada forward. El resultado es una aceleración sin pérdida de calidad, ya que la salida greedy es idéntica a la del verificador ejecutado en solitario.

El modelo se entrena con la librería speculators, del proyecto vLLM, y emplea una arquitectura de 3 capas tipo Qwen3 con atención de ventana deslizante de 2048 tokens, tamaño oculto 2048, 32 cabezas de atención sobre 8 cabezas KV y unos 0,3 mil millones de parámetros en bfloat16. Propone bloques de 8 tokens por paso de verificación, con una longitud media de aceptación de 3,15 tokens y hasta 4,57 en HumanEval.

Su relevancia es práctica: permite reducir la latencia de inferencia de Llama-3.2-1B-Instruct en despliegues vLLM y llama.cpp sin alterar las respuestas, con ganancias concentradas en cargas de código, matemáticas y tool calling. Está pensado para equipos que ya sirven el verificador y quieren mejorar el throughput sin reentrenar el modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (3 capas), draft model para decodificacion especulativa |
| Parametros totales | 301.776.001 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de atencion deslizante de 2048 tokens; entrenamiento con secuencias de 8192 tokens |
| Tipos de cuantizacion | bfloat16 en pesos originales; existe variante GGUF Q8_0 (rasyosef/Llama-3.2-1B-Instruct-DSpark-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (transformers); GGUF para llama.cpp |

## Arquitectura y entrenamiento

El borrador consta de 3 capas con hidden size 2048, intermediate size 8192, 32 cabezas de atencion sobre 8 cabezas KV y atencion de ventana deslizante de 2048 tokens. Usa un vocabulario de borrador reducido a 32.000 tokens, capas auxiliares de hidden states en las posiciones 2, 8 y 14, y una cabeza de confianza con Markov de rango 256. El tamaño de bloque es 8 y los pesos se publican en bfloat16.

El entrenamiento se realizó durante 3 épocas con learning rate 3e-4 (AdamW, scheduler coseno con 4% de warmup) sobre 100.000 prompts de Open PerfectBlend regenerados por el propio verificador, divididos 96/4 en train y validación, con una pérdida compuesta de pesos {"ce": 0.1, "tv": 0.9}. Los prompts se prepararon a 1024 tokens, la longitud de secuencia de entrenamiento fue 8192 y se admitieron hasta 1024 anclas por muestra. Los hidden states del verificador se extraían bajo demanda desde un servidor vLLM en ejecución y se eliminaban tras su uso. El stack empleado fue speculators 0.8.0.dev207, vLLM 0.28.0, transformers 5.15.1 y torch 2.13.0.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa con verificación sin pérdida.
- Propuesta de bloques de hasta 8 tokens por paso de verificación.
- Mayor aceptación en código (HumanEval), razonamiento matemático y tool calling.
- Integración con vLLM mediante servicio compatible con la API de OpenAI.
- Integración con llama.cpp mediante llama-server y el tipo de especulación draft-dspark.
- Metadatos sidecar con el tamaño de bloque, que limita el valor de n-max.
- Informe de métricas por respuesta (draft_n y draft_n_accepted) en llama.cpp.
- No es un modelo autónomo: no genera respuestas por sí mismo ni soporta tool calling de forma directa.

## Casos de uso

- Aceleración de atención al cliente: desplegar el verificador Llama-3.2-1B-Instruct con este borrador en vLLM reduce la latencia por token en conversaciones multi-turno, aunque la ganancia será moderada porque el tráfico conversacional se parece a los subsets de prosa con aceptación baja (2,0-2,6).
- Generación de código en producción: con una aceptación media de 4,57 en HumanEval, es el escenario donde más se aprovecha el bloque de 8 tokens; encaja en asistentes de autocompletado y revisión de código servidos con vLLM.
- Razonamiento matemático en pipelines educativos: el subset math_reasoning alcanza 4,436 de aceptación, por lo que la decodificación especulativa acelera la generación de soluciones paso a paso sin alterar el resultado.
- Agentes con tool calling: el subset tool_call rinde 3,462, lo que permite acelerar la emisión de llamadas estructuradas en flujos de agentes que ya usan el verificador.
- Despliegue en hardware de consumo con llama.cpp: la variante GGUF Q8_0 del borrador, junto al verificador Q8_0, permite activar decodificación especulativa en equipos con GPU consumer usando llama-server.
- Serving de bajo coste en vLLM: al cargar el verificador automáticamente desde la config, se puede levantar un endpoint compatible con OpenAI en un solo comando y ajustar gpu-memory-utilization para convivir con otras cargas.
- Evaluación comparativa de técnicas de decodificación: sirve como referencia para medir la aceptación por subset con evaluate.py throughput sobre speculator_benchmarks antes de adoptar la técnica en producción.

## Benchmarks y rendimiento

Resultados de evaluate.py throughput sobre los nueve subsets de RedHatAI/speculator_benchmarks. acceptance_length es la media de tokens confirmados por paso de verificación, incluido el token bonus; el suelo es 1,0 y el techo 9,0 con bloque de 8.

| Subset | acceptance_length | pos_0 | pos_1 | pos_2 | pos_3 | pos_4 | pos_5 | pos_6 | pos_7 |
|---|---|---|---|---|---|---|---|---|---|
| HumanEval | 4.573 | 83.7% | 68.5% | 56.2% | 46.0% | 36.8% | 28.3% | 21.7% | 16.1% |
| math_reasoning | 4.436 | 83.6% | 68.2% | 55.0% | 43.8% | 34.5% | 25.8% | 19.2% | 13.4% |
| tool_call | 3.462 | 73.3% | 55.5% | 41.3% | 30.1% | 20.2% | 13.3% | 8.1% | 4.3% |
| question | 2.646 | 63.0% | 38.9% | 24.3% | 15.8% | 9.7% | 6.4% | 4.0% | 2.5% |
| writing | 2.636 | 61.7% | 38.8% | 24.4% | 15.8% | 9.9% | 6.2% | 4.1% | 2.6% |
| rag | 2.523 | 64.9% | 39.4% | 23.9% | 13.3% | 6.4% | 2.8% | 1.1% | 0.5% |
| qa | 2.258 | 55.4% | 32.1% | 18.2% | 9.6% | 5.2% | 2.8% | 1.6% | 0.9% |
| summarization | 2.182 | 58.5% | 31.0% | 16.3% | 7.6% | 3.2% | 1.1% | 0.4% | 0.1% |
| translation | 2.021 | 54.6% | 28.6% | 12.6% | 4.3% | 1.3% | 0.5% | 0.2% | 0.0% |

Media ponderada en todos los subsets: 3,148 sobre 89.102 pasos de verificación.

## Requisitos de hardware

- VRAM del borrador: unos 0,6 GB en bfloat16 (301,8 M de parámetros); alrededor de 0,3 GB en GGUF Q8_0.
- VRAM del verificador: Llama-3.2-1B-Instruct en bfloat16 ocupa aproximadamente 2,5 GB de pesos; en Q8_0, cerca de 1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede alojar el par verificador más borrador en precisión reducida; para bfloat16 se recomienda partir de 16 GB.
- GPU consumer: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; también en GPUs de 8 GB con cuantización Q8_0.
- Despliegue en vLLM: vllm serve rasyosef/Llama-3.2-1B-Instruct-DSpark --port 8000 --gpu-memory-utilization 0.8; el verificador se carga desde la config y no debe pasarse por separado.
- Despliegue en llama.cpp: llama-server con el verificador GGUF Q8_0 y el borrador GGUF Q8_0, flags --spec-type draft-dspark, --spec-draft-n-max 8, --spec-draft-n-min 0, -fa on y -ngl 99.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; la ganancia depende de la mezcla de tráfico y de la aceptación media (3,148 global, 4,573 en HumanEval, 2,021 en traducción).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rasyosef/Llama-3.2-1B-Instruct-DSpark | 301,8 M | ventana 2048; entrenamiento 8192 | Borrador para Llama-3.2-1B-Instruct | Llama 3.2 Community | Hugging Face, safetensors y GGUF |
| unsloth/Llama-3.2-1B-Instruct | 1,24 mil M (aproximado, no confirmado en la informacion) | no disponible | Verificador y modelo autonomo | Llama 3.2 Community | Hugging Face, safetensors y GGUF |
| Otros borradores de speculators para Llama-3.2-1B | no disponible | no disponible | Borrador para decodificacion especulativa | no disponible | no disponible |

## Limitaciones y advertencias

- Solo funciona con Llama-3.2-1B-Instruct como verificador; no es utilizable como modelo independiente.
- La aceptación cae con fuerza a partir de las primeras posiciones en tráfico de prosa (summarization, qa, translation), por lo que un bloque de 8 tokens se desaprovecha en esos casos.
- Las ganancias se concentran en código, matemáticas y tool calls; la velocidad real depende de la mezcla de tráfico de cada despliegue.
- La verificación es sin pérdida, de modo que los sesgos y errores del verificador se transmiten sin cambios a la salida.
- No se dispone de información sobre sesgos propios del borrador ni sobre idiomas soportados más allá de los del verificador.
- Licencia Llama 3.2 Community: el uso comercial está sujeto a los términos de dicha licencia, heredados del verificador; el código de entrenamiento de speculators es Apache-2.0.
- El tamaño de bloque se lee de los metadatos sidecar y n-max se recorta a ese valor; configurar un bloque mayor no aporta mejoras.
- No se han publicado cifras absolutas de latencia o throughput en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasyosef/Llama-3.2-1B-Instruct-DSpark
- Variante GGUF: https://huggingface.co/rasyosef/Llama-3.2-1B-Instruct-DSpark-GGUF
- Verificador: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Verificador GGUF: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct-GGUF
- Código de entrenamiento: https://github.com/rasyosef/train-dspark-draft-models
- Librería speculators: https://github.com/vllm-project/speculators
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Benchmarks: https://huggingface.co/datasets/RedHatAI/speculator_benchmarks
