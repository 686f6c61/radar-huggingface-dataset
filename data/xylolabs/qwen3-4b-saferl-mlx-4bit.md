# Xylolabs/Qwen3-4B-SafeRL-MLX-4bit

## Resumen

Xylolabs/Qwen3-4B-SafeRL-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen3-4B-SafeRL (commit `1b95ccb8`), optimizada para ejecucion en Apple Silicon. El modelo base pertenece a la familia Qwen3 de Alibaba, de 4.000 millones de parametros y arquitectura transformer densa, afinada con tecnicas de RLHF/DPO orientadas a seguridad (SafeRL). Xylolabs publica la version cuantizada para reducir el peso del repo a 2,3 GB y permitir inferencia local en equipos con memoria unificada desde 16 GB.

La relevancia de esta ficha radica en que ofrece una alternativa de bajo consumo de memoria para desplegar un modelo de 4B con calidad cercana al BF16 en tareas de chat y generacion de texto, con una perdida media de divergencia KL de 0,064 frente a la referencia BF16 y un 88,7 % de acuerdo top-1 en WikiText-2. El modelo soporta una ventana de contexto de 32K segun la tabla de hardware del autor y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial.

Al estar cuantizado especificamente para MLX, su uso queda restringido al ecosistema de Apple Silicon (mlx-lm); no es directamente utilizable en GPUs NVIDIA ni en pipelines basados en vLLM o llama.cpp sin conversion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit MLX (por debajo de 4,5 bpw); variantes 3-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-4B-SafeRL es un transformer denso de 4.000 millones de parametros de la familia Qwen3, afinado con tecnicas de reinforcement learning con recompensas de seguridad (SafeRL). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni los metodos especificos de RLHF/DPO empleados en el modelo base; esa informacion debe consultarse en la ficha del modelo original.

La cuantizacion MLX 4-bit de Xylolabs reduce el peso a 2,318 GB (por debajo de 4,5 bits por peso) y esta pensada para entornos con memoria limitada. El autor publica metricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,064 y 88,68 % de acuerdo top-1 en WikiText-2, KL de 0,062 y 90,41 % top-1 en conversacion, y KL de 0,067 y 88,16 % top-1 en prosa retenida, con 6/7 en la comprobacion de respuestas. La version 8-bit del mismo autor reduce la KL a 0,002 con 97,7 % top-1, lo que marca el coste de calidad de bajar a 4 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matematicas basicas, con la limitacion propia de un modelo de 4B y cuantizacion 4-bit.
- Generacion de codigo y asistencia de programacion en tareas de complejidad media.
- Soporte de etiquetas think del modelo base Qwen3 para modos de razonamiento extendido (comportamiento heredado del modelo sin cuantizar; la model card de esta cuantizacion no lo detalla).
- Capacidades multilingues no documentadas en esta ficha; heredadas del modelo base, consultar la ficha de Qwen/Qwen3-4B-SafeRL.
- Inferencia local en Apple Silicon mediante `mlx_lm` (comando `mlx_lm.generate`).
- Alineacion de seguridad reforzada por el ajuste SafeRL del modelo base.

## Casos de uso

- Asistente local en macOS: ejecucion de un chatbot de 4B en MacBook Air de 16 GB con 32K de contexto, sin conexion a la nube y con memoria unificada suficiente para el modelo (2,3 GB).
- Generacion de texto y borradores en aplicaciones de escritorio: integracion mediante `mlx_lm.generate` en scripts o apps nativas para tareas de redaccion, resumen y parafraseo.
- Prototipado rapido de pipelines de chat: probar prompts y flujos conversacionales en local antes de desplegar el modelo base BF16 en servidores.
- Asistencia de codigo offline en estaciones de desarrollo Apple: autocompletado y explicacion de fragmentos en editores que llamen al modelo via MLX.
- Procesamiento de documentos con contexto largo: la ventana de 32K permite resumir actas, articulos o hilos de correo completos en una sola pasada en equipos con 16 GB o mas de memoria unificada.
- Evaluacion de seguridad y comportamiento alineado: el ajuste SafeRL lo hace adecuado para probar respuestas a prompts sensibles en entornos de investigacion, con la advertencia de que un modelo de 4B no garantiza filtrado completo.
- Educacion y demos en Mac mini: despliegue en aulas o laboratorios con hardware Apple sin GPU dedicada, aprovechando la cuantizacion de bajo consumo.

