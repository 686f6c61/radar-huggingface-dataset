# precisit/Dory2.0-4B-MLX-Mixed-6.80bpw

## Resumen

Dory2.0-4B-MLX-Mixed-6.80bpw es una cuantizacion de precision mixta en formato MLX del modelo NVIDIA Nemotron Labs Dory2.0-4B (BF16), publicada por el usuario precisit. El modelo base es un hibrido con arquitectura de transformer recurrente en bucle (*looped transformer*): 14 capas de entrada, 24 capas recurrentes compartidas que se ejecutan entre 1 y 4 veces por token (`k = 1..4`) y 14 capas de salida, con atencion GQA sin posiciones (NoPE), mecanismo Gated DeltaProduct con Householder-3 y MLP con activacion `relu²`. Cuenta con aproximadamente 4.116 millones de parametros y una ventana de contexto que la model card no detalla de forma explicita.

La principal aportacion de esta variante es la cuantizacion consciente del bucle (SegKGB v2.5, con `k = 4`) y precision mixta: calibra los 263 modulos cuantizables reproduciendo exactamente el prefijo de multiples bucles para evitar que el error de cuantizacion se componga de forma recursiva en el nucleo recurrente, que se visita 4 veces por token. El resultado son 3.499.952.768 bytes de pesos (6,80 bits efectivos por peso, 3,26 GiB), con una divergencia KL media a 16K tokens de 0,00758 frente a BF16 y un 95,65 % de acuerdo top-1.

Es relevante porque demuestra que una cuantizacion nativa para Apple Silicon puede igualar el presupuesto de bytes de NVIDIA NVFP4 reduciendo la perdida de fidelidad en mas de un orden de magnitud (KLD 0,00758 frente a 0,03534 del NVFP4), mientras se carga directamente en `mlx-vlm` upstream en equipos Mac de 8 a 16 GB o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid looped transformer (14 capas de entrada → 24 capas recurrentes compartidas ejecutadas k=1..4 veces → 14 capas de salida; Householder-3 Gated DeltaProduct, NoPE GQA, MLP relu²) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card evalua fidelidad con prompts de 16.352 tokens) |
| Tipos de cuantizacion | Precision mixta MLX: 4-bit grupo 64, 6-bit grupo 64, 8-bit grupo 32 y 8-bit grupo 64; tensor others en BF16 (safetensors, 6,80 bpw efectivos) |
| Idiomas soportados | en |
| Licencia | OpenMDW-1.1 (otra) |
| Formato de pesos | safetensors MLX |

## Arquitectura y entrenamiento

El modelo base NVIDIA Nemotron Labs Dory2.0-4B es un transformer hibrido con nucleo recurrente en bucle: 24 capas compartidas se ejecutan repetidamente (`k = 1..4`) por token, lo que permite escalar de forma elastica la precision de razonamiento en inferencia sin anadir parametros. Incluye Gated DeltaProduct con transformaciones Householder-3, atencion GQA sin posiciones (NoPE) y MLP con `relu²`. La model card no detalla el dataset de entrenamiento, el numero de tokens ni si se empleo RLHF o DPO.

La variante MLX emplea la herramienta propietaria `smt` de Precisit (algoritmo SegKGB v2.5) para cuantizar los 263 modulos candidatos con calibracion a `k = 4` y reproduccion exacta del prefijo multi-bucle. Los 205 modulos sensibles de control/compuerta (`mixer.a_proj`, `mixer.b_proj`, `loop_conditioning.{adapter_gate,beta_head,gamma_head,gate_head}`, `loop_conditioner`, `loop_seam`, `state_update.proj`) y 306 tensores estructurales (conv1d de rango 3, RMSNorms, vectores 1D, sesgos) se conservan en BF16 sin tocar. La asignacion de bits usa programacion dinamica exacta GCD y busqueda minimax en 3 ejes. Las reparticiones por bloque quedan en 6,81 bpw (entrada, 1×), 6,76 bpw (recurrente, 4×) y 6,67 bpw (salida, 1×); el histograma final es `4@64`: 1, `6@64`: 118, `8@32`: 6, `8@64`: 138, con `embed_tokens = 4@64` y `lm_head = 6@64`.

## Capacidades

