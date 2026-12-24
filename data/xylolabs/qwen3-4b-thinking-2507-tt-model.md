# Xylolabs/Qwen3-4B-Thinking-2507-tt-model

## Resumen

Qwen3-4B-Thinking-2507-tt-model es un paquete de despliegue creado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3-4B-Thinking-2507 (4.000 millones de parametros, arquitectura transformer densa, modo de razonamiento con etiquetas think) sobre hardware Tenstorrent Blackhole, en concreto sobre un chip P150. El paquete no contiene pesos originales, sino los scripts, manifiestos y configuracion necesarios para cargar los pesos ya convertidos a formato bfp8-packed que publica el propio autor en Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix (5,43 GB).

El modelo base de Qwen resuelve tareas de razonamiento paso a paso, generacion de codigo y matematicas en un tamano de 4B que cabe en un unico acelerador. La relevancia de esta ficha ahora es que demuestra la portabilidad de la familia Qwen3 a silicios alternativos a GPU (Tenstorrent), con un servidor compatible con la API de OpenAI basado en tensix-runner y tensix-kernels sobre ttnn==0.83.0, y con datos de rendimiento medidos en un TT-QuietBox 2.

La ficha tecnica del modelo base (contexto nativo de 262.144 tokens en Qwen3-4B-Thinking-2507) queda recortada en este despliegue a una ventana por defecto de 4.224 tokens y a servicio de un solo usuario, por lo que la ficha debe leerse como una receta de ejecucion especifica de hardware mas que como el modelo Qwen original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B-Thinking-2507); despliegue sobre Tenstorrent Blackhole con TT-NN |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Thinking-2507) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.224 tokens por defecto en este despliegue (el modelo base Qwen3-4B-Thinking-2507 soporta hasta 262.144 tokens, no habilitado aqui) |
| Tipos de cuantizacion | bfp8-packed (formato nativo de Tenstorrent, pesos de 5,43 GB) |
| Idiomas soportados | No disponible en la ficha del bundle; el modelo base Qwen3 es multilingue |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream apache-2.0) |
| Formato de pesos | Pesos bfp8-packed servidos desde Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix (commit 748cf92775bb); el bundle en si no incluye pesos, se descargan con `tt-model pull --with-weights` |

## Arquitectura y entrenamiento

El bundle no reentrena ni modifica el modelo: empaqueta Qwen3-4B-Thinking-2507, un transformer denso de 4B con modo de razonamiento ("thinking") introducido por Qwen en julio de 2025, y lo ejecuta sobre un chip Tenstorrent Blackhole de un solo die mediante tensix-runner, tensix-kernels y ttnn 0.83.0. Los pesos se almacenan en bfp8-packed, formato de punto flotante de bloque propio de Tenstorrent que reduce el peso total a 5,43 GB, compatible con la memoria GDDR6 de 32 GB del chip.

El servidor expuesto es compatible con la API de OpenAI y se gestiona con tt-model-manager (`tt-model pull`, `serve`, `check`, `stop`). No se documenta en la informacion disponible ningun proceso adicional de cuantizacion, destilacion, RLHF o DPO por parte de Xylolabs; el bundle solo publica la receta de compilacion y ejecucion de los kernels TT-NN, con commits de tensix-runner y tensix-kernels fijados en `install.sh` y SFPI 7.96.0 provisto en el venv del bundle. No se dispone de datos sobre el dataset de entrenamiento original de Qwen3-4B-Thinking-2507 en esta informacion.

## Capacidades

- Generacion de texto y razonamiento paso a paso en modo thinking (etiquetas think) heredado del modelo base Qwen3-4B-Thinking-2507.
- Generacion de codigo y resolucion de problemas matematicos propios de la familia Qwen3-4B.
- Servidor HTTP compatible con OpenAI (`tt-model serve --port 20000`), integrable con clientes que hablan ese protocolo.
- Soporte de tool calling: el propio bundle incluye la comprobacion `tt-model check --tools` para validar function calling.
- Capacidades multilingues heredadas del modelo base Qwen3 (no se detalla lista de idiomas en la informacion disponible).
- Ejecucion sobre acelerador Tenstorrent Blackhole P150/P300 (1, 2 o 4 chips) con perfilado energetico y throughput medido.

## Casos de uso

