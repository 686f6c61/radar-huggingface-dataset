# reaperdoesntknow/Echo_R

## Resumen

Echo_R es un checkpoint de investigación publicado por el usuario reaperdoesntknow en Hugging Face bajo la familia arquitectónica TAMELM (model_type `tamelm_two_axis`). Se trata de un transformer de 12 capas y 1024 dimensiones de embedding que incorpora tres mecanismos poco habituales en modelos abiertos: atención enrutada (routed attention), atención de profundidad (depth attention) y una mezcla de expertos sin descarte de tokens (dropless MoE) con 4 expertos y top-k 2. Con 707.140.400 parámetros totales y un vocabulario de 49.152 tokens, el modelo se posiciona en la gama de los ~700M parámetros, aunque su diseño MoE implica que solo una fracción de los expertos se activa por token.

El modelo no documenta receta de entrenamiento, composición del dataset, número de tokens vistos ni proceso de alineación (RLHF/DPO). La model card es explícita al señalar que los nombres de arquitectura y los campos de configuración describen la implementación, no una capacidad de razonamiento demostrada ni resultados de benchmarks. Por tanto, debe tratarse como un artefacto de investigación arquitectónica más que como un modelo listo para producción.

Su relevancia actual es fundamentalmente exploratoria: propone una combinación de atención enrutada, atención de profundidad y MoE agrupada que no está presente en las arquitecturas estándar de Transformers, y se distribuye con código de modelado propio (`modeling_tamelm.py`) que requiere `trust_remote_code`. La ventana de contexto configurada es de solo 1024 tokens, lo que limita su aplicabilidad práctica frente a modelos contemporáneos de tamaño similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con atención enrutada, atención de profundidad y MoE dropless |
| Parametros totales | 707.140.400 |
| Parametros activos | no disponible (MoE con 4 expertos y top-k 2; el número exacto de parámetros activos por token no se documenta) |
| Longitud de contexto | 1024 tokens (máximo configurado) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en float32; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card declara que no se asigna licencia) |
| Formato de pesos | safetensors, más `config.json`, tokenizer y `modeling_tamelm.py` (código custom) |

Otros parámetros relevantes de la configuración publicada:

| Parametro | Valor |
|---|---|
| Capas | 12 |
| Dimensión de embedding | 1024 |
| Cabezas de query | 16 |
| Cabezas key/value | 4 (GQA) |
| Expertos | 4 |
| Expert top-k | 2 |
| Dimensión oculta de experto | 4096 |
| Modo de profundidad | `attention` |
| Dimensión de profundidad | 768 |
| Cabezas de profundidad | 8 |
| Slots de profundidad | 16 |
| Backend de atención | `dense` |
| Backend de expertos | `grouped` |
| Vocabulario | 49152 |
| dtype configurado | float32 |
| Versión de Transformers registrada | 5.5.0 |
| Uso de caché | `false` |
| Tamaño del repo | 11.3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 12 capas con embedding de 1024 dimensiones, 16 cabezas de query y 4 cabezas key/value (atención con query grouping). Sobre esa base se superponen tres componentes propietarios: atención enrutada, atención de profundidad con 768 dimensiones, 8 cabezas y 16 slots, y una capa MoE dropless con 4 expertos de dimensión oculta 4096 y top-k 2. El backend de atención seleccionado en este export es `dense`; existe un export hermano (`echo`) que selecciona `flex` (FlexAttention), pero la model card advierte que esa diferencia de configuración no establece linaje de entrenamiento ni equivalencia entre pesos.

La implementación incluye alternativas densas de referencia y aceleración opcional mediante CUDA FlexAttention y Triton grouped-GEMM, de modo que la compatibilidad de backend depende del runtime, el hardware y los paquetes instalados. El repositorio no documenta receta de entrenamiento: se desconocen datasets y sus licencias, preprocesado, duración o número de tokens, optimizador, hardware y criterios de selección de checkpoint. Tampoco se documenta RLHF, DPO ni ninguna fase de alineación. El campo `use cache: false` en la configuración sugiere que la generación autoregresiva no emplea caché KV estándar en este export, lo que afecta directamente a la latencia.

## Capacidades

- Generación de texto autoregresiva mediante `AutoModelForCausalLM` con código custom (`trust_remote_code`).
- Razonamiento y matemáticas: no hay evidencia publicada; la model card no reclama capacidades de razonamiento demostradas.
- Generación de código: no documentada ni evaluada.
- Tool calling / function calling: no soportado de forma documentada.
- Uso como agente o razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; no se declara lista de idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Exploración arquitectónica: el modelo sí permite investigar atención enrutada, atención de profundidad y MoE agrupada con backends densos y acelerados.

## Casos de uso

