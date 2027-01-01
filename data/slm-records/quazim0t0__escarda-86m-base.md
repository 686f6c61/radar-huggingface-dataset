# SLM-Records/Quazim0t0__Escarda-86M-Base

## Resumen
Escarda-86M-Base es un modelo de lenguaje decoder-only de aproximadamente 86 millones de parámetros (97.272.836 parámetros según los metadatos del Hub, con pesos atados) desarrollado por SLM-Records / Quazim0t0. Se trata de un modelo entrenado desde cero una arquitectura propia denominada SpikeWhaleLM, con Multi-head Latent Attention (MLA), memoria de n-gramas (engram), capas de hash-lookup, hyper-connections, refinamiento HRM y predicción multi-token (MTP) al estilo DeepSeek-V3. Está entrenado sobre unos 20.000 millones de tokens de HuggingFaceFW/fineweb-edu, lo que equivale a unas 233 veces el número de parámetros, muy por encima del óptimo de Chinchilla para su tamaño.

Es la variante base (no instruct, no chat) de la familia Escarda: el checkpoint publicado es una instantánea destilada con JEPA del modelo base, pensada para seguir preentrenando o aplicar SFT, no para usarse como asistente conversacional. Su relevancia radica en que explora combinaciones arquitectónicas poco habituales en modelos de menos de 100M (MLA con un solo KV head, n-gram engram, MTP, JEPA) y en que sirve como banco de pruebas con contexto de 4096 tokens y licencia Apache-2.0 permisiva, lo que permite experimentar con costes muy bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer, `SpikeWhaleLM` (`model_type: spike_whale`) |
| Parametros totales | ~85,7M (pesos atados, `tie_word_embeddings=True`); 97.272.836 según metadatos del Hub |
| Parametros activos | no disponible (FFN denso; MoE desactivado en esta release) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Hidden size / capas | 640 / 16 |
| Atencion | 10 query heads (`head_dim=64`), 1 KV head (MQA), MLA con Q/O comprimidos en rango 128, RoPE (16) + NoPE (48), QK-norm |
| Vocabulario | 16.512 tokens (`SpikeTokenizer`, byte-level length-max) |
| Biblioteca | transformers (`trust_remote_code=True`) |
| Tamano del repositorio | ~0,4 GB |

## Arquitectura y entrenamiento
SpikeWhaleLM es un decoder-only de 16 capas y 640 dimensiones ocultas con embeddings atados. El bloque de atención usa Multi-head Latent Attention (MLA + XSA) con proyecciones Q y O comprimidas mediante LoRA de rango 128, diez cabezas de consulta de dimensión 64 y una única cabeza KV (MQA). Cada cabeza divide su dimensión en 16 para RoPE y 48 para NoPE, y aplica QK-norm. Además de la atención, incorpora una tabla de memoria de n-gramas (engram) con compuertas que hace hash de n-gramas locales hasta trigramas en 4096 filas y los mezcla en la conexión residual; dos capas de hash-lookup que aportan características direccionables por contenido junto a los embeddings de token; hyper-connections para residuales ensanchados con enrutamiento Sinkhorn en lugar de una suma simple; un refinamiento HRM que ejecuta una pasada latente adicional sobre los estados ocultos antes de la cabeza de salida; y una cabeza extra de Multi-Token Prediction (MTP) al estilo DeepSeek-V3 que solo se usa en entrenamiento. El FFN es denso: aunque el bloque contempla MoE, está desactivado en esta publicación.

El entrenamiento parte de cero sobre unos 20.000 millones de tokens de `HuggingFaceFW/fineweb-edu` (~28.000 pasos) y el checkpoint publicado es una destilación JEPA del base, es decir, una instantánea entrenada con predicción de latentes futuros (JEPA) juntamente con el refinamiento HRM, algo que la tarjeta del modelo destaca frente a variantes como Byrne, que omite JEPA. No se menciona RLHF ni DPO. El presupuesto de datos (~233 tokens/parámetro) está muy por encima del óptimo de Chinchilla (~20 tokens/parámetro): según el ajuste publicado, el modelo está sobreentrenado unas 4,6 veces respecto al óptimo computacional para 86M (~4,3B tokens), y el codo de rendimientos decrecientes se sitúa hacia los 22,5B tokens. El análisis concluye que el modelo está limitado por parámetros y no por datos (término de capacidad ~0,82 nats frente a ~0,54 nats del término de datos).

