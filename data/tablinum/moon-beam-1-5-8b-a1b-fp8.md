# tablinum/Moon-Beam-1.5-8B-A1B-FP8

## Resumen

Moon-Beam 1.5 (8B-A1B) es un modelo de lenguaje de mezcla de expertos (MoE) de pesos abiertos desarrollado por `tablinum`, con 7,89 mil millones de parámetros totales y aproximadamente 1.000 millones de parámetros activos por token. Se construye desde cero a partir de Moon-Beam 1.0 (`merged-r2`) y combina una arquitectura híbrida `bailing_hybrid` (18 capas KDA y 6 capas MLA, con 128 expertos enrutados top-8 más un experto compartido) con entrenamiento por SFT y DAPO/GRPO.

La versión que describe esta ficha es la cuantización FP8 Block-128 (`ue8m0`), un build de 8,43 GB que reproduce exactamente el layout de tensores de `inclusionAI/Ling-3.0-tiny-fp8` (9.018 tensores cuantizados, 265 mantenidos, 0 faltantes o extra). Está etiquetada como preview `GRPO-R3` de revisión privada, con mejoras medidas en longitud de razonamiento (31% menos tokens, 617 de mediana frente a 894) y en coste de cómputo de los modos Swarm y RalphLoop.

Es relevante ahora porque reduce el coste de inferencia de un MoE de 8B a una huella de memoria de 8,43 GB en FP8, con activaciones de ~1B por token, y porque publica todos los formatos (BF16, GGUF, MLX y FP8) del mismo checkpoint, lo que permite desplegarlo desde GPUs de centro de datos hasta Apple Silicon y GPUs de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida `bailing_hybrid` (18 capas KDA + 6 capas MLA, 128 expertos enrutados top-8 + 1 experto compartido) |
| Parámetros totales | 7.893.392.800 (7,89B) |
| Parámetros activos | ~1B por token (A1B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 Block-128 (`ue8m0`); el ecosistema del modelo además ofrece BF16, GGUF (Q8_0 a 1-bit curado) y MLX 4b/8b |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8 Block-128) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida MoE con 24 capas en total: 18 capas KDA (atención con decaimiento por clave, de tipo lineal) y 6 capas MLA (atención latente multi-cabeza). El bloque de expertos tiene 128 expertos enrutados con top-8 activos por token más un experto compartido, lo que fija la activación en torno a 1.000 millones de parámetros sobre un total de 7,89 mil millones. Esta configuración reduce el coste de memoria por token respecto a un modelo denso de tamaño equivalente.

El entrenamiento parte de Moon-Beam 1.0 (`merged-r2`, 5,4003 de deriva base) y pasa por SFT (`ScopeA` y `SFT-W2`) y fases de optimización de preferencias con DAPO y GRPO. El checkpoint publicado corresponde a `GRPO-R3` (preview), con deriva de máxima violación de 0,58% respecto a la base. El repositorio incluye además un head de decodificación especulativa MTP (Layer-24, 0,55 GB) en los builds GGUF, y dos modos de inferencia propios del autor: RalphLoop (bucle de auto-revisión con etiquetas de razonamiento intrínsecas, 2K de contexto de auto-chequeo y 1 slot de KV-cache) y AdaptiveSwarm (enrutamiento multi-llamada con salida temprana del 69,2% y 2,925 llamadas de media).

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento (etiquetas think) y control de longitud de la cadena de pensamiento.
- Razonamiento matemático de competición (GSM8K, MATH-500, HMMT).
- Auto-revisión intrínseca (`RalphLoop`): el modelo verifica su propia respuesta antes de devolverla, con un 89,7% de recall de defectos a 2K de contexto de chequeo.
- Modo `AdaptiveSwarm`: generación de múltiples llamadas internas con salida temprana y enrutamiento adaptativo, orientado a tareas de razonamiento difíciles.
- Capacidad de decodificación especulativa mediante el head MTP Layer-24 presente en los builds GGUF.
- Soporte de tool calling / function calling: no disponible (no documentado en la información proporcionada).
- Capacidades de agente multi-paso: el bucle interno `RalphLoop` actúa como agentes con revisión iterativa, con las limitaciones propias de un modelo de 1B activos.
- Capacidades multilingües: solo inglés declarado.
- Visión y audio: no disponible.

## Casos de uso

