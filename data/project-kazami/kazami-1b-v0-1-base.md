# PROJECT-KAZAMI/KAZAMI-1B-v0.1-base

## Resumen

KAZAMI-1B-v0.1-base es un modelo de lenguaje en japonés entrenado desde cero por Project KAZAMI Developers, concebido como el primer hito de la serie `KAZAMI-1B-Preview`. Su particularidad no es el tamaño (994,6 millones de parámetros totales) sino la arquitectura híbrida: combina un backbone transformer de solo 194,6 millones de parámetros con una tabla N-gram de memoria condicional de tipo Engram de 800 millones de parámetros dispersos, que actúa como memoria de conocimiento recuperable por búsqueda.

El backbone sigue un diseño *Sandwich Looped Transformer* con profundidad recurrente: 2 capas de preludio, un núcleo físico de 8 capas que se reutilizan en R bucles (con inyección de entrada con puerta y normalización específica por bucle) y 2 capas de coda. Con el valor de entrenamiento `R=2`, la profundidad efectiva es de 20 capas. La tabla Engram se inserta tras la segunda capa del preludio y aplica n-gramas de orden 2 y 3 con 16 cabezas y 25.000.112 filas de 32 dimensiones.

Es relevante por dos motivos: demuestra empíricamente que el escalado por bucles reduce la perplejidad de validación un 45,3 % al pasar de `R=1` a `R=2`, y ofrece un modo de desalojo de la tabla Engram a RAM de host que permite inferencia con menos de 400 MB de VRAM. Es un modelo base (sin ajuste conversacional) entrenado con solo 209,7 millones de tokens, por lo que debe considerarse un experimento arquitectónico más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sandwich Looped Transformer (profundidad recurrente) + Engram Conditional Memory (tabla N-gram dispersa) |
| Parametros totales | 994.583.552 (~1,0 B) |
| Parametros activos | No es MoE; el backbone computacional es de 194.579.968 (~195 M, incluidas embeddings de 33,6 M con pesos atados) y la tabla Engram aporta 800.003.584 (~800 M) por búsqueda dispersa |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No se documentan cuantizaciones publicadas; los pesos se distribuyen en BF16 y el autor reporta inferencia en FP32 sobre CPU |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | Apache License 2.0 |
| Formato de pesos | `safetensors` (archivo único BF16, ~1,99 GB) |

Otros datos técnicos: `hidden_size = 1024`, `intermediate_size = 3456` (SwiGLU), atención GQA con 16 cabezas de consulta y 4 de clave/valor, `head_dim = 64`, RoPE con `theta = 10000` y QK-Norm. Tokenizador SentencePiece Unigram propio de 32.768 tokens con `byte_fallback=True` y una media de ~2,12 caracteres por token.

## Arquitectura y entrenamiento

El flujo de cómputo es: embeddings de entrada, preludio de 2 capas (GQA + RoPE + QK-Norm + SwiGLU), inserción de la memoria Engram tras la segunda capa, ancla de inyección de entrada `h_pre`, núcleo recurrente de 8 capas físicas repetidas R veces con pesos compartidos, coda de 2 capas, RMSNorm y cabeza de lenguaje con pesos atados a la embedding de entrada. La tabla Engram opera con una puerta de contexto alfa y una convolución causal 1D de expansión cero inicializada (kernel 4, dilatación 3), e incluye mapas de normalización japonesa (NFKC, ancho completo/medio, unificación de espacios) como buffers internos del modelo. Con `R=1` la red efectiva tiene 12 capas; con `R=2`, 20; con `R=3`, 28.

El entrenamiento corresponde a la etapa Stage 1-A (preentrenamiento base desde cero) sobre un corpus web japonés limpiado con reglas, procedente de `HuggingFaceFW/fineweb-2` (`jpn_Jpan`), con 191 millones de tokens disponibles y 209,7 millones de tokens procesados en 3.200 pasos (`seq_len=1024`, 65.536 tokens por paso). Se usó precisión mixta BF16, optimizador híbrido Muon + AdamW para el backbone y SparseHostAdam con desalojo a CPU para la tabla Engram, todo sobre una RTX 3060 Ti de 8 GB y 128 GB de RAM en aproximadamente 9,74 horas. No se documenta RLHF, DPO ni ajuste por instrucciones en esta etapa.

## Capacidades

- Generación de texto en japonés: continuación de texto libre con el tokenizador nativo y el modo de bucle por defecto.
- Modelado de lenguaje base: útil como punto de partida para ajuste fino supervisado, no como asistente conversacional.
- Razonamiento latente por recurrencia: el parámetro `num_loops` permite ejecutar el núcleo con R=1, 2 o 3; el autor reporta mejora de perplejidad con R=2 y extrapolación con R=3.
- Memoria de conocimiento por búsqueda N-gram: recuperación de patrones léxicos y colocaciones japonesas mediante la tabla Engram de 800 M de parámetros.
- Inferencia de bajo consumo de VRAM: con `engram_offload_to_cpu=True` la tabla reside en RAM de host y la GPU solo mantiene el backbone.
- No soporta tool calling ni function calling de forma nativa (no se documenta plantilla de herramientas).
- No soporta agentes ni razonamiento multi-paso guiado por instrucciones (sin ajuste conversacional).
- Capacidades multilingües limitadas al japonés; no se documenta entrenamiento en otros idiomas.
- No dispone de visión, audio ni modo de pensamiento explícito en esta versión base.

## Casos de uso