- Generacion de texto y conversacion multi-turno con etiqueta de pipeline `text-generation`.
- Razonamiento de precision ajustable en inferencia mediante el numero de bucles `k = 1..4`, sin cambios en los pesos.
- Soporte de codigo y matematicas en ingles (evaluado con dominios `en`, `code`, `math`, `recent2026` y `sv`).
- Capacidad multilingue limitada: la model card declara unico idioma `en`.
- Formato nativo compatible con `mlx-vlm >= 0.8.6` para ejecucion en Apple Silicon.
- No se documenta en la informacion disponible soporte de tool calling, function calling, modo thinking explicito, vision ni audio.

## Casos de uso

- Razonamiento en local en Apple Silicon: un desarrollador puede ejecutar el modelo en un Mac de 8 a 16 GB con un payload de 3,26 GiB y 4,64 GiB de RAM pico, algo inviable con el BF16 de 7,67 GiB.
- Evaluacion de trade-offs de cuantizacion: los datos publicados de KLD a 16K por dominio (`en` 0,00497, `code` 0,00453, `recent2026` 0,00666, `sv` 0,01416) permiten comparar directamente el impacto de la precision mixta frente a cuantizaciones uniformes de 4 bits.
- Servicio de generacion de texto para prompts cortos y medianos: con throughput de decodificacion de 30,8 tok/s a `k = 4` y 1.000 tok/s de prefill de 1.000 tokens en M5 Pro, es adecuado para tareas de asistencia interactiva local.
- Pipeline de agentes en dispositivos con memoria acotada: el modelo admite `k = 1..4` para reducir el coste de decodificacion cuando se requiere velocidad y subir a `k = 4` cuando se necesita maxima fidelidad de razonamiento.
- Investigacion sobre arquitecturas recurrentes en bucle: la variante permite reproducir estudios comparativos de precision mixta en una arquitectura que repite bloques compartidos por token.
- Evaluacion comparativa de formatos: puede usarse como referencia en benchmarks propios de KLD y acuerdo top-1 frente a cuantizaciones GGUF o NVFP4 del mismo modelo base.
- Modelo auxiliar de prototipos en Mac para aplicaciones Python con `mlx`/`mlx-vlm` antes de migrar a despliegue en GPU CUDA.

## Benchmarks y rendimiento

| Modelo | Payload | BPW eff. | KLD medio 16K | P99 KLD | Top-1 | Prefill 1K / Decode (k=4) | RAM pico |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dory2.0-4B-BF16 (referencia) | 7,67 GiB | 16,00 | 0,00000 | 0,0000 | 100,00 % | 961 / 15,7 tok/s | 8,76 GiB |
| Dory2.0-4B-4bit uniforme | 2,71 GiB | 5,65 | 0,08349 | 0,6866 | 85,55 % | 1004 / 36,3 tok/s | 4,08 GiB |
| NVIDIA NVFP4 (3,5 GB, dequant en memoria) | 3,26 GiB | 6,80 | 0,03534 | 0,3741 | 91,26 % | no nativo en mlx-vlm | no disponible |
| MLX Mixed 4,70 bpw | 2,25 GiB | 4,70 | 0,11036 | 0,9710 | 84,02 % | 978 / 40,6 tok/s | 3,67 GiB |
| MLX Mixed 5,65 bpw | 2,71 GiB | 5,65 | 0,03730 | 0,4011 | 90,87 % | 975 / 35,2 tok/s | 4,09 GiB |
| **MLX Mixed 6,80 bpw (este modelo)** | 3,26 GiB | 6,80 | **0,00758** | 0,0764 | 95,65 % | 1000 / 30,8 tok/s | 4,64 GiB |
| MLX Mixed 8,76 bpw | 4,20 GiB | 8,76 | 0,00141 | 0,0107 | 97,97 % | 1037 / 25,5 tok/s | 5,52 GiB |

Medido en Apple M5 Pro 64 GB con `mlx 0.33.0` y `mlx-vlm 0.8.6` (`prompt_tokens = 1078`, `max_tokens = 128`, `temperature = 0.0`, mediana de 3 ejecuciones). Fidelidad agregada a 16K: P50 KLD 0,00289, P99.9 0,3780, PPL 10,5973; por dominio, `en` 0,00497 (96,38 % top-1), `code` 0,00453 (97,48 %), `recent2026` 0,00666 (96,01 %), `sv` 0,01416 (92,71 %). Tokenizer con 20/20 identicos en round-trip.

