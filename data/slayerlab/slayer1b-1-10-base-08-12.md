# SlayerLab/Slayer1B-1.10-Base-08.12

## Resumen

Slayer1B-1.10-Base-08.12 es un modelo base monolingüe-bilingüe (polaco e inglés) de 1.073.912.851 parámetros desarrollado por SlayerLab (Fabryka AI). No es un modelo instruct ni un asistente conversacional: se distribuye como base limpia, sin plantilla de chat, sin persona de asistente y sin ajuste de seguridad, pensada como punto de partida para SFT y RL posteriores orientados a flujos agénticos. Emplea una arquitectura transformer densa de 20 capas con atención multi-cabeza estándar (MHA), dimensión oculta 2048, 16 cabezas, SwiGLU, RMSNorm, RoPE con theta 5e5, QK-norm, value residual y embeddings atados.

Su relevancia inmediata está en el contexto: la versión instruct anterior (Slayer1B-1.10-Instruct-30.11) partía de un checkpoint con ventana de 4096 tokens, insuficiente para sesiones agénticas con salidas de herramientas y documentos. Esta entrega extiende el contexto a 16.384 tokens mediante un microanneal de 16k combinado con el checkpoint 9530 en un model soup 0.75/0.25, sin regresión en capacidades generales y con mejoras medibles en fluidez en polaco y en comportamiento agéntico.

El modelo se publica bajo licencia Apache-2.0, con pesos en safetensors y un repositorio de 2,1 GB. La model card documenta explícitamente que los benchmarks de opción múltiple fueron secundarios: el objetivo era construir una base más capaz, con contexto largo y fluida en polaco, para SFT y RL agénticos posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (20 capas, d=2048, 16 cabezas MHA, SwiGLU, RMSNorm, RoPE theta=5e5, QK-norm, value residual, embeddings atados) |
| Parametros totales | 1.073.912.851 (1.07B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (entrenado); anterior 4.096 |
| Tipos de cuantizacion | No disponible (la model card no enumera cuantizaciones publicadas) |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors); repo incluye config.json, tokenizer.json, load_slayer.py, train_gpt_ref_r23.py |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 20 capas con dimensión oculta 2048 y 16 cabezas de atención multi-cabeza estándar (no GQA), lo que condiciona el consumo de memoria en contexto largo. Incorpora SwiGLU en las FFN, RMSNorm, RoPE con theta 5e5 para favorecer la extrapolación de contexto, QK-norm, value residual y embeddings atados entre entrada y salida. El tokenizador es BPE de 32.768 tokens, sin cambios respecto a la línea 1.10.

El entrenamiento parte del checkpoint 9530 de la trayectoria de preentrenamiento Slayer1B-1.10, seleccionado por superar al 21450 en ARC, BoolQ y razonamiento en polaco. Sobre esa base se ejecutó un microanneal de contexto 16k (receta m12) y se fusionó con el checkpoint 9530 mediante un model soup con pesos 0.75 × m12 + 0.25 × 9530. La model card documenta que un intento previo de mid-training pesado (HighGear-B, 2.800 millones de tokens) extendía el contexto pero provocaba una regresión severa en razonamiento general (ARC −16 puntos), motivo por el que se descartó en favor del microanneal. No se especifican en la información disponible el volumen total de tokens de preentrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO (el modelo es base, sin ajuste de instrucciones).

## Capacidades

- Generación de texto autoregresiva en polaco e inglés como modelo base, sin plantilla de chat ni persona de asistente.
- Razonamiento de sentido común y respuesta a preguntas (ARC-Easy, ARC-Challenge, OpenBookQA, BoolQ, HellaSwag) en evaluación 0-shot.
- Comprensión lectora multilingüe limitada a polaco e inglés (Belebele en formato cloze).
- Modelado de lenguaje medido en bits-per-byte sobre FLORES y WikiText-2, con mejora específica en polaco.
- Comportamiento agéntico incipiente: la métrica `tool_none_ok` (no alucinar llamadas a herramientas cuando no son necesarias) sube de 51 a 70, lo que indica mejor calibración para no invocar herramientas de forma espuria.
- Manejo de contextos de hasta 16.384 tokens, adecuado para salidas de herramientas, extractos de páginas web y documentos de longitud media.
- No incluye capacidades de visión, audio, thinking mode ni tool calling nativo entrenado; se distribuye como base para que el SFT y el RL posteriores incorporen esas funciones.

## Casos de uso

- Punto de partida para SFT agéntico: el modelo sirve como base para entrenar un asistente con tool calling real; su contexto de 16k permite incluir trayectorias completas de llamadas a herramientas en las muestras de entrenamiento sin truncar.
- Entrenamiento por RL de agentes: la métrica `tool_none_ok` de 70 y la ausencia de sesgos de persona lo convierten en una base razonable para recompensas basadas en uso correcto de herramientas y en no invocar herramientas innecesarias.
- Modelado de lenguaje en polaco: con bpb de 0.836 en FLORES-PL, es adecuado para tareas de continuación, resumen y generación en polaco donde se requiera una base ligera y no un instruct.
- Preentrenamiento continuado y experimentación académica: al ser Apache-2.0 y 1.07B, permite experimentos de mid-training, annealing de contexto y model soups en hardware modesto, replicando la receta documentada.
- Evaluación comparativa de recetas de contexto largo: sirve como referencia reproducible para estudiar el compromiso entre extender contexto y preservar razonamiento general (el caso HighGear-B frente a m12).
- Generación de datos sintéticos bilingües: puede emplearse para producir corpus en polaco e inglés en pipelines de destilación o aumento de datos, dado su tamaño reducido y su licencia permisiva.
- Base para clasificación y extracción con fine-tuning: con 1.07B y contexto de 16k, es viable ajustar tareas de extracción de información sobre documentos medios en entornos con una sola GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (0-shot salvo indicación):

