# ScAGI/rattle-shared-prefix-kv-sm75

## Resumen

Rattle-CUDA Shared-Prefix Multi-Agent KV Engine (`sm_75`) es un componente de inferencia para modelos de lenguaje, no un modelo de pesos entrenado: implementa en CUDA nativo la arquitectura de reutilización de caché KV con prefijo compartido entre múltiples agentes, portada desde el proyecto `blood.cpp` al backend CUDA formalmente verificado de Rattle. Su propósito es ejecutar hasta 16 agentes concurrentes sobre un mismo prefijo de prompt en FP16 de solo lectura, aislando la continuación privada de cada agente en buffers de cola por agente no solapados.

La relevancia técnica está en el ahorro de memoria y ancho de banda: al sesgar la lectura del prefijo en un único bloque compartido y usar `mma.sync.aligned.m16n8k8` de Tensor Cores nativos de Turing (`sm_75`), el motor reduce la VRAM de caché KV de 7–13× frente a cachés duplicadas por agente. Todo se emite como PTX 7.5 puro (18 kernels, 153.991 bytes), sin operaciones de cómputo en PyTorch y sin `nvcc`/`ptxas` en tiempo de ejecución.

Los resultados verificados se miden sobre una RTX 2060 (6 GB VRAM, 30 SM), con formas de modelo Llama-3.2-1B/3B y Qwen3-8B, además de una generación real multi-agente con SmolLM2-135M-Instruct (96/96 tokens idénticos a la referencia FP32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor CUDA/PTX de atención con caché KV compartida por prefijo y colas privadas por agente; kernels PTX 7.5 para `sm_75` que implementan atención transformer estándar (GQA, FP16) con Tensor Cores `mma.sync.aligned.m16n8k8` |
| Parametros totales | No disponible (no es un modelo de pesos; es un runtime de inferencia) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible como límite fijado; evaluado con prefijos compartidos de hasta 4.096 tokens y colas de 64 tokens |
| Tipos de cuantizacion | Q4_0 con direccionamiento por grupos de 32 (soportado en el camino de decodificación completa de 28 capas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (carga modelos tipo `HuggingFaceTB/SmolLM2-135M-Instruct`; los artefactos propios son PTX y ELF nativo) |

## Arquitectura y entrenamiento

El motor no se entrena: es una implementación de inferencia. Su arquitectura se organiza en dos capas. La primera es un emisor de PTX 7.5 verificado formalmente (`ptx/emit_shared_kv_sm75_proved.rt`), que produce 18 kernels `sm_75` con guardas de escritura cero sobre buffers cortos (`cap < 153991 => 0`). La segunda son los contratos y teoremas en Rattle (`proofs/SharedPrefixKvBounds.antt`, `proofs/shared_prefix_kv.rt`), que demuestran disjunción de colas privadas entre agentes (`a1 < a2 => a1*S + off1 < a2*S + off2`), no solapamiento entre prefijo compartido y colas, cobertura de chunks del split-K, positividad estricta del denominador en la fusión `softmax` online y cotas de memoria compartida de 48 KiB y de Higham en binario32 (`gamma_128 <= 256u`). Los 8 mutantes adversariales de solidez fueron rechazados.

La innovación central es la lectura conjunta del prefijo (`M_CTA = 64`) combinada con GQA, reducciones por warp-shuffle y split-K, frente a una versión naive que replica la caché KV por agente. La ablación controlada compara ambos caminos con las mismas cargas `v4.u32` coalescidas, la misma memoria compartida y el mismo reutilizado de cabezas. Todos los kernels compilan con `0 B` de spills locales de registros; por ejemplo, `rgpu_shared_prefix_tc_f16_d128_m64` usa 128 registros y 8.192 B de memoria compartida.

## Capacidades

- Decodificación autoregresiva multi-agente: hasta 16 agentes concurrentes sobre un prefijo compartido de solo lectura.
- Aislamiento estricto de estado privado por agente: mutar la cola KV del agente 5 produce un delta de salida de `2.012e-1` en ese agente y `0.000e+00` bit-exacto en los otros 15; el SHA-256 del prefijo compartido permanece idéntico antes y después de la decodificación.
- Atención FP16 con GQA y Tensor Cores nativos de Turing (`mma.sync.aligned.m16n8k8`).
- Prefill único del prefijo compartido (ejemplo medido: 185,1 ms para 1.024 tokens) y paso de decodificación por agente.
- Decodificación completa de 28 capas en Q4_0 con agregación de rendimiento entre agentes.
- Ejecución sin operaciones de cómputo en PyTorch y sin invocaciones a `nvcc`/`ptxas` en tiempo de ejecución.
- Coincidencia codiciosa exacta con referencia PyTorch FP32 en el caso de prueba: 96/96 tokens (100,0 %).
- Tool calling, function calling, razonamiento multi-paso y capacidades multimodales: no disponibles (son responsabilidad del modelo servido, no de este motor).

## Casos de uso

- Servicio multi-agente con prompt de sistema compartido: N agentes atienden peticiones distintas usando el mismo prefijo de instrucciones y documentos. Con 16 agentes y prefijo de 3.072 tokens, la caché KV de atención pasa de 5.488 MiB a 448 MiB en forma Llama-3.2-3B, un factor de 12,2×.
- Despliegue en GPU de consumo: una RTX 2060 de 6 GB ejecuta 16 agentes con prefijo de 4.096 tokens y forma Llama-3.2-3B Q4_0 en 2.202 MiB de pico, mientras la variante naive directamente da OOM (>6 GB). Adecuado para demos, prototipos y entornos de desarrollo locales.
- Enrutamiento y clasificación por lotes con contexto largo idéntico: si todos los agentes comparten el mismo manual, base de conocimiento o esquema de herramientas, el coste de atención del prefijo se amortiza entre los 16 agentes y el throughput agregado llega a 410,0 tok/s con `B=16, P=1024`.
- Comparativa de respuestas de agentes sobre el mismo contexto: cada agente recibe una pregunta privada distinta y su cola KV queda aislada bit a bit, lo que permite evaluar variantes de prompting sobre un mismo prefijo sin contaminación cruzada.
- Integración en motores de inferencia CUDA personalizados: los 18 kernels PTX 7.5 se pueden JIT-compilar en cualquier GPU `sm_75` (Turing: T4, RTX 2060/2070/2080) sin toolchain de compilación en el nodo de servicio.
- Investigación en sistemas con verificación formal: los contratos Rattle permiten auditar invariantes de memoria (no aliasing, cotas de memoria compartida, positividad de denominadores) antes de desplegar el motor en producción.
- Optimización de memoria en GPU de borde: con forma Llama-3.2-1B (`32Q/8KV, D=64`), 16 agentes con prefijo de 3.072 tokens reducen la caché KV de 1.568 MiB a 128 MiB (12,2×), encajando en GPUs modestas o Jetson con `sm_75`.

## Benchmarks y rendimiento

Atención multi-agente con prefijo compartido (3 rondas aleatorizadas × 60 iteraciones cronometradas con eventos GPU, `T=64` de cola, RTX 2060 `sm_75`, 6 GB VRAM, 30 SM):

| Forma de modelo | Agentes `B` | Prefijo `P` | Rattle TC Shared | Rattle Naive | PyTorch SDPA (FP16 GQA) | Speedup vs Naive | Speedup vs PyTorch | KV VRAM (Shared vs Naive) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Llama-3.2-3B (`24Q/8KV, D=128`) | 8 | 3.072 | 0,129 ms | 0,437 ms | 0,903 ms | 3,38× | 6,98× | 392 vs 2.744 MiB (7,0×) |
| Llama-3.2-3B (`24Q/8KV, D=128`) | 16 | 3.072 | 0,192 ms | 0,914 ms | 1,632 ms | 4,76× | 8,50× | 448 vs 5.488 MiB (12,2×) |
| Llama-3.2-3B (`24Q/8KV, D=128`) | 16 | 4.096 | 0,281 ms | 1,222 ms | 2,125 ms | 4,35× | 7,56× | 560 vs 7.280 MiB (13,0×) |
| Qwen3-8B (`32Q/8KV, D=128`) | 16 | 3.072 | 0,231 ms | 1,075 ms | 2,101 ms | 4,65× | 9,09× | 576 vs 7.056 MiB (12,2×) |
| Llama-3.2-1B (`32Q/8KV, D=64`) | 16 | 3.072 | 0,152 ms | 0,763 ms | 1,921 ms | 5,04× | 12,68× | 128 vs 1.568 MiB (12,2×) |

Decodificación completa de 28 capas con forma Llama-3.2-3B en Q4_0 (PTX `sm_75` puro, 0 operaciones de cómputo en PyTorch):

| Configuración | Paso con prefijo compartido | Agregado (tok/s) | VRAM pico compartida | Paso naive independiente | VRAM estimada naive |
|---|---:|---:|---:|---:|---:|
| `B=8, P=1024` | 36,60 ms | 218,6 | 1.752 MiB | 40,40 ms (198,0 tok/s, 1,10×) | 2.469 MiB |
| `B=16, P=1024` | 39,02 ms | 410,0 | 1.835 MiB | 46,44 ms (344,5 tok/s, 1,19×) | 3.421 MiB |
| `B=8, P=3072` | 37,86 ms | 211,3 | 1.986 MiB | 48,24 ms (165,8 tok/s, 1,27×) | 4.261 MiB |
| `B=16, P=3072` | 41,22 ms | 388,2 | 2.061 MiB | OOM (>6 GB) | 7.057 MiB |
| `B=16, P=4096` | 43,03 ms | 371,8 | 2.202 MiB | OOM (>6 GB) | 8.849 MiB |

Generación real multi-agente con `HuggingFaceTB/SmolLM2-135M-Instruct` (30 capas, GQA `9Q/3KV, D=64`):

| Metrica | Valor |
|---|---|
| Agentes simultaneos | 16 |
| Prefijo compartido | 1.024 tokens (prefill único: 185,1 ms) |
| Paso de decodificación | 30,60 ms/step |
| Throughput agregado | 522,9 tok/s |
| Coincidencia codiciosa exacta vs referencia PyTorch FP32 | 96/96 tokens (100,0 %) |
| Delta de salida al mutar la cola KV del agente 5 | 2,012e-1 (agente 5); 0,000e+00 en los otros 15 |

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo servido y de la cuantización. Medido: 1.752–2.202 MiB de pico para una forma Llama-3.2-3B de 28 capas en Q4_0 con 8–16 agentes y prefijos de 1.024–4.096 tokens; 128 MiB de KV para forma Llama-3.2-1B con 16 agentes y 3.072 tokens de prefijo.
- GPU recomendadas: con los datos disponibles solo se ha validado sobre NVIDIA GeForce RTX 2060 (`sm_75`, 6 GB, 30 SM). Los kernels son específicos de PTX 7.5 para `sm_75`, por lo que el conjunto objetivo es Turing (T4, RTX 2060/2070/2080).
- Cabe en GPU de consumo: sí, en RTX 2060 de 6 GB, con los valores de VRAM indicados; la variante naive da OOM en los casos `B=16, P=3072` y `B=16, P=4096`, lo que marca el límite práctico de la aproximación sin prefijo compartido.
- Opciones de despliegue: ejecución JIT de PTX 7.5 sobre el driver CUDA de la GPU; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible. Requiere un runtime que invoque los kernels Rattle, sin `nvcc`/`ptxas` en tiempo de ejecución.
- Latencia y throughput estimados: 0,129–0,281 ms por operación de atención (según forma, `B` y `P`), 36,60–43,03 ms por paso de decodificación de 28 capas en Q4_0, y 522,9 tok/s agregados con 16 agentes en SmolLM2-135M-Instruct.
- Memoria compartida: los kernels `sm_75` se validan contra el límite de 48 KiB de shared memory; los teoremas Rattle incluyen esa cota.

## Comparativa con modelos similares

| Aspecto | Rattle Shared-Prefix KV (`sm_75`) | Rattle Naive (matched) | PyTorch SDPA (FP16 GQA) |
|---|---|---|---|
| Enfoque | Prefijo KV compartido con Tensor Cores `sm_75` (`M_CTA = 64`) | Caché KV duplicada por agente (`B_tile = 1`) | Atención estándar en FP16 con GQA |
| Agentes soportados | Hasta 16 concurrentes | Hasta 16, con duplicación de KV | Según implementación |
| Latencia, 16 agentes `P=3.072` (3B) | 0,192 ms | 0,914 ms | 1,632 ms |
| VRAM de caché KV, 16 agentes `P=3.072` (3B) | 448 MiB | 5.488 MiB | No disponible |
| Requiere `nvcc` en ejecución | No | No | No disponible |
| Verificación formal de invariantes | Sí (contratos y teoremas Rattle, 0 `--unproved`) | No disponible | No disponible |
| Licencia | No disponible | No disponible | No disponible |
| Disponibilidad de pesos | No aplica (motor) | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo entrenado: no tiene pesos, capacidades lingüísticas ni benchmarks tipo MMLU/HumanEval/GSM8K. Cualquier evaluacion de calidad depende del modelo que se le cargue (por ejemplo, SmolLM2-135M-Instruct).
- La información disponible solo valida el motor en una RTX 2060 con `sm_75` (6 GB, 30 SM). Los kernels son PTX 7.5 para `sm_75`; el comportamiento en Ampere, Ada o Hopper no está documentado.
- El rendimiento medido corresponde a formas de modelo concretas (Llama-3.2-1B/3B, Qwen3-8B y SmolLM2-135M-Instruct) y a configuraciones de `B` y `P` acotadas (hasta 16 agentes y prefijos de hasta 4.096 tokens). No hay datos para contextos mayores ni para más de 16 agentes.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni las condiciones de redistribución.
- La verificación formal cubre contratos matemáticos, invariantes de no solapamiento, positividad de denominadores de `softmax` en split-K, cotas de mosaico, memoria compartida y Higham, y la emisión exacta de PTX; no cubre la corrección semántica de los modelos servidos ni el comportamiento del driver CUDA.
- El aislamiento entre agentes depende de que se respeten las direcciones de cola privadas; la prueba documentada muestra delta bit-exacto nulo en los otros 15 agentes, pero las invariantes están verificadas sobre los contratos del emisor, no sobre cada despliegue.
- El hito de ``coincidencia exacta´´ (96/96 tokens) es una prueba codiciosa en un caso de 135M de parámetros; no garantiza equivalencia numérica en modelos mayores ni con muestreo no determinista.
- Riesgo de alucinación, sesgos e idiomas: no disponibles, al no ser un modelo de lenguaje en sí.
- Se menciona un requisito de memoria compartida de 48 KiB y una guarda de buffer corto (`cap < 153991 => 0`); un buffer de salida menor que el tamaño del binario PTX devuelve cero bytes emitidos, lo que hay que controlar en la integración.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/rattle-shared-prefix-kv-sm75
- Informe interactivo y explorador de benchmarks: https://opentransformers.dynv6.net/scagi-rattle-shared-kv/
- Espejos: https://sg1.opentransformers.dynv6.net/scagi-rattle-shared-kv/ · https://sg2.opentransformers.dynv6.net/scagi-rattle-shared-kv/ · https://zqx.lat/scagi-rattle-shared-kv/
- Rama de GitHub: https://github.com/Marxist-Leninist/rattle/tree/experiments/gpu-shared-prefix-kv-sm75-20261225
- Proyecto de origen (`blood.cpp`): https://github.com/Heman10x-NGU/blood.cpp
- Modelo usado en la prueba real: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
