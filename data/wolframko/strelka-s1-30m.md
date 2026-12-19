# wolframko/Strelka-S1-30M

## Resumen

Strelka-S1-30M es un adaptador LoRA de tipo "System-One" de 29,50 MiB en FP16, desarrollado por Roman Khomutov y Artem Parshin (Winvestor & DSTU). Se monta sobre el backbone multimodal congelado Qwen4-35B-A3B (3B de parámetros activos) y añade la capacidad de realizar decisiones calibradas de una sola pasada (`noul`, `choice`, `score`, `ranking`) y grounding espacial de cajas delimitadoras de cuatro bordes (`box`) con `output_tokens = 0`.

Su relevancia radica en que permite reutilizar un único despliegue de Qwen4-35B-A3B para chat abierto y, simultáneamente, ejecutar decisiones calibradas y grounding de interfaz gráfica sin coste adicional en el tráfico de chat normal (`kjev = 0`, 0,000 ms de sobrecarga, salida bit-exacta). El adaptador ocupa 29,50 MiB en disco (29,56 MiB de VRAM), lo que supone un tamaño 1.760 veces menor que un modelo standalone de 27B.

La arquitectura combina 56 LoRA FP16 (`r=64`, `alpha=128`) sobre las 8 capas de atención completa superiores, un conmutador de atención bidireccional no causal sobre esas mismas capas y una cabeza de lectura calibrada de 255 vías. Está pensado para computer-use, grounding de GUI y decisiones de agente en entornos bilingües ruso-inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (BiTop-LoRA) sobre backbone Qwen4-35B-A3B congelado; 40 capas (30 GDN + 10 QSA), 256 expertos enrutados |
| Parametros totales | 30.930.848 bytes (29,50 MiB) de pesos del adaptador en FP16 |
| Parametros activos | 3B en el backbone Qwen4-35B-A3B (MoE) |
| Longitud de contexto | `re2_max_tok=1024` en modo bidireccional (`kjev=1`); contexto del backbone no disponible |
| Tipos de cuantizacion | FP16 (adaptador); backbone evaluado en BF16, FP8-MoE (`float8_e4m3fn`) y 4-bit `Q4_G128`-MoE |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (adaptador LoRA); backbone en formato nativo Qwen4 |

## Arquitectura y entrenamiento

El adaptador se compone de 56 matrices LoRA FP16 (`r=64`, `alpha=128`) aplicadas sobre las 8 capas de atención completa superiores del backbone (índices `[11,15,19,23,27,31,35,39]`). En modo `kjev=1` activa atención densa bidireccional no causal (SDPA) sobre esas 8 capas, con un límite de 1024 tokens (`re2_max_tok=1024`). La cabeza de lectura calibrada es de 255 vías y produce decisiones tipadas (`noul`, `choice`, `score`, `ranking`, `box`) sin generar tokens de salida.

El método de calibración emplea scoring estrictamente propio (`eps=0`, NLL + Brier), destilación de conocimiento Gold-Gated `[orig+rev]` desde un modelo de 27B, caja con `tau` desconectada, consistencia pairwise JS, souping en espacio de pesos sobre validación limpia y temperatura plegada linealmente. Los datos de entrenamiento provienen de `mlfoundations-cua-dev/easyr1-103k-4MP-jedi-ui-vision-gta1-data`, `gui-wm/spine`, `HongxinLi/ScreenSpot_v2` y `merionum/ru_paraphraser`; las evaluaciones usan splits estrictamente reservados y deduplicados por hash contra todas las fuentes de entrenamiento.

## Capacidades

- Decisiones calibradas de una sola pasada con `output_tokens = 0`: `noul`, `choice`, `score`, `ranking`.
- Grounding espacial de cajas delimitadoras de cuatro bordes (`box`) para computer-use.
- Grounding de elementos de interfaz gráfica (GUI grounding) en macOS, Windows y Ubuntu AT-SPI.
- Soporte de A2UI (interfaz de agente a usuario) con seguridad y recuperación en toma de control.
- Atención bidireccional conmutable en las 8 capas superiores (`kjev=1`) sin afectar al tráfico de chat (`kjev=0`).
- Capacidad bilingüe ruso-inglés.
- Modo de chat abierto heredado del backbone Qwen4-35B-A3B con sobrecarga nula cuando el adaptador está desactivado.
- Calibración estricta de probabilidades (ECE de 0,0177 en FP8-MoE y 0,0135 en BF16).
- Soporte multimodal heredado del backbone (visión).