- Investigación en arquitecturas recurrentes: reproducir el experimento de escalado por bucles (R=1 frente a R=2 frente a R=3) sobre el mismo checkpoint para estudiar el compromiso entre profundidad efectiva y coste computacional.
- Punto de partida para ajuste fino en japonés: al ser un modelo base con licencia Apache 2.0, sirve para SFT o DPO sobre dominios concretos (legal, técnico, atención al cliente) partiendo de un backbone de solo 195 M de parámetros.
- Generación de texto japonés en entornos con GPU modesta: el modo de desalojo permite ejecutar el modelo con menos de 400 MB de VRAM, adecuado para prototipos en portátiles o GPUs de gama de entrada.
- Estudio de memorias condicionales tipo Engram: analizar el efecto de una tabla N-gram de 800 M de parámetros sobre la perplejidad en comparación con un transformer denso equivalente.
- Evaluación de tokenizadores japoneses: el vocabulario Unigram de 32.768 tokens con `byte_fallback` y ~2,12 caracteres por token permite comparar eficiencia de tokenización frente a tokenizadores multilingües genéricos.
- Investigación lingüística sobre gramática japonesa: el autor reporta un diagnóstico de pares mínimos gramaticales con 10 aciertos sobre 12, utilizable como base para pruebas controladas de competencia gramatical.
- Generación de texto en CPU: con 14,25 tok/s en FP32 sobre un Core i9-13900K, viable para tareas por lotes sin GPU.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Perplejidad de validación (`public_v3`, contexto 24b) | 49,04 (BPC 2,68) |
| Perplejidad de validación (`public_v3`, contexto 32b) | 53,65 (BPC 2,74) |
| Escalado por bucles (`public_v3`, 32b) | `R=1`: 98,01; `R=2`: 53,65 (−45,3 %); `R=3` (extrapolación): 61,47 |
| Pares mínimos gramaticales japoneses (12 preguntas) | 10/12 (83,3 %) |
| Velocidad de inferencia en CPU (FP32, Core i9-13900K) | 14,25 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes en japonés) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16 completo: ~2,0 GB (backbone más tabla Engram en GPU).
- VRAM estimada con `engram_offload_to_cpu=True`: menos de 400 MB en GPU más ~1,6 GB de RAM de host.
- GPU recomendadas: cualquier GPU con 4 GB o más para el modo completo (RTX 3050, RTX 4060, RTX 3060 Ti, T4); para el modo desalojado basta una GPU con 1 GB o menos de VRAM libre.
- Cabe en GPU de consumo: sí, en toda la gama RTX 30/40 y equivalentes AMD, así como en iGPUs con suficiente memoria compartida en modo desalojado.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (vía documentada y única soportada por el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el código personalizado y la tabla Engram dificultan su portabilidad a esos motores.
- Latencia y throughput: 14,25 tok/s en CPU FP32 (Core i9-13900K); no se documenta throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KAZAMI-1B-v0.1-base | 994,6 M (195 M computacionales + 800 M Engram) | 2.048 | Apache 2.0 | Base japonés desde cero, profundidad recurrente, sin benchmarks estándar publicados |
| KAZAMI-1B-v0.2-base (misma familia) | ~1,0 B con la misma estructura | No disponible | Apache 2.0 | Entrenado con 1,16 B de tokens y bucles múltiples `R=1,2,3`; versión posterior recomendada por el autor |
| KAZAMI-1B-v0.1-chat (misma familia) | ~1,0 B con la misma estructura | No disponible | Apache 2.0 | Variante con ajuste conversacional y etiquetas think, recomendada para uso de chat |
| Modelos japoneses densos de ~1 B (por ejemplo, variantes pequeñas de la familia Llama o Qwen ajustadas a japonés) | ~1 B | Variable | Variable | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de comparaciones verificadas con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste conversacional: no sigue instrucciones ni mantiene diálogos; el propio autor recomienda `KAZAMI-1B-v0.2-chat` para uso conversacional.
- Entrenamiento muy limitado: 209,7 millones de tokens, muy por debajo de lo habitual en modelos de su tamaño, lo que se traduce en conocimiento del mundo escaso y calidad de generación limitada.
- Riesgo alto de alucinación: el autor advierte explícitamente de que no se garantiza la exactitud factual ni la actualidad de la información.
- Uso prohibido en decisiones médicas, legales, financieras o de seguridad según la model card.
- Contexto corto: 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Monolingüe en japonés: no se documenta competencia en otros idiomas.
- Dependencia de `trust_remote_code=True` y de código personalizado: el modelo no carga en motores de inferencia estándar sin adaptación, lo que limita su despliegue en producción.
- El bucle está fijado a `R=2` durante el entrenamiento; usar otros valores en inferencia produce comportamiento fuera de distribución (el propio autor reporta degradación con `R=3`).
- Licencia Apache 2.0 permite uso comercial, pero la cláusula 6 obliga a respetar la política de protección de marca y nombres del proyecto; conviene revisar `NOTICE` antes de redistribuir.
- Sin datos de benchmarks estándar: no es posible comparar su calidad de forma objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PROJECT-KAZAMI/KAZAMI-1B-v0.1-base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Referencia sobre Engram y memorias condicionales N-gram: https://arxiv.org/abs/2601.07372
- Referencia sobre looped transformers: https://arxiv.org/abs/2502.05171
- Referencia sobre GQA: https://arxiv.org/abs/2305.13245
- Referencia sobre RoPE: https://arxiv.org/abs/2104.09864
- Referencia sobre SwiGLU: https://arxiv.org/abs/2002.05202
- Referencia sobre RMSNorm: https://arxiv.org/abs/1910.07467
- Referencia sobre SentencePiece: https://arxiv.org/abs/1808.06226
- Referencia adicional citada en la model card: https://arxiv.org/abs/2502.16982
- Referencia adicional citada en la model card: https://arxiv.org/abs/2010.04245
