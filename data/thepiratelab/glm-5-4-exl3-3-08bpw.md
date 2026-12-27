# thepiratelab/GLM-5.4-EXL3-3.08bpw

## Resumen

GLM-5.4-EXL3-3.08bpw es un pack de cuantización para servir el modelo GLM-5.4 de zai-org (753B de parámetros físicos, arquitectura MoE con 106 slots en bucle) desarrollado por thepiratelab. El paquete combina pesos MXFP8 y BF16 sin pérdida para las partes no enrutadas (MLA, densas y torre de visión) con cuantización EXL3 MUL1 pura en enteros de 3 a 4 bits por experto para el trunk MoE enrutado, alcanzando una media de 3,08 bits por peso.

El objetivo es permitir el despliegue de un modelo de 753B en configuraciones de 4× u 8× NVIDIA RTX PRO 6000 Blackwell (sm_120) con VRAM pura, sin offload a CPU, manteniendo una torre de visión BF16 sin pérdida y soportando hasta 3,08 millones de tokens de KV en caché en el modo pp2_reent. Se publica bajo licencia MIT y con receta y stack de serving asociados (vLLM-Moet).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformador con 106 slots en bucle (looped MoE), atención MLA, torre de visión multimodal BF16 |
| Parametros totales | 753B (físicos) |
| Parametros activos | no disponible |
| Longitud de contexto | no especificada en la información disponible; el pack soporta hasta 3.080.674 tokens de KV en VRAM pura en modo pp2_reent |
| Tipos de cuantizacion | EXL3 MUL1 en enteros mixtos K∈{3,4} por experto (routed trunk); MXFP8 byte-idéntico (MLA, densas, shared, MTP L78); BF16 sin pérdida (embed_tokens, lm_head, norms, loop_region_gate, 24 bloques visuales) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (shards por capa, index.json incluido) |

## Arquitectura y entrenamiento

El modelo base GLM-5.4 utiliza una arquitectura MoE en bucle con 106 slots y 753B de parámetros físicos, junto con atención MLA y una torre de visión multimodal de 24 bloques. La cuantización se realizó mediante una conversión EXL3 MUL1 calibrada en 109 pasos conscientes del bucle, partiendo de zai-org/GLM-5.4-BF16, con acumulación de Hessian dual (Ciclo 0 y Ciclo 1), `--moe_affinity_eps 0.01` y 262.144 filas de calibración muestreadas por capa.

El reparto de precisión es: 17.664 expertos enrutados a K=3 bits y 1.536 expertos de mayor sensibilidad dual a K=4 bits, con pesos adicionales (`loop_weight=2.0` en L26–53 y `tail_coda_weight=1.5` en L72–77). Las partes no enrutadas (`base/`, 30,54 GiB) mantienen MXFP8 byte-idéntico y BF16 sin pérdida; los expertos enrutados (`exl3/`, 260,75 GiB, 75 shards L3–L77) se compactan por capa. No se detallan datos de entrenamiento (número de tokens, composición del dataset ni uso de RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y razonamiento multistep (paridad verificada en QA, código Python, matemáticas con resultado 1060 y tool calling).
- Capacidades multimodales con torre de visión BF16 sin pérdida (verificación de forma/color y OCR matemático en BF16).
- Tool calling / function calling verificado en el gate de calidad.
- Manejo de contexto largo: needles de 32K y 131K superados; en el modo pp2_reent se soportan 2,94× contextos concurrentes de 1M sin offload a CPU.
- Decodificación especulativa compatible con draft model `Inferact/GLM-5.4-DFlash2` (K=3).
- Capacidades multilingües: no disponibles en la información proporcionada (el único dato es el throughput medido en prosa inglesa).

## Casos de uso

- Serving de un modelo de 753B en un nodo de 4× RTX PRO 6000: el pack permite desplegar el modelo completo en VRAM pura con 92,6–117,8 tok/s en un solo stream y 392–436 tok/s a 32 streams, sin necesidad de offload a CPU.
- Atención al cliente y RAG de contexto largo: con 334.753 tokens de KV en VRAM pura (4× PRO 6000) o 3.080.674 en 8× PRO 6000 modo pp2_reent, se pueden mantener sesiones concurrentes de gran contexto para documentos extensos y multi-turno.
- Asistentes con tool calling en pipelines de agentes: al superar el gate de verificación de tool call y razonamiento multistep, es adecuado para orquestación de funciones en backend de producción.
- Procesamiento documental multimodal con OCR matemático: la torre de visión BF16 sin pérdida permite tareas de extracción y verificación de ecuaciones e imágenes sin degradación de cuantización en la parte visual.
- Generación y revisión de código en producción: paridad verificada en código Python y tool call; la decodificación especulativa con DFlash2 K=3 mejora el throughput para cargas interactivas.
- Razonamiento matemático de propósito general: verificado en el gate de calidad con el resultado 1060; aprovechable en entornos de cálculo simbólico o tutoría.
- Infraestructura multi-nodo NUMA: con la topología DP2×TP4 en 8× PRO 6000 se obtiene escalado 2,00× exacto con tráfico cero entre NUMA, útil en despliegues de alto rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8G, etc.) en la información disponible. Los únicos datos de rendimiento son de serving:

