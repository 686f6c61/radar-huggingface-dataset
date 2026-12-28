# xabarquti/Qwen2.5-3B-Instruct-zLLM

## Resumen

Qwen2.5-3B-Instruct-zLLM es un checkpoint cuantizado en un unico archivo del formato propietario `.zllm` v1, derivado del modelo instructivo Qwen2.5-3B-Instruct de Alibaba. Lo publica el usuario xabarquti y aplica una tuberia de cuantizacion sin QAT (zero-QAT) que combina SmoothQuant, una transformacion de Walsh-Hadamard por bloques de 128 (`H_128`) y GPTQ con codificacion bit-plane de 3 planos (`bp3`, unos 3,125 bits en las capas FFN), junto con atencion en INT4 con grupos de 32.

El objetivo es reducir el peso del modelo a 1.436 MiB (1,40 GiB) manteniendo una perplejidad de 12,46 en WikiText-2, solo 1,32 puntos por encima de la linea base en BF16 (11,14). Segun el autor, en una RTX 4050 de 6 GB alcanza 105,8 tok/s en decodificacion base y hasta 140,4 tok/s con decodificacion especulativa sin perdida usando un borrador de 0,5B.

Su interes practico reside en que permite ejecutar un modelo de 3B con calidad instructiva en GPU de gama de entrada y en CPU (25,1 tok/s en un i5-13420H), con una huella de VRAM de aproximadamente 1,4 GiB, mediante un runtime propio (`zllm-run`) disponible en GitHub bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen2.5-3B-Instruct, cuantizado con SmoothQuant + Walsh-Hadamard por bloques de 128 + GPTQ bit-plane (`bp3`) y atencion INT4 por grupos de 32 |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Bit-plane de 3 planos (~3,125 bits) en FFN; INT4 con grupos de 32 en atencion; activaciones GPU en punto flotante y CPU en `int8_g128` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.zllm` v1 (checkpoint de un solo archivo); tamano 1.436,09 MiB / 1,40 GiB |

## Arquitectura y entrenamiento

El modelo parte del checkpoint instructivo denso Qwen2.5-3B-Instruct y no se reentrena: la model card indica explicitamente "0 QAT". La cuantizacion se realiza en post-entrenamiento con una receta de tres etapas: SmoothQuant para redistribuir desequilibrios de magnitud entre activaciones y pesos, una transformacion de Walsh-Hadamard por bloques de 128 (`H_128`) para aplanar valores atipicos, y GPTQ con representacion bit-plane de 3 planos en las capas feed-forward. Las capas de atencion se cuantizan en INT4 con grupos de 32.

Destaca la inversion computacional del proceso: la conversion completa tarda 728,1 s (12,1 minutos) en una unica RTX 4050 de 6 GB, con un pico de VRAM de 2,18 GiB. El autor reporta ademas mejoras funcionales en el runtime, como decodificacion especulativa sin perdida con un borrador de 0,5B (`K=4`, 100 % bit-exact), prefill con Tensor Cores en bloques de 8 (356-456 tok/s) y activaciones CPU en `int8_g128`.

## Capacidades

- Generacion de texto conversacional en modo chat (`--chat`) con prompts multi-paso.
- Razonamiento de sentido comun y problemas aritmeticos basicos: la model card usa como ejemplo el clasico problema del bate y la pelota.
- Razonamiento multi-paso y respuesta a instrucciones heredados de Qwen2.5-3B-Instruct.
- Decodificacion especulativa sin perdida con un modelo borrador de 0,5B del mismo formato.
- Compatibilidad con los idiomas del modelo base: la model card no los enumera, por lo que no se detallan aqui.
- Capacidad de servirse en GPU (CUDA) y en CPU desde el mismo archivo `.zllm`.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Despliegue en portatiles y equipos de consumo con GPU de 6 GB: el checkpoint cabe en 1,40 GiB de VRAM, de modo que puede ejecutarse en una RTX 4050 o inferior sin desplazar otras aplicaciones, con 105,8 tok/s.
- Asistentes conversacionales locales sin conexion: el runtime incluye modo chat y el modelo base esta ajustado para instrucciones, lo que sirve para prototipos de chatbots de baja latencia en equipos personales.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece PPL comparadas (12,46 frente a 11,14 en BF16) y metricas de velocidad que permiten reproducir estudios de calidad-cuantizacion en un lab de recursos limitados.
- Analisis de datos y generacion de texto en CPU: 25,1 tok/s en un i5-13420H lo hace viable para procesamiento por lotes de resumenes o extraccion en servidores sin GPU.
- Decodificacion especulativa en produccion ligera: combinado con el borrador de 0,5B y `--draft-k 4`, alcanza hasta 140,4 tok/s con correccion bit-exacta, util cuando se necesita baja latencia interactiva.
- Formacion y demostraciones de cuantizacion bit-plane: el formato `.zllm` y su conversor permiten ilustrar mecanismos como Walsh-Hadamard y GPTQ en talleres y cursos sin necesidad de infraestructura de QAT.
- Inferencia edge con presupuesto de memoria minimo: los 1.728 MiB de VRAM totales con borrador y los 1.434 MiB en modo base se ajustan a entornos de memoria restringida donde el GGUF Q4_K_M de 3B resulta menos economico.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia | Diferencia |
|---|---|---|---|
| Perplejidad WikiText-2 (64x512, no solapado) | 12,46 | BF16 baseline 11,1407 | +1,32 |
| Perplejidad WikiText-2 con activacion GPU FP | 12,4566 | - | - |
| Perplejidad WikiText-2 con activacion CPU `int8_g128` | 12,4553 | - | - |
| Decodificacion RTX 4050 (K=1, 1.434 MiB VRAM) | 105,8 tok/s | llama.cpp Q4_K_M 82,8 tok/s; Q3_K_M 97,4 tok/s | +27,7 % / +8,6 % |
| Decodificacion especulativa sin perdida (borrador 0,5B, K=4, 1.728 MiB) | 98,6 - 140,4 tok/s, 100 % bit-exact | - | - |
| Prefill con Tensor Core chunk-8 | 356 - 456 tok/s | - | - |
| Decodificacion en CPU i5-13420H (12 hilos) | 25,1 tok/s | llama.cpp Q4_K_M 21,8 tok/s | +15,0 % |
| Tiempo de conversion | 728,1 s (12,1 min), pico 2,18 GiB VRAM en RTX 4050 | - | - |

Los datos proceden de la model card del autor; no hay evaluaciones de benchmarks tipo MMLU, HumanEval o GSM8K publicadas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: ~1,40 GiB en modo base (K=1) y ~1,73 GiB con decodificacion especulativa activada.
- GPU compatibles: CUDA (RTX 4050 de 6 GB es la referencia de medidas del autor); al ocupar menos de 2 GiB, cualquier GPU NVIDIA reciente con al menos 4 GB de VRAM podria ejecutarlo, aunque no se han publicado mediciones en otras tarjetas.
- Equipo de conversion: 1x RTX 4050 de 6 GB con 2,18 GiB de pico, sin requerir QAT.
- CPU: 25,1 tok/s en un Intel i5-13420H con 12 hilos; no se reportan datos en otras CPUs.
- Despliegue: runtime propio `zllm-run` (repositorio zllm, compilacion con `make build`), con soporte `--gpu`, `--lm-tiles`, `--pin-tokens`, `--draft` y `--draft-k`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 356-456 tok/s con Tensor Cores chunk-8; decodificacion de 105,8 a 140,4 tok/s segun uso de borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamaño/quant | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Instruct-zLLM (`bp3`) | 3B | no disponible | 1,40 GiB, bit-plane 3 (~3,125 b) | Apache 2.0 | Hugging Face + runtime zllm |
| Qwen2.5-3B-Instruct (original) | 3B | no disponible en la ficha | ~6 GiB en BF16 | Apache 2.0 | Hugging Face y ecosistema Qwen |
| Qwen2.5-3B-Instruct en GGUF Q4_K_M | 3B | no disponible | ~2 GiB | Apache 2.0 (derivada) | llama.cpp, Ollama |
| Qwen2.5-3B-Instruct en GGUF Q3_K_M | 3B | no disponible | ~1,7 GiB | Apache 2.0 (derivada) | llama.cpp, Ollama |

Los datos comparativos de velocidad provienen de la model card: 82,8 tok/s (Q4_K_M) y 97,4 tok/s (Q3_K_M) frente a 105,8 tok/s del checkpoint `.zllm`. Otros formatos de cuantizacion comparables con misma calidad no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida medible: +1,32 de perplejidad frente al modelo base en BF16, lo que puede afectar tareas sensibles a precision.
- El formato `.zllm` es propietario y solo se ejecuta con el runtime `zllm` del mismo autor, lo que limita el ecosistema de herramientas disponibles (no hay soporte documentado en llama.cpp, vLLM u Ollama).
- El repositorio tiene 0 descargas y 0 likes, y la fecha de creacion es muy reciente; no existe validacion independiente del autor ni de terceros.
- No se documentan en la model card: contexto maximo, idiomas soportados, sesgos conocidos, evaluaciones de seguridad ni probabilidad de alucinacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-3B-Instruct y del runtime `zllm` antes de produccion.
- La decodificacion especulativa tiene un rango de rendimiento amplio (98,6-140,4 tok/s), lo que indica variabilidad segun la carga y el borrador.
- No hay datos de latencia en edge, en servidores con otras GPUs ni con cuantizacion dinamica en CPU.
- Se recomienda comprobar el repositorio `MuhammadSadiyev/zllm` para confirmar mantenimiento y compatibilidad antes de adoptar el formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xabarquti/Qwen2.5-3B-Instruct-zLLM
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio del runtime zLLM: https://github.com/MuhammadSadiyev/zllm
- Mismo linaje, 0.5B (borrador): https://huggingface.co/xabarquti/Qwen2.5-0.5B-Instruct-zLLM
- Mismo linaje, 1.5B: https://huggingface.co/xabarquti/Qwen2.5-1.5B-Instruct-zLLM
- Mismo linaje, 7B: https://huggingface.co/xabarquti/Qwen2.5-7B-Instruct-zLLM
- Checkpoint directo del archivo: https://huggingface.co/xabarquti/Qwen2.5-3B-Instruct-zLLM/resolve/main/qwen2.5-3b-h128-gptq-bp3.zllm
