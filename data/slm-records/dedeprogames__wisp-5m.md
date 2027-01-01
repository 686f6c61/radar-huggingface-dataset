# SLM-Records/DedeProGames__Wisp-5M

## Resumen
Wisp-5M es un modelo de lenguaje decoder-only de 5,1 millones de parámetros desarrollado por SLM-Records (perfil DedeProGames) dentro de la familia Wisp. Se entrenó desde cero sobre 3.000 millones de tokens de texto web en inglés, código y matemáticas. Emplea una arquitectura LLaMA estándar (RMSNorm, RoPE, SwiGLU, GQA y embeddings de entrada/salida atados), por lo que carga directamente con `transformers` mediante `LlamaForCausalLM` sin código personalizado.

El modelo tiene 2048 tokens de contexto y un vocabulario de 8.192 tokens (BPE byte-level). Es un modelo base, no ajustado para instrucciones, orientado a investigación, educación, experimentos en dispositivo y como borrador en decodificación especulativa. Su interés actual radica en demostrar que el entrenamiento de modelos diminutos puede hacerse con coste mínimo: el autor reporta unos 2,28 dólares en Hugging Face Jobs con una única NVIDIA Tesla T4. La familia Wisp incluye Wisp-15M y tiene previsto un Wisp-60M, todos comparables entre sí al compartir tokenizador y mismos datos en el mismo orden.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA (pre-norm RMSNorm, RoPE con theta 10.000, SwiGLU, GQA, sin sesgos, embeddings atados) |
| Parametros totales | 5,1M (5.115.456 según el Hub); 3,5M no-embedding |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo no documenta cuantizaciones GGUF ni INT8) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, LlamaForCausalLM) |

Datos adicionales del modelo: hidden size 192, 9 capas, 6 cabezas de atención, 2 cabezas KV (GQA), FFN de 512, tokenizador BPE de 8.192 tokens con dígitos separados individualmente y `<|endoftext|>` como BOS/EOS y separador de documentos.

## Arquitectura y entrenamiento
La arquitectura es un transformer decoder-only de perfil "deep-and-thin" (sigue la línea de MobileLLM), con 9 capas y dimensión 192. Usa RMSNorm previa, embeddings rotacionales, SwiGLU, atención con query groups (GQA) de 2 cabezas KV y embeddings de entrada/salida atados. La longitud de secuencia durante el entrenamiento es 2048 tokens, alineada con la ventana de contexto.

El entrenamiento cubrió 3.000 millones de tokens en 11.444 pasos de 262.144 tokens, sobre una mezcla de datos de 8.000 millones de tokens pre-tokenizada y barajada una sola vez en ventanas de 2048 tokens. La composición es: FineWeb-Edu (sample-100BT) 45%, DCLM-Baseline (global-shard_01) 35%, The Stack v3 (40 lenguajes populares, sin vendor files, ≤64 KB) 12% y FineMath (finemath-4plus) 8%. Se optimizó con Muon para las matrices ocultas más AdamW para embeddings y normas, LR pico de 0,01, weight decay de 0,1, y un schedule Warmup-Stable-Decay con 1% de warmup y decaimiento lineal durante el último 20% del entrenamiento. Se usó precisión mixta (bf16/fp16 con pesos maestros en fp32) y `torch.compile`, ejecutado en una NVIDIA Tesla T4 durante 340 minutos. No se reporta RLHF, DPO ni ajuste por instrucciones: es un modelo base.

## Capacidades
- Generación de texto autoregresiva en inglés con contexto de 2048 tokens.
- Continuación de texto y completado de documentos con formulación base (no conversacional).
- Generación de código limitada: entrenado con The Stack v3 pero sin garantías de corrección sintáctica o funcional.
- Cálculo aritmético incipiente gracias a la tokenización que separa dígitos individualmente, aunque los ejemplos de la model card muestran resultados incorrectos.
- No dispone de tool calling ni function calling.
- No dispone de modo agente ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni razonamiento extendido.
- Capacidad de servir como borrador en decodificación especulativa sobre un modelo grande compatible.

## Casos de uso
- Investigación sobre scaling laws y dinámica de entrenamiento: su coste es tan bajo (registro de ~2,28 USD) que permite reproducir curvas de pérdida y comparar configuraciones arquitectónicas con presupuesto mínimo.
- Educación en sistemas de ML: cargarlo con `transformers` sin código personalizado permite ilustrar el pipeline completo (tokenización, feedforward, generación) en un aula o portátil.
- Decodificación especulativa: sirve como modelo borrador de 5M parámetros para verificar candidatos generados por un modelo grande; su reducido tamaño implica un coste de verificación mínimo y la arquitectura LLaMA facilita la compatibilidad.
- Experimentación on-device: el tamaño de 5M parámetros cabe en CPU, Raspberry Pi o teléfonos, para prototipos de completado de texto sin GPU.
- Punto de partida para fine-tuning: el licenciamiento Apache 2.0 y el formato safetensors estándar lo hacen apto como base para ajustes específicos con coste muy bajo, aunque sin rendimiento práctico garantizado.
- Benchmark comparativo de la familia Wisp: al compartir datos, tokenizador y orden, permite estudiar el efecto del tamaño (5M frente a 15M y 60M planificado) de forma controlada.
- Análisis de lexicografía y tokenización: el tokenizador de 8.192 tokens con dígitos individuales sirve para estudiar efectos de tokenización en modelos pequeños.

