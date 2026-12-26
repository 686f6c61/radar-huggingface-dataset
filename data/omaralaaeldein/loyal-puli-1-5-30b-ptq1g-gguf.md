# OmarAlaaeldein/Loyal-Puli-1.5-30B-PTQ1G-GGUF

## Resumen

Loyal-Puli-1.5-30B-PTQ1G-GGUF es una cuantización ternaria extrema del modelo Loyal-Puli-1.5-30B de LoyalAI, publicada por OmarAlaaeldein. Repackea los pesos ternarios del formato oficial TQ1_G (tipo GGML 144) al formato PTQ1_G (tipo GGML 146), manteniendo exactamente la misma tasa de 1,8125 bits por peso (29 bytes por cada 128 pesos) pero habilitando su ejecución en GPU NVIDIA mediante kernels CUDA implementados en un fork de PrismML de llama.cpp. El modelo base tiene 27.875.486.208 parámetros (aproximadamente 27,9 mil millones) y una arquitectura tipo Muse Glimmer con 52 capas, de las cuales 13 usan atención completa y 39 usan ventana deslizante de 2048 tokens.

La relevancia de esta versión radica en que, hasta la fecha, los kernels oficiales de TQ1_G solo funcionaban en CPU y Apple Metal; esta cuantización permite desplegar un modelo de casi 28 mil millones de parámetros en una GPU de consumo de 8 GB de VRAM (RTX 3070 Laptop), alcanzando ~41 tokens por segundo en decodificación y soportando ventanas de contexto de hasta 131.072 tokens con caché KV cuantizada en q4_0. El repositorio ocupa 7,6 GB e incluye el parche, el conversor y el script de compilación necesarios para reproducir el entorno.

Se trata de un artefacto técnico muy especializado, orientado a desarrolladores que quieran experimentar con inferencia de modelos ternarios de gran tamaño en hardware CUDA limitado. No es un modelo nuevo entrenado desde cero, sino una cuantización post-entrenamiento (PTQ) con verificación bit-exacta frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención completa y ventana deslizante (52 capas: 13 full attention + 39 sliding window de 2048); pesos ternarios en el modelo base |
| Parametros totales | 27.875.486.208 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE; no disponible en la información) |
| Longitud de contexto | Hasta 131.072 tokens con caché KV q4_0 en 8 GB VRAM; 65.536 con q8_0; contexto nativo completo mencionado como 131.072 |
| Tipos de cuantizacion | PTQ1_G (1,8125 bpw, tipo GGML 146, 29 B / 128 pesos) para pesos ternarios; Q4_1 en token_embd/output; Q8_0 en attn_k/attn_v; F32/F16 en normales, escalas y matrices Hadamard; caché KV en q4_0, q8_0 o f16 |
| Idiomas soportados | No disponible |
| Licencia | no-anthropic-license-v1.0 (licencia "other" con LICENSE-NAL.txt) |
| Formato de pesos | GGUF (contenedor llama.cpp); también safetensors del modelo base disponible en LoyalAI/Loyal-Puli-1.5-30B |

## Arquitectura y entrenamiento

El modelo base Loyal-Puli-1.5-30B utiliza una arquitectura de transformer con 52 capas que combinan atención completa (13 capas) y atención con ventana deslizante de 2048 tokens (39 capas), patrón habitual en modelos que buscan equilibrar contexto largo con coste computacional. La cuantización PTQ1_G convierte los 312 tensores ternarios (6 por capa × 52 capas) a bloques de 29 bytes con 128 pesos: 24 bytes de trits (qs), 2 bytes de índice base-3 (qh), 2 bytes con ocho ganancias de 2 bits (g) en el rango {0,62; 0,86; 1,12; 1,48} una por cada 16 pesos, y 1 byte de escala logarítmica (s) con código 2^((s-128)/24). El resto de tensores (1.203 en total: normas, escalas, matrices Hadamard F16 y embeddings Q4_1) se preservan byte a byte del original.

La innovación técnica del repack radica en rediseñar el formato binario para que sea compatible con kernels CUDA de PrismML: decodificación con kernel `mmvq` planar-transpuesto fusionado con `in_scale`, FWHT y `out_scale` fusionados, y prefill con tensor cores `m16n8k16` en modo split-16 para Ampere, sin memoria de desescalado de pesos. El modelo original de Loyal fue entrenado con pesos ternarios (TQ1_G), pero la información proporcionada no detalla el dataset, número de tokens ni si hubo RLHF/DPO. No se indica innovación de entrenamiento adicional; la contribución principal de este repo es la ingeniería de runtime y el repack bit-exacto.

## Capacidades

