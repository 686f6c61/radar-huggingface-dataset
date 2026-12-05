# PROJECT-KAZAMI/KAZAMI-1B-v0.2-chat

## Resumen

KAZAMI-1B-v0.2-chat es un modelo de lenguaje conversacional en japones de aproximadamente 1.000 millones de parametros, desarrollado por Project KAZAMI Developers y publicado bajo licencia Apache 2.0. Se trata de la version de chat de la serie `KAZAMI-1B-Preview`, inicializada a partir de `KAZAMI-1B-v0.2-base` y afinada con SFT sobre respuestas de asistente. Su interes tecnico radica en que no es un transformer convencional: combina un **Sandwich Looped Transformer** con profundidad recurrente (un nucleo de 8 capas fisicas que se reutilizan R veces) con una **tabla N-gram de memoria condicional estilo Engram** de unos 800 millones de parametros de lookup disperso.

El modelo se ha entrenado desde cero para japones, con un tokenizador SentencePiece Unigram propio de 32.768 tokens y un contexto de 2.048 tokens. La innovacion mas practica es la posibilidad de descargar la tabla Engram a RAM de host (`engram_offload_to_cpu=True`), lo que permite inferencia con menos de 400 MB de VRAM en GPU, un requisito excepcionalmente bajo para un modelo de esta categoria.

Es relevante ahora porque explora una via alternativa a la escala bruta: en lugar de aumentar parametros densos, separa el conocimiento (tabla N-gram) del computo (backbone de ~195M) y anade profundidad efectiva mediante bucles configurables en tiempo de inferencia (`num_loops=1, 2, 3`). Es un modelo de preview, con margen de mejora declarado por el propio autor, orientado a experimentacion e investigacion en arquitecturas eficientes para japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sandwich Looped Transformer (Prelude 2 + Recurrent Core 8xR + Coda 2) con Engram Conditional Memory (tabla N-gram) |
| Parametros totales | 994.583.552 (~1,0B) |
| Parametros activos | No es MoE; backbone de computo ~194,6M (incluye embeddings de 33,6M con pesos atados) + tabla Engram de ~800,0M |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico archivo BF16, ~1,99 GB) |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres bloques. Un **Prelude** de 2 capas (GQA con 16 cabezas de query y 4 de KV, `head_dim=64`, RoPE con theta 10000, QK-Norm y SwiGLU con `hidden_size=1024` e `intermediate_size=3456`) procesa la entrada. Justo despues de la segunda capa se inserta la **Engram Conditional Memory**: dos tablas N-gram (2-gram y 3-gram) con 8 cabezas cada una, 25.000.112 filas en total por 32 dimensiones, que suman 800.003.584 parametros. Esta memoria incorpora un mapa de normalizacion japonesa (NFKC, conversion ancho/completo, unificacion de espacios) como buffer interno, una compuerta de contexto alfa y una Conv1D causal de extension con kernel 4 y dilation 3 inicializada a cero. La salida del Prelude actua como ancla de inyeccion de entrada (`h_pre`) para el **Recurrent Core**, un bloque de 8 capas fisicas con pesos compartidos que se ejecuta R veces; con `R=1` equivale a 12 capas efectivas, con `R=2` a 20 y con `R=3` a 28. Cada iteracion usa inyeccion de entrada con compuerta y escalas de normalizacion propias del bucle. El **Coda** de 2 capas, una RMSNorm y una LM Head con pesos atados completan el modelo.

El entrenamiento parte de `KAZAMI-1B-v0.2-base` (1,16 mil millones de tokens acumulados sobre cinco corpus japoneses: FineWeb-2, llm-jp-corpus v4 SIP y Kaken, Kokkai v2 y Aozora Bunko). La fase de chat es un SFT solo sobre respuestas de asistente (mascara `-100` en los turnos de usuario) con 4.364 conversaciones y datos de pensamiento interno en japones, repartidas en 4.190 de entrenamiento y 174 de validacion (75% del lote), mas un 25% de replay del corpus publico `public_v5`. El mejor checkpoint fue el paso 120 (~1,7 epocas, `sft_val_loss = 2.8400`, `seq_len=1024`, 16.384 tokens por paso). El entrenamiento Multi-Loop cubre `R=1, 2, 3`, de modo que el mismo modelo ofrece distintos regimenes de computo en inferencia.

## Capacidades

- Generacion de texto conversacional en japones con registro formal y educado (keigo).
- Razonamiento interno mediante etiquetas think, activable de forma espontanea o con `enable_thinking=True`; el autor declara cero fugas de etiquetas.
- Profundidad de computo configurable en inferencia: `num_loops=1` (rapido), `2` (recomendado) o `3` (profundo).
- Memoria de conocimiento via tabla N-gram con normalizacion japonesa integrada (manejo de variantes de ancho y espacios).
- Inferencia de bajo consumo de VRAM mediante descarga de la tabla Engram a RAM de host.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni multimodalidad.
- Capacidad multilingue limitada: solo japones declarado.

## Casos de uso

