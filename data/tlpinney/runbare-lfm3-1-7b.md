# tlpinney/runbare-lfm3-1.7b

## Resumen

runbare-lfm3-1.7b es un paquete de inferencia "bare-metal" (sin dependencias de frameworks de alto nivel) para el modelo Liquid AI LFM3-1.7B, publicado por el usuario tlpinney en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una distribucion empaquetada del modelo LFM3-1.7B de Liquid AI junto con kernels nativos compilados para Apple Silicon (Metal) y para NVIDIA Blackwell (CUDA sm_121, orientado a DGX Spark). El repositorio ocupa 1,2 GB e incluye los pesos en formato MLX con cuantizacion afín de 4, 6 y 8 bits (group_size=64).

El interes de esta publicacion es la ingenieria de despliegue: ofrece una imagen lista para ejecutar el modelo en hardware de consumo y de borde sin necesidad de instalar PyTorch, vLLM o llama.cpp. Incluye una biblioteca Metal nativa (lfm3.metallib, 195 KB para Apple9 y 207 KB para Apple7/Apple8) y una biblioteca CUDA C-ABI precompilada (librunbare_lfm3_cuda.so, 1,1 MB) que no requiere invocar nvcc en tiempo de compilacion.

La relevancia actual es doble: por un lado, demuestra que un modelo hibrido de 1,7B puede ejecutarse con 1,08 GiB de RAM en un Mac o en un DGX Spark; por otro, sirve como referencia de como empaquetar modelos de Liquid AI para despliegues de baja latencia y sin dependencias pesadas. La licencia de los pesos es la LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-hibrida: 13x ShortConv + 6x Full GQA + 5x Sliding-Window Attention (Lfm3ForCausalLM) |
| Parametros totales | 1,7B (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX afín group_size=64 en 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | MLX (cuantizacion afín); librerias nativas Metal y CUDA |
| Dimension del modelo (D) | 2048 |
| Dimension FFN | 7680 |
| RAM en inferencia | 1,08 GiB |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base es una variante hibrida propietaria de Liquid AI: 13 capas ShortConv (convoluciones de corto alcance), 6 capas Full GQA (Grouped Query Attention completa) y 5 capas de Sliding-Window Attention, con dimension oculta D=2048 y FFN de 7680. Esta combinacion busca reducir el coste computacional del attention clasico manteniendo capacidad de modelado de secuencias largas, algo caracteristico de la familia LFM de Liquid AI.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del paquete runbare no las detalla. La innovacion destacable de esta publicacion no esta en el entrenamiento sino en el empaquetado: kernels Metal 3.1 nativos con tipo bfloat, seleccion automatica de metallib segun la generacion de Apple Silicon (Apple9 para M3/M4, Apple7/Apple8 para M1/M2), una biblioteca CUDA compilada para Blackwell sm_121 con Tensor Cores BF16 de cuBLAS, y un protocolo IPC por socket Unix (bare-engine-v1) que permite hablar con el motor sin frameworks intermedios.

## Capacidades

- Generacion de texto autoregresiva mediante el motor bare-engine-v1.
- Decodificacion especulativa (speculative verify) con lotes B=4 y B=8, segun los benchmarks publicados.
- Inferencia en Apple Silicon (M1, M2, M3, M4) mediante Metal.
- Inferencia en NVIDIA Blackwell (sm_121) mediante CUDA, orientada a DGX Spark.
- Cuantizacion seleccionable en 4, 6 y 8 bits (MLX afín).
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Despliegue local en Mac para asistentes personales: el modelo cabe en 1,08 GiB de RAM y arranca en menos de un segundo (893 ms en M3), lo que permite tener un asistente siempre disponible en el portatil sin depender de la nube.
- Prototipado rapido en Apple Silicon: gracias a la seleccion automatica de metallib y a la compilacion con swiftc -O, un desarrollador puede integrar el motor en una app macOS sin instalar PyTorch.
- Inferencia de borde en DGX Spark: con 8.785 tok/s de prefill y 154,9 tok/s de decode, es adecuado para tareas interactivas en un dispositivo de borde con GPU Blackwell.
- Servicio de generacion de texto de baja latencia: el decode a 6,45 ms/token en DGX Spark permite construir un endpoint HTTP con tiempos de respuesta por debajo de 200 ms para respuestas cortas.
- Evaluacion comparativa de cuantizaciones: al incluir pesos en 4, 6 y 8 bits, sirve para medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.
- Educacion e investigacion: el codigo abierto del host (engines/lfm3/metal/ y engines/lfm3/cuda/) permite estudiar como se implementa un motor de inferencia nativo para arquitecturas hibridas.
- Decodificacion especulativa en produccion: los ceilings de 548 tok/s (B=4) y 673 tok/s (B=8) en DGX Spark hacen viable usar verificacion especulativa en pipelines de generacion con requisitos de throughput.

## Benchmarks y rendimiento

Los unicos datos publicados son los del paquete runbare, medidos sobre el modelo LFM3-1.7B cuantizado:

| Metrica | Apple M3 (100 GB/s) | NVIDIA DGX Spark GB10 (273 GB/s, sm_121) |
|---|---:|---:|
| Arranque en frio (1,08 GiB) | 893 ms | 772 ms |
| Prefill (T=512) | 931,2 tok/s (550 ms) | 8.785,4 tok/s (58,3 ms) |
| Decode plano (B=1) | 68,1 tok/s (14,68 ms/tok) | 154,9 tok/s (6,45 ms/tok) |
| Verificacion especulativa (B=4) | 19,67 ms (techo 203 tok/s) | 7,29 ms (techo 548 tok/s) |
| Verificacion especulativa (B=8) | 32,87 ms (techo 243 tok/s) | 11,89 ms (techo 673 tok/s) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- RAM de inferencia: 1,08 GiB con los pesos cuantizados incluidos.
- Apple Silicon: M1, M2 (metallib Apple7/Apple8) y M3, M4 (metallib Apple9, Metal 3.1 nativo con bfloat).
- NVIDIA: GPU Blackwell con compute capability sm_121 (DGX Spark GB10); requiere cuBLAS con Tensor Cores BF16.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y en GPUs NVIDIA Blackwell compatibles con sm_121; no se mencionan otras arquitecturas NVIDIA.
- Despliegue: motor propio bare-engine-v1 sobre socket Unix; no usa vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 14,68 ms/token en M3 y 6,45 ms/token en DGX Spark en decode plano.
- Throughput: 68,1 tok/s (M3) y 154,9 tok/s (DGX Spark) en decode B=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| runbare-lfm3-1.7b | 1,7B | no disponible | LFM Open License v1.0 | Hugging Face (13 descargas) |
| Liquid AI LFM3-1.7B (original) | 1,7B | no disponible | LFM Open License v1.0 | pesos originales de Liquid AI |
| Alternativas de ~1-2B (p. ej. Qwen, Llama) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de calidad para comparar con otras alternativas; la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Es un paquete de inferencia, no un modelo nuevo: la calidad depende enteramente del LFM3-1.7B original de Liquid AI.
- Solo soporta plataformas concretas: Apple Silicon (Metal) y NVIDIA Blackwell sm_121; no hay soporte documentado para GPUs NVIDIA anteriores ni para CPU x86.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE incluido.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma en la informacion proporcionada.
- El repositorio tiene muy poca traccion (13 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento continuo.
- El uso de kernels nativos compilados implica que la portabilidad a otras plataformas requiere trabajo adicional.
- No se ofrecen garantias de calidad ni benchmarks de tareas downstream.

## Enlaces

- Hugging Face: https://huggingface.co/tlpinney/runbare-lfm3-1.7b
- Modelo base Liquid AI LFM3-1.7B: no disponible en la informacion proporcionada
- Paper, blog o demo del paquete runbare: no disponible en la informacion proporcionada
- Repositorio del motor bare-engine-v1: no disponible en la informacion proporcionada
