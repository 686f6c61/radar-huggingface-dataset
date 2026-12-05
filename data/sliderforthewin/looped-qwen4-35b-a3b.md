# sliderforthewin/Looped-Qwen4-35B-A3B

## Resumen

Looped-Qwen4-35B-A3B es un adaptador de recurrencia pura (pure-recurrence adapter) sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario sliderforthewin. No se trata de un modelo entrenado desde cero, sino de un conjunto de pesos auxiliares (sidecar) de apenas 22,8 MB que, aplicados sobre el modelo base, hacen que las 16 capas centrales (L12..27) se ejecuten de forma recurrente T=2 o T=3 veces por token, mientras que el preludio (L0..11) y la coda (L28..39) se ejecutan una sola vez. El objetivo es mejorar el razonamiento en código y matemáticas sin reentrenar el modelo completo.

La innovación clave es que el adaptador no contiene pesos LoRA de capa (todos los `lora_b` son exactamente 0.0), sino únicamente un workspace de HyperConnection de 4 flujos (rank 128) y cuatro mixers de frontera QSA. Esto significa que el coste computacional añadido es mínimo: no hay GEMMs LoRA en tiempo de ejecución, solo la repetición de las capas centrales. El autor reporta ganancias de +18,33 pp en LiveCodeBench v6, +6,67 pp en AIME 2024 y +3,33 pp en BFCL Tool Calling respecto al base.

El modelo hereda la arquitectura MoE híbrida de Qwen4-35B-A3B (40 capas, 256 expertos, Gated DeltaNet + Qwen Sparse Attention) y se distribuye bajo licencia MIT. Es relevante ahora porque demuestra que la recurrencia selectiva sobre capas centrales de un MoE ya entrenado puede aportar mejoras medibles en razonamiento con un coste de almacenamiento ínfimo y sin tocar los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con recurrencia selectiva (looped-transformer, recurrent-depth) sobre Qwen4 MoE |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE, 256 expertos + experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (checkpoint base), BF16, STQ (Cooler Pack en sushi) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador 22,8 MB / checkpoint 104,6 MB); sidecar para sushi (Zig) y MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B tiene `model_type: qwen4_moe`, 40 capas organizadas como 10 macro-bloques de [3 Gated DeltaNet + 1 Qwen Sparse Attention], `hidden_size = 2048`, 256 expertos más un experto compartido, y un PLE (engram) de 3-gramas de 10,2B en la capa L2. Usa un residual highway de HyperConnection de 4 flujos (S = 4 × 2048 = 8192). Sobre esta base, el adaptador hace un bucle únicamente de las 16 capas centrales (L12..27, 4 macro-bloques híbridos) durante T=2 o T=3 pasadas, mientras que el preludio L0..11 y la coda L28..39 corren una vez por token.

El entrenamiento se realizó en fases: el checkpoint ganador (`ckpt_best`, paso 40, fase A de canal abierto) se seleccionó estrictamente por NLL de validación retenida (nll_base_t1 = 0,16205 → nll_t2 = 0,15474 → nll_t3 = 0,15450, con una ganancia de bucle de +0,00755 nats en T=3). En ese paso, la fase A tenía `lora_frozen = True`, por lo que todas las matrices LoRA B de Core y Coda son exactamente 0.0. Solo están activos el `HCWorkspaceEntry` de 4 flujos (rank 128, `s_hat_mode = "rms_match"`) y cuatro `HCCrossPassMixers` de frontera QSA (L15, 19, 23, 27, rank 128, `mixer_source = "core_exit"`), sumando 22,8 MB de pesos BF16 pre-plegados. El resultado es que en tiempo de ejecución no hay ninguna GEMM LoRA: solo se repiten las capas centrales y se aplican los mixers de frontera.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de recurrencia configurable (T=2 o T=3 pasadas sobre las capas centrales).
- Razonamiento matemático: mejoras reportadas en AIME 2024 (+6,67 pp) y AIME 2025 (+3,33 pp con −13,9% de tokens).
- Generación de código: +18,33 pp en LiveCodeBench v6 y +12,12 pp en el slice LCB Hard de 33 problemas.
- Tool calling / function calling: soporte evaluado en BFCL Tool Calling (+3,33 pp).
- Capacidades multilingües: heredadas del modelo base Qwen4-35B-A3B (idiomas no especificados en la información disponible).
- Despliegue en Apple Silicon mediante `beamivalice/sushi` (sidecar en Zig) y en MLX (Hibana v4).
- Despliegue en NVIDIA Hopper mediante vLLM con el checkpoint `alesha_v3` multi-horizonte (T=1..8).
- No se menciona soporte de visión ni audio en la información disponible.

## Casos de uso

- Generación de código en producción: el adaptador mejora LiveCodeBench v6 de 48,33% a 66,67%, por lo que encaja en pipelines de CI/CD donde se genera o revisa código y se necesita mayor tasa de acierto en problemas de programación competitiva y reales.
- Razonamiento matemático asistido: con +6,67 pp en AIME 2024 y menor consumo de tokens en AIME 2025, es adecuado para herramientas de resolución de problemas matemáticos y verificación de demostraciones.
- Agentes con tool calling: la mejora en BFCL (90,00% → 93,33%) lo hace apto para orquestación de agentes que invocan funciones externas en flujos multi-paso.
- Servicio de inferencia de alto throughput en H100: con 1.120–1.360 tok/s en T=3 y 1.490–1.740 tok/s en T=2 sobre una sola H100 de 80 GB con FP8, es viable para APIs de chat o generación masiva de código.
- Despliegue local en Apple Silicon: el sidecar de 22,8 MB se carga con `sushi serve` sobre un pack STQ o BF16, permitiendo ejecutar el modelo mejorado en portátiles y estaciones Mac sin GPU dedicada.
- Investigación en arquitecturas recurrentes: sirve como banco de pruebas para estudiar el efecto de la profundidad recurrente sobre un MoE ya entrenado, con checkpoints multi-horizonte T=1..8 y contratos de validación (`check_loop_sidecar.py`).
- Evaluación comparativa de razonamiento: el scorecard de 8 suites y 681 problemas con grading simétrico `stop`-only permite reproducir comparaciones controladas frente al base.

