# wcardia/WM1-Base

## Resumen

WM1-Base es un modelo de lenguaje denso de 251 millones de parámetros desarrollado por wcardia, entrenado desde cero en portugués e inglés sobre GPUs de consumo (RTX 5060 Ti). Emplea la arquitectura Qwen3.5 densa en una variante híbrida con atención lineal (DeltaNet) y 18 capas, de las cuales 14 son de atención lineal y 4 de atención completa. El entrenamiento consumió 17.000 millones de tokens con una distribución aproximada del 63 % portugués, 25 % inglés, 6 % código y 5,5 % matemáticas.

El modelo destaca por su enfoque en portugués brasileño: utiliza el tokenizador Leire de 32.768 entradas, optimizado específicamente para PT-BR, byte-level y con 0 % de tokens desconocidos. Es la base de la familia WM1, de la que deriva la variante de chat y herramientas WM1. Su relevancia radica en demostrar que un modelo de esta escala puede entrenarse íntegramente en hardware de consumo con una receta moderna (Muon + AdamW, FP8 con cuantización diferida, DDP) y obtener resultados competitivos en tareas de portugués frente a modelos similares de mayor presupuesto.

Es un modelo base sin contrato de chat: está pensado para continuación de texto, fine-tuning, completado y cálculo de log-verosimilitud, no para uso interactivo directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido Qwen3.5 (`qwen3_5_text`): 14 capas de atención lineal DeltaNet + 4 capas de atención completa (intervalo 4) |
| Parametros totales | 251.222.848 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (ventana útil de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; soporte GGUF vía llama.cpp mencionado) |
| Idiomas soportados | Inglés y portugués (entrenamiento ~63 % PT / ~25 % EN); metadatos del Hub indican `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (vía llama.cpp) |

## Arquitectura y entrenamiento

WM1-Base sigue la arquitectura Qwen3.5 densa en su variante híbrida con atención lineal. Cuenta con 18 capas: 14 de atención lineal DeltaNet (GatedDeltaNet) y 4 de atención completa con intervalo 4. La dimensión oculta es 1024, con 16 cabezas de consulta y 8 de clave (GQA), dimensión de cabeza 64 e intermedio de 2560 con activación SiLU. El vocabulario es de 32.768 entradas con embeddings atados (`tie_word_embeddings`), y la ventana de entrenamiento es de 2.048 tokens.

La receta de entrenamiento combina Muon para los pesos lineales y AdamW para embeddings y cabezas, con un schedule WSD (warmup, hold y decaimiento coseno hasta cero), FP8 con cuantización diferida (`fp8_delayed`) y `torch.compile` bajo DDP. Se entrenó en una RTX 5060 Ti (las primeras ~21 horas en dos GPUs) durante aproximadamente 165 horas de reloj (~186 GPU-horas), consumiendo 17.000 millones de tokens. Los datos provienen de Gigaverbo PT, Wikipedia PT, libros y Pindorama para portugués; FineWeb-Edu y UltraFineWeb con filtro de calidad, Wikipedia EN y ciencia/cosmopedia para inglés; Megamath/Web_Pro y FineMath para matemáticas; y stack_edu_python y `translated_code` de MegaMath para código.

El tokenizador Leire 32k es un BPE byte-level de 32.768 entradas elegido tras un benchmark interno en cuatro dominios. Frente a tucano32k y Llama-2 (32k SPM), Leire logra 262,9 tokens por 1.000 caracteres en PT y 254,5 en EN, con una compresión media de ~3,8 bytes por token y 0 % de tokens desconocidos.

## Capacidades

- Generación de texto y continuación de secuencia en portugués e inglés.
- Completado de texto y cálculo de log-verosimilitud (modelo base, sin plantilla de chat).
- Base para fine-tuning y entrenamiento de variantes instructivas (de ella deriva WM1 chat/tools).
- Razonamiento básico y conocimiento factual limitado por su escala de 251M parámetros.
- Capacidad matemática y de código básica (entrenado con ~5,5 % de matemáticas y ~6 % de código).
- No incluye tool calling, function calling ni soporte de agentes de forma nativa (requiere la variante WM1).
- No dispone de modo de razonamiento extendido ni etiquetas think.
- No soporta visión, audio ni multimodalidad.

## Casos de uso

- Fine-tuning para dominio portugués: el modelo sirve como punto de partida para ajustar tareas específicas en PT-BR (clasificación, extracción, resumen) gracias a su tokenizador optimizado y su licencia Apache 2.0 permisiva.
- Investigación sobre arquitecturas híbridas de atención lineal: permite estudiar el comportamiento de DeltaNet frente a atención completa en un modelo pequeño y reproducible, con la receta de entrenamiento documentada.
- Generación de texto y completado en aplicaciones de bajo presupuesto: con 251M parámetros cabe en GPUs de consumo y puede desplegarse para tareas de continuación de texto o autocompletado en entornos con recursos limitados.
- Evaluación de tokenizadores y métricas de compresión: el modelo y su tokenizador Leire sirven como referencia para comparar eficiencia de tokenización en PT y EN.
- Base para modelos de chat y herramientas: al ser el modelo fundacional de la familia WM1, se usa para entrenar la variante instructiva WM1 destinada a uso interactivo.
- Experimentación educativa y reproducción de entrenamiento: su coste (~186 GPU-horas en hardware de consumo) lo hace viable para laboratorios pequeños o proyectos académicos que quieran reproducir el pipeline completo.
- Cálculo de log-verosimilitud y scoring: útil para tareas de evaluación de perplejidad o puntuación de candidatos en pipelines de NLP.

## Benchmarks y rendimiento

Mediciones internas del autor:

| Metrica | Valor |
|---|---|
| WikiText-2 (EN) | 1,105 bpb |
| WikiText-PT (PT) | 1,054 bpb |

Comparativa con modelos similares (LM Evaluation Harness, EleutherAI):

| Metrica | LFM2.5-230M-Base | gemma-3-270m | Aurora2-400M-A20M | WM1-Base |
|---|---|---|---|---|
| **Portugues** | | | | |
| knowledge PT | 51,6 | 49,9 | 29,8 | 60,5 |
| Grammar PT | 55,0 | 74,2 | 46,7 | 86,7 |
| Winograd PT | 49,1 | 51,6 | 51,2 | 53,0 |
| InferBR | 33,2 | 33,3 | 33,2 | 33,4 |
| ASSIN2 | 48,7 | 50,0 | 50,0 | 49,3 |
| MMLU-PT | 35,7 | 24,9 | 24,3 | 24,2 |
| **Ingles** | | | | |
| GPQA | 20,2 | 23,2 | 23,2 | 21,7 |
| HellaSwag | 39,3 | 41,4 | 38,4 | 32,4 |
| ARC Easy | 59,5 | 57,0 | 48,0 | 41,9 |
| ARC | 35,0 | 28,3 | 26,1 | 25,2 |
| PIQA | 63,3 | 68,2 | 67,3 | 59,1 |
| ArithMark3 | 48,1 | 37,0 | 37,6 | 32,5 |
| MMLU-EN | 39,9 | 26,1 | 24,4 | 24,8 |
| IFEval (strict) | 32,3 | 19,0 | 14,4 | 13,3 |

WM1-Base destaca en conocimiento y gramática en portugués (60,5 y 86,7), pero queda por detrás de LFM2.5-230M-Base y gemma-3-270m en la mayoría de benchmarks en inglés. Las métricas `acc_norm` en inglés pueden divergir de la convención de tokenizadores ingleses por el tokenizador optimizado para PT.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5 GB en bfloat16 (251M parámetros), ~0,25 GB en cuantización de 8 bits y ~0,15 GB en 4 bits, más overhead de activaciones y caché.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en RTX 5060 Ti. Funciona en GPUs de consumo como RTX 3060, 4060, 4090, etc.
- Cabe holgadamente en GPUs de consumo; también en CPU, aunque el kernel GDN (fla/Triton) no está disponible en CPU y se usa un fallback de torch más lento.
- Opciones de despliegue: transformers ≥ 5.x (probado en 5.17.0, sin `trust_remote_code`), vLLM (soporte nativo de checkpoint text-only Qwen3.5), llama.cpp (GGUF). SGLang presenta un gap upstream con `Qwen3_5ForCausalLM` (issue sgl-project/sglang#27872).
- Para la ruta rápida de las 14 capas de atención lineal se recomienda `flash-linear-attention` (fla) y, opcionalmente, `causal-conv1d`; sin ellas hay un fallback de torch correcto pero lento.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Punto fuerte |
|---|---|---|---|---|
| WM1-Base | 251M | 2.048 | Apache 2.0 | Portugués (conocimiento y gramática) |
| LFM2.5-230M-Base | ~230M | no disponible | no disponible | Rendimiento general en inglés |
| gemma-3-270m | ~270M | no disponible | no disponible | Gramática PT y varios benchmarks EN |
| Aurora2-400M-A20M | ~400M | no disponible | no disponible | Intermedio en PT, débil en EN |

WM1-Base lidera en conocimiento PT (60,5) y gramática PT (86,7), pero pierde frente a LFM2.5-230M-Base y gemma-3-270m en MMLU-EN, HellaSwag, ARC, PIQA e IFEval. Aurora2-400M-A20M queda por detrás en casi todas las métricas PT.

## Limitaciones y advertencias

- Ventana útil de 2.048 tokens: RoPE y DeltaNet se entrenaron a ese horizonte; posiciones más allá y la extrapolación YaRN no recuperan calidad (solo 4 de 18 capas de atención escalan).
- Modelo pequeño: razonamiento, recuperación factual de largo alcance y seguimiento de instrucciones siguen siendo limitados; para uso interactivo se recomienda la variante instructiva WM1.
- El tokenizador Leire está optimizado para PT; las métricas `acc_norm` en benchmarks EN divergen de la convención de tokenizadores ingleses.
- Riesgo de alucinación y salidas factualmente incorrectas o engañosas en completados brutos.
- Uso experimental únicamente según el autor; no está pensado para producción sin fine-tuning.
- Sin plantilla de chat: no debe usarse como asistente conversacional directamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es experimental y sin garantías.
- El kernel GDN (fla/Triton) requiere CUDA; en CPU la inferencia es más lenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wcardia/WM1-Base
- Variante chat/tools WM1: https://huggingface.co/wcardia/WM1
- Informe técnico en portugués: https://wcardia.com.br/2026/12/treinei-um-modelo-de-linguagem-em-portugues-do-zero-conheca-o-wm1-250m/
- Dataset del tokenizador Leire: https://huggingface.co/datasets/raulmodena/leire-corpus
- Dataset Knowledge-PT v1: https://huggingface.co/datasets/wcardia/knowledge-pt
- Dataset Grammar-PT v1: https://huggingface.co/datasets/wcardia/grammar-pt
- Issue de SGLang: https://github.com/sgl-project/sglang/issues/27872
