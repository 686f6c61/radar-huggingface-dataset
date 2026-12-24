# Xylolabs/Qwen3-4B-NVFP4

## Resumen

Xylolabs/Qwen3-4B-NVFP4 es una version cuantizada en formato NVFP4 (4 bits en pesos, W4A16) del modelo Qwen3-4B de Alibaba Qwen. El modelo original es un transformer causal denso de 4.000 millones de parametros (3.600 millones sin embeddings) con 36 capas y atencion GQA (32 cabezas de consulta y 8 de clave/valor), y ha sido cuantizado por Xylolabs manteniendo la licencia Apache-2.0 del modelo base.

La cuantizacion reduce el peso del repositorio a 2,82 GB, lo que permite servir el modelo en una sola GPU NVIDIA de gama alta o en un DGX Spark, con una degradacion medida muy contenida: KL media de 0,05291 frente a BF16 y un 91,37 % de acuerdo top-1 sobre 159 ventanas de 512 tokens (80 de WikiText-2, 39 de chat y 40 hold-out). La perplejidad pasa de 20,9 (BF16) a 21,9 en WikiText-2 y de 15,2 a 15,4 en el conjunto hold-out.

Es relevante ahora porque demuestra que un modelo de 4B con contexto nativo de 32.768 tokens y ampliable a 131.072 mediante YaRN puede desplegarse en formato de 4 bits con vLLM (`--quantization modelopt_fp4`) conservando casi toda la precision del BF16, a un coste de memoria de menos de 3 GB en pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, atencion GQA (32 Q / 8 KV) |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos de 4 bits con escalas de peso); el repo incluye solo escalas de pesos, no de activaciones |
| Idiomas soportados | 100+ idiomas y dialectos (segun el modelo base Qwen3); la ficha del cuantizado no lista idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; compatible con vLLM via modelopt_fp4) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer causal denso con 36 capas y atencion de consulta agrupada (GQA) con 32 cabezas de consulta y 8 de clave/valor. Fue entrenado por Qwen en dos fases, preentrenamiento y postentrenamiento, e incorpora soporte para cambiar entre modo de razonamiento (thinking) y modo sin razonamiento dentro del mismo modelo. El modelo base emplea etiquetas think para delimitar el razonamiento interno; el cuantizado hereda ese comportamiento.

Esta variante de Xylolabs no reentrena el modelo: aplica cuantizacion NVFP4 con las herramientas de NVIDIA ModelOpt (tag `modelopt`) sobre los pesos del checkpoint `1cfa9a7208` de Qwen/Qwen3-4B. La cuantizacion es de pesos a 4 bits con activaciones en 16 bits (W4A16). La actualizacion del 2026-12-22 reemplazo los pesos para que las capas que vLLM fusiona compartan una unica escala y elimino las escalas de activacion de los ficheros. El autor informa de que, si se anaden tambien activaciones de 4 bits, la perplejidad en DGX Spark sube de 21,9/15,4 a 22,5/15,9.

## Capacidades