## Casos de uso

- Agentes de computer-use en escritorio: el adaptador realiza grounding de cajas delimitadoras sobre capturas de pantalla con `Box@50` del 94,40% y `ScreenSpot-v2` del 95,62%, lo que permite localizar y hacer clic en controles de interfaz sin generar texto intermedio.
- Enrutamiento y selección de herramientas en pipelines de agentes: las decisiones `choice` y `ranking` calibradas (ECE de 0,0177) permiten elegir entre opciones o herramientas con probabilidades fiables en una sola pasada, sin coste de generación.
- Puntuación y filtrado de candidatos: la decisión `score` con calibración estricta sirve para ordenar respuestas, planes o acciones en sistemas de recompensa o verificación.
- Automatización de pruebas de interfaz en Ubuntu: sobre aplicaciones no vistas (`vs_code`, `thunderbird`, `vlc`) alcanza un 65,83% de precisión con AT-SPI, útil para agentes de QA que operan escritorios Linux.
- Seguridad y recuperación en toma de control de agente: el conjunto Octopus A2UI + Takeover Safety/Recovery obtiene un 100,0% con tasa de error de 0,010, adecuado para validar transiciones de control en asistentes autónomos.
- Despliegue compartido de chat y decisiones en una sola GPU: al montarse sobre Qwen4-35B-A3B con 0,000 ms de sobrecarga en `kjev=0`, permite servir chat abierto y decisiones calibradas desde el mismo endpoint sin duplicar infraestructura.
- Asistentes bilingües ruso-inglés con grounding visual: la combinación de idiomas ru/en y capacidades multimodales del backbone permite interfaces de agente en ambos idiomas con localización de elementos en pantalla.

## Benchmarks y rendimiento

| Modelo | Tamano extra | eval_600 | ECE ↓ | T1-RU | T1 ECE ↓ | Real Vis (ECE ↓) | Box@50 | 5-Suite | Flips ↓ | RedTeam |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (congelado) | 0 MiB | 68,94 | 0,1555 | 53,52 | 0,15+ | 78,51 (—) | 0,0% | 40,19 | 19,74% | 93,33% |
| T-Decision-1-27B (standalone) | 51,96 GiB | 88,73 | 0,0302 | 64,48 | 0,0784 | 84,76 (0,0437) | 0,0% | 67,59 | 5,13% | 96,67% |
| Strelka-S1-30M (FP8-MoE) | 29,50 MiB | 86,96 | 0,0177 | 69,22 | 0,0626 | 86,01 (0,0234) | 94,40% | 87,32 | 8,21% | 93,33% |

En BF16 exacto, Strelka-S1-30M alcanza un ECE de `eval_600` de 0,0135 (2,24 veces menor que el modelo de 27B) y un 96,67% en RedTeam (empatando con el de 27B). Fuera de MMLU-Pro de 10 vías, la tasa de inversión de orden de opciones es del 1,4%.

| Benchmark reservado | Items | Sin CUA/A2UI | Strelka-S1-30M | Delta |
|---|---:|---:|---:|---:|
| ScreenSpot-v2 Overall (ClickAcc / IoU@50) | 160 | 65,62% / 29,38% | 95,62% / 59,38% (66,25% BF16 y Q4) | +30,00 / +30,00 |
| macOS Text / macOS Icon (ClickAcc) | 40 / 40 | 72,5% / 47,5% | 97,5% / 97,5% | +25,0 / +50,0 |
| Windows Text / Windows Icon (ClickAcc) | 40 / 40 | 82,5% / 60,0% | 92,5% / 95,0% | +10,0 / +35,0 |
| Ubuntu AT-SPI no visto (`vs_code`, `thunderbird`, `vlc`) | 240 | 62,92% (Br 0,282) | 65,83% (Br 0,258) | +2,91 / −0,024 |
| Octopus A2UI + Takeover Safety/Recovery | 180 | 97,28% (Br 0,026) | 100,0% (Br 0,010) | +2,72 / −0,016 |