## Benchmarks y rendimiento

Evaluación zero-shot con lm-evaluation-harness (acc_norm para HellaSwag/ARC/PIQA/OpenBookQA/SciQ, acc para WinoGrande/LAMBADA). Referencia Pythia-70M según las evaluaciones publicadas por EleutherAI.

| Tarea | Wisp-5M | Pythia-70M | Aleatorio |
|---|---|---|---|
| HellaSwag | 27,1 | — | 25,0 |
| ARC-Easy | 32,7 | 35,0 | 25,0 |
| ARC-Challenge | 22,7 | 22,1 | 25,0 |
| PIQA | 54,2 | 59,1 | 50,0 |
| WinoGrande | 48,6 | 52,8 | 50,0 |
| OpenBookQA | 24,6 | — | 25,0 |
| SciQ | 60,2 | 55,2 | 25,0 |
| LAMBADA | 16,8 | 18,5 | 0,0 |
| LAMBADA ppl | 266,9 | 142,4 | — |

Pérdida de entropía cruzada en documentos retenidos (nats/token, menor es mejor):

| FineWeb-Edu | DCLM | Stack v3 | FineMath | Media |
|---|---|---|---|---|
| 3,228 | 3,456 | 1,768 | 2,575 | 2,757 |

La pérdida ponderada según la mezcla de entrenamiento (45/35/12/8) es de 3,080. El código tiene una pérdida mucho más baja porque es más predecible.

## Requisitos de hardware
- VRAM estimada: por debajo de 100 MB en FP16/BF16 para los pesos (5,1M parámetros), sin contar buffer de KV caché (9 capas, 2 cabezas KV, contexto de 2048, muy reducido).
- GPU recomendadas: cualquier GPU moderna cumple ampliamente; para entrenamiento y despliegues masivos se usó una NVIDIA Tesla T4 en Hugging Face Jobs. Funciona igualmente en A100, H100, RTX 4090 o incluso el GPU integrado de un portátil.
- Cabe en GPU de consumo sin problema; también en CPU y en dispositivos de borde.
- Despliegue: `transformers` (pipeline de Hugging Face), Text Generation Inference (el Hub lo etiqueta como endpoints_compatible y text-generation-inference); no se documenta soporte GGUF/llama.cpp en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se esperan latencias del orden de pocos milisegundos por token en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisp-5M | 5,1M | 2048 | 3B tokens | Apache 2.0 | Hugging Face (SLM-Records) |
| Wisp-15M | 15,5M | no disponible | 3B tokens (misma mezcla) | Apache 2.0 (según familia) | Hugging Face (DedeProGames) |
| Pythia-70M | 70M | no disponible en esta ficha | 300B tokens (Pile) | Apache 2.0 | EleutherAI, Hugging Face |

Wisp-5M se queda por debajo de Pythia-70M en la mayoría de tareas (ARC-Easy, PIQA, WinoGrande, LAMBADA) y sólo destaca en SciQ, lo cual es coherente con una diferencia de más de un orden de magnitud en parámetros y de dos órdenes en tokens. Wisp-15M es el comparable directo dentro de la familia; no se han publicado aquí sus resultados numéricos.

## Limitaciones y advertencias
- Modelo base sin ajuste por instrucciones: no responde a preguntas ni sigue instrucciones de forma conversacional.
- Riesgo alto de alucinación y de texto incoherente: los ejemplos de la model card muestran repeticiones y errores de aritmética y de derivadas.
- Conocimiento factual prácticamente nulo; el autor indica explícitamente que no se esperen hechos correctos.
- Sólo inglés; no se documenta multilingüismo.
- La ventana de contexto es de 2048 tokens, insuficiente para documentos largos.
- Licencia Apache 2.0, sin restricción comercial documentada, pero la aptitud práctica para producción es excluida por el propio autor.
- Los benchmarks en la mayoría de tareas quedan cerca del nivel aleatorio; no debe compararse con modelos de uso general.
- En la información disponible no consta el contenido íntegro de la sección de limitaciones de la model card (se corta al final).
- El identificador de Hugging Face es SLM-Records/DedeProGames__Wisp-5M, mientras que la model card referencia `DedeProGames/Wisp-5M`; la ruta de carga debe verificarse antes de usarla.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/DedeProGames__Wisp-5M
- Modelo Wisp-5M referenciado en la model card: https://huggingface.co/DedeProGames/Wisp-5M
- Modelo Wisp-15M: https://huggingface.co/DedeProGames/Wisp-15M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM-Baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset The Stack v3: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
