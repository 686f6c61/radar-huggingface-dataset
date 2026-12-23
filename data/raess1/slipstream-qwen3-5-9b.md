# raess1/Slipstream-Qwen3.5-9B

## Resumen

Slipstream-Qwen3.5-9B es un paquete de pesos cuantizados del modelo Qwen/Qwen3.5-9B preparado por el usuario raess1 para el motor de inferencia Slipstream, un runtime escrito directamente en CUDA (sin framework en la ruta critica, con un grafo CUDA por paso de decodificacion). No es un modelo nuevo ni un fine-tune: es una conversion de formato del modelo base de Qwen a un formato propietario optimizado para lectura rapida en GPU.

El formato codifica las matrices con trellis coding a 3,5 bits por peso, almacenadas transpuestas y en el orden en que las lee un paso de decodificacion, de modo que los hilos de un warp leen direcciones contiguas y cada flujo se recorre exactamente una vez por token. El resultado pesa 3,48 GB frente a los 5,04 GB de la copia 4 bits y reduce la divergencia KL respecto al modelo en float de 0,249 (MLX 4 bits) a 0,188, con una coincidencia de siguiente token del 84,2 % frente al 84,0 %.

Es relevante porque demuestra una via alternativa de despliegue de modelos de 9B en GPU de consumo de 8 GB con contexto largo (6,59 GB medidos a 8.192 tokens), a costa de quedar atado a un motor concreto y de no ser cargable por transformers, llama.cpp, MLX ni otros runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-9B); 32 capas, 4.096 de dimension oculta segun `dims.txt` |
| Parametros totales | No disponible de forma explicita; el modelo base es de 9B |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | 8.192 tokens medidos (memoria de 6,59 GB); configuracion por defecto de 1.024 tokens (4,83 GB) |
| Tipos de cuantizacion | Trellis-coded a 3,5 bits por peso (`q-s3p5h.bin`); copia 4 bits de MLX en `weights.bin`; normas en bf16 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Propietario de Slipstream: `weights.bin`, `q-s3p5h.bin`, `tok.bin`, `dims.txt`, `manifest.txt` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.5-9B, un transformer decoder-only de 32 capas y 4.096 de dimension oculta, con cabeza de salida propia. El paquete de Slipstream no modifica los pesos en sentido de entrenamiento: no hay fine-tuning ni RLHF adicional documentado; se trata de una recodificacion de los pesos.

La innovacion tecnica esta en el formato: las matrices se codifican con trellis coding a 3,5 bits por peso a partir del modelo original en float (incluida la cabeza de salida), se almacenan transpuestas y en el orden de lectura de un paso de decodificacion, y el motor usa instrucciones Ampere (`mma.m16n8k32` para matrices cuantizadas, `mma.m16n8k16.bf16` para atencion) con 96 KB de memoria compartida por bloque. La tabla de embeddings y las normas provienen del checkpoint MLX 4 bits (embedding de 0,57 GB, normas en bf16), lo que permite comparar ambos formatos leyendo exactamente el mismo embedding. El motor no incluye cabeza de salida gruesa (`chead-*.bin`) ni cabeza draft (`mtp.bin`) para este modelo, por lo que no hay decodificacion especulativa disponible en este paquete.

## Capacidades

- Generacion de texto autoregresiva mediante el motor Slipstream (un grafo CUDA por paso de decodificacion).
- Razonamiento, codigo y matematicas: capacidades heredadas de Qwen3.5-9B, no verificadas de forma independiente en este paquete.
- Servidor HTTP incluido en el motor con tablas de tokenizador (`tok.bin`, 6 MB).
- Contexto largo: hasta 8.192 tokens medidos con 6,59 GB de memoria en tarjeta.
- Verificacion determinista: `bench/portable-check.txt` debe producir 42 filas de 248.320 float32 con SHA-256 `338DE218F1C1CBA84F35DD88694D964677BFAA2A7E327D95D6E26393315790C5`.
- Tool calling, agentes, vision, audio y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo de 8 GB: el paquete cabe con contexto de 8.192 tokens (6,59 GB medidos) y margen libre, lo que permite ejecutar un modelo de 9B en tarjetas como RTX 3060 Ti, RTX 3070 o RTX 4060 Ti de 8 GB.
- Servicio de inferencia de baja latencia en un solo flujo: al leer cada peso exactamente una vez por token y usar un unico grafo CUDA por paso, el formato esta pensado para cargas interactivas de un usuario donde el cuello de botella es el ancho de banda de memoria.
- Evaluacion de formatos de cuantizacion: el paquete sirve como referencia reproducible para comparar trellis 3,5 bits frente a MLX 4 bits sobre el mismo embedding (KL 0,188 frente a 0,249 en 5.120 posiciones retenidas).
- Prototipado de motores CUDA: el repositorio incluye `bench/portable-check.txt` y una salida esperada de tokens, util para validar portabilidad de kernels entre tarjetas Ampere o superiores.
- Generacion de texto en entornos con presupuesto de memoria estricto: con 4,83 GB a 1.024 tokens, el modelo deja espacio para otros procesos en la misma GPU.
- Investigacion sobre cuantizacion con trellis coding: el codigo de empaquetado (`engine/pack.py`) y las metricas publicadas permiten reproducir el proceso sobre otros modelos del mismo formato (existe un paquete equivalente de 2B).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de calidad publicados son metricas de fidelidad respecto al modelo en float:

| Metrica | Slipstream 3,5 bits | MLX 4 bits |
|---|---|---|
| Divergencia KL respecto al float | 0,188 | 0,249 |
| Coincidencia de siguiente token | 84,2 % | 84,0 % |
| Posiciones evaluadas | 5.120 (retenidas de la calibracion) | 5.120 (retenidas de la calibracion) |
| Tamano de las matrices | 3,48 GB | 5,04 GB (copia 4 bits) |

## Requisitos de hardware

- VRAM medida: 4,83 GB con contexto de 1.024 tokens y 6,59 GB con 8.192 tokens (motor desde el commit `2f47215`).
- Compilacion obligatoria para esta forma: 32 capas, 4.096 de dimension oculta y cabeza de salida propia, con los flags de `dims.txt`; compilar sin ellos falla con un mensaje explicito.
- GPU: requiere sm_80 o superior (Ampere o posterior); Turing (sm_75) no compila. El ejemplo de compilacion usa `-arch=sm_86`.
- Cabe en GPU de consumo de 8 GB con contexto largo; con 1.024 tokens cabe incluso en tarjetas de 6 GB.
- Opciones de despliegue: exclusivamente el motor Slipstream (compilacion con `nvcc` y ejecucion de `engine/v2` con `V2_Q=s3p5h`); no es cargable por vLLM, llama.cpp, Ollama, TGI, transformers ni MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de versiones: builds anteriores a `f33baf3` suben tambien la copia 4 bits de las matrices (4,16 GB de `weights.bin`) y necesitan 9,3 GB; builds anteriores a `2f47215` retienen buffers por capa sin liberar (147 MB a contexto por defecto, unos 855 MB a 8.192 tokens), llegando a unos 11,5 GB en contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slipstream-Qwen3.5-9B | 9B (base) | 8.192 medidos | Slipstream trellis 3,5 bits | apache-2.0 | Solo motor Slipstream, sm_80+ |
| Qwen/Qwen3.5-9B (float original) | 9B | No disponible | Safetensors (float) | No disponible en esta ficha | transformers, vLLM, etc. |
| Qwen3.5-9B en MLX 4 bits | 9B | No disponible | MLX 4 bits | No disponible en esta ficha | Runtime MLX (Apple Silicon) |
| Slipstream-Qwen3.5-2B | 2B (base) | No disponible | Slipstream trellis 3,5 bits | No disponible en esta ficha | Motor Slipstream; incluye `chead` y `mtp` |

Frente a la cuantizacion MLX 4 bits del mismo modelo, el paquete Slipstream ocupa menos (3,48 GB frente a 5,04 GB para las matrices) y pierde menos fidelidad (KL 0,188 frente a 0,249), pero solo funciona en el motor Slipstream sobre GPU NVIDIA Ampere o superior, mientras que MLX se ejecuta en Apple Silicon.

## Limitaciones y advertencias

- No es cargable por transformers, MLX, llama.cpp ni ningun otro runtime distinto de Slipstream; el formato es propietario y exige compilar el motor con los flags de `dims.txt`.
- Requiere GPU sm_80 o superior; Turing y anteriores no son compatibles.
- Sin cabeza draft (`mtp.bin`) ni cabeza de salida gruesa (`chead-*.bin`) para este modelo, por lo que no hay decodificacion especulativa disponible.
- El embedding y las normas provienen del checkpoint MLX 4 bits, no del float original; solo las matrices trellis se codifican desde el float.
- Las metricas de calidad (KL 0,188, coincidencia 84,2 %) se midieron en 5.120 posiciones retenidas de los textos de calibracion, no en benchmarks estandar de tareas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son los heredados del modelo base Qwen3.5-9B.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia apache-2.0 declarada en la model card; conviene verificar las condiciones del modelo base Qwen3.5-9B antes de uso comercial.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- `weights.bin` se descarga igualmente aunque sus matrices 4 bits no se usen, porque contiene normas, embedding y la forma del modelo en `manifest.txt`.

## Enlaces

- Hugging Face: https://huggingface.co/raess1/Slipstream-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paquete de 2B en el mismo formato: https://huggingface.co/raess1/Slipstream-Qwen3.5-2B
- Motor Slipstream: https://github.com/robinandreeklund-collab/Slipstreams