## Benchmarks y rendimiento

Resultados reportados por el autor (evaluados sobre Qwen/Qwen4-35B-A3B-FP8, `max_tokens = 28.672` en coding/math, grading simétrico `stop`-only):

| Benchmark | Base | Looped (T=3) | Delta |
|---|---|---|---|
| LiveCodeBench v6 | 48,33% | 66,67% | +18,33 pp |
| LCB Hard (33 problemas) | 18,18% | 30,30% | +12,12 pp |
| AIME 2024 | 86,67% | 93,33% | +6,67 pp |
| AIME 2025 | no disponible | no disponible | +3,33 pp (−13,9% tokens) |
| BFCL Tool Calling | 90,00% | 93,33% | +3,33 pp |

Métricas de validación interna: NLL base T=1 = 0,16205; T=2 = 0,15474; T=3 = 0,15450; ganancia de bucle T=3 = +0,00755 nats.

Throughput en 1× H100 80 GB con FP8: 1.120–1.360 tok/s en T=3 y 1.490–1.740 tok/s en T=2.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 35B parámetros; en FP8 requiere aproximadamente 35–40 GB de pesos más KV cache, por lo que una GPU de 80 GB es el objetivo recomendado. El adaptador en sí ocupa 22,8 MB (sidecar) o 104,6 MB (checkpoint completo).
- GPU recomendadas: NVIDIA H100 de 80 GB (configuración validada por el autor con vLLM, FP8 y CUDAGraphs `FULL_DECODE_ONLY`). No se especifican requisitos para A100, RTX 4090 u otras.
- Cabe en consumer GPU: no disponible en la información proporcionada para el modelo completo; el sidecar de 22,8 MB sí cabe en cualquier dispositivo, pero requiere el modelo base.
- Opciones de despliegue: vLLM (con `vllm_looped_qwen38` y `--hf-overrides`), `beamivalice/sushi` v1.9.1 o HEAD (Apple Silicon, STQ o BF16 Cooler Pack), MLX con Hibana v4, y el trainer PyTorch de `loopedqwen-next`.
- Latencia y throughput: 1.120–1.360 tok/s (T=3) y 1.490–1.740 tok/s (T=2) en 1× H100 80 GB con FP8 y offload UVA del PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Looped-Qwen4-35B-A3B | 35B totales / 3B activos (MoE) | no disponible | MIT | Adaptador de recurrencia sobre Qwen4-35B-A3B; +18,33 pp en LCB v6 |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | no disponible | no disponible | Modelo base sin recurrencia; referencia de los deltas reportados |
| Qwen4-35B-A3B-FP8 (base cuantizado) | 35B totales / 3B activos (MoE) | no disponible | no disponible | Variante FP8 usada para las evaluaciones y el despliegue en H100 |

No se dispone de datos de benchmarks de modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- El adaptador depende totalmente del modelo base Qwen4-35B-A3B; no es un modelo autónomo y requiere cargar los pesos base (STQ, BF16 o FP8).
- Los benchmarks reportados proceden del propio autor y de un conjunto de 681 problemas con grading `stop`-only; no se han verificado de forma independiente en la información disponible.
- El checkpoint ganador está en fase A con LoRA congelados, por lo que no se ha explotado el ajuste fino de capas; el margen de mejora futuro es incierto.
- El soporte en `sushi` para `delta_rms_match` (necesario para igualar el ratio RMS por flujo de los términos delta `gm`/`gamma`) aún no está implementado por defecto; requiere unas 25 líneas adicionales en `qwen4_loop.zig` y `loop_ops.zig`.
- El despliegue en vLLM depende de overrides específicos (`LoopedQwen4MoeForCausalLM`, `loop_ckpt`, `loop_num_passes`, `loop_core_start`, `loop_core_end`) y de un engine Hopper concreto; no es un servido estándar sin configuración.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; se heredan los del modelo base.
- Idiomas soportados y longitud de contexto: no disponibles; conviene verificar en la model card del base antes de usarlo en producción multilingüe o con contextos largos.
- Licencia MIT declarada en el adaptador; verificar la licencia del modelo base Qwen4-35B-A3B para uso comercial, ya que no se especifica en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- GitHub trainer y benchmarks: https://github.com/jasontitus/loopedqwen
- GitHub engine vLLM Hopper: https://github.com/jasontitus/loopedqwen-next
- Spec de integración sushi `qwen4_moe`: https://github.com/jasontitus/loopedqwen-next/blob/main/docs/SUSHI_QWEN4_35B.md
- Scorecard de 8 suites (681 problemas): https://github.com/jasontitus/loopedqwen/blob/main/runs/qwen4_35b_v41/SCORECARD_QWEN4_35B.md
- Optimizaciones del engine Qwen4: https://github.com/jasontitus/loopedqwen/blob/main/docs/QWEN4_ENGINE_OPTIMIZATIONS.md
