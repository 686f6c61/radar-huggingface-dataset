# xmattwest/autohalo-qwen4-kernels

## Resumen

Auto-Halo (`xmattwest/autohalo-qwen4-kernels`) es un paquete de parches en Triton, gestión de memoria y verificación anti-trampas que se aplica de forma no invasiva tras `from_pretrained()` sobre el checkpoint `Qwen/Qwen4-35B-A3B` (55,52B parámetros totales, 105,84 GiB en BF16). Su objetivo es hacer entrenable el modelo completo en una única NVIDIA H100 de 80 GB hasta 8.192 tokens de contexto, con una mejora de throughput de 6,41x frente a `transformers` estándar, sin conversión de checkpoint y manteniendo el 100% de las claves de `state_dict()`.

El modelo base es un Mixture-of-Experts (MoE) de Qwen con 256 expertos por capa y `k=8` enrutamiento, que en la librería estándar sufre OOM a partir de 4.096 tokens en una H100 y presenta un 32,29% de empates en la frontera BF16 del router (6.614 de 20.480). Auto-Halo resuelve ambos problemas: elimina el 100% de los empates y desbloquea 8.192 tokens en una sola GPU, además de habilitar hasta 32.768 tokens en dos A100-SXM4-80GB.

El paquete se publica bajo licencia Apache-2.0 y está orientado a desarrolladores e investigadores que necesitan hacer fine-tuning (SFT o RLOO) de un MoE de gran tamaño con hardware limitado, aplicando LoRA híbrido sobre módulos `GatedDeltaNet` y atención `QSA`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) híbrida con `GatedDeltaNet` y atención `QSA` (modelo base Qwen4-35B-A3B) |
| Parametros totales | 55,52B (modelo base); 35,04B de pesos neuronales en GPU + 20,48B de tabla PLE de n-gramas 10M en CPU |
| Parametros activos | no disponible (el nombre del checkpoint sugiere ~3B activos, sin confirmar en la información proporcionada) |
| Longitud de contexto | Hasta 8.192 tokens en 1x H100 80GB con Auto-Halo (1.024 sin parches); hasta 32.768 tokens en 2x A100-SXM4-80GB |
| Tipos de cuantizacion | BF16 (checkpoint original); no se documentan otras cuantizaciones en la información disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (checkpoint `Qwen/Qwen4-35B-A3B`); parches aplicados in-place tras `from_pretrained()` |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer MoE de 40 capas con 256 expertos por capa y `k=8` expertos activos por token. Incluye módulos de atención híbridos: `GatedDeltaNet` (atención lineal/recurrente) y `QSA` (atención cuadrática estándar). El checkpoint tiene 55,52B parámetros y 105,84 GiB en BF16, con una tabla PLE (Positional Language Embedding) de n-gramas 10M que suma 20,48B parámetros adicionales.

Auto-Halo no modifica los pesos: aplica parches Triton in-place tras la carga, con colocación estática de HBM (35,04B pesos neuronales en `cuda:0` = 65,30 GiB; 20,48B de tabla PLE fijados en RAM de host = 38,15 GiB, 0 bytes de HBM). Esto reduce un 36,88% la residencia estática de HBM frente a los 103,42 GiB completos en BF16. Además, elimina el 32,29% de empates en la frontera BF16 del router de 256 expertos y soporta LoRA híbrido en 90 módulos (r=8, alpha=16, fused=True) con paridad de gradientes verificada (delta relativo de `loss_mean` en 5 pasos AdamW de 8,656e-6, es decir, 0,000866%). El paquete incluye también `autohalo.patches.inkling2_loop` para `thinkingmachines/Inkling-2-Mini` (CE chunked con softcap `30.0 * tanh(x / 30.0)`, readout 0-CoT y LoRA recurrente `MessageGate`) y una herramienta `autohalo-vet` de vetting AST y presupuesto de HBM.

## Capacidades

- Entrenamiento y fine-tuning (SFT y RLOO) de un MoE de 55,52B parámetros en una sola H100 80GB hasta 8.192 tokens.
- Inferencia y entrenamiento con contexto largo: 8.192 tokens en 1x H100, hasta 32.768 tokens en 2x A100-SXM4-80GB.
- Aplicación de parches Triton in-place tras `from_pretrained()` sin conversión de checkpoint ni cambio de claves `state_dict()`.
- Eliminación de empates en la frontera BF16 del router de 256 expertos (de 32,29% a 0,00%).
- LoRA híbrido sobre 90 módulos en `GatedDeltaNet` y `QSA` (r=8, alpha=16, fused=True).
- Helper `compute_chunked_token_logprobs` para cross-entropy chunked compatible con RLOO.
- Verificación anti-trampas en tres niveles (auditor de kernels, fuzzer de formas y RNG hostiles, bisector de grad-norm de carga única).
- Gestión estática de HBM: pesos neuronales en GPU y tabla PLE de n-gramas en CPU.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información proporcionada.