## Benchmarks y rendimiento

Metricas de fidelidad publicadas por el autor frente a la referencia BF16 (divergencia KL media y acuerdo top-1):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta ficha) | 2,318 | 0,064354 | 88,68 % | 0,061976 | 90,41 % | 0,066913 | 88,16 % | 6/7 |
| MLX 6-bit | 3,366 | 0,004809 | 96,97 % | 0,004280 | 97,65 % | 0,004101 | 97,15 % | 7/7 |
| MLX 8-bit | 4,274 | 0,002046 | 97,74 % | 0,001606 | 98,28 % | 0,002007 | 97,58 % | no disponible |
| MLX 3-bit | 1,713 | 0,244273 | 80,23 % | 0,210908 | 82,47 % | 0,220540 | 79,49 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: el autor indica compatibilidad con equipos Apple Silicon desde 16 GB (MacBook Air / Mac mini) hasta 256 GB (Mac Studio Ultra), todos con 32K de contexto segun su tabla.
- Peso en disco del repo: 2,3 GB para la cuantizacion 4-bit.
- GPU recomendadas: exclusivamente Apple Silicon (serie M). No hay soporte documentado para GPUs NVIDIA, AMD o CUDA.
- Encaje en consumer: si, en cualquier Mac con 16 GB de memoria unificada o mas; no es utilizable en GPU consumer de PC por el formato MLX.
- Despliegue: `mlx_lm` (libreria `mlx-lm`), con el comando `mlx_lm.generate --model Xylolabs/Qwen3-4B-SafeRL-MLX-4bit --prompt "Hello"`. No hay soporte directo documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Distribucion |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-MLX-4bit | 4B (sin verificar) | 32K | 4-bit MLX | 2,318 GB | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs/Qwen3-4B-SafeRL-MLX-8bit | 4B (sin verificar) | 32K | 8-bit MLX | 4,274 GB | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs/Qwen3-4B-SafeRL-MLX-6bit | 4B (sin verificar) | 32K | 6-bit MLX | 3,366 GB | Apache 2.0 | MLX (Apple Silicon) |
| Qwen/Qwen3-4B-SafeRL (base BF16) | 4B (sin verificar) | no disponible en esta ficha | BF16 | no disponible | Apache 2.0 | safetensors (transformers) |

La cuantizacion 4-bit ofrece el menor consumo de memoria (2,3 GB) a costa de una KL de 0,064 frente a 0,002 del 8-bit, con 88,7 % frente a 97,7 % de acuerdo top-1 en WikiText-2. El modelo base BF16 es la referencia de calidad maxima y la unica opcion portable fuera de Apple Silicon.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una degradacion medible: 88,68 % de acuerdo top-1 frente a BF16 en WikiText-2 y 6/7 en la comprobacion de respuestas; para tareas sensibles a la precision se recomienda la variante 6-bit o 8-bit.
- El modelo base es de 4.000 millones de parametros: sufre mayor riesgo de alucinacion y menor capacidad de razonamiento complejo que modelos de mayor tamano; el ajuste SafeRL reduce pero no elimina este riesgo.
- Compatibilidad exclusiva con MLX y Apple Silicon: no se puede desplegar en GPUs NVIDIA ni en servidores x86 con CUDA sin convertir los pesos a otro formato.
- La model card no documenta idiomas soportados, composicion del dataset de entrenamiento ni evaluaciones de seguridad independientes.
- Al estar basado en Qwen3, hereda los sesgos y limitaciones del modelo original; consultar la ficha de Qwen/Qwen3-4B-SafeRL antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones de atribucion.
- El contexto de 32K aparece solo en la tabla de hardware del autor; no hay verificacion independiente de su comportamiento en secuencias largas.
- El repositorio tiene 250 descargas y 0 likes en el momento de redactar la ficha: es un paquete reciente y poco validado por la comunidad.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos o VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto tensix-bfp-gptq (assets del autor): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
