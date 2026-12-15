# wcardia/WM1-250M-Base

## Resumen

WM1-250M-Base es un modelo de lenguaje denso de 251 millones de parámetros entrenado desde cero en portugués e inglés por el autor independiente wcardia. Se trata de la variante base (preentrenamiento puro, sin contrato de chat) de la familia WM1-250M, sobre la que se construye la versión instructiva con soporte de herramientas WM1-250M. El entrenamiento se realizó íntegramente en GPUs de consumo (una RTX 5060 Ti, con las primeras ~21 horas en dos GPUs) sobre 17.000 millones de tokens, lo que lo convierte en un caso poco habitual de modelo entrenado desde cero con recursos limitados y foco explícito en portugués de Brasil.

Técnicamente emplea la arquitectura Qwen3.5 densa en su variante híbrida con atención lineal (`qwen3_5_text`): 18 capas, de las cuales 14 son de atención lineal DeltaNet y 4 de atención completa con intervalo 4. El vocabulario es de 32.768 tokens mediante el tokenizador Leire, un BPE a nivel de byte optimizado para portugués. La longitud de contexto de entrenamiento es de 2.048 tokens. Su relevancia actual radica en que demuestra que es viable entrenar un modelo multilingüe decente en portugués con hardware de consumo, publicando además sondas de evaluación propias (Knowledge-PT, Grammar-PT) y una comparativa independiente con modelos de tamaño similar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 denso (`qwen3_5_text`): 14 capas de atención lineal DeltaNet + 4 capas de atención completa (intervalo 4) |
| Parámetros totales | 251.222.848 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (ventana de entrenamiento; no recupera calidad más allá) |
| Tipos de cuantización | No disponible en la información proporcionada (pesos publicados en safetensors; se menciona GGUF como opción de despliegue vía llama.cpp) |
| Idiomas soportados | Inglés y portugués (portugués de Brasil); distribución de entrenamiento ~63 % PT / ~25 % EN |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (checkpoint HF con prefijos `model.*`, embeddings atados, sin `lm_head.weight`) |

Detalles adicionales de arquitectura: `hidden_size` 1024, 16 cabezas Q / 8 KV con GQA, `head_dim` 64, `intermediate_size` 2560 con activación SiLU, vocabulario de 32.768 tokens (tokenizador Leire) y embeddings atados (`tie_word_embeddings`). Tamaño del repositorio: 1,0 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 densa en versión híbrida: de las 18 capas totales, 14 utilizan atención lineal DeltaNet (GatedDeltaNet) y 4 utilizan atención completa, intercaladas con intervalo 4. Esta combinación busca reducir el coste computacional de la atención manteniendo capacidad de recuperación de contexto. El tokenizador Leire (32.768 tokens, BPE a nivel de byte) fue seleccionado tras un benchmark interno en cuatro dominios; según la model card, obtiene 262,9 tokens por cada 1.000 caracteres en portugués y 254,5 en inglés, con 0 % de tokens desconocidos y una compresión media de ~3,8 bytes por token.

La receta de entrenamiento combina el optimizador Muon para los pesos lineales y AdamW para embeddings y cabezas, con un schedule WSD (warmup, hold, cosine decay hasta cero), cuantización FP8 con cuantización diferida (`fp8_delayed`), `torch.compile` y DDP. El presupuesto total fue de 17.000 millones de tokens en aproximadamente 165 horas de reloj de GPU (~186 GPU-horas). La distribución de datos es ~63 % portugués, ~25 % inglés, ~5,5 % matemáticas y ~6 % código, con fuentes como Gigaverbo PT, Wikipedia PT, libros y Pindorama para portugués; FineWeb-Edu, UltraFineWeb, Wikipedia EN y cosmopedia para inglés; Megamath/Web_Pro y FineMath para matemáticas; y stack_edu_python y `translated_code` de MegaMath para código. No se menciona RLHF ni DPO: es un checkpoint exclusivamente de preentrenamiento.

## Capacidades

- Generación de texto y continuación de texto en modo completion, sin plantilla de chat.
- Cálculo de loglikelihood sobre secuencias, útil para evaluación y reranking.
- Capacidad base de razonamiento, matemáticas y código, limitada por el tamaño del modelo (251 M de parámetros).
- Multilingüe en inglés y portugués, con especial énfasis en portugués de Brasil.
- Punto de partida para fine-tuning: la versión instructiva WM1-250M se entrena a partir de este checkpoint.
- No incluye soporte nativo de tool calling ni de agentes en esta variante base; esas capacidades corresponden a la variante WM1-250M.
- No dispone de modo de razonamiento explícito ni capacidades de visión o audio.

