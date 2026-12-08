# zch4/EA-v1-10B-A1B-128K-SFT

## Resumen

EA-v1-10B-A1B-128K-SFT es un checkpoint de ajuste supervisado (SFT) del modelo Expert-Attention Transformer (EA v1), desarrollado por el usuario zch4. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) entrenado desde cero, con 10.338 millones de parámetros totales y aproximadamente 0.923 mil millones de parámetros activos sin contar embeddings (1.079 mil millones con embeddings atados). Su rasgo más distintivo es una arquitectura experimental de "expert-attention" que sustituye la atención tradicional por un enrutamiento de expertos sobre ventanas solapadas del estado oculto.

El modelo parte de un preentrenamiento sobre 1.01 billones de tokens con contexto nativo de 131.072 tokens (128K) y se ha afinado durante 2 épocas adicionales (1.020 billones de tokens acumulados) para diálogo multilingüe inglés-chino, razonamiento STEM, modo de pensamiento híbrido (etiquetas think activables y desactivables) y llamada a herramientas. Es relevante ahora como artefacto de investigación abierto para estudiar arquitecturas MoE dispersas, escalado de contexto largo y fusionado de pesos tras RLVR.

La familia incluye tres checkpoints: Base (preentrenamiento de 1.01T tokens), SFT (este modelo) e Instruct (fusión TIES de tres vías tras RLVR). La licencia es Apache-2.0 y los pesos se distribuyen en formato safetensors con código personalizado que requiere `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Expert-Attention circular medio-solapada (EA v1), 24 capas, GQA |
| Parametros totales | 10.338.680.576 (10,34B) |
| Parametros activos | 0,923B sin embeddings; 1,079B con embeddings atados |
| Longitud de contexto | 131.072 tokens (128K) nativo |
| Tipos de cuantizacion | no disponible (solo se documenta bfloat16 en el ejemplo de uso) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 20,7 GB), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

Cada bloque Transformer de EA v1 calcula `x += Attn(RMSNorm(x))` seguido de `x += FFN(MoE(RMSNorm(x)))`. El componente MoE de expert-attention divide el estado oculto normalizado de 1.024 dimensiones en 4 ventanas circulares medio-solapadas de 512 dimensiones con paso 256. Cada cabeza enruta de forma independiente dentro de su propio conjunto de 400 expertos GELU (con forma 512 → 1024 → 512, `top_k=8`, `router_dim=32`, sesgo de balanceo de carga sin pérdida auxiliar y compuertas softmax en FP32) y recombina las salidas promediando las posiciones solapadas, seguidas de una FFN residual GELU de 1024 → 1024 → 1024. Cada 4 capas se comparte un pool de expertos, resultando en 6 pools sobre las 24 capas.

La atención usa GQA con 8 cabezas de consulta y 2 de clave/valor (`head_dim=128`), RoPE con `theta=8.000.000` y vocabulario Qwen3 de 151.936 tokens con embedding y cabeza LM atados. El preentrenamiento cubrió 1.01 billones de tokens (unos 98 tokens por parámetro total, sin destilación de profesor); el SFT añadió 2 épocas hasta 1.020 billones de tokens acumulados, con diálogo multilingüe, razonamiento STEM, modo de pensamiento híbrido y llamada a herramientas. La atención supone solo el 6,8% de los parámetros activos sin embeddings (62,9M de 923M), un dato relevante sobre el equilibrio atención-FFN en MoE de residual estrecho.

## Capacidades

- Generación de texto conversacional multilingüe en inglés y chino.
- Razonamiento STEM (matemáticas y ciencia) con modo de pensamiento híbrido: etiquetas think activables o desactivables mediante `enable_thinking`.
- Llamada a herramientas y funciones de un solo turno (BFCL Live 49,78%, When2Call 38,67% en el checkpoint Instruct).
- Recuperación en contexto largo de 128K tokens (pruebas NIAH con resultados de 100/96/64/72 en las variantes SN/MN/ST/MT).
- Generación de código a nivel de función (HumanEval+ 29,27%, MBPP+ 32,28% en Instruct).
- Seguimiento de instrucciones (IFEval 60,63% con pensamiento activo en Instruct).
- Capacidad de agentes limitada: el propio autor indica que el backbone de 0,92B activos queda por debajo del umbral necesario para edición multi-turno de repositorios.

## Casos de uso

- Investigación de arquitecturas MoE: el modelo sirve como banco de pruebas reproducible para estudiar enrutamiento de expertos solapados, balanceo de carga sin pérdida auxiliar y el impacto del ratio atención-FFN en modelos de residual estrecho.
- Estudio de escalado de contexto largo: con 128K nativos y resultados NIAH documentados, permite experimentar con recuperación de información en ventanas extensas y comparar estrategias de atención.
- Asistente conversacional bilingüe EN/ZH: adecuado para prototipos de diálogo multilingüe con contexto largo, aprovechando la ventana de 128K para conversaciones multi-turno extensas.
- Razonamiento matemático y STEM en modo pensamiento: útil para evaluar el efecto del modo híbrido (think on/off) en tareas de GSM8K y MATH-500 en un entorno controlado.
- Llamada a herramientas de un solo turno: integrable en pipelines que requieran invocar funciones externas con un solo paso, dado su soporte de tool calling y sus métricas BFCL documentadas.
- Generación de código a nivel de función: puede emplearse para autocompletado o generación de funciones sueltas, aunque no para edición de repositorios completa.
- Evaluación de técnicas de post-entrenamiento: el checkpoint SFT sirve de base para experimentar con RLVR y fusionado de pesos (como demuestra el checkpoint Instruct con TIES de tres vías).

## Benchmarks y rendimiento

Resultados publicados por el autor con `T=1.0, top_p=0.95, top_k=20` (pensamiento desactivado a `T=0.0`):

| Modelo | C-Eval | CMMLU | MMLU-Redux | GSM8K (OFF/ON) | MATH-500 (OFF/ON) | IFEval (OFF/ON) | HumanEval+ | MBPP+ | BFCL Live | When2Call | 128K NIAH (SN/MN/ST/MT) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SFT-2ep | 49,11% | 47,95% | 51,01% | 55,65% / 55,12% | 43,80% / 43,80% | 58,60% / 56,38% | 28,05% | 29,89% | 40,39% | 30,00% | 100/96/68/72 |
| PPO-60 | 49,18% | 48,25% | 50,96% | 55,72% / 56,94% | 43,40% / 44,20% | 60,26% / 63,59% | 28,66% | 29,63% | 43,01% | 32,67% | 100/100/72/68 |
| Instruct (TIES_3way) | 50,67% | 48,01% | 51,14% | 55,72% / 54,13% | 44,60% / 44,80% | 60,63% / 59,70% | 29,27% | 32,28% | 49,78% | 38,67% | 100/96/64/72 |

## Requisitos de hardware

- VRAM estimada en bfloat16: unos 20,7 GB solo para pesos (tamaño del repo), más overhead de activaciones y caché KV para contexto largo; el contexto de 128K con GQA de 2 cabezas KV incrementa notablemente la memoria de caché.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 128K; RTX 4090 (24 GB) puede alojar los pesos en bf16 pero con margen muy ajustado para contextos largos.
- En GPU de consumo: posible en RTX 4090 con contextos moderados; para 128K se recomienda cuantización o GPUs de mayor memoria.
- Opciones de despliegue: transformers con `trust_remote_code=True` (documentado por el autor); vLLM, llama.cpp, Ollama y TGI no están confirmados para esta arquitectura personalizada (no disponible).
- Latencia y throughput: no disponibles; al ser MoE con 0,92B activos, la inferencia debería ser comparativamente ligera en cómputo, pero la memoria total de 10,34B condiciona el despliegue.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EA-v1-10B-A1B-128K-SFT | 10,34B / 0,92B | 128K | Apache-2.0 | Hugging Face (repo propio) |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Checkpoint de investigación, no un modelo de frontera: preentrenado desde cero sobre 1.01T tokens sin destilación, pensado como artefacto abierto para estudiar MoE dispersas y contexto largo.
- Agentes de código multi-turno: el autor reporta tasas de éxito del 0-5% en benchmarks de edición de repositorios (OpenCode/OpenHands, 20 tareas) incluso tras SFT multi-harness; no es apto para edición end-to-end de repositorios.
- Riesgo de alucinación: no cuantificado en la información disponible, pero esperable en un modelo de este tamaño y presupuesto de entrenamiento.
- Idiomas: solo inglés y chino documentados; sin soporte declarado para castellano.
- Contexto: aunque nativo de 128K, los resultados NIAH muestran degradación en las variantes ST/MT (64-72), lo que sugiere pérdida de recuperación en escenarios multi-aguja.
- Licencia Apache-2.0: permite uso comercial, pero el modelo requiere `trust_remote_code=True` con código personalizado, lo que implica revisar el código remoto antes de producción.
- Ratio atención-FFN muy bajo (6,8% de parámetros activos en atención): puede limitar el rendimiento en tareas que dependen fuertemente de la atención.

## Enlaces

- Hugging Face: https://huggingface.co/zch4/EA-v1-10B-A1B-128K-SFT
- Repositorio de código y scripts de entrenamiento/evaluación: https://github.com/zch4321/expert-attention-transformer
- Modelo Base: https://huggingface.co/zch4/EA-v1-10B-A1B-128K-Base
- Modelo Instruct: https://huggingface.co/zch4/EA-v1-10B-A1B-128K-Instruct