- Asistente de razonamiento local sobre TT-QuietBox 2: desplegar el modelo con `tt-model serve` para tener un endpoint compatible con OpenAI en una maquina con un chip Blackhole, util en entornos con restricciones de GPU NVIDIA.
- Generacion de codigo en un IDE o pipeline interno: el soporte de tool calling (`tt-model check --tools`) permite integrar el modelo en flujos que necesitan llamar a funciones o herramientas, con 4.224 tokens de contexto suficientes para fragmentos de codigo y prompts cortos.
- Automatizacion de tareas de analisis de una sola peticion (batch 1, max_num_seqs 1): resumenes, clasificacion, extraccion estructurada y respuesta a preguntas sobre documentos de menos de 4.000 tokens.
- Evaluacion e investigacion de portabilidad a Tenstorrent: el bundle sirve como referencia reproducible para comparar latencias y consumo (TTFT 119,9 ms en P150, 77,9 ms en P300, 65,0 ms en P300x2 con ISL 512/OSL 128) frente a despliegues en GPU.
- Prototipado de agentes de un solo hilo: el modelo soporta razonamiento multi-paso con etiquetas think, adecuado para demostraciones en las que cada conversacion se atiende en serie.
- Demos de inferencia de bajo consumo: el perfil P150 mide 71,0 W y 0,853 J/token con ISL 512/OSL 128, interesante para escenarios de borde o laboratorio con presupuesto energetico.
- Validacion de kernels TT-NN: util para desarrolladores que quieran probar tensix-runner/tensix-kernels con un modelo de 4B ya convertido a bfp8-packed.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El bundle si publica mediciones de rendimiento de inferencia sobre Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode sin MTP, ttnn 0.83.0):

| Perfil | Chips | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 1 | 512 | 128 | 1 | 119,9 | 4.269,6 | 78,79 | 71,0 | 0,853 | bfp8-packed, d4096: 69,69 tok/s |
| p300 | 2 | 512 | 128 | 1 | 77,9 | 6.576,3 | 123,18 | 134,1 | 0,998 | bfp8-packed, d4096: 106,53 tok/s |
| p300x2 | 4 | 512 | 128 | 1 | 65,0 | 7.873,7 | 132,62 | 218,2 | 1,517 | bfp8-packed, d4096: 114,67 tok/s |

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole obligatorio: un chip P150 (32 GB GDDR6) o configuraciones P300 (2 chips) y P300x2 (4 chips).
- Sistema operativo: Linux x86_64.
- Driver: TT-KMD >= 2.11.
- Memoria: pesos bfp8-packed de 5,43 GB; el bundle calcula los kernels TT-NN por longitud de prompt en `.tt-cache` en el primer arranque.
- Despliegue: gestionado con tt-model-manager (`tt-model pull Xylolabs/Qwen3-4B-Thinking-2507-tt-model --with-weights`, `tt-model serve ... --port 20000`), servidor compatible con OpenAI sobre ttnn 0.83.0.
- No hay soporte documentado para vLLM estandar, llama.cpp, Ollama ni TGI en esta informacion; el tag vllm aparece en la model card, pero la receta indicada es tt-model.
- Throughput y latencia medidos (ISL 512, OSL 128, usuario unico): TTFT de 119,9 ms (P150) a 65,0 ms (P300x2); generacion de 78,79 tok/s (P150) a 132,62 tok/s (P300x2); consumo entre 71,0 W y 218,2 W.
- No cabe en GPU consumer: requiere silicio Tenstorrent Blackhole, no CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-tt-model (este) | 4B densos | 4.224 tokens (despliegue) | Hasta 132,62 tok/s en P300x2, 0,853-1,517 J/tok | Apache-2.0 | Requiere Blackhole P150/P300 y TT-KMD >= 2.11 |
| Qwen/Qwen3-4B-Thinking-2507 (base, en GPU) | 4B densos | 262.144 tokens | No disponible en esta informacion | Apache-2.0 | GPU NVIDIA/AMD, hub de Hugging Face |
| Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix | 4B densos | Pesos sin servidor | No disponible | Apache-2.0 | Pesos bfp8-packed en Hugging Face |

La comparativa directa con otros despliegues de Qwen3-4B en GPU (por ejemplo, en vLLM sobre A100 o RTX 4090) no esta disponible en la informacion aportada: no hay cifras comparables publicadas por el autor.

## Limitaciones y advertencias

- Servicio de un solo usuario (`max_num_seqs: 1`) y contexto por defecto de solo 4.224 tokens, muy lejos de los 262.144 del modelo base; no sirve para conversaciones o documentos largos.
- El primer arranque compila kernels TT-NN por cada longitud de prompt en `.tt-cache`, lo que incrementa la latencia inicial.
- Requisitos estrictos de plataforma: Linux x86_64, chip Tenstorrent Blackhole, TT-KMD >= 2.11, ttnn 0.83.0 y commits concretos de tensix-runner y tensix-kernels fijados en `install.sh`.
- No hay datos de evaluacion de calidad (alucinacion, sesgos, idiomas) especificos de este bundle; las limitaciones de razonamiento y sesgos del modelo base Qwen3-4B-Thinking-2507 aplican sin cuantificar aqui.
- Los pesos en bfp8-packed introducen cuantizacion de bloque, con el posible impacto en precision frente a bf16 que no se ha medido en la informacion disponible.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones de la licencia Apache-2.0 al redistribuir los scripts y el servidor (requiere conservar avisos de copyright de Jiyong Youn y Xylolabs Inc.).

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (assets de marca del bundle): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
