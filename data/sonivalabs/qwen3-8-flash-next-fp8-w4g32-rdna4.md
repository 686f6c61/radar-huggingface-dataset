# sonivalabs/Qwen3.8-Flash-Next-FP8-W4G32-RDNA4

## Resumen

Qwen3.8-Flash-Next-FP8-W4G32-RDNA4 es una compilación cuantizada del checkpoint oficial Qwen/Qwen3.8-Flash-Next (revisión BF16 `812d96e10a0dd82b69d749e68693698cf6c36daa`, 131 shards y 360 GB), publicada por Soniva Labs el 9 de diciembre de 2026. Se trata de un transformer Mixture-of-Experts (MoE) de 72.101.511.059 parámetros totales según los metadatos del Hub, con 512 expertos enrutados por capa y un drafter MTP (multi-token prediction) incluido, además de una torre visual.

La particularidad de este build es su esquema de cuantización mixto diseñado para GPUs AMD de arquitectura RDNA4 (`gfx1201`, p. ej. Radeon AI PRO R9700): el trunk denso se mantiene en FP8 E4M3 con una escala float32 por fila, mientras que los expertos enrutados pasan a INT4 W4A16 con grupos de 32 elementos y zero point 8, con escalas almacenadas en BF16. Los componentes sensibles —router, `shared_expert_gate`, experto compartido, normas, conv taps, `A_log`, `dt_bias`, embeddings, `lm_head`, el mixer final, los tensores densos del drafter MTP y la torre visual— permanecen en BF16.

Es relevante porque documenta un camino poco habitual: cuantización profunda de un MoE de 72B para ejecutarse en un nodo de 4× Radeon AI PRO R9700 (22,34 GB de VRAM por tarjeta con TP4) mediante el runtime open source `soniva-infer` (Apache-2.0), con métricas de precisión, latencia y throughput publicadas frente a un baseline FP8/g128. Aun así, el proyecto tiene solo 84 descargas y 0 likes, y no cuenta con verificación independiente en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 512 expertos enrutados por capa, drafter MTP y torre visual |
| Parametros totales | 72.101.511.059 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el runtime se ha probado hasta 128K tokens) |
| Tipos de cuantizacion | Trunk denso FP8 E4M3 (escala float32 por fila); expertos enrutados INT4 W4A16 g32 (grupo 32, zero point 8, escalas BF16); PLE en F8_E4M3 con escala global única; router, experto compartido, normas, embeddings, `lm_head`, drafter denso y torre visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (tamaño del repo: 128,3 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un MoE denso-en-trunk que conserva bloques de atención con mecanismo flash y mixers de hiper-conexión, más capas con mecanismo GDN (Gated Delta Network, deducido de los kernels `SONIVA_GDN_REG` del runtime). Los expertos enrutados se cuantizan de forma agresiva (INT4 g32) porque concentran la mayor parte del peso, mientras que el trunk denso se mantiene en FP8 para preservar el rendimiento de los kernels de 2 operaciones/byte: según la model card, un trunk denso g32 resultaba ALU-bound (~12 ops/byte de desempaquetado de nibbles), más lento que FP8 y con una coseno de capa de 0,998 frente a 0,9997 en FP8.

El empaquetado de los expertos usa `weight_packed` en I32 con forma [N, K/8] (un uint4 cada 32 elementos de K) y `weight_scale` en BF16 con forma [N, K/32]. El nibble n se decodifica como `(n - 8) * scale`, y los pesos se redondean contra la escala redondeada a BF16, de modo que la desquantización es exacta respecto al valor almacenado. El coste del g32 frente al g128 INT4 previo es de 4,5 bpw frente a 4,125 bpw (+1,24 GB por tarjeta de VRAM), a cambio de una fidelidad mejor (coseno de pesos 0,9953 frente a 0,9925).

No se proporciona información sobre los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO o REF). Todas las cifras de entrenamiento y ajuste del modelo base quedan como no disponibles.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: evaluado con GSM8K (`exact_match,flexible-extract`, n=400) con resultado 0,905.
- Generación de código: la model card recoge ventanas de benchmark de "code" con 132-185 tok/s y una ventana de repetición distinta a la de chat.
- Torre visual incluida en el checkpoint: la model card menciona que la torre visual se mantiene en BF16, aunque no detalla capacidades multimodales concretas (no disponible).
- Inferencia especulativa: incluye un drafter MTP cuyos tensores densos se mantienen en BF16; el throughput depende de la tasa de aceptación del drafter.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no listados en el Hub).
- Pensamiento extendido (thinking mode): no disponible.