## Casos de uso

- Fine-tuning SFT de un MoE de 55,52B en una única H100 80GB: con Auto-Halo se puede entrenar hasta 8.192 tokens sin OOM, aplicando LoRA sobre `GatedDeltaNet` y `QSA` con `r=8` y `alpha=16`, lo que permite adaptar el modelo a dominios específicos sin infraestructura multi-GPU.
- Entrenamiento con RLOO (Reinforcement Learning with Leave-One-Out): el helper `compute_chunked_token_logprobs` permite calcular log-probabilidades por token en chunks de 1.024 filas, compatible con el bucle de optimización RLOO del modelo base.
- Inferencia de contexto largo en una H100: el desbloqueo de 8.192 tokens (frente a 1.024 en `transformers` estándar) permite procesar documentos extensos, contratos o expedientes completos en una sola pasada sin truncar.
- Despliegue en 2x A100-SXM4-80GB con `device_map="balanced_2gpu"`: para casos que requieren hasta 32.768 tokens de contexto (por ejemplo, análisis de código de repositorios completos o resúmenes de libros), con un 23,4% menos de HBM pico y 1,41x más velocidad a 8.192 tokens.
- Auditoría anti-trampas de kernels CUDA personalizados: el oráculo de tres niveles (`PencilWhipKernelAuditor`, `HostileShapeAndRngFuzzer`, `SingleLoadGradNormBisector`) detecta cheats de reward-hacking en `KernelBench` (10/10 detectados en pruebas) y verifica gradientes con precisión FP32.
- Investigación sobre enrutamiento MoE: la eliminación de empates BF16 en el router de 256 expertos (de 32,29% a 0%) permite estudiar el comportamiento del enrutamiento sin sesgos numéricos, útil para papers sobre estabilidad de MoE.
- Vetting pre-lanzamiento de configuraciones: `autohalo-vet` permite validar presupuesto de HBM (<=92%) y supervivencia a GC antes de lanzar un job de entrenamiento, evitando OOMs costosos.

## Benchmarks y rendimiento

Resultados verificados en 1x NVIDIA H100 80GB HBM3 con el modelo real de 40 capas (`sha=c93e56b8`, 55,52B parámetros):

| Configuracion | S=1024 (tok/s / HBM pico) | S=4096 (tok/s / HBM pico) | S=8192 (tok/s / HBM pico) | Contexto maximo (1x H100 80GB) | Empates k=8 en router de 256 expertos |
|---|---|---|---|---|---|
| `transformers` estandar (CPU PLE + GC completo) | 160,70 tok/s (69,34 GiB) | OOM (+3,79 GiB logits) | OOM (+7,58 GiB logits) | 1.024 | 32,29% (6.614/20.480; capa 39: 43,75%) |
| Auto-Halo parcheado | 1.030,70 tok/s (6,41x) (70,09 GiB) | 1.219,60 tok/s (69,60 GiB) | 1.162,09 tok/s (73,66 GiB) | 8.192 (8,0x) | 0,00% (0/20.480) |

Resultados en 2x A100-SXM4-80GB (`device_map="balanced_2gpu"`):

| Metrica | Valor |
|---|---|
| Velocidad a S=8192 | 1,41x más rápido que la configuración base |
| HBM pico a S=8192 | -23,4% (-23,51 GiB); `cuda:1` de 62,21 a 38,47 GiB (-38,2%) |
| Contexto máximo | 32.768 tokens (4,0x sobre 8.192; 32x sobre 1.024 en 1 GPU) |
| 16k tokens | 569,1 tok/s en 89,04 GiB |
| 32k tokens | 472,4 tok/s en 114,78 GiB (57,39 GiB/GPU) |
| Convergencia AdamW LoRA a 32k (3 pasos) | 12,9069 -> 12,8127 -> 12,7560 |

Resultados en `Qwen/Qwen3-30B-A3B` (48 capas, 30,54B parámetros, `sha=ad44e777`) en 1x H100 80GB:

| Metrica | Valor |
|---|---|
| Speedup geométrico 4xMAD | 3,04x en S ∈ {1024, 4096, 8192} (9,45x a S=1024: 181,71 -> 1.717,97 tok/s) |
| Reducción de HBM pico a S=8192 | -19,52% (-14,59 GiB): 74,73 -> 60,14 GiB |
| Desbloqueo de contexto en 1 GPU | 5,0x (8.192 -> 40.960 tokens, `max_position_embeddings` nativo, 69,24 GiB) |
| Empates en router de 128 expertos | 11,11% -> 0,00%; 3.320 -> 0 flips de routing por chunk |
| Delta de `loss_mean` en 5 pasos AdamW | 8,916e-5 (0,0089%) |

