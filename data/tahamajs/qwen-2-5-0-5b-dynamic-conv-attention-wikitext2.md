# tahamajs/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` (494 millones de parámetros, 24 capas, dimensión oculta 896, 14 cabezas de consulta y 2 de clave/valor) en el que 18 de las 24 capas de atención se han sustituido por un operador de convolución causal dinámica por profundidad (`dynamic_conv_attention`) del proyecto NeuralOps. Lo publica el usuario tahamajs dentro de la iniciativa "Hoosha AI Attention Surgery Zoo", un banco de pruebas controlado para comparar arquitecturas de atención alternativas a la atención softmax cuadrática.

El checkpoint ha pasado por una destilación de conocimiento en dos etapas sobre WikiText-2 para recuperar la calidad tras la cirugía de atención, que deja la perplejidad en 356.266,72 en el momento del transplante y la reduce hasta 216,40 tras la destilación, frente a 15,38 del modelo docente original. Es relevante ahora porque documenta, con métricas verificadas en hardware consumer (RTX 3090), cuánto se degrada un modelo compacto de 0,5B al cambiar la atención por un operador subcuadrático y cuánto se puede recuperar con destilación de representaciones.

Se trata de un modelo de investigación, no de un sustituto listo para producción del Qwen2.5-0.5B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal basado en Qwen2.5-0.5B con topología híbrida `hybrid_3_1`: 18 de 24 capas con `DynamicConvAttention` y 6 capas con atención GQA nativa de Qwen2 |
| Parametros totales | 494M (modelo base Qwen/Qwen2.5-0.5B); parámetros exactos del checkpoint destilado no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (entrenado con secuencias de longitud 512) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16, 1035,20 MB, más un adaptador) |
| Idiomas soportados | inglés (`language: en` en la model card) |
| Licencia | MIT |
| Formato de pesos | Full FP16 (1035,20 MB) más adaptador; biblioteca `neuralops` |

## Arquitectura y entrenamiento