## Casos de uso

- Servicio de chat conversacional en infraestructura AMD RDNA4: el checkpoint está pensado para el motor `engine_fp8s` en TP4 con 4× Radeon AI PRO R9700 (22,34 GB de VRAM por tarjeta) y el runtime `soniva-infer`, con 151-189 tok/s en ventanas de 32 a 128 tokens nuevos.
- Evaluación de cuantización MoE en producción: sirve como referencia reproducible para comparar esquemas FP8-dense + INT4-g32 frente a FP8/g128 con las métricas de coseno de pesos y de capa documentadas (0,99961 mín. en denso, 0,98983 mín. en expertos).
- Razonamiento matemático automatizado: el modelo alcanza 0,905 en GSM8K (n=400), utilizable en pipelines de resolución de problemas aritméticos con verificación posterior.
- Despliegue de modelos de 72B en nodos modestos: con el reparto TP4 el modelo cabe en 4 tarjetas de 32 GB, ahorrando el coste de un nodo de GPU de centro de datos.
- Prefill de contexto largo (hasta 128K): con `soniva-infer` v0.5.1 el TTFT en frío es de 2,129 s a 4K, 32,606 s a 64K y 69,607 s a 128K, lo que permite cargas de resumen y análisis de documentos extensos.
- Experimentación con decodificación especulativa (MTP): útil para estudiar cómo la tasa de aceptación del drafter afecta al throughput sin cambiar el tiempo por ronda (16,1-16,3 ms/ronda).
- Plataforma de referencia para desarrollo de kernels HIP/ROCm: los repositorios de kernels (GDN, GEMM, MoE down, flash-attention split-KV, P×V) sirven como base para optimizaciones en `gfx1201`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| GSM8K (`exact_match,flexible-extract`, n=400) | 0,905 (baseline 0,910, tolerancia 0,025) |
| Coseno de peor capa frente a un oráculo numpy BF16 (capas 0-3, posiciones 1-19) | 0,998730 (0,996537 incluyendo la posición 0, outlier de PLE en frío) |
| Peor coseno por capa | 0,99961 / 0,99915 / 0,99885 / 0,99873 |
| Coseno de pesos frente a BF16 | Denso: 0,99961 mín. / 0,99972 media; Expertos: 0,98983 mín. / 0,99525 media |
| VERIFYCHK M=4 frente a M=1 argmax | 0 diferencias en 7 rondas |
| Tiempo por ronda (`engine_fp8s`, 4× R9700, HIP Graphs) | 16,1-16,3 ms/ronda en seis ventanas de 32-128 tokens |
| Throughput en ventanas de chat (32→128 tokens nuevos) | 151-189 tok/s (código: 132-185 tok/s) |
| Tiempo por ronda frente al baseline FP8/g128 (32 tokens) | +0,07 ms (chat), +0,09 ms (código) |
| Onset de repetición a 128 tokens | Chat: token 44 (baseline 43); código: token 59 (baseline 52) |
| VRAM por tarjeta (TP4, 4× 32 GB) | 22,34 GB |
| TTFT en frío 4K (v0.5.1) | 2,129 s (−34,2 % frente a 3,238 s en v0.4.2) |
| TTFT en frío 64K (v0.5.1) | 32,606 s (−39,3 % frente a 53,692 s) |
| TTFT en frío 128K (v0.5.1) | 69,607 s (−41,7 % frente a 119,475 s) |
| P×V en flash-attention (standalone, 64K) | 36,9 → 70,2 TFLOPS |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, etc.) en la información disponible. Las cifras anteriores son resultados del build cuantizado medidos por el autor del checkpoint, no verificaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,34 GB por tarjeta en un nodo TP4 de 4× 32 GB (88 GB efectivos en el nodo).
- GPU recomendadas: 4× AMD Radeon AI PRO R9700 (`gfx1201`, ROCm 7.2.4, HIP Graphs), arquitectura objetivo del build.
- Compatibilidad con GPU de consumo: no disponible; el checkpoint está orientado a RDNA4 y requiere adaptation de kernels HIP específicos de `gfx1201`.
- Opciones de despliegue: runtime `soniva-infer` (Apache-2.0) con Docker (base ROCm 7.2.4) o compilación desde fuente con `hipcc --offload-arch=gfx1201`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados.
- Latencia y throughput estimados: 16,1-16,3 ms por ronda de decodificación; 151-189 tok/s en chat (32→128 tokens nuevos).
- Nota de runtime: las filas densas se shardean por rank en tiempo de carga y los ficheros contienen el modelo completo sin shardear.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8-W4G32-RDNA4 (este) | 72,1B (metadatos Hub) | no disponible (probado hasta 128K) | FP8 denso + INT4 g32 MoE + BF16 mixto | qwen-community-license-1.0 | 4× Radeon AI PRO R9700 (TP4, 88 GB) |
| Qwen/Qwen3.8-Flash-Next (base BF16) | no disponible (checkpoint 360 GB / 131 shards) | no disponible | BF16 | licencia Qwen (no disponible en detalle) | Checkpoint BF16 de 360 GB; requiere nodo de centro de datos |
| Build FP8/g128 bloqueado de Soniva Labs | mismo modelo base | no disponible | FP8 + INT4 g128 | qwen-community-license-1.0 | 4× Radeon AI PRO R9700; 4,125 bpw frente a 4,5 bpw del build g32, es decir, ~1,24 GB menos por tarjeta |