- Generación de texto conversacional: el modelo está orientado a diálogo multi-turno.
- Tool use / function calling: etiquetado explícitamente con el tag `tool-use`.
- Razonamiento (reasoning): existente según los tags del autor y la base.
- Razonamiento multi-paso y uso en agentes: compatible con los tags `reasoning` y `tool-use`, aunque la model card no detalla capacidades de agente explícitas.
- Idiomas: la información disponible no lista idiomas soportados; hay que consultar la model card del modelo base.
- Capacidades especiales: soporte de ventana de contexto larga (hasta 131.072 tokens) gracias a la combinación de atención parcial y caché KV cuantizada; ejecución en CUDA mediante kernels específicos para PTQ1_G.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Atención al cliente automatizada de contexto largo: con hasta 131.072 tokens de ventana mediante caché KV q4_0, puede mantener conversaciones con historiales extensos o documentos adjuntos sin truncar. Es adecuado por la combinación de contexto amplio y footprint reducido (7,2 GB de VRAM).
- Asistente de código con tool calling en CI/CD: el tag `tool-use` y el pipeline `text-generation` permiten integrarlo como asistente en pipelines que invocan herramientas externas; su binario GGUF se despliega con llama.cpp en servidores modestos.
- Despliegue en estaciones de trabajo con RTX 3070/4060 de 8 GB: 41 t/s de decodificación medidos en RTX 3070 Laptop demuestran velocidad suficiente para prototipos interactivos de un modelo de casi 28B en hardware de consumo.
- Experimentación en inferencia ternaria: este repo es el punto de partida para reproducir y evaluar kernels CUDA de pesos ternarios, con comparación de perplejidad y KL frente al TQ1_G oficial en CPU (KLD media 0,000273 con KV f16).
- Servidores de herramientas con presupuesto de memoria estricto: la combinación PTQ1_G + token_embd en CPU (`-ot token_embd=CPU`) permite liberar ~800 MiB de VRAM y ejecutar el modelo en GPUs de 8 GB con contexto de 64k o 131k; útil para servicios de chat internos de baja concurrencia.
- Investigación en cuantización post-entrenamiento: los scripts `tq1g_to_ptq1g.py` y el patch permiten reproducir bit-exactamente el repack (24.986.517.504 pesos verificados) y servir como base para nuevas metodologías PTQ.

## Benchmarks y rendimiento

Datos medidos por el autor en RTX 3070 Laptop GPU (8 GB VRAM, SM86), CUDA 12.9, Windows 11, commit `3ec6b61`, con `llama-bench -ngl 99 -ot token_embd=CPU -lm none -fa on -b 2048 -ub 512 -t 4 -r 3`:

| KV cache | Contexto máximo en 8 GB | VRAM pico | pp512 | pp2048 | tg128 |
|---|---:|---:|---:|---:|---:|
| q4_0 | 131.072 | 7.235 MiB | 467,16 ± 0,53 t/s | 456,91 ± 1,02 t/s | 41,10 ± 0,10 t/s |
| q8_0 | 65.536 | ~7.232 MiB | 459,75 ± 0,38 t/s | 450,04 ± 0,91 t/s | 40,51 ± 0,08 t/s |

Verificación de perplejidad en wikitext-2 (2.048 tokens) frente al TQ1_G oficial en CPU (llama.cpp b13449):

| Build / KV | PPL media | PPL ref | Corr | KLD media | KLD mediana | KLD max | Top-1 igual |
|---|---:|---:|---:|---:|---:|---:|---:|
| PTQ1_G CUDA, f16 KV | 7,4217 | 7,4043 | 99,96% | 0,000273 | 0,000123 | 0,0203 | 99,314% |
| PTQ1_G CUDA, q8_0 KV | 7,4326 | 7,4043 | 99,96% | 0,000250 | 0,000144 | 0,0091 | 99,608% |
| PTQ1_G CUDA, q4_0 KV | 7,6181 | 7,4043 | 99,75% | 0,011158 | 0,006210 | 0,4050 | 95,784% |