## Capacidades
- Generación de texto autoregresiva en inglés con continuación de log-likelihood, orientada a extracción de características y modelado de lenguaje.
- Soporte de contextos de hasta 4096 tokens, adecuado para secuencias cortas y experimentación.
- Tokenizador consciente de ChatML (`<|im_start|>`, `<|im_end|>`, etiquetas think, marcadores de tool-call, `<begin_solution>`/`<end_solution>`), lo que facilita aplicar SFT posterior con formato de chat.
- Cabeza de predicción multi-token disponible durante el entrenamiento (no en inferencia).
- Modelo base sin alineamiento conversacional: no está optimizado para seguir instrucciones ni para diálogo.
- Capacidades multilingues limitadas al inglés.
- No se documentan capacidades de visión, audio ni tool calling en inferencia para este checkpoint.

## Casos de uso
- Punto de partida para preentrenamiento continuado: por sus ~86M de parámetros y licencia Apache-2.0, se puede reanudar entrenamiento sobre dominios específicos (código, documentos técnicos) en una sola GPU de consumo y verificar cambios de pérdida con rapidez.
- SFT y ajuste a formato de chat: el tokenizador ya incluye marcadores ChatML y etiquetas think, de modo que la conversión a un modelo instruct requiere solamente un dataset de instrucciones y un bucle de ajuste pequeño.
- Extracción de características y representaciones: la etiqueta `feature-extraction` y las capas de hash-lookup lo hacen útil para experimentos de embeddings de frases o clasificación lineal sobre modelos diminutos.
- Investigación sobre arquitecturas eficientes: permite reproducir y probar ablaciones de MLA, MQA, engram, hyper-connections o HRM a una escala que cabe en portátiles y en presupuestos de investigación académica.
- Benchmarking de tokenizadores: al ser un tokenizador byte-level greedy longest-match no BPE, sirve para medir el impacto del tokenizador en perplejidad por byte en inglés frente a modelos BPE de tamaño comparable.
- Prototipado educativo de pipelines de transformers: se carga con `AutoTokenizer` y `AutoModelForCausalLM` usando `trust_remote_code=True` y permite enseñar el ciclo completo de preentrenamiento, destilación JEPA y evaluación zero-shot sin infraestructura grande.
- Evaluación de destilación JEPA: el checkpoint es un buen caso de estudio para medir hasta qué punto una destilación JEPA altera pérdida frente a capacidades aguas abajo.

## Benchmarks y rendimiento

Evaluación zero-shot de opción múltiple por log-likelihood de continuación sobre los splits de validación/test de cada tarea. `byte_ppl` es `exp(sum_NLL_nats / total_UTF8_bytes)` en WikiText-2 test; BLiMP es la fracción de pares mínimos con `logprob(good) > logprob(bad)` (12 paradigmas × 150).

| Metrica | Valor |
|---|---|
| WikiText-2 byte_ppl (↓) | 2,2228 |
| BLiMP acc (↑) | 0,7144 |

| Tarea | acc | ± | acc_norm | ± |
|---|---|---|---|---|
| arc_easy | 0,3801 | 0,0100 | 0,3615 | 0,0099 |
| arc_challenge | 0,1886 | 0,0114 | 0,2235 | 0,0122 |
| hellaswag | 0,2759 | 0,0045 | 0,2832 | 0,0045 |
| winogrande | 0,5162 | 0,0140 | - | - |
| piqa | 0,5843 | 0,0115 | 0,5631 | 0,0116 |
| openbookqa | 0,1300 | 0,0150 | 0,2500 | 0,0194 |
| boolq | 0,5138 | 0,0087 | - | - |

| ArithMark-2.0 | Valor |
|---|---|
| acc | 0,2536 ± 0,0087 |
| acc_norm | 0,2348 ± 0,0085 |