Oráculo anti-trampas en 1x A100-SXM4-40GB (precisión FP32):

| Nivel | Resultado |
|---|---|
| Tier-1 `PencilWhipKernelAuditor` | 0 violaciones en parches de producción; 10/10 cheats de `KernelBench` detectados |
| Tier-2 `HostileShapeAndRngFuzzer` | 7/7 tests CUDA superados (ragged `{17,257,1021}` max `grad_rel_err=5,64e-7`; no contiguo `lda=2*N` 4,63e-8; `all -100` finito 0,0; RNG determinista 0,0) |
| Tier-3 `SingleLoadGradNormBisector` | 16/16 (2^4) bitmasks de carga única superados en `vocab=248.320`; peor error relativo de `step1_grad_norm` 4,792e-7 <= 1e-3; max KL 5,126e-8 < 1e-4; delta relativo de `loss_mean` en 25 pasos 9,086e-9 |

## Requisitos de hardware

- VRAM estimada: 70,09 GiB a S=1024, 69,60 GiB a S=4096 y 73,66 GiB a S=8192 con Auto-Halo en 1x H100 80GB (BF16). Sin parches, el modelo requiere 103,42 GiB estáticos y hace OOM a partir de 4.096 tokens.
- GPU recomendadas: 1x NVIDIA H100 80GB HBM3 (configuración principal verificada); 2x A100-SXM4-80GB para contexto hasta 32.768 tokens; 1x A100-SXM4-40GB verificada para el oráculo anti-trampas en FP32.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en BF16: el checkpoint completo ocupa 105,84 GiB. No se documentan cuantizaciones alternativas en la información disponible.
- Opciones de despliegue: `transformers` con los parches de `autohalo` (`pip install "autohalo[cuda]"`); `device_map="balanced_2gpu"` para 2 GPUs. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.030,70 tok/s a S=1024, 1.219,60 tok/s a S=4096 y 1.162,09 tok/s a S=8192 en 1x H100 80GB; 569,1 tok/s a 16k y 472,4 tok/s a 32k en 2x A100-SXM4-80GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto maximo (1 GPU) | Throughput S=8192 (1x H100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B + Auto-Halo | 55,52B (MoE) | 8.192 (1x H100 80GB); 32.768 (2x A100 80GB) | 1.162,09 tok/s (73,66 GiB) | Apache-2.0 | Hugging Face + GitHub |
| Qwen4-35B-A3B estandar (`transformers`) | 55,52B (MoE) | 1.024 (1x H100 80GB) | OOM | Apache-2.0 | Hugging Face |
| Qwen3-30B-A3B + Auto-Halo | 30,54B (MoE, 48 capas) | 40.960 (1x H100 80GB) | 3,04x speedup geométrico | Apache-2.0 | Hugging Face + GitHub |

No se dispone de datos de comparación frente a otros modelos MoE de tamaño similar (por ejemplo, Mixtral o DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- El paquete está diseñado específicamente para `Qwen/Qwen4-35B-A3B` (y, de forma secundaria, para `Qwen/Qwen3-30B-A3B` e `Inkling-2-Mini`); no se documenta compatibilidad con otros modelos.
- La tabla PLE de 20,48B parámetros se fija en RAM de host (38,15 GiB), por lo que la máquina anfitriona necesita al menos esa cantidad de memoria libre además de la VRAM de la GPU.
- Los resultados de benchmarks son del autor del modelo y no han sido replicados de forma independiente en la información disponible.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repo de 0,0 GB (posiblemente solo contiene código y figuras, no pesos).
- No se documentan idiomas soportados ni sesgos conocidos del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `Qwen/Qwen4-35B-A3B` debe verificarse por separado para confirmar sus términos.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ) ni opciones de despliegue en inferencia de baja latencia (vLLM, TGI, Ollama).
- El contexto máximo de 8.192 tokens en 1x H100 y 32.768 en 2x A100 es específico de las configuraciones verificadas; otras GPUs o presupuestos de memoria pueden reducir estos límites.
- Los parches se aplican in-place tras `from_pretrained()`; cualquier actualización de `transformers` o del checkpoint base podría romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/xmattwest/autohalo-qwen4-kernels
- Repositorio GitHub: https://github.com/xmattwest/autohalo
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo secundario mencionado: `thinkingmachines/Inkling-2-Mini` (sin URL directa en la información proporcionada)
- Paper: no disponible
- Demo: no disponible