No se dispone de otros modelos comparables (de tamaño y tarea equivalentes y sobre arquitectura AMD) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Alucinación: no hay evaluación de veracidad ni de tasa de alucinación; el onset de repetición detectado por el autor es a partir del token 44 en chat y 59 en código dentro de ventanas de 128 tokens, lo que indica riesgo de degeneración en generaciones largas.
- Contexto e idioma: no se especifica la longitud de contexto oficial ni los idiomas soportados; la validación empírica cubre hasta 128K tokens.
- Licencia: la licencia `qwen-community-license-1.0` (etiquetada como `other`) impone restricciones que no se detallan en la información disponible; hay que revisar `LICENSE` antes de uso comercial.
- Hardware restringido: este checkpoint está orientado únicamente a RDNA4/`gfx1201` con `soniva-infer`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni con GPUs NVIDIA.
- Verificación limitada: las métricas de coseno se calculan sobre las capas 0-3 y posiciones 1-19 frente a un oráculo numpy del BF16, no sobre la inferencia completa; el resto de cifras provienen del propio autor y no han sido replicadas de forma independiente.
- Popularidad mínima: 84 descargas y 0 likes en el Hub; el ecosistema de usuarios es muy reducido y el soporte técnico no está garantizado.
- Dependencias frágiles: el build asume ROCm 7.2.4, HIP Graphs y flags de entorno de `soniva-infer` v0.5.1; las kernel optimizaciones de prefill no afectan a decode.

## Enlaces

- Hugging Face: https://huggingface.co/sonivalabs/Qwen3.8-Flash-Next-FP8-W4G32-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime `soniva-infer`: https://github.com/sonivalabs/soniva-infer
- Publicación de resultados y benchmark del build: https://sonivalabs.ai