## Casos de uso

- Fine-tuning específico de dominio en portugués: al ser un modelo base con licencia Apache-2.0, es un punto de partida económico para ajustar tareas como clasificación de textos, extracción de entidades o resumen en corpus portugueses, con la ventaja de que el tokenizador Leire comprime bien el portugués (~262,9 tokens/1k caracteres).
- Evaluación de modelos pequeños en investigación: sirve como referencia reproducible para estudiar el efecto de la atención lineal híbrida (DeltaNet + atención completa) en modelos de 250 M de parámetros entrenados en hardware de consumo.
- Generación de texto asistida y autocompletado en aplicaciones de bajo coste: su tamaño permite ejecutarlo en GPUs de consumo o incluso en CPU (con el fallback lento de PyTorch), adecuado para completar frases o párrafos en herramientas de escritura en portugués.
- Cálculo de loglikelihood para scoring: puede emplearse para puntuar candidatos en tareas de corrección gramatical o selección de respuestas, aprovechando su buen resultado en la sonda Grammar-PT (86,7 frente a 74,2 de gemma-3-270m).
- Investigación sobre tokenizadores: el modelo y el corpus Leire permiten reproducir y comparar el impacto de distintos tokenizadores (Leire, tucano32k, Llama-2) en modelos pequeños multilingües.
- Prototipado educativo: su entrenamiento completo en una RTX 5060 Ti con receta documentada (Muon, WSD, FP8 diferido) lo convierte en un caso de estudio práctico para aprender a entrenar modelos desde cero.
- Base para destilación o experimentos de decodificación especulativa: al ser un modelo pequeño y denso, puede actuar como modelo borrador en pipelines de decodificación especulativa junto a modelos mayores.

## Benchmarks y rendimiento

Métricas internas publicadas en la model card:

| Métrica | Valor |
|---|---|
| WikiText-2 (EN) | 1,105 bpb |
| WikiText-PT (PT) | 1,054 bpb |

Comparativa publicada (LM Evaluation Harness, EleutherAI):

| Métrica | LFM2.5-230M-Base | gemma-3-270m | Aurora2-400M-A20M | WM1-250M-Base |
|---|---|---|---|---|
| knowledge PT | 51,6 | 49,9 | 29,8 | 60,5 |
| Grammar PT | 55,0 | 74,2 | 46,7 | 86,7 |
| Winograd PT | 49,1 | 51,6 | 51,2 | 53,0 |
| InferBR | 33,2 | 33,3 | 33,2 | 33,4 |
| ASSIN2 | 48,7 | 50,0 | 50,0 | 49,3 |
| MMLU-PT | 35,7 | 24,9 | 24,3 | 24,2 |
| GPQA | 20,2 | 23,2 | 23,2 | 21,7 |
| HellaSwag | 39,3 | 41,4 | 38,4 | 32,4 |
| ARC Easy | 59,5 | 57,0 | 48,0 | 41,9 |
| ARC | 35,0 | 28,3 | 26,1 | 25,2 |
| PIQA | 63,3 | 68,2 | 67,3 | 59,1 |
| ArithMark3 | 48,1 | 37,0 | 37,6 | 32,5 |
| MMLU-EN | 39,9 | 26,1 | 24,4 | 24,8 |
| IFEval (strict) | 32,3 | 19,0 | 14,4 | 13,3 |