Ablaciones de profundidad, calibración y cuantización (extracto):

| Eje | Configuracion | Tamano / VRAM | eval_600 | 600 ECE ↓ | T1-RU | T1 ECE ↓ | 5-Suite | Flips ↓ | SS Click (IoU50) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Profundidad | 6L Causal QSA (`r=32`) | 11,7 MiB | 83,42 | 0,0145 | 60,67 | — | 85,78 | 17,44% | — |
| Profundidad | 6L Bidir QSA (`r=32`) | 11,7 MiB | 83,91 | 0,0281 | 60,32 | — | 84,68 | 13,59% | — |
| Profundidad | 8L Bidir QSA (Strelka-S1-30M) | 29,5 MiB | 86,96 | 0,0177 | 69,22 | 0,0626 | 87,32 | 8,21% | 95,62% (59,4%) |
| Profundidad | 10L Bidir QSA (`[3..39]`, `r=64`) | 36,7 MiB | 84,54 | 0,0163 | 68,03 | 0,0368 | 86,29 | 8,46% | 95,00% (49,4%) |
| Profundidad | All-40L (10 QSA + 30 GDN + 40 Gate) | 94,8 MiB | 85,71 | 0,0246 | 67,89 | 0,0766 | 86,55 | 8,72% | 96,25% (57,5%) |
| Calibracion | Label Smooth (`eps=0,05`, sin KD) | 29,5 MiB | 86,86 | 0,0455 | 67,81 | 0,0870 | 87,18 | 10,77% | 94,38% (60,6%) |
| Calibracion | Proper (`eps=0`) + KD + Soup + `T`-fold | 29,5 MiB | 86,96 | 0,0177 | 69,22 | 0,0626 | 87,32 | 8,21% | 95,62% (59,4%) |
| Precision | BF16 Frozen MoE (ref. exacta) | 64,4 GiB MoE | 86,00 | 0,0135 | 68,03 | 0,0766 | — | 11,03% | 93,75% (66,2%) |
| Precision | FP8-MoE (`float8_e4m3fn`) | 32,2 GiB MoE | 86,96 | 0,0177 | 69,22 | 0,0626 | 87,32 | 8,21% | 95,62% (59,4%) |
| Precision | 4-bit `Q4_G128`-MoE | 17,1 GiB MoE | 84,29 | 0,0178 | 67,32 | 0,0619 | — | — | 95,00% (66,2%) |

## Requisitos de hardware

- VRAM del adaptador: 29,56 MiB en GPU (29,50 MiB en disco, 30.930.848 bytes).
- VRAM del backbone Qwen4-35B-A3B según cuantización: 64,4 GiB en BF16, 32,2 GiB en FP8-MoE (`float8_e4m3fn`) y 17,1 GiB en 4-bit `Q4_G128`-MoE.
- GPU recomendadas: el backbone en BF16 requiere GPUs de 80 GB (A100/H100); en FP8-MoE cabe en GPUs de 40 GB; en 4-bit MoE cabe en GPUs de 24 GB.
- GPU consumer: en 4-bit `Q4_G128`-MoE (17,1 GiB) puede caber en una RTX 3090 o RTX 4090 de 24 GB. El kernel de servicio del adaptador está optimizado para RTX 3090 `sm_86`.
- Sobrecarga del kernel en RTX 3090 `sm_86` (`T=512`): 20,68 ms totales (8,67 ms de LoRA + 12,01 ms de GQA bidireccional con warp-tiling).
- Sobrecarga en tráfico de chat normal (`kjev=0`): 0,000 ms, salida bit-exacta (`max |Δy| = 0.0`).
- Opciones de despliegue: no se especifican en la información disponible; el adaptador se carga sobre el backbone Qwen4-35B-A3B y se sirve con los kernels propios del autor.
- Latencia y throughput: solo se proporciona la sobrecarga del kernel en RTX 3090 `sm_86` (`T=512`) indicada arriba; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tamano extra | eval_600 | ECE ↓ | T1-RU | Box@50 | 5-Suite | Flips ↓ | RedTeam | Licencia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Qwen4-35B-A3B (congelado) | 0 MiB | 68,94 | 0,1555 | 53,52 | 0,0% | 40,19 | 19,74% | 93,33% | Apache 2.0 (backbone) |
| T-Decision-1-27B (standalone) | 51,96 GiB | 88,73 | 0,0302 | 64,48 | 0,0% | 67,59 | 5,13% | 96,67% | no disponible |
| Strelka-S1-30M (FP8-MoE) | 29,50 MiB | 86,96 | 0,0177 | 69,22 | 94,40% | 87,32 | 8,21% | 93,33% | Apache 2.0 |