Verificación de fidelidad: 312 de 312 tensores ternarios (24.986.517.504 pesos) verificados bit-exactos; 1.203 tensores no ternarios copiados byte a byte; coincidencia greedy de 48 tokens carácter a carácter con el build CPU oficial; `test-backend-ops` con `MUL_MAT -p ptq1_g` 28/28 aprobados y `GET_ROWS -p ptq1_g` 1/1 aprobado. No hay resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 6.436,7 MiB para pesos CUDA (52 capas), más 495,5 MiB de caché KV q4_0 a 131.072 tokens, más 302,7 MiB de buffer de cómputo con `ub=512`; el embedding de tokens (~802 MiB) queda en RAM con `-ot token_embd=CPU`. Total en GPU: ~7,2 GB de VRAM.
- GPU recomendadas: RTX 3070 Laptop (medido), y en general GPUs NVIDIA Ampere o superior con al menos 8 GB. No se detallan mediciones en A100, H100 u otras.
- Cabe en GPU de consumo: sí, en RTX 3070 Laptop 8 GB (SM86) con KV q4_0 o q8_0. No se declara compatibilidad con GPUs de menos de 8 GB.
- Opciones de despliegue: llama.cpp (fork `OmarAlaaeldein/llama.cpp`, rama `ptq1_g-muse-glimmer`) con CUDA; PR de PrismML (#556) aún no fusionado; el llama.cpp stock no puede cargar PTQ1_G. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput medidos: 41,10 t/s de decodificación (tg128) y 467,16 t/s de prefill (pp512) con KV q4_0 en RTX 3070 Laptop; 40,51 y 459,75 respectivamente con KV q8_0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (medido/declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Loyal-Puli-1.5-30B-PTQ1G-GGUF | GGUF ternario 1,8125 bpw (PTQ1_G) | 27.875.486.208 | hasta 131.072 en 8 GB (KV q4_0) | ~41 t/s decodificación en RTX 3070 Laptop; PPL 7,42 en wikitext-2 | other (no-anthropic-license-v1.0) | Hugging Face; requiere fork de llama.cpp |
| LoyalAI/Loyal-Puli-1.5-30B-GGUF (TQ1_G) | GGUF ternario 1,8125 bpw (TQ1_G) | 27.875.486.208 | 131.072 (en hardware adecuado) | ~40,9 t/s en CPU del autor; kernels CPU y Apple Metal | other (según model card base) | Hugging Face; llama.cpp oficial con parche |
| LoyalAI/Loyal-Puli-1.5-30B (safetensors) | Pesos completos (formato base) | 27.875.486.208 | No disponible | No disponible | other | Hugging Face |
| Otros modelos GGUF ternarios de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos públicos en la información proporcionada para comparar con otros modelos ternarios de tamaño similar (por ejemplo, alternativas de 30B) en benchmarks estándar; la comparativa se limita al propio ecosistema Loyal Puli.

## Limitaciones y advertencias

- Requiere obligatoriamente un fork de llama.cpp (`OmarAlaaeldein/llama.cpp`, rama `ptq1_g-muse-glimmer`) o aplicar un parche sobre PrismML `llama.cpp:prism`; el llama.cpp mainline no carga PTQ1_G. Esto implica riesgo de mantenimiento: si el PR (#556) no se fusiona, habrá que mantener el fork.
- Verificación limitada: los benchmarks se han medido únicamente en RTX 3070 Laptop 8 GB con Windows 11; el rendimiento en A100, H100, RTX 4090 u otras GPUs no está documentado.
- Idiomas soportados no disponibles: no se detalla la cobertura lingüística del modelo base; para producción multilingüe hay que validar.
- Licencia restrictiva: se trata de una licencia propietaria ("no-anthropic-license-v1.0") con términos establecidos en LICENSE-NAL.txt; hay que revisar los términos antes de uso comercial y verificar cómo se aplica a esta cuantización derivada.
- Riesgo de alucinación: no hay estudios de seguridad o alucinación en la información proporcionada; al ser un modelo de 30B cuantizado agresivamente a 1,8125 bpw, se recomienda evaluación específica en dominio.
- El KLD medido con KV q4_0 sube a 0,011158 (frente a 0,000273 con f16), con un máximo de 0,4050 y 95,8% de coincidencia top-1: para tareas sensibles a la precisión conviene usar q8_0 o f16 KV aunque reduzca la ventana de contexto.
- Perplejidad del modelo base no se reporta en benchmarks estándar (MMLU, HumanEval, GSM8K), solo PPL en wikitext-2 (7,4043 en CPU de referencia), por lo que la calidad comparada con otros modelos no está evaluada públicamente.
- El estado del repositorio (0 descargas, 0 likes, actualizado en diciembre de 2026) sugiere un artefacto técnico reciente y sin validación por terceros; conviene verificar en entorno propio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OmarAlaaeldein/Loyal-Puli-1.5-30B-PTQ1G-GGUF
- Modelo base GGUF: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF
- Fork llama.cpp: https://github.com/OmarAlaaeldein/llama.cpp/tree/ptq1_g-muse-glimmer
- PR de PrismML: https://github.com/PrismML-Eng/llama.cpp/pull/556
- RFC en llama.cpp mainline: https://github.com/ggml-org/llama.cpp/issues/35906
- Web oficial de Loyal: https://loyal.ai
- Licencia: https://huggingface.co/OmarAlaaeldein/Loyal-Puli-1.5-30B-PTQ1G-GGUF/blob/main/LICENSE-NAL.txt
