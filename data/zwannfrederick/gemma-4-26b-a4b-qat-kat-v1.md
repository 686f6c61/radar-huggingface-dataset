# ZwannFrederick/Gemma-4-26B-A4B-QAT-KAT-v1

## Resumen

Gemma-4-26B-A4B-QAT-KAT-v1 es un adaptador LoRA publicado por ZwannFrederick sobre los checkpoints oficiales QAT de Google DeepMind Gemma 4 26B-A4B (26.000 millones de parámetros totales, 4.000 millones activos). Su objetivo no es mejorar el modelo base en términos absolutos, sino hacer viable la inferencia de un MoE multimodal de 26B en hardware de consumo mediante computación adaptativa: entrenamiento tolerante a distintos valores de top-k (KAT) y un enrutador de valor de cómputo (VoC) que decide cuándo merece la pena activar más expertos.

La propuesta técnica es concreta: en lugar de ejecutar siempre K=8 expertos por token, el adaptador permite operar con K ∈ {2, 4, 8} en tiempo de ejecución, reduciendo lecturas de ancho de banda de memoria en GPU de gama baja. El autor reporta en una RTX 3050 Ti de 4 GB un incremento de throughput de 1,51× (18,5 a 27,9 tok/s) y una mejora de precisión en tareas duras de 43,8% a 87,5% (7/16 a 14/16) al comparar KAT con K=4 frente al base con K=8, en un conjunto de evaluación propio y reducido.

El release incluye el adaptador en dos formatos (GGUF de 39 MB para llama.cpp/ARGUS y safetensors PEFT de 77 MB para PyTorch), un enrutador VoC de 11 KB en NumPy puro, scripts de entrenamiento y calibración, y mediciones crudas en JSON. La licencia declarada es Apache 2.0, heredada de los checkpoints QAT de Gemma 4, con la salvedad de que los pesos base no se redistribuyen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE disperso (base Gemma 4 26B-A4B) con adaptador LoRA KAT y enrutador VoC externo |
| Parámetros totales | 19.998.720 en el adaptador safetensors (modelo base: 26B totales) |
| Parámetros activos | 4B en el modelo base (A4B); top-k dinámico K ∈ {2, 4, 8} |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Base Q4_0 (QAT oficial de Google); adaptador GGUF en BF16; VoC calibrado para Q4_0 |
| Idiomas soportados | en, tr (según model card) |
| Licencia | Apache 2.0 (licencia Gemma 4: ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors (PEFT), GGUF (LoRA BF16, 470 tensores, r=16), NPZ (enrutador VoC) |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente sobre pesos siempre activos del modelo base: atención (q/k/v/o), MLP compartida (gate/up/down) y enrutador MoE (ffn_gate_inp), con rango r=16 y 470 tensores en BF16. El entrenamiento KAT (K-Aware Training) cubre K ∈ {8, 4, 2} con dos regímenes: por un lado, slices de razonamiento multi-paso (GSM8K, trazas de ejecución Python en turco e inglés, lógica y razonamiento visual sintético) entrenados con trazas de pensamiento concisas y un ancla KL de profesor K=8 cuando K < 8; por otro, slices fáciles y aleatorios entrenados con destilación KL pura (p_K=8 || p_K) en K ∈ {2, 4} y thinking desactivado, para preservar fluidez sin memorización.

El componente VoC es un enrutador lineal de 2.817 parámetros (11 KB) calibrado de forma autosupervisada sobre Q4_0, sin etiquetas de dificultad, que estima el valor de cómputo de cada petición para decidir el K adecuado. Existe también una variante de referencia en BF16 con MLP de dos capas y 363.777 parámetros. El método se presenta como agnóstico a la arquitectura, aplicable a cualquier MoE disperso con enrutamiento top-k dinámico. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de las slices mencionadas.

## Capacidades

- Generación de texto y razonamiento multi-paso con trazas de pensamiento (etiquetas think).
- Razonamiento matemático (entrenado sobre GSM8K) y ejecución de trazas de código Python.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), incluyendo razonamiento sobre gráficos sintéticos.
- Enrutamiento dinámico de expertos por petición: K=2, K=4 o K=8 según el presupuesto de cómputo.
- Enrutador VoC autosupervisado para selección automática de K (AUROC 0,9417 en la separación fácil+aleatorio frente a difícil).
- Soporte de adaptadores especialistas complementarios (ToolUse v2 para tool calling de agentes y PC Vision v1 para grounding de UI de escritorio), distribuidos en un release aparte.
- Idiomas: inglés y turco.
- Integración con llama.cpp y ARGUS (servidor llama-server con cambio de adaptadores en caliente vía HTTP /lora-adapters).

## Casos de uso

- Inferencia de un MoE de 26B en portátiles con GPU de 4 GB: el adaptador permite mantener los 30 expertos anclados en RAM (32 GB) y ejecutar decodificación a 27,9 tok/s con K=4, haciendo viable el modelo en hardware que de otro modo no lo soportaría.
- Razonamiento matemático y lógico en producción con presupuesto variable: el enrutador VoC permite enviar consultas fáciles a K=2 y reservar K=8 para consultas difíciles, reduciendo coste medio sin degradar la precisión en los casos que importan.
- Asistentes de código con trazas de ejecución: el entrenamiento sobre trazas Python en inglés y turco lo hace adecuado para generación y verificación de código en pipelines de CI/CD donde se requiere razonamiento paso a paso.
- Análisis de gráficos e imágenes técnicas: el pipeline image-text-to-text con soporte mmproj permite responder preguntas sobre gráficos y capturas, con la salvedad de que el soporte multimodal consume VRAM adicional (la configuración reportada usa --mmproj --no-mmproj-offload).
- Agentes con tool calling: combinado con el cartucho ToolUse v2 del release complementario, se puede desplegar un servidor único de 4 GB que alterna entre adaptadores de razonamiento y de herramientas con un cambio de 0,65-0,96 ms.
- Automatización de escritorio: con el cartucho PC Vision v1, el modelo puede hacer grounding de elementos de interfaz para agentes que operan aplicaciones de escritorio.
- Experimentación en investigación sobre computación adaptativa: los scripts de entrenamiento, calibración y evaluación A/B incluidos permiten reproducir el método KAT + VoC sobre otros MoE con top-k dinámico.