n = 2500; el azar en ArithMark-2.0 corresponde a 0,25, por lo que el resultado está aproximadamente al nivel de azar. La tarjeta del modelo califica este checkpoint como la variante con menor perplejidad por byte de la familia Escarda pero con rendimiento aguas abajo más débil, y advierte explícitamente de que la perplejidad no es una clasificación de capacidad. No se han publicado resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware
- VRAM estimada en fp32: ~350 MB para 86M de parámetros; en fp16/bf16: ~175 MB; en cuantización de 8 bits: ~90 MB; en 4 bits: ~45-50 MB (estimaciones teóricas a partir del número de parámetros, la tarjeta no publica valores medidos).
- Cabe con holgura en cualquier GPU de consumo: desde GPUs de 4 GB (GTX 1650, RTX 3050) hasta RTX 4090, A100, H100 o incluso CPU, con margen para cachés KV de 4096 tokens (1 KV head con MLA, muy pequeña).
- Despliegue: `transformers` con `trust_remote_code=True` es la vía documentada. vLLM, llama.cpp, Ollama o TGI requieren soporte de la arquitectura `spike_whale`; no se documenta compatibilidad en la tarjeta, por lo que debe considerarse no disponible sin portar el código.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Escarda-86M-Base | ~85,7M | 4096 | Apache-2.0 | Base destilado con JEPA, entrenado con ~20B tokens, encoder MQA/MLA y tokenizador propio |
| Quazim0t0/Escarda-86M | ~85,7M | 4096 | no informada en la ficha | Hermano chat, misma pila SpikeWhaleLM |
| Modelos base pequenos tipo GPT-2 (124M) / Pythia-70M / SmolLM | 70M-135M | 1024-2048 según modelo | MIT / Apache-2.0 según modelo | Contexto y arquitectura distintos; no se han comparado en la información disponible |
| Byrne (variante citada por el autor) | no disponible | no disponible | no disponible | Variante que elimina JEPA y conserva solo HRM |

No se han publicado comparaciones directas con estos modelos en la información proporcionada; los datos de la tabla anterior son referencia de categoría, no resultados de benchmarking conjunto.

## Limitaciones y advertencias
- Es un modelo base: no está entrenado para seguir instrucciones, por lo que generará continuaciones de texto y no respuestas dialogadas; para chat debe usarse el modelo hermano o aplicar SFT.
- Solo inglés: no hay soporte multilingue documentado y el tokenizador es byte-level, lo que penaliza idiomas no ingleses.
- Rendimiento aguas abajo bajo: en el suite de opción múltiple la mayoría de tareas están cerca del azar o por debajo de modelos base de tamaño similar, y ArithMark-2.0 (0,2536) equivale a azar (0,25).
- Riesgo de alucinación elevado en usos generativos por su tamaño y perplejidad: no debe usarse en producción para tareas factuales sin supervisión.
- El modelo requiere `trust_remote_code=True` para cargar `spike_tokenizer.py` y el código de `spike_whale`; hay que revisar ese código antes de ejecutarlo en entornos no controlados.
- MoE desactivado y FFN denso: no se obtienen ventajas de rutas expertas; los parámetros efectivos coinciden con los totales.
- La cuantización y el soporte en runtimes de alto rendimiento no están documentados, por lo que el despliegue eficiente supone trabajo adicional de portado.
- Es un modelo experimental del hackatón "Small Models, Big Adventures" (entrenado con créditos de Modal): no hay garantías de mantenimiento ni de soporte a largo plazo.
- Licencia Apache-2.0: uso comercial permitido con atribución y sin aval; aun así, el bajo rendimiento limita el uso comercial real.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Quazim0t0/Escarda-86M-Base
- Ficha Hub indexada: https://huggingface.co/SLM-Records/Quazim0t0__Escarda-86M-Base
- Modelo chat relacionado: https://huggingface.co/Quazim0t0/Escarda-86M
- Demo (Space): https://huggingface.co/spaces/Quazim0t0/Escarda-86M-Chat
- Tarjeta de arquitectura (en el chat): https://huggingface.co/Quazim0t0/Escarda-86M#architecture
- Visor de arquitectura: https://hfviewer.com/Quazim0t0/Escarda-86M-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de evaluación ArithMark-2.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-2.0
