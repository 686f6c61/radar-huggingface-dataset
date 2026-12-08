# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB es una cuantización extrema del modelo MoE Qwen/Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos por token) desarrollada por el usuario shinmegamiboson dentro del proyecto LookAtMyQuant. El objetivo es permitir la inferencia de un modelo de esta escala en dispositivos con un presupuesto de memoria de 8 GB, como un smartphone de gama alta o un portátil básico, mediante una división del checkpoint en pesos calientes residentes en RAM (3,5 GB de pico) y expertos enrutados fríos almacenados en flash (15,62 GB) que se leen bajo demanda con `os.pread`.

La innovación central es un esquema de offload selectivo con caché LRU de 256 MB para expertos fríos, junto con un router conmutable entre dos modos (`stock` y `fast`) que intercambian precisión por reducción de tráfico de E/S. El modo `stock` alcanza un 85,17% de precisión en un conjunto combinado de 263 ítems, mientras que `fast` reduce las lecturas de flash por token de 141,0 MB a 59,3 MB a costa de bajar al 74,90%.

El modelo se distribuye con el runtime propio LookAtMyQuant, que soporta Apple Silicon (MLX) y NVIDIA CUDA, y se acompaña de un drafter especulativo de 4 bits de 51,9 MB que acelera la decodificación en Apple Silicon. Es relevante ahora porque demuestra que un MoE de 35B puede ejecutarse en hardware móvil con latencias de decodificación de decenas de tokens por segundo, un hito práctico para el despliegue de LLM en el borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, 40 capas según ficheros `layer_00` a `layer_39`) |
| Parámetros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3.000 millones por token (MoE) |
| Longitud de contexto | no disponible (el conjunto de evaluación cubre 0–16K y multi-hop 8K–32K) |
| Tipos de cuantización | Destilación 2-bit con cola de 2–3 bits en expertos fríos; drafter especulativo de 4 bits; tablas n-gram/embedding de 100M tokens |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos calientes), binarios `.bin` alineados a 4.096 bytes (expertos fríos), `steering.safetensors`, `luts.safetensors` |
| Tamaño en disco | 18,56 GB total (15,62 GB en flash fría + pesos calientes) |
| RAM pico | 3,5 GB |
| Runtime | LookAtMyQuant (`trellis`), MLX y CUDA |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos. La cuantización LookAtMyQuant no reentrena el modelo desde cero, sino que parte de los pesos destilados de 2 bits del checkpoint de 11,4 GB y los reorganiza en una división caliente/frío: las proyecciones densas, la cabeza de salida y los expertos enrutados más frecuentes permanecen en RAM (2,90 GB de pesos calientes más routers conmutables), mientras que los expertos fríos se almacenan en ficheros `layer_XX_cold.bin` alineados a 4.096 bytes y se transmiten mediante `os.pread` con una caché LRU de 256 MB. El runtime mantiene además unos 0,45 GB para caché KV y overhead.

Las innovaciones técnicas incluyen una tabla n-gram/embedding de 100M tokens (7,07 GB) que se transmite desde flash sin ocupar RAM, con lecturas paralelas de 16 vías y fijación opcional de buckets calientes en RAM (`--ple-ram-mb`); una cola de precisión de 2–3 bits que recupera +6,4 puntos porcentuales en recall factual sobre PopQA+SimpleQA sin coste adicional de RAM; y dos conjuntos de routers destilados en `steering.safetensors` (modos `stock` y `fast`). El modo `stock` iguala la precisión del modelo destilado completo de 11,4 GB (85,17%), mientras que `fast` reduce el tráfico de flash por token 2,4 veces. Se incluye un drafter especulativo de 4 bits (51,9 MB) que logra 1,87 tokens por paso de verificación sin pérdida de precisión.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo matemáticas de competición y problemas de nivel MATH-500.
- Razonamiento científico de nivel graduado (evaluado en el conjunto Graduate Science).
- Razonamiento multi-hop sobre contextos largos (evaluado en 8K–32K).
- Recuperación factual (evaluada en PopQA y SimpleQA) mejorada por la cola de 2–3 bits.
- Modo de pensamiento (`thinking=True`) en la API Python del runtime.
- Decodificación especulativa opcional con drafter de 4 bits en Apple Silicon.
- Conmutación instantánea de router (`stock` / `fast`) para ajustar latencia y precisión.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Asistente matemático en dispositivo móvil: el modelo resuelve problemas de competición y ecuaciones lineales (por ejemplo, sistemas 3x+4y=31 y 5x-2y=17) con un 71,67% de precisión en modo `stock`, ejecutándose en 3,5 GB de RAM pico, lo que permite integrarlo en una app de smartphone sin depender de la nube.
- Tutor de ciencias en portátil de 8 GB: con un 68,75% de precisión en Graduate Science y lecturas de flash de 141 MB/token, puede desplegarse en un portátil básico para responder preguntas de física, química y biología con razonamiento paso a paso.
- Razonamiento sobre documentos largos en el borde: el conjunto de evaluación multi-hop 8K–32K alcanza un 100% en modo `stock`, lo que lo hace adecuado para resumir y conectar información en informes extensos sin salir del dispositivo.
- Recuperación factual asistida: la cola de 2–3 bits y la tabla n-gram mejoran el recall en PopQA+SimpleQA en +6,4 puntos, útil para sistemas de preguntas y respuestas sobre bases de conocimiento factual en entornos con RAM limitada.
- Despliegue en servidor con CUDA: en una H100 alcanza 157,0 tokens/s en modo `stock` y 163,0 en `fast` (medido por kernels de GPU más lecturas de flash solapadas), adecuado para servir un MoE de 35B con presupuesto de VRAM reducido frente a los 19,1 GB del checkpoint completo.
- Prototipado rápido en Apple Silicon: con un M5 Max y el drafter de 4 bits se alcanzan 61,5 tokens/s en `stock` y 74,8 en `fast`, lo que permite iterar en desarrollo local sin GPU dedicada.
- Evaluación de cuantizaciones extremas: el checkpoint sirve como banco de pruebas para investigar el equilibrio entre precisión, tráfico de E/S y latencia en esquemas de offload de expertos MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (conjunto combinado de 263 ítems):