- **Despliegue en GPU de consumo con cuantización FP8 o lower**: la versión FP8 Block-128 ocupa 8,43 GB, de modo que un único modelo cabe en GPUs con 12 GB o más (RTX 4080/4090, L40S) usando kernels FP8 compatibles, y en versiones GGUF Q4_K_M o curadas de 1 bit en GPUs con 8 GB o menos.
- **Razonamiento matemático con coste controlado**: para pipelines que resuelven problemas GSM8K/MATH-500 en lote, el modo single (69,78% en tareas held-out) con 617 tokens de mediana reduce el coste frente a modelos densos de 7-8B que suelen generar cadenas de pensamiento mucho más largas.
- **Verificación automática de respuestas (`RalphLoop`)**: integrado en un bucle de revisión, el modelo eleva su tasa de acierto de 67,5% a 76,7% en BF16 y de 39,3% a 51,8% en `LB3-IQ1_M-Healed`, lo que permite usarlo como verificador de bajo coste en pipelines de evaluación.
- **Serving con vLLM/TGI en producción**: al estar en FP8 Block-128 con layout compatible con `inclusionAI/Ling-3.0-tiny-fp8`, se puede servir con vLLM en GPUs A100/H100 con kernels FP8 y una huella de KV-cache reducida por la arquitectura híbrida (18 capas KDA + 6 MLA).
- **Apple Silicon local**: los builds MLX (4,93 GB en Beam Mix 4b/8b y 8,88 GB en 8-bit) permiten inferencia local en Macs con 16 GB o 24 GB de memoria unificada para prototipos y pruebas de razonamiento.
- **Investigación en arquitecturas MoE híbridas**: el modelo permite comparar KDA frente a MLA con ratios 18:6, y estudiar el efecto de la cuantización Block-128 ue8m0 en precisión de razonamiento mediante comparativas entre BF16, FP8, Q4_K_M y curas de 1 bit publicadas.
- **Decodificación especulativa con MTP**: usar el head Layer-24 de 0,55 GB junto con el modelo base en llama.cpp para acelerar la generación en tareas de razonamiento con cadenas largas.

## Benchmarks y rendimiento

Resultados del autor en tareas de razonamiento, con `T=1.0, top_p=0.95, top_k=20`, comparando Moon-Beam 1.0, la SFT y las distintas rondas GRPO. La tabla siguiente recoge exclusivamente los datos publicados en la model card; los resultados de MATH-500, AIME 24/26 y GPQA Diamond con RalphLoop y AdaptiveSwarm están pendientes de publicar.

| Checkpoint | Single (n=268) | Med Tok | Swarm (n=120) | Swarm FLOP | Ralph (n=120) | Ralph FLOP | W2-Hard (n=80) | MaxVio Drift |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Moon-Beam 1.0 (`merged-r2`) | 65,67% | 894 | 75,00% | 17,22T | — | — | — | base (5,4003) |
| Wave-1 SFT `ScopeA` | 71,27% | 676 | 77,50% | 13,72T | — | — | — | +0,30% |
| GRPO-R1 (`ScopeA → DAPO`) | 70,52% | 631 | 80,00% | 14,73T | 71,67% | 11,66T | 73,75% | +0,23% |
| GRPO-R2 (`SFT-W2 → DAPO`) | 69,78% | 620 | 76,67% | 13,74T | 75,83% | 10,77T | 77,50% | +0,55% |
| GRPO-R3 (esta preview) | 69,78% | 617 | 79,17% | 12,06T | 76,67% | 11,22T | 80,00% | +0,58% |

Auto-chequeo (`RalphLoop @ 2K`, 1 slot de KV-cache): tareas resueltas en primera respuesta y tras self-check en BF16 67,5% → 76,7%; Q4_K_M 66,1% → 78,6%; LB3-IQ2_XXS 50,0% → 62,5%; LB3-IQ1_M-Healed 39,3% → 51,8%; LB3-IQ1_S-Ultra-Healed 32,1% → 48,2%. Recall de defectos del self-check: 89,7%.

Benchmarks adicionales citados en las figuras de la model card: GSM8K 95,3%, MATH-500 85,2%, HMMT Feb 2025 52,5% (Moon-Beam 1.5) frente a GSM8K 95,5%, MATH-500 86,0%, HMMT Feb 2025 52,9% (Moon-Beam 1.0), diferencias dentro del ruido de muestreo.

## Requisitos de hardware