| Configuracion | Streams | Tokens/s | Prefill frio | KV en VRAM | Latencia por paso |
|---|---|---|---|---|---|
| 4× PRO 6000 (`MODE=dp2_tp4`) | 1 | 92,6–117,8 | 2,74K tok/s | 334.753 (211.059 con vision) | 22,5 ms/step |
| 4× PRO 6000 (`MODE=dp2_tp4`) | 32 | 392–436 (727 en prosa EN) | — | — | no disponible |
| 8× PRO 6000 (`DP2 × TP4`) | 2 | 177–231 | 5,47K tok/s | 669.506 | no disponible |
| 8× PRO 6000 (`DP2 × TP4`) | 64 | 787–865 | — | — | no disponible |
| 8× PRO 6000 (`MODE=pp2_reent`, cut=42) | 1 | 101,6–122,1 | 4,19K tok/s | 3.080.674 | 19,9 ms/step |
| 8× PRO 6000 (`MODE=pp2_reent`) | 32 | 513–585 | — | — | no disponible |

## Requisitos de hardware

- VRAM estimada: el pack ocupa 291,3 GiB en disco (30,54 GiB `base/` + 260,75 GiB `exl3/`), por lo que la inferencia requiere repartir los pesos en varias GPU; no cabe en una sola consumer GPU.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (sm_120), 4× en modo `dp2_tp4` (92,6–117,8 tok/s single-stream) u 8× (177–231 tok/s a 2 streams; 3,08M KV en `pp2_reent`).
- Cabe en consumer GPU: no disponible o no viable; los tags y la receta apuntan exclusivamente a Blackwell sm_120 de datacenter/pro.
- Opciones de despliegue: stack vLLM-Moet (`kacper-daftcode/vLLM-Moet`), imagen Docker preconstruida `ghcr.io/kacper-daftcode/vllm-moet:glm54-exl3-r1`, recipe `recipes/glm54-exl3-4xpro6000.md` y script `docker/sm120/run-glm54-sm120.sh`.
- Latencia y throughput: 22,5 ms/step en 4× PRO 6000 y 19,9 ms/step en 8× modo `pp2_reent`; el draft model recomendado es `Inferact/GLM-5.4-DFlash2` con K=3.
- Nota NUMA: en 8× PRO 6000 `DP2 × TP4` se requiere asignación NUMA 0+1 para escalado 2,00× exacto con tráfico cruzado cero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| thepiratelab/GLM-5.4-EXL3-3.08bpw | 753B (106-slot looped MoE) | hasta 3,08M KV en VRAM pura (`pp2_reent`) | MIT | Hugging Face (0 descargas, 1 like) |
| zai-org/GLM-5.4 | 753B | no disponible | no disponible | modelo base en Hugging Face |
| zai-org/GLM-5.4-BF16 | 753B | no disponible | no disponible | usado como origen de la conversión |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización EXL3 a 3,08 bits por peso es agresiva en los expertos enrutados; el autor solo reporta paridad en 6 pruebas de calidad y 2 de visión, sin benchmarks públicos de precisión (MMLU, HumanEval, etc.) que permitan cuantificar la degradación frente al BF16.
- El pack está construido específicamente para NVIDIA Blackwell sm_120; no es desplegable en GPUs Ampere, Hopper ni consumer previas.
- Requiere 291,3 GiB de pesos en disco y reparto en 4 u 8 GPUs PRO 6000; no está pensado para entornos con menos VRAM.
- Riesgo de alucinación inherente a modelos de gran tamaño; no hay datos de calibración de seguridad ni de sesgos en la información disponible.
- Idiomas soportados no declarados; la documentación solo reporta throughput medido en prosa inglesa.
- La calidad se ha verificado únicamente con la stack vLLM-Moet y la imagen Docker proporcionadas; no hay evidencia de compatibilidad con llama.cpp, Ollama o TGI para este pack concreto.
- El modo `pp2_reent` y la cifra de 3,08M de tokens KV requieren exactamente 8 GPUs y la configuración `cut=42`; otros modos tienen límites de KV menores.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; se trata de un artefacto recién publicado (26 de diciembre de 2026) sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thepiratelab/GLM-5.4-EXL3-3.08bpw
- Modelo base: zai-org/GLM-5.4 (referenciado en la model card)
- Modelo base BF16: zai-org/GLM-5.4-BF16 (referenciado en la model card)
- Receta 4× PRO 6000: https://thepiratelab.com/recipes/glm54-exl3-4xpro6000
- Receta 8× PRO 6000: https://thepiratelab.com/recipes/glm54-exl3-8xpro6000
- Serving stack vLLM-Moet: https://github.com/kacper-daftcode/vLLM-Moet
- Draft model: `Inferact/GLM-5.4-DFlash2` (K=3)
- Imagen Docker: `ghcr.io/kacper-daftcode/vllm-moet:glm54-exl3-r1`