- Generacion de texto conversacional multi-turno en modo instruct.
- Razonamiento en modo thinking (matematicas, logica, codigo) y modo no-thinking para dialogo general, conmutables en el mismo modelo.
- Generacion de codigo y soporte de tareas de programacion.
- Capacidades de agente y uso de herramientas externas (tool calling / function calling) en ambos modos, segun el modelo base.
- Instrucciones multilingues y traduccion en mas de 100 idiomas y dialectos (heredado de Qwen3).
- Alineacion con preferencias humanas para escritura creativa, role-playing e instrucciones.
- Procesamiento de texto largo: 32.768 tokens nativos y hasta 131.072 con YaRN.
- No dispone de vision ni audio (modelo solo de texto).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens, suficiente para historiales largos y base de conocimiento inyectada, con un consumo de memoria de menos de 3 GB en pesos.
- Agentes con tool calling: su soporte de function calling permite construir asistentes que consulten APIs o bases de datos en varios pasos, con modo thinking para planificar y modo no-thinking para respuestas rapidas.
- Generacion de codigo en pipelines de CI/CD: puede integrarse en revisiones automaticas o generacion de tests, y el formato NVFP4 acelera la inferencia en GPUs NVIDIA recientes.
- Razonamiento matematico en modo thinking: adecuado para tutoria o resolucion paso a paso, activando el modo de razonamiento solo cuando la tarea lo requiere.
- Traduccion y atencion multilingue: cubre mas de 100 idiomas, util para soporte o localizacion con un unico modelo de 4B.
- Despliegue en hardware limitado (DGX Spark o una GPU de 24 GB): permite servir el modelo con vLLM a 68,3 tokens/s por peticion y 624 tokens/s con 16 peticiones concurrentes en DGX Spark.
- Procesamiento de documentos largos con YaRN: hasta 131.072 tokens para resumen o extraccion sobre contratos e informes extensos.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al BF16 y de perplejidad; no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica (vs BF16, ventanas de 512 tokens) | Valor |
|---|---|
| KL WikiText-2 (80 ventanas) | 0,05045 |
| KL chat (39 ventanas) | 0,05713 |
| KL hold-out (40 ventanas) | 0,05115 |
| KL media | 0,05291 |
| Acuerdo top-1 | 91,37 % |
| Respuestas correctas | 6/7 (BF16: 7/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad hold-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 21,9 | 15,4 |
| BF16, NVIDIA H200 | - | 20,9 | 15,2 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 21,9 | 15,4 |
| BF16, NVIDIA DGX Spark | - | 20,9 | 15,2 |

Throughput en DGX Spark (1.024 tokens de entrada y 256 de salida por peticion): 68,3 tokens/s con una peticion y 624 tokens/s con 16 concurrentes. Con activaciones de 4 bits adicionales, 65,3 y 624 tokens/s respectivamente.

## Requisitos de hardware

- VRAM en pesos: 2,82 GB en NVFP4 (W4A16), mas la cache KV y el resto de estado de inferencia; el contexto de 32.768 tokens aumenta la demanda de memoria respecto a los pesos solos.
- GPU recomendadas: NVIDIA H200 (validado por el autor) y NVIDIA DGX Spark (validado, con las cifras de throughput indicadas).
- Compatibilidad con GPU de consumo: no consta validacion en RTX 4090 u otras GPU consumer en la informacion disponible; el formato NVFP4 requiere soporte de cuantizacion FP4 en la GPU y en la pila de inferencia.
- Opciones de despliegue: vLLM 0.35.0 o superior con `vllm serve Xylolabs/Qwen3-4B-NVFP4 --quantization modelopt_fp4`; stack transformers. No consta soporte en llama.cpp u Ollama con este formato.
- Latencia y throughput: en DGX Spark, 68,3 tokens/s por peticion y 624 tokens/s con 16 peticiones concurrentes (entrada de 1.024 tokens, salida de 256).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Perdida vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-NVFP4 | 4,0B (dense) | 32.768 nativo / 131.072 YaRN | NVFP4 W4A16 (2,82 GB) | KL media 0,05291; top-1 91,37 % | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-4B (BF16) | 4,0B (dense) | 32.768 nativo / 131.072 YaRN | Sin cuantizar | Referencia | Apache-2.0 | Hugging Face |
| Qwen3-4B en otras cuantizaciones | 4,0B (dense) | Igual que el base | No disponible en esta informacion | El autor remite a BENCHMARKS.md y accuracy-by-size.csv | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos frente a modelos de otros autores de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion propio de un modelo de 4B; el acuerdo top-1 del 91,37 % implica que aproximadamente 1 de cada 12 predicciones difiere del BF16, ademas del error intrinseco del modelo base.
- La cuantizacion degrada ligeramente la perplejidad (21,9 frente a 20,9 en WikiText-2) y reduce las respuestas correctas en la prueba del autor de 7/7 a 6/7.
- Los ficheros solo incluyen escalas de pesos; si se anaden activaciones de 4 bits, la perplejidad empeora adicionalmente (22,5 y 15,9 segun el autor).
- Requiere `transformers>=4.51.0` para cargar la arquitectura qwen3 (`KeyError: 'qwen3'` en versiones anteriores).
- La cuantizacion NVFP4 esta validada solo en H200 y DGX Spark; no consta funcionamiento en GPU sin soporte FP4.
- El modelo base recomienda parametros de muestreo concretos y `presence_penalty` de 1,5 para evitar repeticiones interminables en modo thinking.
- La ficha del cuantizado no lista los idiomas soportados; la cobertura de 100+ idiomas proviene de la documentacion de Qwen3-4B.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de licencia del modelo base y de la cuantizacion.
- El repositorio no declara resultados de benchmarks estandar; cualquier evaluacion de calidad debe realizarse por cuenta del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Benchmarks del cuantizado: https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