- **FP8 Block-128 (`ue8m0`)**: 8,43 GB de pesos. Inferencia cómoda con 12 GB de VRAM o más (RTX 4080/4090, L40S, A10) con kernels FP8, y con 16 GB para dejar margen de KV-cache.
- **BF16 completo**: 15,81 GB de pesos; requiere 24 GB de VRAM (RTX 3090/4090 con margen limitado, A100 40GB/80GB, H100).
- **GGUF**: rango de 2,57 GB a 15,80 GB según la cuantización (`Q8_0` → `LB3-IQ1_S-Ultra-Healed`); el build `Q4_K_M` y los curados de 1 bit caben en GPUs de 8 GB o en Apple Silicon con 16 GB de memoria unificada.
- **MLX**: 4,93 GB (Beam Mix 4b/8b) y 8,88 GB (8-bit) para Apple Silicon; requieren 16 GB o 24 GB de memoria unificada.
- **Opciones de despliegue**: compatible con llama.cpp/Ollama (GGUF + MTP + `tablinum.json`), vLLM/TGI (FP8 con layout compatible con Ling-3.0-tiny-fp8), y MLX para Apple Silicon.
- **Latencia y throughput**: no disponible en la información proporcionada (solo se reportan FLOPs de los modos Swarm y RalphLoop).
- **Rendimiento con self-check y Swarm**: el número de llamadas internas es 2,925 de media en Swarm y la salida temprana alcanza el 69,2%; el coste de RalphLoop es ~11,22T FLOPs frente a 12,06T FLOPs de Swarm.

## Comparativa con modelos similares

| Modelo | Parámetros | Parámetros activos | Contexto | 2026 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **Moon-Beam 1.5 8B-A1B FP8** | 7,89B totales | ~1B | no disponible | 69,78% single, 79,17% swarm | MIT | HF (FP8, BF16, GGUF, MLX) |
| **Moon-Beam 1.0 8B-A1B (BF16)** | 7,89B totales | ~1B | no disponible | 65,67% single, 75,00% swarm | MIT | HF (repo base) |
| **Ling-3.0-tiny FP8 (layout de referencia)** | no disponible | no disponible | no disponible | no disponible | no disponible | HF (`inclusionAI/Ling-3.0-tiny-fp8`) |
| **Moon-Beam 1.5 8B-A1B GGUF** | 7,89B totales | ~1B | no disponible | no disponible | MIT | HF (Q8_0 a 1-bit) |

La comparativa con modelos densos de 7-8B no está disponible en la información proporcionada porque el autor solo publica comparativas internas frente a versiones anteriores del propio Moon-Beam.

## Limitaciones y advertencias

- **Estado preview**: la model card indica explícitamente que se trata de una preview de revisión privada; los benchmarks públicos con RalphLoop y AdaptiveSwarm sobre MATH-500, AIME 24/26 y GPQA Diamond están pendientes de publicación.
- **Idioma**: solo se declara inglés; el rendimiento en castellano y en otros idiomas no está documentado ni garantizado.
- **Sesgos y alucinaciones**: no hay datos publicados sobre sesgos; en tareas de razonamiento con problemas matemáticos de competición (HMMT 52,5%) el margen de error es sustancial y puede traducirse en alucinaciones en dominios no evaluados.
- **Cuantización 1-bit**: las curas de 1 bit (`LB3-IQ1_M-Healed`, `LB3-IQ1_S-Ultra-Healed`) reducen mucho el acierto en primera respuesta (39,3% y 32,1% frente a 67,5% en BF16) y dependen críticamente del self-check para aproximarse a la precisión del modelo en BF16.
- **Longitud de contexto**: no disponible, por lo que no se debe asumir una ventana larga en producción sin verificación.
- **Tool calling y agentes**: no documentado; el único bucle de agentes descrito es el self-check interno, no un control de herramientas externas.
- **Licencia MIT**: permisiva, sin restricciones adicionales de uso comercial más allá del aviso de responsabilidad; aun así, al ser una preview, el comportamiento en producción debe validarse contra los checkpoints estables.
- **Kernels FP8**: la inferencia con `ue8m0` Block-128 requiere kernels específicos (vLLM reciente o llama.cpp con soporte de FP8 por bloques); en hardware sin soporte se degrada o no funciona.
- **Dependencia de modo de decodificación**: los números de Swarm y RalphLoop dependen de parámetros propios del autor (`T=1.0, top_p=0.95, top_k=20`, tamaño de self-check y número de llamadas), no son comparables directamente con inferencia estándar.

## Enlaces

- Modelo FP8 en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-FP8
- Modelo base (BF16): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B
- Variante GGUF + MTP: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-GGUF
- Variante MLX Beam Mix: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX
- Variante MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX-8bit
- Modelo base de entrenamiento Moon-Beam 1.0: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Layout de referencia FP8: https://huggingface.co/inclusionAI/Ling-3.0-tiny-fp8
- Activos gráficos citados en la model card: `assets/moon-beam-1-5.webp`, `assets/shorter-thinking.webp`, `assets/scores-held.webp`, `assets/self-check.webp` bajo https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-FP8/resolve/main/
