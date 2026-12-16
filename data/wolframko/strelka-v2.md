# wolframko/Strelka-V2

## Resumen

Strelka-V2 es un adaptador LoRA multimodal de tipo "System-One" (modelo de decisión de un solo paso) desarrollado por Roman Khomutov (Winvestor & DSTU) y Artem Parshin (DSTU). Se distribuye como un paquete INT8 por canal de 210,8 MiB que se ejecuta sobre el backbone multimodal `Qwen4-35B-A3B`, estrictamente congelado, con 3B de parámetros activos. Su función no es generar texto libre, sino resolver de forma conjunta un esquema de 4 a 20 preguntas de decisión (clasificación, grounding espacial, seguridad, triaje visual) en un único prefill causal, con `output_tokens = 0`.

La relevancia técnica reside en que conserva la compatibilidad bit-exacta con el prefijo y la caché KV de un chat causal estándar (`kjev=0`, 0,000 ms de sobrecoste) y, al mismo tiempo, empaqueta varias preguntas en un solo prefill, lo que reporta aceleraciones de 3,07× a 3,85× frente a prefills separados. El repositorio incluye además un adaptador complementario de grounding espacial (`strelka_v2_box_60m.kjl`, 65,0 MiB) con IoU@50 del 94,0 % y 95,62 % de click accuracy en ScreenSpot-v2.

