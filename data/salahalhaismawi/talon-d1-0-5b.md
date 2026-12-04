# SalahALHaismawi/Talon-D1-0.5B

## Resumen

Talon-D1-0.5B es un modelo de lenguaje decoder-only desarrollado por SalahALHaismawi y entrenado desde cero en PyTorch, sin recurrir a las clases de modelo de `transformers`. No es un asistente, sino un artefacto de investigación: un par de modelos base (una variante densa y una variante Mixture-of-Experts) entrenados en condiciones controladas para comparar ambas arquitecturas con parámetros activos igualados.

El repositorio contiene dos generaciones. La relevante es el "clean rerun", compuesto por una rama densa de 480,5 millones de parámetros y una rama MoE de 933,5 millones totales con 480,6 millones activos por token. Ambas comparten pila de atención, corpus (FineWeb-Edu, 20.000 millones de tokens), orden de datos y todos los hiperparámetros, y difieren únicamente en el bloque feedforward. La comparación se documenta en un artículo académico en preparación.

La relevancia del modelo es metodológica más que de producto: ofrece un protocolo verificado de comparación densa vs. MoE a parámetros activos igualados, con registros por ítem, historiales de entrenamiento y checkpoints intermedios publicados para permitir la reproducibilidad. Su ventana de contexto es de solo 2.048 tokens y no ha recibido ajuste por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RMSNorm, RoPE, GQA, SwiGLU); rama densa y rama MoE |
| Parametros totales | Densa: 480.463.872 / MoE: 933.547.008 |
| Parametros activos | Densa: 480.463.872 / MoE: 480.562.176 (0,02% superior) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos en bfloat16; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ambas ramas comparten la pila de atención: dimensión de modelo 1.024, 24 capas, Grouped Query Attention con 16 cabezas de consulta y 8 de clave-valor (dimensión de cabeza 64), RoPE con base 10.000, pre-norm RMSNorm con epsilon 1e-6, activación SwiGLU, vocabulario de 50.257 tokens con tokenizer GPT-2 BPE, embeddings no atados, sin dropout y sin sesgos. La rama densa usa una dimensión feedforward de 4.096 en todas las capas. La rama MoE sustituye el feedforward en las capas impares (12 de 24) por 8 expertos de dimensión 2.048 con enrutamiento top-2, router en float32, sin límite de capacidad ni descarte de tokens, y una pérdida auxiliar Switch de balanceo de carga con coeficiente 0,01.

El entrenamiento se realizó sobre FineWeb-Edu tokenizado una sola vez con el tokenizer GPT-2 en un flujo uint16 congelado: 9.765.625 secuencias de 2.048 tokens, con el 0,5% final reservado para validación. Se procesaron 19.999.490.048 tokens en 38.146 pasos de optimizador (524.288 tokens por paso), una época sin repetición. Optimizador AdamW (betas 0,9/0,95, epsilon 1e-8, weight decay 0,1, clipping de gradiente 1,0), calentamiento lineal de 500 pasos hasta 3,0e-4 seguido de decaimiento coseno hasta 3,0e-5, precisión bfloat16 con pesos maestros en float32, paralelismo DDP, semilla 1, sobre 8 GPU NVIDIA A100-SXM4-40GB, con PyTorch 2.7.1, CUDA 12.8 y Flash Attention 2.

## Capacidades

- Generación de texto autoregresiva y continuación de texto en inglés.
- Razonamiento de lenguaje natural de nivel base, sin ajuste por instrucciones.
- Capacidades de código y matemáticas no evaluadas en la información disponible.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Multilingüe limitado: solo inglés declarado.
- Sin modo de razonamiento explícito, visión ni audio.
- Capacidad de servir como artefacto de investigación reproducible: checkpoints intermedios en los pasos 10.000, 20.000 y 30.000, registros por ítem e historiales de entrenamiento.

## Casos de uso

- Investigación sobre arquitecturas MoE: permite reproducir la comparación densa vs. MoE a parámetros activos igualados con el código y los registros publicados, y verificar los resultados del artículo.
- Estudio de enrutamiento de expertos: los checkpoints de la rama MoE permiten analizar la distribución de carga entre expertos (la pérdida auxiliar final es 0,1202 nats, cercana a su suelo de 0,12) y el comportamiento del router top-2.
- Reproducibilidad de entrenamiento: los historiales y la configuración permiten auditar la programación de learning rate, el orden de datos y las aserciones automatizadas del protocolo.
- Evaluación de técnicas de tokenización: al usar un flujo uint16 congelado con GPT-2 BPE, sirve para estudiar el impacto del preprocesado en corpus de 20.000 millones de tokens.
- Benchmarking de eficiencia: la diferencia de tiempo por paso (3,05 s densa vs. 4,85 s MoE en 8 GPU, 1,59× más lento) permite calibrar modelos de coste para despliegues MoE.
- Experimentos de ajuste fino posteriores: al ser un modelo base pequeño con licencia Apache 2.0, puede servir como punto de partida controlado para estudiar SFT o DPO sobre una arquitectura conocida.
- Docencia y divulgación: implementación desde cero de RMSNorm, RoPE, GQA, SwiGLU y capas MoE sin `transformers`, útil como material de referencia.