La base es `Qwen/Qwen2.5-0.5B`: 24 capas de decodificador, 494M de parámetros, D=896, H_q=14, H_kv=2 y d_h=64, con Grouped-Query Attention y RoPE (theta = 1.000.000). Sobre esa base se aplica una cirugía de atención determinista con ratio `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `DynamicConvAttention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax original como anclas de recuperación contextual y enrutamiento global. Las capas transplantadas heredan los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` preentrenados del docente, con expansión de cabezas KV de 2 a 14 mediante el adaptador.

`DynamicConvAttention` sustituye la atención por una convolución causal dinámica por profundidad: cada token t genera, por cabeza, un filtro de K taps mediante `w_t = softmax(MLP(x_t))` en R^(H × K), y la salida se calcula como `out_t[h, :] = sum_{k=0}^{K-1} w_t[h, k] · V_{t-K+1+k}[h, :]`. Solo se usan las proyecciones V y O; Q y K se fijan a `None`. El operador dispone de despacho de kernel en tres niveles (CUDA, Triton y PyTorch) y soporta generación autorregresiva causal.

El entrenamiento consistió en una destilación de conocimiento en dos fases con la arquitectura de caché offline de representaciones de NeuralOps, ejecutada en una RTX 3090 de 24 GB con 0 MB de VRAM de docente. La fase 1 (30 % del presupuesto, 96 pasos) congela el backbone y alinea el subespacio entrenando los módulos de atención y normalización de capa. Los detalles completos de la fase 2 y del dataset de destilación no están disponibles en la información proporcionada. La evaluación se realizó sobre el split de validación de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512, batch_size 8 y grad_accum 4.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Razonamiento y conversación básicos heredados del modelo base Qwen2.5-0.5B, degradados tras la cirugía y la destilación.
- Atención subcuadrática mediante convolución causal dinámica en 18 de las 24 capas, con coste lineal respecto a la longitud de secuencia.
- Compatibilidad con generación condicionada por rotación posicional (RoPE) gestionada por adaptador.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (aunque Qwen2.5 lo incluye de base, no se documenta en este checkpoint).
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Investigación comparativa de arquitecturas de atención: el modelo sirve como punto de medida en el banco de pruebas Attention Zoo para cuantificar el efecto de sustituir la atención softmax por convolución dinámica en un modelo de 0,5B, usando la perplejidad en WikiText-2 como métrica controlada.
- Estudio de estrategias de rescate tras cirugía de atención: la diferencia entre 356.266,72 de perplejidad zero-shot y 216,40 tras destilación permite evaluar protocolos de destilación de representaciones ocultas en dos fases.
- Prototipado de operadores subcuadráticos: permite validar implementaciones CUDA, Triton y PyTorch de `DynamicConvAttention` integradas en un transformer real con Grouped-Query Attention y RoPE.
- Experimentos de eficiencia en contexto largo: las 18 capas con coste lineal son adecuadas para medir latencia y memoria frente a las 6 capas de atención softmax en secuencias crecientes.
- Docencia y divulgación sobre attention surgery: sirve para ilustrar cómo se preservan anclas de atención nativa (ratio 3:1) y cómo se heredan pesos de proyección para evitar el colapso de la inicialización.
- Generación de texto en inglés de baja exigencia en entornos de laboratorio: con una perplejidad de 216,4 en WikiText-2 solo es apto para pruebas cualitativas y no para tareas de producción.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados independientemente):

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad del docente (Qwen/Qwen2.5-0.5B) | 15,38 | Referencia GQA softmax exacta |
| Perplejidad zero-shot del estudiante (pre-destilación) | 356.266,72 | Tras el transplante de 18/24 capas |
| Perplejidad post-destilación del estudiante | 216,40 | Tras destilación de representaciones en 2 fases |
| Delta absoluto de perplejidad | -356.050,32 | Mejora lograda con destilación |
| Reducción relativa de perplejidad | 99,94 % | Recuperación desde el pico post-cirugía |

Dataset: WikiText-2 (`wikitext-2-raw-v1`), split de validación, longitud de secuencia 512, batch_size 8, grad_accum 4, en una RTX 3090 de 24 GB.

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: alrededor de 2-2,5 GB para pesos (1035 MB de pesos FP16 más el adaptador), sin contar la caché KV ni activaciones; en cuantización de 4 bits, aunque no se ofrece oficialmente, bajaría por debajo de 1 GB.
- GPU recomendadas: el autor validó la destilación en una NVIDIA GeForce RTX 3090 (24 GB) con 0 MB de VRAM de docente; cualquier GPU con 6 GB o más puede ejecutar inferencia.
- Cabe en GPU consumer: sí, en tarjetas de gama media y alta como RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes.
- Opciones de despliegue: la biblioteca declarada es `neuralops`, con despacho CUDA/Triton/PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y los pesos en FP16 más el adaptador no están en GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2 | 494M | no disponible | 216,40 (validación, seq 512) | MIT | Hugging Face, librería `neuralops` |
| Qwen/Qwen2.5-0.5B (modelo base) | 494M | 32.768 tokens (según Qwen2.5) | 15,38 (referencia del propio autor) | Apache 2.0 | Hugging Face, ecosistema estándar (vLLM, llama.cpp, Ollama, TGI) |
| Otras variantes del Attention Zoo (Hoosha AI) | alrededor de 494M | no disponible | publicadas en el leaderboard del proyecto | MIT | Hugging Face |

## Limitaciones y advertencias

- La perplejidad post-destilación (216,40) es más de 14 veces superior a la del modelo base (15,38): la calidad de generación está muy degradada y el modelo no es apto para uso en producción.
- La perplejidad zero-shot tras la cirugía (356.266,72) indica que la sustitución de atención rompe gravemente el modelo sin destilación posterior.
- Solo se declara inglés (`language: en`); el comportamiento en otros idiomas no está evaluado.
- El contexto de entrenamiento documentado es de 512 tokens; no hay información sobre capacidad de extrapolación a contextos más largos.
- Riessgo de alucinación elevado dado el deterioro de calidad; no existe evaluación de seguridad, sesgos ni toxicidad.
- La licencia MIT permite uso comercial, pero el checkpoint depende de la librería `neuralops` y su adaptador, que pueden no ser compatibles con los runners estándar de Hugging Face.
- Las 6 capas de atención GQA nativa mantienen pesos preentrenados del docente, mientras que las 18 capas con `DynamicConvAttention` usan Q y K fijados a `None`: el comportamiento puede diferir del esperado en tareas que dependen de cabezas de inducción.
- Las métricas son declaradas por el autor y no aparecen verificadas independientemente.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Leaderboard del proyecto: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `DynamicConvAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/dynamic_conv_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
