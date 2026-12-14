# Xerv-AI/Torus-0.1

## Resumen

Torus 0.1 es un modelo de lenguaje causal de 128,6 millones de parámetros desarrollado por Xerv-AI, entrenado con una variante de *predictive coding* incremental (iPC) que sustituye la retropropagación global extremo a extremo por actualizaciones locales por bloque. El modelo combina recurrencia circular con pesos compartidos (6 bloques únicos aplicados dos veces, 12 capas efectivas), FlashAttention y salida temprana condicionada por confianza, además de un mecanismo de aprendizaje continuo en línea (`ipc_step`) que permite adaptar los pesos durante la inferencia.

La propuesta es relevante como experimento reproducible de entrenamiento biológicamente inspirado: el autor publica comparaciones controladas contra un transformer causal de clase 50M sobre 32,77 millones de tokens de FineWeb-Edu, con registros JSON de consumo energético medidos en una única AMD Instinct MI300X. No obstante, se trata de un modelo de investigación con ventana de contexto de 512 tokens, entrenamiento exclusivamente en inglés y un volumen total de 1.050 millones de tokens, muy lejos de los estándares de producción.

La licencia Apache 2.0 y el tamaño reducido del repositorio (0,5 GB) facilitan su inspección y reproducción, pero su adopción práctica está limitada por el contexto corto, el idioma y la ausencia de benchmarks estándar publicados (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con recurrencia circular (6 bloques únicos × 2 bucles), RMSNorm + RoPE + Flash SDPA + SwiGLU, puertas de bucle aprendidas y salida temprana |
| Parametros totales | 128.607.232 (capacidad efectiva ~257M por reutilización de capas) |
| Parametros activos | no disponible (no es MoE; la salida temprana reduce cómputo por token, no parámetros) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El backbone consta de 6 bloques Transformer únicos que se aplican dos veces en bucle, dando 12 capas efectivas. Cada bloque usa pre-norm RMSNorm (eps = 1e-6), RoPE con theta = 10000, atención Flash SDPA con `is_causal=True` y FFN SwiGLU con d_ff = 2816 sobre una dimensión oculta de 1024 (16 cabezas, head_dim = 64). La especialización por bucle se logra mediante puertas residuales aprendidas `loop_gates[n_loops, n_unique, d_model]`. El tokenizador es tiktoken (gpt2) con vocabulario de 50.257 tokens ampliado a 50.304 por alineación con tensor cores; la cabeza LM está atada a los embeddings.

El entrenamiento usa iPC: cada bloque recibe un estado de actividad desconectado (`detach`) y se actualiza con gradientes locales derivados del error de predicción, propagado de arriba abajo con amortiguación `gamma_x = 0.90` y sin grafo de autograd entre capas. El autor reconoce explícitamente que con `gamma_x = 1.0` el método se reduce matemáticamente a retropropagación por bloques, por lo que mantiene el amortiguamiento para diferenciarse. Los datos son FineWeb-Edu (sample-10BT) y yahma/alpaca-cleaned para el ajuste supervisado, con un total de 1.050 millones de tokens en la fase de escalado. Todo el entrenamiento y las ablaciones se ejecutaron en una AMD Instinct MI300X VF (196,3 GB HBM3, 304 CUs, gfx942) con PyTorch 2.13.0+rocm7.1 en bfloat16 y medición de potencia por socket con `amd-smi`.

## Capacidades

- Generación de texto causal en inglés con ventana de 512 tokens.
- Salida temprana condicionada por confianza: si la probabilidad máxima del siguiente token supera el umbral tau tras el primer bucle, se emite la predicción sin ejecutar el segundo bucle.
- Aprendizaje continuo en línea mediante `ipc_step`, que permite adaptar los pesos a nuevos datos durante la inferencia.
- Ajuste supervisado con alpaca-cleaned, lo que le otorga cierta capacidad de seguir instrucciones simples.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de visión, audio ni modo de razonamiento extendido.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Investigación en reglas de aprendizaje local: el modelo sirve como banco de pruebas reproducible para comparar iPC frente a retropropagación por bloques, con logs JSON y scripts de ablación incluidos en el repositorio.
- Experimentos de aprendizaje continuo: `ipc_step` permite estudiar adaptación en línea a dominios nuevos sin reentrenamiento completo, útil en entornos de investigación sobre plasticidad y olvido catastrófico.
- Inferencia con presupuesto energético ajustable: la salida temprana por confianza permite reducir cómputo y consumo en tokens "fáciles", un escenario interesante para estudiar eficiencia en hardware AMD ROCm.
- Generación de texto corto en inglés: borradores, resúmenes de una o dos frases o completado de plantillas donde 512 tokens de contexto sean suficientes.
- Ajuste fino supervisado de bajo coste: con 128,6M de parámetros y licencia Apache 2.0, es viable afinarlo en una sola GPU consumer para tareas de nicho en inglés.
- Docencia y divulgación: su arquitectura compacta y su documentación detallada lo hacen adecuado para explicar predictive coding, recurrencia con pesos compartidos y salida temprana en cursos o talleres.
- Prototipado de pipelines de evaluación energética: los scripts de medición de potencia con `amd-smi` pueden reutilizarse para comparar estrategias de decodificación en GPUs AMD.

## Benchmarks y rendimiento

Los datos disponibles son de perplejidad de validación sobre FineWeb-Edu (sample-10BT) en ablaciones internas del autor, no benchmarks estándar.

| Configuracion | val_ppl | Notas |
|---|---|---|
| ipc_v1 (MSE local puro) | 2116,01 | Desajuste de escala 1/(B*T); 24,6 % menos VRAM (19,92 GB vs 26,41 GB) |
| ipc_v2 (normalización corregida + skip_alpha 0.25) | 273,44 | Ruido desalineado en capas intermedias |
| ipc_v3 (gamma_x = 1.0) | 145,39 | Equivale a retropropagación por bloques; iguala al transformer (4,9794) |
| ipc_v4_true_local (skip_alpha 0.0) | 162,08 | 24,6 % menos VRAM (19,91 GB), pero 18 % más lento (2,19 kJ/1M tok) |
| alt_sparse_ipc | 1307,58 | Fallo por saltar la mitad de bloques inferiores |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 0,26 GB solo para pesos (128,6M × 2 bytes), más activaciones y caché KV para 512 tokens; cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU AMD con ROCm 7.1 (el autor valida en MI300X) o NVIDIA con CUDA; para reproducción exacta del entorno, una MI300X.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060, RTX 4090 o equivalentes AMD (RX 7900 XTX con ROCm).
- Opciones de despliegue: el repositorio usa PyTorch puro con safetensors; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. La decodificación con salida temprana requiere implementación propia.
- Latencia y throughput: no disponible. El autor reporta consumo energético de 2,19 kJ por millón de tokens para la variante iPC local puro, pero no cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Torus 0.1 | 128,6M | 512 | Apache 2.0 | iPC con recurrencia circular y salida temprana |
| GPT-2 small | 124M | 1024 | MIT | Transformer causal clásico |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | Transformer causal con datos curados |
| Pythia-160M | 160M | 2048 | Apache 2.0 | Transformer causal con suite de interpretabilidad |

La comparación de rendimiento con estas alternativas no está disponible: el autor solo publica perplejidad frente a su propio transformer de control de clase 50M, no frente a modelos públicos de tamaño similar.

## Limitaciones y advertencias

- Ventana de contexto de 512 tokens, insuficiente para la mayoría de aplicaciones conversacionales o de recuperación aumentada.
- Entrenamiento exclusivamente en inglés; no hay evidencia de competencia multilingüe.
- Solo 1.050 millones de tokens de entrenamiento, un volumen muy bajo que se traduce en conocimiento factual limitado y alta propensión a alucinaciones.
- El propio autor documenta modos de fallo y ablaciones fallidas (alt_sparse_ipc, v1, v2), lo que indica que la receta iPC es frágil a hiperparámetros.
- La salida temprana introduce comportamiento no determinista en el coste computacional por token: la latencia depende de la confianza del modelo, lo que complica el dimensionamiento de infraestructura.
- El aprendizaje continuo en línea puede provocar olvido catastrófico o deriva de pesos si se aplica sin control; no se documentan salvaguardas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción y no se ofrecen garantías ni evaluaciones de seguridad.
- No se publican datos de sesgo, toxicidad ni evaluaciones de alineamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xerv-AI/Torus-0.1
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de ajuste supervisado: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Registros de resultados y ablaciones: carpeta `results/` dentro del repositorio del modelo
- No se han encontrado en la búsqueda web papers, blogs o demos adicionales asociados al modelo.
