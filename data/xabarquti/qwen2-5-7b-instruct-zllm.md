# xabarquti/Qwen2.5-7B-Instruct-zLLM

## Resumen

Qwen2.5-7B-Instruct-zLLM es un checkpoint cuantizado en un unico fichero con formato `.zllm` v1 del modelo Qwen2.5-7B-Instruct (Qwen Team, Alibaba). Lo publica el usuario xabarquti bajo licencia Apache 2.0 y combina SmoothQuant Zero-QAT, una transformada Walsh-Hadamard por bloques de 128 (`H_128`) y GPTQ en formato de planos de bits (`bp3`, 3.125 bits en las capas FFN) con atencion en INT4 de grupo 32.

El problema que resuelve es el despliegue de un modelo de 7B parametros en GPU de consumo con poca memoria: el fichero ocupa 3.60 GiB y, segun la model card, corre integramente en una RTX 4050 de 6 GB dejando 2.4 GiB libres para cache KV, con 50.7 tok/s en decodificacion base y entre 64.8 y 102.5 tok/s con decodificacion especulativa sin perdida usando un draft de 0.5B.

Es relevante para desarrolladores que buscan alternativas a llama.cpp en cuantizaciones sub-4 bits: la model card reporta mejoras de +38.7% frente a `Q4_K_M` en RTX 4050 y +69.7% en CPU (i5-13420H), a cambio de una penalizacion de perplejidad de +0.74 puntos sobre BF16 en WikiText-2. El modelo posee 7B parametros (no MoE) y mantiene la arquitectura y la ventana de contexto del Qwen2.5-7B-Instruct original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen2.5-7B-Instruct (heredada), cuantizada con SmoothQuant + H_128 + GPTQ bp3 / INT4 |
| Parametros totales | 7B (modelo base Qwen/Qwen2.5-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen2.5-7B-Instruct base, valor no declarado) |
| Tipos de cuantizacion | FFN en bit-plane de 3 planos (3.125 bits), atencion INT4 con grupo 32, `H_128` Walsh-Hadamard por bloques de 128, SmoothQuant Zero-QAT, activaciones FP en GPU o int8_g128 en CPU |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.zllm` v1 (fichero unico, `qwen2.5-7b-h128-gptq-bp3.zllm`, 3,687.08 MiB / 3.60 GiB); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura Qwen2.5-7B-Instruct sin reentrenamiento: la conversion es Zero-QAT (sin quantisation-aware training) y consistio en apply SmoothQuant para reequilibrar escalas, una transformada Walsh-Hadamard `H_128` por bloques, y GPTQ con representacion bit-plane de 3 planos (`bp3`, 3.125 bits) en las FFN. Las capas de atencion se cuantizan a INT4 con grupo 32. La conversion se ejecuto en 810.5 s (13.5 min) sobre una RTX 4050 de 6 GB con streaming de safetensors y 4.09 GiB de VRAM pico, sin swap.

La model card reporta la perplejidad en WikiText-2 (`64x512`, sin solapamiento): 10.2383 con activaciones FP en GPU, 10.2320 con activaciones `int8_g128` en CPU, frente a 9.4917 del BF16 baseline, es decir, una penalizacion de +0.74. Se incluye un modo de decodificacion especulativa sin perdida (100% bit-exact) con un draft de 0.5B (`K=5`) y un prefill con Tensor Cores en chunks de 8. No se documenta en la informacion proporcionada si el modelo base recibio RLHF, DPO o el numero de tokens de entrenamiento, dato que corresponderia a la ficha de Qwen2.5-7B-Instruct.

## Capacidades

Las capacidades derivan del modelo base Qwen2.5-7B-Instruct, verificado con el runtime `zllm-run` del autor. La model card no enumera capacidades explicitamente, por lo que se listan las que se infieren del base y las que la documentacion respalda:

- Generacion de texto en modo conversacional (`--chat` en `zllm-run`, verificado con un acertijo aritmetico en la guia de inicio rapido).
- Razonamiento aritmetico de varios pasos y resolucion de problemas ("A bat and a ball cost $1.10..."), usado como ejemplo de la propia model card.
- Decodificacion especulativa sin perdida con el draft de 0.5B (`--draft-k 5`, 100% bit-exact).
- Prefill acelerado con Tensor Cores en chunks de 8.
- Ejecucion en GPU CUDA y en CPU con activaciones int8_g128.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este checkpoint.
- Capacidades de agentes y razonamiento multi-step: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas del checkpoint no estan declarados.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatil con GPU de 6 GB: ejecutar el modelo en una RTX 4050 con 3,691 MiB de VRAM (3.60 GiB en disco) dejando 2.4 GiB para cache KV, lo que permite tener un asistente de 7B en un equipo de consumo sin depender de la nube.
- Despliegue en servidor sin GPU: el checkpoint corre a 15.2 tok/s en un Intel i5-13420H (12 hilos) con activaciones `int8_g128`, +69.7% frente a `llama.cpp Q4_K_M`, lo que lo hace viable en equipos con CPU de portatil.
- Generacion de codigo y resolucion de problemas en IDE: el modelo base Qwen2.5-7B-Instruct esta orientado a codigo, matemticas y razonamiento; la cuantizacion mantiene un delta de perplejidad de +0.74, suficiente para autocompletado y generacion de funciones.
- Prototipado de agentes y tool calling: el modelo base soporta function calling; el checkpoint puede servirse via `zllm-run` para pruebas locales de pipelines de agentes antes de escalar a instancias mayores.
- Evaluacion de cuantizacion sub-4 bits: comparar la fidelidad de `bp3` (3.125 bits) frente a GGUF Q4_K_M y Q3_K_M con la misma prompt y medir perplejidad en WikiText-2, util para investigadores que estudian cuantizacion sin QAT.
- Pruebas de decodificacion especulativa sin perdida: validar el draft de 0.5B (`K=5`) y medir el rango de 64.8–102.5 tok/s en hardware concreto (3,993 MiB de VRAM total), como referencia para disenar sistemas de inferencia de baja latencia.
- Demos offline en entorno de desarrollo: un unico fichero de 3.60 GiB con runtime C++/CUDA permite distribuir el modelo sin conversion previa en entornos sin red y con disco limitado.

## Benchmarks y rendimiento

La model card proporciona datos de perplejidad en WikiText-2 (no pesta de MMLU, HumanEval ni GSM8K). Se presenta lo disponible:

| Metrica | Resultado |
|---|---|
| WikiText-2 PPL (64x512, activacion FP GPU) | 10.2383 |
| WikiText-2 PPL (64x512, activacion int8_g128 CPU) | 10.2320 |
| WikiText-2 PPL BF16 baseline | 9.4917 |
| Delta PPL vs BF16 | +0.74 |
| Throughput RTX 4050, K=1 | 50.7 tok/s (3,691 MiB VRAM) |
| Throughput RTX 4050 vs llama.cpp Q4_K_M (36.6 tok/s) | +38.7% |
| Throughput RTX 4050 vs llama.cpp Q3_K_M (47.1 tok/s) | +7.7% |
| Decodificacion especulativa K=5 (draft 0.5B, 100% bit-exact) | 64.8–102.5 tok/s, 2.80x vs Q4_K_M, 3,993 MiB VRAM |
| Prefill Tensor Core (chunk-8) | 158–203 tok/s |
| CPU Intel i5-13420H (12t) | 15.2 tok/s, +69.7% vs Q4_K_M (9.0), +32.2% vs Q3_K_M (11.5) |
| Tiempo de conversion | 810.5 s (13.5 min) en RTX 4050 6 GB, 4.09 GiB pico |

No hay datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM pico declarada: 3,691 MiB en modo base `K=1` y 3,993 MiB con decodificacion especulativa y draft de 0.5B (RTX 4050 6 GB).
- GPU verificada por el autor: NVIDIA RTX 4050 de 6 GB con `lm=512` y `pin=8192`; caben tambien modelos con 6 GB o mas, y no requiere swap a memoria del sistema.
- GPU recomendadas adicionales (A100, H100, RTX 4090): no evaluadas en la informacion proporcionada.
- CPU: Intel i5-13420H (12 hilos) con activaciones `int8_g128`, 15.2 tok/s.
- Opciones de despliegue: runtime propio `zllm-run` (repositorio github.com/MuhammadSadiyev/zllm, compilacion con `make build`); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, y el formato `.zllm` no es GGUF ni safetensors, por lo que no se puede cargar en esas herramientas sin conversion.
- Latencia y throughput: 50.7 tok/s base en RTX 4050, 64.8–102.5 tok/s con especulativa, 158–203 tok/s en prefill.

## Comparativa con modelos similares

Comparativa de cuantizaciones del mismo modelo base Qwen2.5-7B-Instruct:

| Modelo | Parametros | Tamano de pesos | Contexto | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-zLLM (este) | 7B | 3.60 GiB (.zllm) | no disponible | Apache 2.0 | 50.7 tok/s RTX 4050, PPL WinkText-2 10.23, +38.7% vs Q4_K_M |
| llama.cpp Q4_K_M (base Qwen2.5-7B-Instruct) | 7B | no disponible | no disponible | Apache 2.0 | 36.6 tok/s RTX 4050 (referencia del autor) |
| llama.cpp Q3_K_M (base Qwen2.5-7B-Instruct) | 7B | no disponible | no disponible | Apache 2.0 | 47.1 tok/s RTX 4050 (referencia del autor) |
| Qwen2.5-7B-Instruct BF16 (original) | 7B | no disponible | no disponible | Apache 2.0 | PPL WikiText-2 9.4917, sin cuantizar |

No hay comparativa con otros modelos de 7B (Llama 3.1 8B, Mistral 7B, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de calidad: +0.74 de perplejidad sobre BF16 en WikiText-2; el comportamiento en tareas de razonamiento, codigo o matematicas no esta medido en la informacion disponible.
- Riesgo de alucinacion: heredado del Qwen2.5-7B-Instruct y agravado potencialmente por la cuantizacion a 3.125 bits en FFN; no se cuantifica.
- Soporte de herramientas: el checkpoint no declara soporte propio de tool calling ni de agentes; estas capacidades dependen del base y no estan verificadas en el runtime `zllm-run`.
- Idiomas: la metadata de Hugging Face indica "no disponibles"; no se puede confirmar el soporte multilingue del checkpoint.
- Compatibilidad: formato propietario `.zllm` v1; no es compatible con vLLM, llama.cpp, Ollama, TGI ni con pipeline estandar de Hugging Face. Requiere compilar el runtime `zllm` y convertir o distribuir ficheros `.zllm`.
- Licencia Apache 2.0: permite uso comercial, pero el modelo derivado hereda las obligaciones de atribucion del original.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; el mantenimiento del runtime `zllm` y la reproducibilidad de los numeros dependen del autor.
- No se documenta la longitud de contexto efectiva en el runtime ni el consumo de VRAM para contextos mayores que 512 tokens de prefill.
- El modelo se describe como "0 QAT" y los datos de rendimiento proceden unicamente de una RTX 4050 y un i5-13420H; no hay validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/xabarquti/Qwen2.5-7B-Instruct-zLLM
- Runtime zLLM: https://github.com/MuhammadSadiyev/zllm
- Checkpoint draft 0.5B: https://huggingface.co/xabarquti/Qwen2.5-0.5B-Instruct-zLLM
- Checkpoint 1.5B: https://huggingface.co/xabarquti/Qwen2.5-1.5B-Instruct-zLLM
- Checkpoint 3B: https://huggingface.co/xabarquti/Qwen2.5-3B-Instruct-zLLM
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
