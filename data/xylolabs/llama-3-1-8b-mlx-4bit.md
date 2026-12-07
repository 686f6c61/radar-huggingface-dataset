# Xylolabs/Llama-3.1-8B-MLX-4bit

## Resumen

Llama-3.1-8B-MLX-4bit es una cuantizacion del modelo base meta-llama/Llama-3.1-8B, publicada por Xylolabs para su uso con la libreria MLX en hardware Apple Silicon. No se trata de un modelo nuevo ni de un ajuste fino: es una conversion de los pesos originales (no instruction-tuned) a un esquema de cuantizacion mixta de 4 y 6 bits, optimizada para reducir el espacio en disco y la memoria necesaria sin degradar en exceso la fidelidad respecto al modelo en bfloat16.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.1 con 8.030.261.248 parametros y una ventana de contexto de 128.000 tokens heredada del modelo base. Su interes practico esta en que permite ejecutar un modelo de 8B en equipos con memoria unificada limitada (Macs con 8-16 GB) manteniendo una divergencia KL baja frente al BF16 de referencia, segun los datos publicados por el autor.

La relevancia actual es doble: por un lado, ofrece una alternativa cuantizada dentro del ecosistema MLX, que hasta hace poco contaba con menos opciones pulidas que llama.cpp o GGUF; por otro, documenta con metricas de fidelidad (KL y top-1 agreement) el coste de la cuantizacion, algo que no todos los repositorios cuantizados hacen. El repositorio tiene un tamano de 4,7 GB y emplea el formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredado del modelo base) |
| Tipos de cuantizacion | Mixta 4/6 bits, affine, group size 64; escalas, sesgos y normas en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), RoPE y normalizacion RMSNorm. Este repositorio no entrena el modelo; parte de los pesos base de meta-llama/Llama-3.1-8B (commit d04e592b) y aplica una cuantizacion de pesos con optimizacion de segundo orden.

El esquema de cuantizacion es mixto: 6 bits en 8 capas `mlp.down_proj` y 8 capas `self_attn.v_proj`, y 4 bits en el resto de capas lineales, embeddings y `lm_head`, con grupo de tamano 64. La optimizacion se realiza en dos pasadas por capas con metodo OBS (Optimal Brain Surgeon) e incluye el `lm_head`, calibrada sobre 192 secuencias de texto de 1024 tokens. El resultado son pesos de 4,64 GB frente a los 8,53 GB de la variante de 8 bits del mismo autor.

## Capacidades

- Generacion de texto autoregresiva en el idioma y estilo que se le indique en el prompt.
- Razonamiento basico y continuacion de texto (modelo base, no instruction-tuned).
- Generacion de codigo y matematicas a nivel de modelo base, sin alineamiento conversacional.
- Soporte multilingue heredado de Llama 3.1 (no detallado en la model card).
- No incluye tool calling ni function calling nativo, al ser pesos base sin ajuste instruct.
- No incorpora modo thinking ni capacidades de vision o audio.
- Compatible con `mlx-lm` para generacion, incluyendo decodificacion especulativa si se combina con un modelo draft.

## Casos de uso

- Prototipado local en Mac: ejecutar un 8B en un MacBook con 16 GB de memoria unificada usando `mlx-lm`, sin depender de GPU dedicada, para pruebas de generacion de texto y evaluacion rapida de prompts.
- Fine-tuning ligero sobre el modelo cuantizado: usar los pesos como punto de partida para LoRA o QLoRA en MLX, aprovechando el menor footprint de memoria frente al BF16.
- Generacion de texto en lote para tareas de continuacion y summarizacion sin requisitos de alineamiento conversacional, donde un modelo base es suficiente.
- Servicio de inferencia en dispositivos Apple dentro de pipelines de investigacion, con la ventaja de que el formato MLX evita la conversion a GGUF.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KL y top-1 frente a BF16, lo que permite medir el impacto de 4 bits en tareas concretas antes de desplegar.
- Base para experimentos de decodificacion especulativa: al ser un 8B, puede actuar como modelo objetivo con un draft mas pequeno en MLX para acelerar la generacion.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos frente al mismo modelo en BF16 (WikiText-2: 80 chunks de 512; held-out: 40 chunks de 512; token BOS 128000 por chunk).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 4,64 GB | 0,037686 | 90,66% | 0,025261 | 91,38% |
| Xylolabs MLX 8-bit | 8,53 GB | 0,001399 | 98,059% | 0,001207 | 98,196% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: en torno a 5-6 GB para cargar los pesos de 4,64 GB mas el overhead de MLX y el KV cache; con contexto largo el KV cache crece de forma significativa.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada de 16 GB o superior para uso comodo; 8 GB puede ser insuficiente con contextos largos.
- No esta pensado para GPU NVIDIA: el formato es MLX, no GGUF ni safetensors estandar de PyTorch. Para NVIDIA habria que usar la variante GGUF del mismo autor o el modelo original.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 segun la model card); no compatible directamente con vLLM, TGI ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Llama-3.1-8B-MLX-4bit | 8,03B | 128k | 4/6 bits MLX (4,64 GB) | Llama 3.1 | MLX, safetensors |
| Xylolabs/Llama-3.1-8B-MLX-8bit | 8,03B | 128k | 8 bits MLX (8,53 GB) | Llama 3.1 | MLX, safetensors |
| Xylolabs/Llama-3.1-8B-GGUF | 8,03B | 128k | GGUF (varias) | Llama 3.1 | llama.cpp, Ollama |
| meta-llama/Llama-3.1-8B (BF16) | 8,03B | 128k | ninguna (16 bits) | Llama 3.1 | PyTorch, safetensors |

La comparativa directa con otras cuantizaciones de Llama 3.1 8B (por ejemplo, las de mlx-community) no esta disponible en la informacion proporcionada; el autor solo publica la comparacion frente a su propia variante de 8 bits.

## Limitaciones y advertencias

- Es un modelo base, no instruction-tuned: no sigue instrucciones de forma fiable ni mantiene formato conversacional sin ejemplos en el prompt.
- La cuantizacion a 4 bits introduce divergencia medible: 90,66% de top-1 en WikiText-2 frente al BF16, con degradacion mayor en tareas sensibles a la precision.
- Riesgo de alucinacion inherente a un modelo base de 8B, agravado por la cuantizacion en contextos largos.
- Idiomas soportados no documentados en la model card; el comportamiento multilingue depende del modelo base y puede degradarse con la cuantizacion.
- Licencia Llama 3.1 Community: requiere aceptar la licencia y la Acceptable Use Policy; hay restricciones para uso comercial a gran escala y obligaciones de atribucion.
- Solo funciona con MLX; no es portable a otros runtimes sin conversion.
- El repositorio tiene muy poca traccion (77 descargas, 0 likes) y fue publicado en diciembre de 2026; no hay validacion independiente de las metricas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante GGUF: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