## Benchmarks y rendimiento

Resultados reportados por el autor en una RTX 3050 Ti de 4 GB (suite propia de 16 problemas difíciles de razonamiento/código, 4 fáciles, 2 aleatorios y una prueba needle de 3,2K; comparación KAT K=4 frente a base K=8 en idénticas condiciones de servidor):

| Métrica | Resultado | Notas |
|---|---:|---|
| Precisión en tareas duras | 43,8% → 87,5% (2,0×) | 7/16 → 14/16, KAT K=4 vs base K=8 |
| Throughput de decodificación | 1,51× (18,5 → 27,9 tok/s) | tg_128: 18,32 → 28,71 tok/s |
| VRAM adicional | +60 MiB (2.748 → 2.808 MiB) | con --mmproj --no-mmproj-offload |
| Tamaño del adaptador GGUF | 39 MB (470 tensores BF16) | r=16, atención + MLP compartida + enrutador MoE |
| VoC autosupervisado | AUROC 0,9417 | fácil+aleatorio vs difícil, 11 KB, sin etiquetas |
| Throughput por K (con mmproj) | 18,5 / 28,0 / 38,8 tok/s | K=8 / K=4 / K=2 |
| Throughput por K (solo texto) | 20,9 / 33,8 / 47,1 tok/s | K=8 / K=4 / K=2 |

El propio autor advierte que se trata de una suite pequeña y controlada, no de un benchmark de propósito general (MMLU, GPQA). No hay resultados publicados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM: 4 GB para el modelo base Q4_0 con el adaptador KAT (pico medido de 2.808 MiB con multimodal activado); 32 GB de RAM para anclar los 30 expertos MoE.
- GPU recomendadas: RTX 3050 Ti 4 GB (hardware de referencia del autor); cualquier GPU con al menos 4 GB de VRAM y soporte de llama.cpp.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB o más; el cuello de botella es la RAM del sistema (32 GB) y el ancho de banda de memoria.
- Despliegue: llama.cpp con ARGUS (llama-server, cambio de adaptadores vía HTTP /lora-adapters), PEFT/PyTorch para el adaptador safetensors, y el CLI argus_voc_router.py (NumPy puro, sin PyTorch) para el enrutamiento VoC.
- Latencia y throughput: 18,5-47,1 tok/s según K y si se usa multimodal, medidos en RTX 3050 Ti; el cambio de adaptador en caliente tarda 0,65-0,96 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-QAT-KAT-v1 | 26B (adaptador 20M) | 4B, K dinámico 2/4/8 | no disponible | Apache 2.0 | Computación adaptativa sobre QAT Q4_0 |
| Gemma 4 26B-A4B QAT (base Google) | 26B | 4B, K=8 fijo | no disponible | Apache 2.0 | Checkpoint oficial QAT |
| Gemma-4-26B-A4B-QAT-Specialist-Cartridges-v1 | 26B | 4B | no disponible | Apache 2.0 | Cartuchos especialistas (ToolUse v2, PC Vision v1) |

No se dispone en la información proporcionada de comparaciones con otros adaptadores de computación adaptativa ni con modelos de tamaño equivalente de otros fabricantes.

## Limitaciones y advertencias

- La evaluación se limita a una suite propia de 16 problemas difíciles más un conjunto pequeño de control; no hay resultados en benchmarks estándar (MMLU, GPQA, HumanEval, GSM8K), por lo que las cifras de mejora no son comparables con las de otros modelos.
- El adaptador depende de los checkpoints QAT Q4_0 oficiales de Gemma 4, que no se redistribuyen; es necesario descargarlos por separado desde Google en Hugging Face.
- Idiomas limitados a inglés y turco según la model card; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 se hereda de Gemma 4, pero conviene revisar la licencia específica de Gemma 4 (ai.google.dev/gemma/docs/gemma_4_license) para uso comercial, ya que puede incluir términos adicionales a los de Apache 2.0.
- El enrutamiento a K bajo sin el adaptador KAT colapsa el razonamiento duro (0/16 a K=2 según el autor), de modo que el adaptador es imprescindible si se reduce K.
- El soporte multimodal consume VRAM adicional y requiere la configuración mmproj adecuada; el perfil de 4 GB está medido con --mmproj --no-mmproj-offload.
- Riesgo de alucinación y sesgos del modelo base no evaluado en este release; no hay análisis de sesgo en la información disponible.
- El repositorio tiene 203 descargas y 0 likes en el momento de la consulta, lo que indica validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ZwannFrederick/Gemma-4-26B-A4B-QAT-KAT-v1
- Release complementario de cartuchos especialistas: https://huggingface.co/ZwannFrederick/Gemma-4-26B-A4B-QAT-Specialist-Cartridges-v1
- Repositorio ARGUS: https://github.com/Zwannfrederick/argus/tree/v2.1.0
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Modelo base (unquantized): https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Modelo base (GGUF): https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