| Metrica | 30.11 Base (21450) | 1.10 @ 9530 | Base-08.12 (s_m12_0.75) | Delta vs 9530 |
|---|---:|---:|---:|---:|
| Contexto entrenado | 4.096 | 4.096 | 16.384 | 4x |
| ARC-Easy | 66.7 | 70.3 | 71.1 | +0.8 |
| ARC-Challenge | 36.2 | 39.1 | 38.8 | −0.3 |
| ARC letter-perm (A–D barajado) | — | 65.9 | 66.9 | +1.0 |
| OpenBookQA | 36.6 | 33.8 | 34.4 | +0.6 |
| HellaSwag | 54.3 | 56.5 | 55.9 | −0.6 |
| BoolQ | 59.6 (30.11 SFT) | 68.7 | 67.3 | −1.4 |
| Belebele PL / EN (cloze) | 24.8 (30.11 SFT) | 39.7 / 43.0 | 39.1 / 43.1 | −0.6 / +0.1 |
| bpb PL (FLORES) menor es mejor | — | 0.849 | 0.836 | −1.6% |
| bpb EN (FLORES / WikiText-2) menor es mejor | — | 0.873 / 0.854 | 0.871 / 0.851 | −0.2% / −0.4% |
| tool_none_ok (mayor es mejor) | — | 51 | 70 | +19 |
| Real-use (120 prompts PL/EN) | — | 0.622 | 0.630 | +0.008 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar de razonamiento, código o matemáticas en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 2,1 GB solo para pesos, más KV cache; con 16k de contexto y MHA de 16 cabezas sobre 20 capas, el KV cache añade del orden de 1,3 GB en fp16, por lo que se recomienda reservar 4-6 GB en total según lote.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,1 GB de pesos; en 4 bits, alrededor de 0,6 GB, más el KV cache correspondiente.
- GPU recomendadas: cabe con holgura en RTX 4090, RTX 4080, RTX 3090 y RTX 4070 Ti; también en A100, H100 y L40S para despliegues con lotes grandes o contexto completo.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más en fp16 y en GPU con 4 GB en cuantización de 8 bits, siempre que se limite el lote.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son viables; el repo incluye `load_slayer.py` para carga directa en PyTorch. Al no tener plantilla de chat, el despliegue debe gestionar el prompt manualmente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Slayer1B-1.10-Base-08.12 | 1.07B | 16.384 | pl, en | Apache-2.0 | Base para SFT/RL agéntico; sin benchmarks MMLU/HumanEval publicados |
| Slayer1B-1.10-Instruct-30.11 | 1.07B (misma línea) | 4.096 | pl, en | Apache-2.0 | Instruct previo; contexto 4x menor; peor `tool_none_ok` y bpb PL |
| Slayer1B-1.10 @ 9530 | 1.07B (misma línea) | 4.096 | pl, en | Apache-2.0 | Checkpoint base previo; referencia directa del model soup |
| Alternativas de ~1B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de terceros en la información proporcionada |

No se dispone de datos de benchmarks de modelos de terceros en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Es un modelo base: no tiene plantilla de chat, persona de asistente ni ajuste de seguridad; no debe usarse directamente como chatbot en producción sin SFT previo.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse principalmente en polaco e inglés, puede presentar sesgos culturales y lingüísticos de esos corpus.
- Riesgo de alucinación: inherente a un modelo base; la métrica `tool_none_ok` de 70 indica que aún alucina llamadas a herramientas en aproximadamente un 30% de los casos evaluados, por lo que no es fiable como agente sin entrenamiento adicional.
- Limitaciones de idioma: solo polaco e inglés documentados; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Limitaciones de contexto: 16.384 tokens es el máximo entrenado; no se documenta comportamiento más allá de esa ventana ni técnicas de extrapolación adicionales.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo no incluye cláusulas de seguridad; el usuario asume la responsabilidad del filtrado y la moderación en producción.
- Caveat de producción: la receta de model soup (0.75/0.25) y el microanneal no están validados fuera de la línea Slayer1B; los benchmarks publicados son 0-shot y de opción múltiple, con cobertura limitada de razonamiento, código y matemáticas.
- Advertencia sobre fechas: las fechas de creación y actualización del repositorio (2026-12-08) son posteriores a la fecha de esta ficha; conviene verificar la vigencia del artefacto antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/Slayer1B-1.10-Base-08.12
- Modelo base (checkpoints): https://huggingface.co/SlayerLab/Slayer1B-1.10-checkpoints
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos del autor.
