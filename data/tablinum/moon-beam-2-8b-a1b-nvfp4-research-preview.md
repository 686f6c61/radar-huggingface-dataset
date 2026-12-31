# tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview

## Resumen

Moon-Beam 2 · 8B-A1B · Research NVFP4 es una publicacion experimental del autor tablinum que empaqueta en un unico archivo GGUF de 5,48 GB una cuantizacion NVFP4 (formato de 4 bits de NVIDIA) de los pesos del primer experimento de Moon-Beam 2. El modelo parte de Moon-Beam 1 y le anade un adaptador pequeno (0,29 % de sus parametros, entrenado sobre 14M de tokens) para que las capas centrales se ejecuten dos veces; esta build concreta las ejecuta una sola vez y sirve como referencia reproducible del experimento.

Arquitectonicamente es un transformer de mezcla de expertos (MoE) con 7.893.392.800 parametros totales y aproximadamente 1B activos por token (de ahi la nomenclatura 8B-A1B), con una ventana de contexto de 131.072 tokens. Su relevancia es doble: por un lado demuestra el uso practico de NVFP4 en llama.cpp para reducir un MoE de 8B a menos de 5,5 GB, y por otro documenta de forma transparente un resultado negativo (duplicar capas intermedias no mejora a Moon-Beam 1), lo que lo convierte en material util para investigacion sobre profundidad efectiva en MoE.

No es un modelo recomendado para uso diario: el propio autor remite a la build NVFP4 final, de igual tamano pero con ventana de 3,1M de tokens, y a la version GGUF completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); capas centrales con loop de dos pasadas en el experimento base |
| Parametros totales | 7.893.392.800 (8B) |
| Parametros activos | ~1B (A1B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados de capas 1-19) + Q8_0 (expertos de capas 20-23 y capas de atencion) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo unico `Moon-Beam-2-8B-A1B-RP-NVFP4.gguf`, 5,48 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 8B de parametros totales y alrededor de 1B activos. La innovacion del experimento consiste en ejecutar dos veces las capas centrales del modelo; para ello se entreno un adaptador de apenas el 0,29 % de los parametros sobre 14M de tokens, partiendo de Moon-Beam 1. Esta build Research Preview aplica esa configuracion con una sola pasada de las capas centrales.

La cuantizacion es mixta: los expertos enrutados de las capas 1 a 19 se almacenan en NVFP4 (4 bits de NVIDIA) y los expertos de las capas 20 a 23 junto con las capas de atencion se mantienen en Q8_0. El autor reporta que, frente a los pesos BF16 de investigacion, la coincidencia del siguiente token es del 97,02 % en chat, codigo y matematicas (divergencia KL de 0,0100) y del 92,85 % en WikiText (KL de 0,0249). No se detallan la composicion del dataset de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de modo de razonamiento (etiquetas think) activado por defecto.
- Razonamiento de varios pasos con presupuestos de salida largos: el autor recomienda permitir al menos 32K tokens de salida en problemas dificiles.
- Resolucion de problemas de matematicas y tareas de sentido comun (evaluado en GSM8K y ARC-Challenge).
- Capacidad de codigo implicita en la evaluacion de fidelidad de cuantizacion (chat, codigo y matematicas).
- Ventana de contexto de 131.072 tokens, adecuada para conversaciones y documentos largos.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos de investigacion: el modelo permite repetir el primer experimento de Moon-Beam 2 (loop de capas centrales) con un archivo de 5,48 GB, usando el adaptador original y el codigo de dos pasadas publicado en su pagina.
- Evaluacion de cuantizacion NVFP4 en llama.cpp: sirve para medir en la practica la degradacion de un MoE cuantizado a 4 bits frente a BF16, con metricas publicadas de coincidencia de token y divergencia KL.
- Razonamiento en GPU de gama media: con 5,48 GB de pesos y 131K de contexto, el modelo cabe en tarjetas consumer de 8-12 GB y permite ejecutar tareas de razonamiento con salidas largas de hasta 32K tokens.
- Conversaciones largas en ingles: la ventana de 131K tokens permite mantener dialogos multi-turno extensos o analizar documentos largos en un unico contexto.
- Banco de pruebas de decodificacion: el autor documenta que la decodificacion greedy o temperaturas bajas provocan bucles de repeticion en razonamiento largo, por lo que el modelo es util para calibrar parametros de muestreo (temperatura 1.0, top-p 0.95, top-k 20).
- Referencia base para comparativas de la familia Moon-Beam: permite contrastar el primer experimento frente a Checkpoint 1 y la release final (contexto de 3,1M) en tareas de chat y matematicas.

