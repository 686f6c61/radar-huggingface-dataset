# Sudhanshuu/pixir-4180k

## Resumen

PIXIR-4180K (`v0.1-base`) es un transformer decoder-only de 4.186.992 parámetros entrenado desde cero en PyTorch por el autor independiente Sudhanshuu, como núcleo del servicio chat.pixir.in. Emplea una arquitectura convencional Pre-LayerNorm con RoPE, activación GELU y embeddings de entrada y salida compartidos (tied), con 6 capas, 6 cabezas, dimensión de modelo 192 y dimensión de feed-forward 744.

Se trata de un checkpoint base de tipo small language model (SLM) cuyo objetivo declarado es la exploración educativa de internals de transformers, RoPE, bucles de entrenamiento e inferencia con caché KV, además de servir como punto de partida antes de un futuro ajuste por instrucciones. Su relevancia es limitada pero clara: demuestra el pipeline completo de entrenamiento from-scratch con presupuesto mínimo (una Tesla T4 en Colab) y publica todos los hiperparámetros y datos de entrenamiento.

El entrenamiento consistió en 4.575 pasos de optimización con AdamW y schedule coseno, sobre 74.956.800 tokens de HuggingFaceFW/fineweb-edu (`sample-10BT`), con tokenizador BPE a nivel de byte propio de 8.192 entradas y ventana de contexto fija de 512 tokens. Los resultados de validación son loss 4.0759 y perplejidad 58.90.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Pre-LayerNorm, RoPE, GELU, embeddings tied) |
| Parametros totales | 4.186.992 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (no se documentan formatos cuantizados) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo en PyTorch) |
| Capas / cabezas / d_model / d_head / d_ff | 6 / 6 / 192 / 32 / 744 |
| Tokenizador | BPE a nivel de byte propio, vocabulario 8.192 (PAD=0, BOS=1, EOS=2, UNK=3, normalizacion NFC, sensible a mayusculas) |
| Datos de entrenamiento | HuggingFaceFW/fineweb-edu (sample-10BT, licencia ODC-By v1.0), 74.956.800 tokens |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar con normalización Pre-LayerNorm, codificación posicional rotatoria (RoPE), activación GELU y pesos de embedding de entrada y salida atados. La configuración (hash `4c68278a1604`) verifica 4.186.992 parámetros mediante el script `scripts/count_params.py` incluido en el repositorio.

El entrenamiento se realizó en una sola etapa de preentrenamiento causal (next-token prediction) con 4.575 pasos de AdamW y schedule de learning rate coseno, función de pérdida de entropía cruzada y precisión mixta fp16 sobre una Tesla T4 de Colab. No hay etapa de RLHF ni DPO; el ajuste por instrucciones (SFT) está planificado para la fase 4 (`v0.2-instruct`) con un dataset estrictamente separado. El tokenizador se entrenó sobre un slice independiente de 50 MiB (11.070 documentos excluidos del preentrenamiento).

## Capacidades

- Generación de texto autoregresiva en inglés mediante next-token prediction.
- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable.
- Inferencia con caché KV (el autor lo documenta como modo de inferencia objetivo).
- Capacidad de continuación de texto y generación condicionada con sampling (temperatura, top-p, penalización de repetición).
- No dispone de tool calling, function calling, agentes, modo de razonamiento extendido ni vision, según la información disponible.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Exploración educativa de internals de transformer: el modelo y su configuración permiten inspeccionar RoPE, Pre-LayerNorm, embeddings atados y la implementación del bucle de entrenamiento, reproduciendo el pipeline completo con coste prácticamente nulo.
- Investigación de inferencia con caché KV: sus 6 capas y contexto de 512 tokens lo hacen adecuado para experimentar con implementaciones de KV-cache y medir su efecto en latencia y memoria.
- Desarrollo de tokenizadores propios: el repositorio documenta un BPE a nivel de byte de 8.192 entradas con tokens especiales explícitos, útil como caso práctico para estudiar entrenamiento de vocabulario y normalización NFC.
- Pruebas de pipelines de cuantización y despliegue: con ~4,2M de parámetros, un checkpoint de 0.0 GB en el Hub es ideal para validar flujos de cuantización, exportación a GGUF y despliegue en CPU sin coste de infraestructura.
- Baseline de referencia para modelos pequeños: permite comparar pérdida y perplejidad (loss 4.0759, PPL 58.90) frente a experimentos posteriores del propio autor o de terceros con arquitecturas similares.
- Fase de transición hacia un modelo instruct: el checkpoint `v0.1-base` sirve como punto de partida documentado para reproducir el ajuste SFT planificado (`v0.2-instruct`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos publicados son de validación del preentrenamiento:

| Metrica | Valor |
|---|---|
| Validation loss | 4.0759 |
| Perplejidad | 58.90 |
| Tokens vistos en entrenamiento | 74.956.800 |
| Pasos de optimizacion | 4.575 |
| Precision de tareas (gramatica / rewrite / QA) | Planificado en fase 4 (`v0.2-instruct`) |
| Throughput de inferencia (KV-cached) | Planificado en fase 5 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (4.186.992 parámetros × 4 bytes ≈ 16,7 MB de pesos, más overhead de activaciones y caché KV para 512 tokens).
- Cabe holgadamente en cualquier GPU consumer, incluido modelos con poca VRAM (GTX 1050, RTX 3050, integradas), así como en CPU convencional.
- GPU recomendadas para entrenamiento: el autor usó una Tesla T4 de Colab con AMP fp16; el tamaño permite entrenar en cualquier GPU de 8 GB o superior.
- Opciones de despliegue: al ser pesos en safetensors de PyTorch, el despliegue directo se realiza con transformers o PyTorch puro; no se documentan exportaciones a GGUF ni integración con llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el autor indica que el throughput con KV-cache se medirá en la fase 5.

## Comparativa con modelos similares

No se han publicado comparativas del autor frente a otros modelos en la información disponible. A título orientativo, este modelo se sitúa en la categoría de SLMs de preentrenamiento educativo; no hay datos de rendimiento comparables para contrastar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PIXIR-4180K | 4,19M | 512 tokens | MIT | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Capacidad muy reducida (4,19M de parámetros): conocimiento del mundo muy limitado, escaso razonamiento multi-paso y baja consistencia conversacional a largo plazo.
- Es un checkpoint base sin ajuste por instrucciones: no responde siguiendo instrucciones; en decodificación greedy puede repetir texto si no se aplican temperatura, top-p o penalización de repetición.
- Riesgo de alucinación factual sin recuperación externa (el autor menciona PIXIR Search como complemento).
- Ventana de contexto fija de 512 tokens, insuficiente para documentos largos o diálogos extensos.
- Entrenado únicamente en inglés; no soporta español ni otros idiomas de forma fiable.
- No apto para decisiones de alto riesgo en ámbitos médico, legal, financiero o de seguridad.
- El autor no ha publicado evaluación de benchmarks ni comparativas.
- Aunque la licencia MIT permite uso comercial, el estado de desarrollo (v0.1-base) lo hace desaconsejable para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Sudhanshuu/pixir-4180k
- Servicio asociado del autor: https://chat.pixir.in
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