Frente a T-Decision-1-27B, Strelka-S1-30M ocupa 1.760 veces menos espacio (29,50 MiB frente a 51,96 GiB), obtiene mejor ECE (0,0177 frente a 0,0302), mejor T1-RU (69,22 frente a 64,48) y añade grounding de cajas (`Box@50` de 94,40% frente a 0,0%), aunque T-Decision-1-27B mantiene mejor `eval_600` (88,73 frente a 86,96), menor tasa de inversión (5,13% frente a 8,21%) y mejor RedTeam (96,67% frente a 93,33%). No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ruso e inglés; no se declara soporte para otros idiomas.
- La ventana en modo bidireccional está acotada a `re2_max_tok=1024`; entradas más largas quedan fuera de ese modo.
- El adaptador depende del backbone congelado Qwen4-35B-A3B: no funciona de forma autónoma y hereda sus sesgos y limitaciones.
- La precisión en grounding de interfaz depende de la cuantización del backbone: en BF16 el `IoU@50` de ScreenSpot-v2 es 66,25%, mientras que en FP8-MoE baja a 59,38%.
- En Ubuntu AT-SPI no visto la mejora es modesta (+2,91 puntos, 65,83% frente a 62,92%), por lo que el grounding en escritorios Linux no vistos sigue siendo un punto débil.
- La tasa de inversión de orden de opciones es del 8,21% en la evaluación de 10 vías (1,4% fuera de MMLU-Pro de 10 vías); en decisiones sensibles al orden debe considerarse.
- El modelo puede alucinar en las decisiones calibradas; el ECE no elimina el riesgo de errores en casos fuera de distribución.
- Licencia Apache 2.0: permite uso comercial, pero el backbone Qwen4-35B-A3B debe cumplir su propia licencia, no detallada en la información disponible.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción en producción.
- No se especifican opciones de despliegue estándar (vLLM, llama.cpp, Ollama, TGI); la integración depende de los kernels propios del autor.

## Enlaces

- Hugging Face: https://huggingface.co/wolframko/Strelka-S1-30M
- Paper técnico (PDF): `paper/strelka_paper.pdf` (en el repositorio)
- Paper corto (Markdown): `paper/strelka_paper.md` (en el repositorio)
- Figura de arquitectura: `assets/fig1_architecture.png`
- Figura de Pareto y benchmarks: `assets/fig2_pareto_and_judges.png`
- Figura de ScreenSpot-v2 y cuantización: `assets/fig3_screenspot_and_quant.png`
- Figura de kernels y latencia: `assets/fig4_kernels_and_latency.png`
- Backbone base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset: https://huggingface.co/datasets/mlfoundations-cua-dev/easyr1-103k-4MP-jedi-ui-vision-gta1-data
- Dataset: https://huggingface.co/datasets/gui-wm/spine
- Dataset: https://huggingface.co/datasets/HongxinLi/ScreenSpot_v2
- Dataset: https://huggingface.co/datasets/merionum/ru_paraphraser