## Requisitos de hardware

- VRAM/RAM pico reportados: 4,64 GiB en Apple M5 Pro con `k = 4` (4,08 GiB con 4-bit y 8,76 GiB con BF16).
- Tamano de pesos en disco: 3,5 GB de repositorio (payload exacto 3.499.952.768 bytes).
- GPU/SoC recomendados: se promociona para Apple Silicon en equipos Mac de 8 a 16 GB o superiores; no se ofrecen cifras para GPUs NVIDIA o Ampere/Hopper porque el formato es MLX.
- Cabe en GPU consumer: si, en Apple Silicon integrado con 8 GB o mas; en GPUs consumer NVIDIA no aplica en formato nativo MLX.
- Despliegue: `mlx-vlm >= 0.8.6` sobre `mlx 0.33.0` o superior. La model card no indica conversion a GGUF, Ollama, vLLM ni TGI.
- Latencia/throughput: en M5 Pro con `k = 4`, prefill 1.000 tok/s y decodificacion 30,8 tok/s; la tabla completa de `k = 1..16` queda truncada en la model card (solo aparece la fila de `k = 1` sin datos numericos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPW / tamano | Fidelidad | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|---|
| Dory2.0-4B-MLX-Mixed-6,80bpw | 4,116B | no disponible | 6,80 / 3,26 GiB | KLD 0,00758, top-1 95,65 % | OpenMDW-1.1 | Hugging Face, MLX |
| Dory2.0-4B-MLX-Mixed-5,65bpw | 4,116B | no disponible | 5,65 / 2,71 GiB | KLD 0,03730, top-1 90,87 % | OpenMDW-1.1 | Hugging Face, MLX |
| Dory2.0-4B-MLX-Mixed-8,76bpw | 4,116B | no disponible | 8,76 / 4,20 GiB | KLD 0,00141, top-1 97,97 % | OpenMDW-1.1 | Hugging Face, MLX |
| NVIDIA Dory2.0-4B-NVFP4 | 4,116B | no disponible | 6,80 / 3,26 GiB | KLD 0,03534, top-1 91,26 % | OpenMDW-1.1 | Requiere dequant en memoria, no nativo en mlx-vlm |
| NVIDIA Dory2.0-4B-BF16 | 4,116B | no disponible | 16,00 / 7,67 GiB | Referencia | OpenMDW-1.1 | Hugging Face, BF16 |

## Limitaciones y advertencias

- Idiomas: la model card solo declara `en`; el comportamiento en castellano u otros idiomas no esta documentado.
- Contexto: la longitud maxima de contexto no se especifica; las metricas de fidelidad se ofrecen a 16.352 tokens, pero eso no implica que ese sea el limite oficial.
- Precision: incluso a 6,80 bpw, existe una divergencia no trivial frente a BF16 (P99.9 KLD 0,3780), con especial deterioro en `sv` (top-1 92,71 %).
- Versatilidad: no se documenta soporte de tool calling, agentes, vision, audio ni modo thinking; cualquier uso en esos escenarios requeriria verificarlo manualmente.
- Portabilidad: los pesos estan en formato MLX y dependen de `mlx-vlm >= 0.8.6`; no hay conversion publicada a GGUF ni a formatos CUDA.
- Licencia OpenMDW-1.1: conviene revisar sus terminos antes de uso comercial, ya que la model card remite a la pagina oficial y no detalla restricciones.
- El modelo ha sido cuantizado por un tercero (`precisit`) y esta vinculado a una revision fija del modelo base (`d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be`); no esta validado por NVIDIA.
- La informacion disponible no incluye sesgos conocidos ni evaluaciones de datos de entrenamiento, por lo que no se puede valorar su comportamiento en dominios sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-6.80bpw
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Coleccion MLX SegKGB: https://huggingface.co/collections/precisit/dory20-4b-mlx-segkgb-6b2f543170350b9df507ec9f
- Variantes de la misma familia: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-4.70bpw, https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-5.65bpw, https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-8.76bpw
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