## Benchmarks y rendimiento

Los resultados publicados corresponden al adaptador de investigacion (Moon-Beam 1 con el loop de dos pasadas), no a este archivo cuantizado. El autor lo indica explicitamente.

| Tarea | Moon-Beam 1 | Research, una pasada | Research, dos pasadas |
|---|---:|---:|---:|
| ARC-Challenge | 90,7 % | 90,7 % | 91,3 % |
| MMLU | 66,6 % | 67,8 % | 66,6 % |
| GSM8K | 89,0 % | 87,0 % | 87,0 % |

Fidelidad de la cuantizacion NVFP4 frente a los pesos BF16 de investigacion:

| Texto | Mismo siguiente token | Divergencia KL |
|---|---:|---:|
| Chat, codigo y matematicas | 97,02 % | 0,0100 |
| WikiText | 92,85 % | 0,0249 |

Conclusion del autor: ejecutar las capas centrales dos veces apenas cambia los resultados y no supera a Moon-Beam 1, motivo por el que las etapas siguientes reentrenaron todos los pesos con el loop activo.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,48 GB solo de pesos; con contexto de 131K tokens la cache KV anade varios GB adicionales segun la configuracion, por lo que en la practica se recomienda al menos 8-12 GB para contextos largos.
- GPU recomendadas: el autor menciona GPUs NVIDIA (el formato NVFP4 es de NVIDIA); no se especifican modelos concretos en la informacion disponible.
- GPU consumer: los pesos caben en tarjetas de 8 GB o superiores (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores); no se confirma compatibilidad con GPUs AMD o Apple en esta build.
- Opciones de despliegue: llama.cpp con soporte NVFP4 (build `mbloop-b2` del repositorio de chadstthomas-svg) mediante `llama-server -m Moon-Beam-2-8B-A1B-RP-NVFP4.gguf -c 131072 -ngl 99 -fa on --temp 1.0 --top-p 0.95 --top-k 20`. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Tamano minimo |
|---|---|---|---:|---|---:|
| Moon-Beam 2 Research NVFP4 (este) | 8B totales / ~1B activos | 131K | ARC-C 90,7 %, MMLU 67,8 %, GSM8K 87,0 % (medido en el adaptador) | MIT | 5,48 GB |
| Moon-Beam 2 NVFP4 (release final) | 8B totales / ~1B activos | 3,1M | no disponible | MIT | mismo tamano (5,48 GB) |
| Moon-Beam 2 GGUF | 8B totales / ~1B activos | 3,1M | no disponible | MIT | 2,08 GB |
| Moon-Beam 1 GGUF | 8B totales / ~1B activos | 131K | ARC-C 90,7 %, MMLU 66,6 %, GSM8K 89,0 % | MIT | 2,14 GB |

## Limitaciones y advertencias

- No supera a Moon-Beam 1: el experimento de duplicar capas centrales no mejora los resultados, por lo que no aporta ventajas frente al modelo original.
- Contexto limitado a 131K tokens frente a los 3,1M de la release final; el autor recomienda usar la build NVFP4 final para uso cotidiano.
- Solo ingles: no se documenta soporte multilingue.
- Riesgo de bucles de repeticion: la decodificacion greedy o con temperatura baja provoca repeticiones en razonamiento largo; es obligatorio muestrear con temperatura 1.0, top-p 0.95 y top-k 20.
- Requiere un fork especifico de llama.cpp con soporte NVFP4 (`mbloop-b2`), lo que limita el despliegue en herramientas estandar.
- Es una Research Preview: no hay garantias de estabilidad ni de mantenimiento; el propio autor la presenta como pagina de reproduccion de un experimento.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad; los benchmarks disponibles son de opcion multiple y matematicas.
- Licencia MIT: permite uso comercial sin restricciones documentadas, pero el modelo base y el adaptador deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview
- Release NVFP4 final: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4
- Moon-Beam 2 GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Adaptador de investigacion: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Pesos completos Moon-Beam 2: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Moon-Beam 2 GGUF Research: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- Moon-Beam 2 NPU Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview
- Moon-Beam 2 MLX 4-bit Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview
- Moon-Beam 2 MLX 8-bit Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview
- Checkpoint 1 GGUF Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Moon-Beam 1 GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Moon-Beam 3 35B-A3B GGUF: https://huggingface.co/tablinum/Moon-Beam-3-35B-A3B-GGUF
- Moon-Beam 1.5 Q4_K_M GGUF: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-GGUF
- Build de llama.cpp con soporte NVFP4: https://github.com/chadstthomas-svg/llama.cpp/releases/tag/mbloop-b2
- Soporte experimental en Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada/pull/350