| Router | Cold flash/token | Competition Math (60) | MATH-500 L5 (67) | Graduate Science (64) | Multi-Hop 8K–32K (72) | Combinado (263) | Divergencia 0–16K (nats/token) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `stock` (por defecto) | 141,0 MB | 71,67% | 97,01% | 68,75% | 100,00% | 85,17% | 0,0922 |
| `fast` | 59,3 MB | 55,00% | 95,52% | 46,88% | 97,22% | 74,90% | 0,1284 |

Velocidad de decodificación (un solo stream, bs=1, suma de kernels y lecturas solapadas):

| Router | H100 (tok/s) | Apple M5 Max (tok/s) | Apple M5 Max + drafter 4-bit (tok/s) |
|---|---:|---:|---:|
| `stock` | 157,0 | 60,4 | 61,5 |
| `fast` | 163,0 | 64,3 | 74,8 |

Comparativa de la línea LookAtMyQuant sobre Qwen4-35B-A3B:

| Release | RAM | Almacenamiento | Precisión combinada | Divergencia (nats/token) |
|---|---:|---:|---:|---:|
| 19,1 GB | 19,1 GB | 26,13 GB | 90,11% | 0,0206 |
| 14,7 GB | 14,7 GB | 21,69 GB | 88,59% | 0,0495 |
| 11,4 GB | 11,4 GB | 18,45 GB | 85,17% | 0,0922 |
| 5,3–13,5 GB split | 5,3 GB pico | 17,07 GB frío | 84,41% (sweetspot) / 88,59% (stock) | 0,0813 / 0,0495 |
| 3,5–10,6 GB (este repo) | 3,5 GB pico | 15,62 GB frío | 85,17% (stock) / 74,90% (fast) | 0,0922 / 0,1284 |
| Drafter 4-bit | 51,9 MB | 51,9 MB | Sin pérdida (1,87 tok/verificación) | 0,0000 |

## Requisitos de hardware

- VRAM/RAM de inferencia: 3,5 GB de pico en RAM (2,90 GB de pesos calientes + 0,256 GB de caché LRU + ~0,45 GB de caché KV y overhead).
- Almacenamiento: 18,56 GB en disco, de los cuales 15,62 GB son flash fría; se recomienda NVMe por el streaming de expertos.
- GPU recomendadas: NVIDIA H100 para máximo throughput (157–163 tok/s); Apple Silicon M5 Max para 60,4–74,8 tok/s; cualquier GPU CUDA compatible con el runtime LookAtMyQuant.
- Cabe en consumidor: sí, en un smartphone de 8 GB o un portátil de 8 GB de RAM, siempre que se disponga de almacenamiento flash rápido.
- Opciones de despliegue: runtime LookAtMyQuant (`lamq generate`, API Python `runtime_mlx.Runtime`), con soporte MLX y CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 157,0/163,0 tok/s en H100 (stock/fast); 60,4/64,3 tok/s en M5 Max; 61,5/74,8 tok/s en M5 Max con drafter. Medido como suma de kernels, no como throughput end-to-end de servidor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RAM pico | Precisión combinada | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Este checkpoint (3,5–10,6 GB) | 35B (3B activos) | no disponible | 3,5 GB | 85,17% (stock) | no disponible | Hugging Face, runtime LookAtMyQuant |
| LookAtMyQuant 11,4 GB | 35B (3B activos) | no disponible | 11,4 GB | 85,17% | no disponible | Hugging Face |
| LookAtMyQuant 19,1 GB | 35B (3B activos) | no disponible | 19,1 GB | 90,11% | no disponible | Hugging Face |
| LookAtMyQuant 5,3–13,5 GB split | 35B (3B activos) | no disponible | 5,3 GB | 84,41% / 88,59% | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos de otros autores (por ejemplo, otras cuantizaciones de Qwen4-35B-A3B) en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; el modelo base Qwen/Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- Solo inglés declarado; no hay soporte multilingüe confirmado.
- El modo `fast` degrada notablemente el rendimiento: cae del 85,17% al 74,90% combinado y del 68,75% al 46,88% en Graduate Science.
- La precisión depende del patrón de acceso a expertos; el tráfico de flash (141 MB/token en `stock`) exige almacenamiento NVMe rápido y puede degradarse en almacenamiento lento.
- La decodificación medida es por kernels de GPU y lecturas solapadas, no throughput end-to-end de servidor; las cifras reales en producción pueden ser inferiores.
- Riesgo de alucinación inherente al modelo base y agravado por la cuantización de 2 bits; la cola de 2–3 bits solo recupera +6,4 puntos en recall factual.
- La divergencia de next-token de 0,0922 nats/token (stock) indica desviación respecto al modelo original.
- Requiere el runtime propietario LookAtMyQuant; no es compatible con ecosistemas estándar como vLLM, llama.cpp u Ollama.
- Contexto máximo no documentado; las evaluaciones cubren hasta 32K pero no se garantiza estabilidad más allá.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint 11,4 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Checkpoint 19,1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Checkpoint 14,7 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Split 5,3–13,5 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Drafter 4-bit: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