- **Atencion al cliente en japones**: gestion de conversaciones multi-turno con registro formal, aprovechando el SFT sobre dialogos y el contexto de 2.048 tokens para hilos de varias intervenciones.
- **Asistentes conversacionales en dispositivos con GPU modesta**: con `engram_offload_to_cpu=True` el modelo cabe en menos de 400 MB de VRAM, lo que permite desplegarlo en portatiles, mini-PC o GPUs de gama baja.
- **Generacion de respuestas con razonamiento explicito**: activando `enable_thinking=True` se obtiene una traza de pensamiento en japones util para tareas de analisis, explicacion paso a paso o educacion.
- **Prototipado e investigacion de arquitecturas eficientes**: el modelo sirve como banco de pruebas para estudiar profundidad recurrente y memoria N-gram frente a transformers densos de tamano similar.
- **Procesamiento de textos japoneses historicos o formales**: la normalizacion NFKC y la unificacion de ancho/completo de la tabla Engram facilitan el tratamiento de texto con variantes tipograficas.
- **Experimentos de ajuste fino sobre japones**: al ser Apache 2.0 y ~1B, es viable reentrenarlo o afinarlo en un unico GPU de 24 GB con tecnicas de bajo rango.
- **Evaluacion de latencia vs. calidad**: el parametro `num_loops` permite medir el compromiso entre coste computacional y calidad de respuesta en el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la perdida de validacion del SFT (`sft_val_loss = 2.8400` en el paso 120) y no incluye metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- **VRAM en BF16 completo**: aproximadamente 2,0 GB en GPU.
- **Modo de bajo consumo**: con `engram_offload_to_cpu=True`, menos de 400 MB de VRAM mas unos 1,6 GB de RAM de host.
- **GPU recomendadas**: cualquier GPU con 2 GB o mas de VRAM para el modo completo (RTX 3060, RTX 4060, RTX 4090, A100, H100); en modo offload basta una GPU de gama de entrada.
- **Consumer GPU**: si, cabe holgadamente en todas las GPU de consumo actuales, incluso en modo offload en iGPU o equipos con poca memoria de video.
- **Opciones de despliegue**: `transformers` con `trust_remote_code=True` es la via documentada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el modelo usa codigo personalizado (`custom_code`), lo que puede complicar su soporte en esos motores sin adaptaciones.
- **Latencia y throughput**: no documentados. Cabe esperar que `num_loops=1` sea el modo mas rapido y `num_loops=3` el mas lento, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| KAZAMI-1B-v0.2-chat | ~1,0B (195M de computo + 800M Engram) | 2.048 | Japones | Apache 2.0 | Looped transformer con memoria N-gram; preview |
| KAZAMI-1B-v0.2-base | ~1,0B | 2.048 | Japones | Apache 2.0 | Mismo backbone sin SFT de chat |
| KAZAMI-1B-v0.1-chat | ~1,0B | No disponible | Japones | Apache 2.0 | Generacion anterior, bucle fijo R=2, 474M tokens |

No se dispone de datos de benchmarks que permitan comparar rendimiento con modelos de otras familias (por ejemplo, LLM japoneses de 1B-3B de otros autores); esa comparacion no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Modelo de preview**: el propio autor lo describe como version inicial con margen de mejora; no debe tratarse como un modelo de produccion consolidado.
- **Solo japones**: no hay soporte declarado de castellano ni de otros idiomas; su uso fuera del japones dara resultados pobres.
- **Contexto corto**: 2.048 tokens limita conversaciones largas, documentos extensos y tareas de recuperacion sobre corpus grandes.
- **Riesgo de alucinacion**: como todo modelo generativo de ~1B, puede inventar hechos, especialmente en dominios especializados no cubiertos por el corpus.
- **Sesgos**: el corpus incluye web filtrada, actas parlamentarias (Kokkai) y literatura (Aozora Bunko); pueden aparecer sesgos propios de esas fuentes, no auditados en la model card.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo depende de `trust_remote_code=True` y codigo personalizado; conviene revisar el codigo remoto antes de desplegarlo en entornos sensibles.
- **Compatibilidad de despliegue**: la ausencia de formatos GGUF o integraciones con motores de inferencia estandar puede requerir trabajo adicional para produccion.
- **Sin datos de benchmarks**: no es posible verificar su calidad frente a alternativas sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PROJECT-KAZAMI/KAZAMI-1B-v0.2-chat
- Modelo base: https://huggingface.co/PROJECT-KAZAMI/KAZAMI-1B-v0.2-base
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset llm-jp-corpus v4 (SIP): https://huggingface.co/datasets/Podtech/llm-jp-corpus-v4-ja_sip_comprehensive_pdf
- Dataset llm-jp-corpus v4 (Kaken): https://huggingface.co/datasets/Podtech/llm-jp-corpus-v4-ja_kaken
- Dataset Kokkai v2: https://huggingface.co/datasets/geniacllm/kokkai_v2
- Dataset Aozora Bunko Clean: https://huggingface.co/datasets/globis-university/aozorabunko-clean
- Paper Engram (arXiv 2502.05171): https://arxiv.org/abs/2502.05171
- Paper recurrencia (arXiv 2601.07372): https://arxiv.org/abs/2601.07372
- Paper adicional (arXiv 2502.16982): https://arxiv.org/abs/2502.16982
- Paper RoPE (arXiv 2104.09864): https://arxiv.org/abs/2104.09864
- Paper GQA (arXiv 2305.13245): https://arxiv.org/abs/2305.13245
- Paper SwiGLU (arXiv 2002.05202): https://arxiv.org/abs/2002.05202
- Paper RMSNorm (arXiv 1910.07467): https://arxiv.org/abs/1910.07467
- Paper SentencePiece (arXiv 1808.06226): https://arxiv.org/abs/1808.06226