## Benchmarks y rendimiento

Resultados del checkpoint final, evaluados con lm-evaluation-harness 0.4.9 en modo zero-shot, batch 16, bfloat16. La prueba de significación es el test exacto de McNemar sobre aciertos por ítem emparejados. La métrica es precisión normalizada por longitud para HellaSwag y PIQA (el resto de la tabla de benchmarks de la model card está truncado en la información disponible).

| Metrica | Densa | MoE | Diferencia |
|---|---|---|---|
| Pérdida held-out en el paso 38.000 | 2,4400 | 2,3755 | 0,0645 nats |
| Perplejidad held-out | 11,47 | 10,76 | — |
| Pérdida held-out, checkpoint final (8.000 secuencias, 16,4M tokens) | 2,4431 | 2,3777 | 0,0654 nats (IC 95%: 0,0647 a 0,0660) |
| Pérdida de entrenamiento, media de los últimos 1.000 pasos | 2,4467 | 2,3801 | 0,0666 nats |
| Tiempo mediano por paso en 8 GPU | 3,05 s | 4,85 s | MoE 1,59× más lento |

En esta ejecución de una sola semilla, la rama MoE alcanzó menor pérdida held-out y fue significativamente más precisa en cuatro de los diez benchmarks zero-shot; la rama densa no fue significativamente más precisa en ninguno. Los intervalos son de bootstrap por bloques emparejados sobre secuencias de validación y describen solo el muestreo de datos de evaluación: con una semilla por rama no puede atribuirse incertidumbre entre ejecuciones de entrenamiento a ninguna diferencia.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB para la rama densa (480M parámetros) y 1,9 GB para la rama MoE (933M parámetros), más overhead de activaciones y caché KV.
- En cuantización de 8 bits: alrededor de 0,5 GB (densa) y 0,9 GB (MoE). En 4 bits: alrededor de 0,25 GB y 0,5 GB respectivamente. Estas cifras son estimaciones a partir del recuento de parámetros; el autor no publica cuantizaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090 24 GB) es sobrada para inferencia. Para entrenamiento se usaron 8× A100-SXM4-40GB.
- Cabe en GPU consumer y en CPU.
- Opciones de despliegue: los pesos están en safetensors y la implementación es PyTorch propia, no `transformers`, por lo que la integración directa con vLLM, TGI u Ollama no está garantizada. llama.cpp requeriría conversión a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles para inferencia. Solo se conoce el tiempo de entrenamiento (3,05 s densa y 4,85 s MoE por paso en 8 A100).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Talon-D1-0.5B (densa) | 480M | 2.048 | Apache 2.0 | Base, sin instrucciones, entrenado desde cero en 20B tokens |
| Talon-D1-0.5B (MoE) | 933M totales / 480M activos | 2.048 | Apache 2.0 | Base, sin instrucciones, misma pila que la densa |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Modelo base e instruct, multilingüe, ampliamente desplegado |
| SmolLM2-360M | 362M | 8.192 | Apache 2.0 | Base e instruct, entrenado sobre corpus mayor |
| GPT-2 small | 124M | 1.024 | MIT | Referencia histórica; tokenizer compartido con Talon |

La comparación con modelos de producción no es directa: Talon no está ajustado por instrucciones y su contexto es mucho menor, pero su interés reside en la reproducibilidad del protocolo de comparación densa vs. MoE, que los modelos anteriores no ofrecen.

## Limitaciones y advertencias

- No es un asistente: no ha recibido ajuste por instrucciones ni RLHF/DPO, por lo que no sigue instrucciones de forma fiable.
- Ventana de contexto muy corta (2.048 tokens), insuficiente para la mayoría de aplicaciones de producción actuales.
- Solo inglés declarado; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación y de generar contenido sesgado o tóxico heredado de FineWeb-Edu, sin filtrado posterior documentado.
- Resultados de una sola semilla por rama: no puede atribuirse incertidumbre entre ejecuciones de entrenamiento a las diferencias observadas.
- La comparación de coste a igual tiempo de reloj no está controlada, ya que la rama MoE se mediría a mitad de la programación.
- El repositorio incluye modelos legacy de enero de 2026 (`base/`, `instruct/`) que no son los descritos en el artículo; conviene no confundirlos.
- El tamaño del repo (27 GB) incluye checkpoints intermedios y material suplementario, no solo pesos finales.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de ajuste por instrucciones y el contexto corto limitan su utilidad en producción.
- La implementación es propia y no usa `transformers`; la compatibilidad con ecosistemas estándar de despliegue no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/SalahALHaismawi/Talon-D1-0.5B
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Alpaca (tatsu-lab/alpaca): https://huggingface.co/datasets/tatsu-lab/alpaca
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Artículo de referencia: *A verified protocol for controlled comparison of dense and Mixture-of-Experts transformers at matched active parameters* (manuscrito en preparación, sin enlace público en la información disponible)
- Resto de enlaces (paper, blog, repos, demos): no disponibles en la información proporcionada