- Investigación de arquitecturas MoE: el modelo sirve para estudiar el comportamiento de una MoE dropless con 4 expertos y top-k 2 en un transformer pequeño, comparando el enrutamiento de tokens entre expertos con implementaciones de referencia.
- Estudio de atención de profundidad: los 16 slots y 8 cabezas de profundidad permiten experimentar con mecanismos de cómputo adaptativo por capa, midiendo su efecto en perplejidad sobre corpus controlados.
- Validación de backends de atención: al ofrecer variantes `dense` y `flex`, es útil para comparar FlexAttention frente a atención densa en términos de velocidad y memoria en GPU con CUDA y Triton.
- Reproducción de código custom en Transformers: sirve como banco de pruebas para el flujo `auto_map` con `AutoConfig` y `AutoModelForCausalLM` apuntando a `modeling_tamelm.py`, incluyendo la revisión de seguridad antes de habilitar ejecución remota.
- Experimentos académicos de bajo presupuesto: con ~707M parámetros y pesos en float32, cabe en GPUs de consumo para investigación, siempre que se acepte la ventana de 1024 tokens.
- Análisis de robustez y sesgos en modelos no alineados: al no documentarse fases de RLHF/DPO, es un candidato para estudiar sesgos y alucinación en modelos base sin ajuste.
- No se recomienda para atención al cliente, generación de código en producción ni pipelines de agentes: la ausencia de evaluación, la ventana de 1024 tokens y la falta de licencia lo desaconsejan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se afirman puntuaciones de benchmark, mejoras comparativas ni garantías de preparación para producción.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2,8 GB solo para pesos (707M × 4 bytes), más activaciones, tokenizer y overhead del runtime; en la práctica, entre 4 y 6 GB según longitud de secuencia y backend.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ), por lo que no existe una ruta oficial para reducir la huella a 4 u 8 bits.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para pruebas en float32; A100, H100 o RTX 4090 para experimentación con FlexAttention y Triton grouped-GEMM.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, siempre que se instalen las dependencias CUDA/Triton correspondientes.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada; no hay soporte confirmado en vLLM, llama.cpp, Ollama ni TGI, y la ausencia de formatos GGUF impide su uso en llama.cpp/Ollama.
- Latencia y throughput: no disponibles. El campo `use cache: false` sugiere que la generación no aprovecha caché KV, lo que penalizaría el throughput en secuencias largas.
- El tamaño del repo (11,3 GB) excede con creces el de los pesos en float32, lo que implica artefactos adicionales u optimizadores incluidos; conviene revisar el árbol de ficheros antes de descargar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Echo_R | 707M | 1024 | TAMELM con MoE y atención de profundidad | no disponible | Hugging Face, código custom |
| Qwen2.5-0.5B | ~494M | 32.768 | Transformer decoder-only denso | Apache 2.0 | Hugging Face, ampliamente soportado |
| SmolLM2-1.7B | ~1.700M | 8.192 | Transformer decoder-only denso | Apache 2.0 | Hugging Face, GGUF y vLLM |
| OLMo-1B | ~1.176M | 2.048 | Transformer decoder-only denso | Apache 2.0 | Hugging Face, receta de entrenamiento publicada |

La comparación es estructural: los tres alternativos son modelos densos con receta de entrenamiento y evaluación publicadas, licencia permisiva y soporte en runtimes estándar, mientras que Echo_R es un artefacto de investigación sin evaluación, sin licencia y con contexto de 1024 tokens. No se dispone de datos de rendimiento de Echo_R para comparar calidad.

## Limitaciones y advertencias

- Sin licencia declarada: la model card indica que no se asigna licencia y que debe confirmarse con el propietario antes de redistribuir o desplegar; el uso comercial queda en un limbo legal.
- Sin evaluación reproducible: no hay benchmarks, ni informe de evaluación, ni criterios de selección de checkpoint.
- Sin receta de entrenamiento: se desconocen datasets, licencias de datos, número de tokens y proceso de alineación, lo que impide auditar sesgos y memorización.
- Riesgo de alucinación y sesgo: al no documentarse alineación, la salida puede ser incorrecta, sesgada o insegura; la model card recomienda verificación independiente para decisiones consecuentes.
- Contexto muy limitado: 1024 tokens configurados, insuficiente para conversaciones multi-turno largas, RAG o análisis de documentos.
- Idiomas no documentados: no puede asumirse un rendimiento multilingüe.
- Código custom: requiere `trust_remote_code=True`, con el riesgo de seguridad asociado; conviene fijar una revisión del repositorio y revisar `modeling_tamelm.py` antes de ejecutarlo.
- Dependencias frágiles: la aceleración con FlexAttention y Triton grouped-GEMM depende de CUDA, hardware y versiones de paquetes; la versión de Transformers registrada (5.5.0) es metadato de exportación, no un lockfile probado.
- Sin caché KV (`use cache: false`): la generación puede ser lenta en secuencias largas.
- Sin cuantizaciones oficiales: no hay GGUF ni formatos de 4/8 bits, lo que limita el despliegue en entornos con poca VRAM y en runtimes de inferencia populares.
- Tamaño del repo desproporcionado (11,3 GB frente a ~2,8 GB de pesos en float32): revisar el contenido antes de descargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/Echo_R
- Ficheros del repositorio: https://huggingface.co/reaperdoesntknow/Echo_R/tree/main
- Configuración publicada: https://huggingface.co/reaperdoesntknow/Echo_R/blob/main/config.json
- Implementación custom del modelo: https://huggingface.co/reaperdoesntknow/Echo_R/blob/main/modeling_tamelm.py