El proyecto se publica bajo licencia Apache 2.0, con soporte bilingüe ruso-inglés, y está orientado a cargas de trabajo de computer-use, GUI grounding y decisión calibrada (ECE de 0,018 en INT8) en entornos de producción con una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA causal (System-One) sobre backbone transformer multimodal Qwen4-35B-A3B congelado, más cabecera `JointSchemaHead` de 6 capas (`2R+4D`, `W=1024`, `16h`, `ff=4096`) |
| Parametros totales | No disponible para el adaptador (250 deltas LoRA con rango medio 80,29 + 60 deltas 1D FP16 + cabecera); el backbone Qwen4-35B-A3B tiene 35B totales |
| Parametros activos | 3B (backbone MoE Qwen4-35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 por canal (pesos del adaptador); backbone servido en BF16 o IQ3_XXS de 3 bits; formato FP16 disponible (410,0 MiB) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.sv2` (binario CUDA nativo para Strata v10), `.pt` (bundle PyTorch INT8), `.kjl` (adaptador KJL v2 para el módulo de grounding) |

## Arquitectura y entrenamiento

Strelka-V2 es un adaptador de decisión que no modifica el backbone: opera sobre `Qwen4-35B-A3B` congelado mediante 250 deltas LoRA causales con adaptación energética (rango medio 80,29, que captura el 95 % de la energía) más 60 deltas 1D en FP16 exacto. Sobre esas representaciones se monta una `JointSchemaHead` de 6 capas que resuelve simultáneamente todas las preguntas de un esquema en una única pasada de prefill causal. A diferencia de Strelka-S1-30M, que empleaba atención no causal top-8 y lectura de vector único `h[T-1]`, V2 usa prefill causal estándar al 100 %, lo que permite reutilizar la caché KV de conversaciones abiertas sin penalización.

El entrenamiento se realizó sobre conjuntos hash-deduplicados contra todas las fuentes de entrenamiento, con evaluación en splits estrictamente held-out. La calibración se ajusta mediante temperatura plegada (`s=1.080`). El repositorio incluye un paper científico en PDF, LaTeX, Markdown y bundle de arXiv. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición del dataset, ni si se empleó RLHF o DPO.

## Capacidades

- Decisión multi-pregunta en un solo prefill: resuelve esquemas de 4 a 20 preguntas de forma conjunta con `output_tokens = 0`.
- Grounding espacial de cajas delimitadoras en 128 bins (adaptador complementario `strelka_v2_box_60m.kjl`): IoU@50 = 94,0 %, ScreenSpot-v2 click = 95,62 %, CU-Octopus = 100,0 %.
- Computer-use y GUI grounding sobre escritorio (AT-SPI en Ubuntu: `vs_code`, `thunderbird`, `vlc`).
- Protocolo A2UI y evaluación de seguridad (96,11 % en BF16, 95,56 % en IQ3_XXS en vivo; 100 % en las 4 suites A2UI y `agent_desktop_takeover`).
- Predicción selectiva con cobertura: Acc@80 % coverage = 98,12 %, AURC = 0,01068.
- Calibración de confianza: ECE de 0,018 en INT8 BF16 y 0,0378 en IQ3_XXS en vivo.
- Capacidades multilingües ruso-inglés (T1-RU = 71,20 % en INT8; 73,00 % en IQ3_XXS en vivo).
- Compatibilidad con caché KV y prefijo de chat abierto sin sobrecoste (`kjev=0`, 0,000 ms, bit-exacto).
- No se menciona soporte de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Triaje visual de pantalla en escritorio: el adaptador `strelka_v2_box_60m.kjl` localiza elementos de interfaz con 95,62 % de click accuracy en ScreenSpot-v2 y 100 % en CU-Octopus, lo que permite automatizar flujos de clic sobre aplicaciones AT-SPI de Ubuntu con una sola GPU.
- Clasificación de tickets empresariales en ruso: el benchmark `ru_enterprise` procesa 4 preguntas por ticket en 85,4 ms (3,85× más rápido que 4 prefills separados) con 94,17 % de precisión, adecuado para enrutado y priorización en atención al cliente.
- Moderación y red-teaming automatizado: la suite `RedTeam` alcanza 96,88 % en INT8, con calibración ECE de 0,018, lo que permite umbrales de confianza fiables en pipelines de seguridad.
- Enrutado de intenciones en banca: `BANKING77` con 98,33 % en INT8 (99,17 % en IQ3_XXS en vivo) sobre 77 clases, útil para clasificación de consultas financieras en producción.
- Agentes de computer-use con presupuesto de latencia estricto: el empaquetado de 3,4 preguntas por prefill en `cu_screen_triage` reduce la latencia de 371,0 ms a 120,7 ms con 100 % de precisión, lo que hace viable el bucle percepción-decisión en tiempo real.
- Predicción selectiva con abstención: con Acc@80 % coverage = 98,12 % y AURC = 0,01068, el modelo puede derivar a revisión humana el 20 % de casos menos seguros en flujos de decisión regulados.
- Despliegue en hardware consumer: el adaptador INT8 ocupa 214,48 MiB de VRAM sobre un backbone IQ3_XXS servido en una RTX 3090, con paridad de −0,17 pp frente a BF16 de 70 GB y determinismo bit-exacto (`max_diff = 0.000000` en 4 ejecuciones).

## Benchmarks y rendimiento

| Modelo / modo de servicio | Tamano extra | `eval_600` | Brier | MMLU-Pro | BANKING77 | HellaSwag | ru_ent | T1-RU | A2UI+Safe | CU-Octopus | Jev-Vis (ECE) | RedTeam |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| T-Decision-1-27B (standalone) | 51,96 GiB | 88,73 % | — | 73,33 % | — | — | — | 64,48 % | — | — | 84,76 (0,044) | 96,67 % |
| Clef-2 (standalone BF16) | ~70 GiB | 93,50 % | 0,0470 | 87,50 % | 100,0 % | 99,17 % | 90,83 % | 68,80 % | 86,67 % | — | 91,25 (0,035) | 99,22 % |
| Strelka-S1-30M (v1) | 29,5 MiB | 90,00 % | 0,0747 | 69,17 % | 96,67 % | 98,33 % | 91,67 % | 79,00 % | 100,0 % | 96,70 % | 92,50 (0,023) | 93,33 % |
| Strelka-V2-Box-60M (`.kjl`) | 65,0 MiB | 89,83 % | 0,0727 | 72,50 % | 95,00 % | 98,33 % | 91,67 % | 77,00 % | 99,33 % | 100,0 % | 91,25 (0,048) | 93,33 % |
| Strelka-V2 (FP16) | 410,0 MiB | 91,67 % | 0,0609 | 76,67 % | 97,50 % | 100,0 % | 94,17 % | 70,00 % | 96,11 % | 97,22 % | 91,88 (0,020) | 96,88 % |
| Strelka-V2 INT8 (BF16) | 210,8 MiB | 92,00 % | 0,0582 | 78,33 % | 98,33 % | 99,17 % | 94,17 % | 71,20 % | 96,11 % | 97,22 % | 91,88 (0,018) | 96,88 % |
| Strelka-V2 Live (RTX 3090 IQ3_XXS) | 214,5 MiB | 91,83 % | 0,1212 | 75,83 % | 99,17 % | 98,33 % | 95,00 % | 73,00 % | 95,56 % | — | — | — |

Rendimiento de empaquetado en un solo prefill:

| Benchmark | Preguntas / prefill | Prefills separados | 1 prefill empaquetado | Aceleración | Precisión |
|---|---:|---:|---:|---:|---:|
| `ru_enterprise` (4Q/ticket) | 4,0 | 328,8 ms | 85,4 ms | 3,85× | 94,17 % (95,0 % en IQ3_XXS en vivo) |
| `cu_screen_triage` (visión) | 3,4 | 371,0 ms | 120,7 ms | 3,07× | 100,0 % |

Otros datos reportados: paridad del IQ3_XXS en vivo frente a BF16 de 70 GB con delta de −0,17 pp en `eval_600` (ECE 0,0378) y +1,80 pp en `T1-RU` (ECE 0,1020); `cal_323` (40 dominios) = 87,00 % (ECE 0,0294); similitud coseno `H_cos` = 0,9119 de media y 0,9682 en el último token; determinismo en 4 ejecuciones con `max_diff = 0.000000`; escritorio Ubuntu AT-SPI held-out = 64,58 % (thunderbird 77,5 %, vlc 63,75 %, vs_code 52,5 %).

## Requisitos de hardware

- VRAM del adaptador: 214,48 MiB en formato `.sv2` (INT8 por canal) y 410,0 MiB en FP16; el adaptador de grounding añade 65,0 MiB.
- VRAM del backbone: el Qwen4-35B-A3B en BF16 ronda los 70 GB; en IQ3_XXS de 3 bits cabe en una RTX 3090 de 24 GB junto con el adaptador.
- GPU recomendadas: RTX 3090 es la plataforma de referencia reportada (servido con Strata v10 y el backend CUDA nativo); para BF16 se requiere hardware de 70 GB o más (A100 80 GB, H100).
- Cabe en GPU consumer: sí, en RTX 3090 con backbone IQ3_XXS, con paridad de −0,17 pp frente a BF16 y determinismo bit-exacto.
- Opciones de despliegue: Strata v10 con el binario CUDA nativo `strelka_v2.{cu,hpp}` y `kordon_jev.{cu,...}`; bundle PyTorch `strelka_v2_int8.pt` con el loader `load_strelka_v2_int8(...)`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia: 2,01 ms de latencia de cabecera en el binario `.sv2`; 85,4 ms por ticket de 4 preguntas en `ru_enterprise`; 120,7 ms por triaje de 3,4 preguntas en `cu_screen_triage`.
- Throughput: no disponible de forma explícita; las cifras de aceleración (3,07×–3,85×) permiten inferir el rendimiento relativo frente a prefills separados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | `eval_600` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Strelka-V2 (INT8) | Adaptador 210,8 MiB sobre Qwen4-35B-A3B (3B activos) | No disponible | 92,00 % | Apache 2.0 | Hugging Face, binario CUDA nativo y PyTorch |
| Strelka-S1-30M (v1) | Adaptador 29,5 MiB, atención no causal top-8 | No disponible | 90,00 % | No disponible en la información | Hugging Face |
| Strelka-V2-Box-60M | Adaptador 65,0 MiB de grounding espacial | No disponible | 89,83 % | No disponible en la información | Hugging Face |
| Clef-2 (standalone BF16) | Modelo completo, ~70 GB | No disponible | 93,50 % | No disponible en la información | No disponible |
| T-Decision-1-27B (standalone) | 27B, 51,96 GiB | No disponible | 88,73 % | No disponible en la información | No disponible |

Strelka-V2 se sitúa a 1,5 pp de Clef-2 en `eval_600` con un tamaño extra 340× menor, y supera a Strelka-S1-30M en MMLU-Pro (78,33 % frente a 69,17 %), BANKING77 (98,33 % frente a 96,67 %) y RedTeam (96,88 % frente a 93,33 %), aunque S1 mantiene ventaja en T1-RU (79,00 % frente a 71,20 %) y en ECE (0,023 frente a 0,018, ligeramente mejor V2).

## Limitaciones y advertencias

- No es un modelo generativo: `output_tokens = 0`, por lo que no sirve para chat abierto ni generación de texto libre; requiere un esquema de preguntas predefinido.
- Dependencia estricta del backbone `Qwen4-35B-A3B` congelado y del runtime Strata v10; el binario `.sv2` es específico de CUDA y del formato de servicio.
- El adaptador de grounding `strelka_v2_box_60m.kjl` es un componente separado; sin él no hay localización espacial de cajas.
- Cobertura lingüística limitada a ruso e inglés; no se declara soporte de otros idiomas.
- El rendimiento en escritorio Ubuntu AT-SPI held-out es moderado (64,58 % global, 52,5 % en `vs_code`), lo que limita su uso autónomo en aplicaciones complejas.
- La cuantización IQ3_XXS en vivo degrada el Brier de 0,0582 a 0,1212 y el ECE de 0,018 a 0,0378, aunque la precisión se mantenga; conviene recalibrar umbrales por despliegue.
- La evaluación se apoya en conjuntos propios (`eval_600`, `cal_323`, `eval_a2ui_and_safety`); no hay resultados en benchmarks públicos estándar como MMLU completo, HumanEval o GSM8K en la información disponible.
- Riesgo de alucinación no evaluado de forma específica en la información disponible; el modo de decisión con `output_tokens = 0` reduce la exposición a texto inventado, pero no la elimina en las etiquetas de salida.
- Licencia Apache 2.0 permite uso comercial, pero el backbone Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/wolframko/Strelka-V2
- Adaptador de grounding: https://huggingface.co/wolframko/Strelka-V2-Box-60M
- Versión anterior: https://huggingface.co/wolframko/Strelka-S1-30M
- Backbone base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper (PDF): `./paper/strelka_v2_paper.pdf` en el repositorio
- Paper (LaTeX): `./paper/strelka_v2_paper.tex`
- Paper (Markdown): `./paper/strelka_v2_paper.md`
- Bundle arXiv: `./paper/strelka_v2_arxiv_bundle.tar.gz`
- Código CUDA: `cuda/strelka_v2.{cu,hpp}`, `cuda/kordon_jev.{cu,...}`
- Loader PyTorch: `strelka_v2_joint.py`