Los resultados muestran un rendimiento destacado en portugués (knowledge PT y Grammar PT) pero claramente inferior en inglés (HellaSwag, ARC, PIQA, MMLU-EN, IFEval) frente a LFM2.5-230M-Base y gemma-3-270m. La model card advierte de que las métricas `acc_norm` en inglés divergen de la convención de tokenizadores ingleses por el uso del tokenizador Leire.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 251 M de parámetros ocupan aproximadamente 0,5 GB de pesos, más activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU con 2-4 GB de VRAM. En cuantizaciones de 8 o 4 bits el uso sería aún menor (no se publican cifras oficiales).
- GPU recomendadas: cualquier GPU NVIDIA moderna con soporte CUDA; el autor entrenó el modelo en una RTX 5060 Ti. Para la ruta rápida de las capas DeltaNet se requiere CUDA con `flash-linear-attention` (fla) y, opcionalmente, `causal-conv1d`.
- GPU de consumo: sí, cabe en cualquier RTX 30/40/50 con 4 GB o más; también en GPUs integradas o CPU, aunque en CPU el kernel GDN de fla/Triton no está disponible y se usa un fallback de PyTorch correcto pero lento.
- Opciones de despliegue: transformers ≥ 5.x (probado en 5.17.0, sin `trust_remote_code`), vLLM (`vllm serve <repo>`, con soporte nativo del checkpoint text-only de Qwen3.5 y caché híbrida), y llama.cpp mediante GGUF. SGLang presenta un hueco upstream para `Qwen3_5ForCausalLM` (issue sgl-project/sglang#27872), por lo que se recomienda vLLM o llama.cpp.
- Latencia y throughput: no se publican cifras oficiales de latencia o tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| WM1-250M-Base | 251 M (denso) | 2.048 tokens | Apache-2.0 | Mejor en portugués (knowledge PT 60,5; Grammar PT 86,7) | Hugging Face (wcardia/WM1-250M-Base) |
| LFM2.5-230M-Base | ~230 M | No disponible | No disponible | Mejor en inglés (MMLU-EN 39,9; IFEval 32,3; ARC 35,0) | No disponible en la información |
| gemma-3-270m | ~270 M | No disponible | No disponible | Mejor equilibrio PT/EN (Grammar PT 74,2; PIQA 68,2) | No disponible en la información |
| Aurora2-400M-A20M | ~400 M totales / 20 M activos | No disponible | No disponible | Inferior en la mayoría de métricas de la tabla | No disponible en la información |

La comparativa procede de la propia model card del autor, ejecutada con LM Evaluation Harness. WM1-250M-Base gana en las sondas de portugués (knowledge PT, Grammar PT, Winograd PT, InferBR) pero pierde en casi todas las métricas de inglés frente a LFM2.5-230M-Base y gemma-3-270m.

## Limitaciones y advertencias

- Ventana útil de 2.048 tokens: RoPE y DeltaNet se entrenaron a ese horizonte; las posiciones más allá y la extrapolación con YaRN no recuperan calidad, ya que solo 4 de las 18 capas de atención escalan.
- Modelo pequeño: el razonamiento, la recuperación factual de largo alcance y el seguimiento de instrucciones son limitados; para uso interactivo se recomienda la variante instructiva WM1-250M.
- Sin contrato de chat: es un checkpoint base; no debe usarse directamente como asistente conversacional sin fine-tuning.
- El tokenizador Leire está optimizado para portugués; las métricas `acc_norm` en benchmarks de inglés divergen de la convención de tokenizadores ingleses, lo que complica comparaciones directas.
- Licencia Apache-2.0: permite uso comercial con atribución, pero la model card declara el modelo como "experimental use only" y de investigación.
- Riesgo de alucinación: inherente a un modelo de 251 M de parámetros entrenado sobre 17.000 millones de tokens; no debe usarse en aplicaciones donde la precisión factual sea crítica sin verificación.
- El kernel GDN de fla/Triton requiere CUDA; en CPU se usa un fallback lento.
- SGLang no soporta todavía la ruta text-only de Qwen3.5 (issue upstream), lo que limita las opciones de servido.
- No se han publicado datos sobre sesgos específicos más allá de la advertencia general de modelo experimental.

## Enlaces

- Hugging Face: https://huggingface.co/wcardia/WM1-250M-Base
- Variante instructiva con herramientas: https://huggingface.co/wcardia/WM1-250M
- Informe técnico completo (en portugués): https://wcardia.com.br/2026/12/treinei-um-modelo-de-linguagem-em-portugues-do-zero-conheca-o-wm1-250m/
- Dataset del tokenizador Leire: https://huggingface.co/datasets/raulmodena/leire-corpus
- Sonda Knowledge-PT v1: https://huggingface.co/datasets/wcardia/knowledge-pt
- Sonda Grammar-PT v1: https://huggingface.co/datasets/wcardia/grammar-pt
- Issue de SGLang sobre Qwen3.5 text-only: sgl-project/sglang#27872
