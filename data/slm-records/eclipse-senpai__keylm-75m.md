# SLM-Records/Eclipse-Senpai__KeyLM-75M

## Resumen

KeyLM-75M es un modelo de lenguaje de tipo base, solo decodificador, con 75.251.200 parámetros, desarrollado por SLM-Records (autor de la model card: Eclipse-Senpai) y entrenado desde inicialización aleatoria sobre aproximadamente 18.000 millones de tokens. Pertenece a la familia de modelos pequeños denominada KeyLM, orientada a explorar cuánto rendimiento se puede obtener de un presupuesto de entrenamiento muy reducido: 18B tokens frente a los ~600B de SmolLM-135M o los ~2T de SmolLM2-135M.

La arquitectura sigue la receta estándar de modelos pequeños tipo Llama y Qwen3: 24 capas, dimensión oculta 512, 8 cabezas de atención con 2 cabezas KV (GQA), embeddings posicionales rotatorios (RoPE), capas feed-forward SwiGLU y QK-RMSNorm por cabeza. La longitud de contexto es de 2048 tokens y el vocabulario de 12.020 entradas con tokenizador ByteLevel BPE.

Es relevante como referencia reproducible de entrenamiento *from scratch* de bajo coste y como base para experimentos de ajuste fino, pero sus capacidades de conocimiento y razonamiento son mínimas: los benchmarks zero-shot se sitúan en torno al azar en tareas dependientes de conocimiento. No es un modelo apto para producción orientada a respuestas factuales; su uso natural es la investigación y el desarrollo de modelos conversacionales derivados (existe una variante Instruct).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer solo decodificador (GQA, RoPE, SwiGLU, QK-RMSNorm) |
| Parametros totales | 75.251.200 |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan cuantizaciones GGUF/INT8/INT4 oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB, codigo personalizado `trust_remote_code`) |
| Capas | 24 |
| Dimension oculta | 512 |
| Cabezas de atencion | 8 cabezas de query, 2 cabezas KV (GQA) |
| Vocabulario | 12.020 (ByteLevel BPE) |
| Precision de entrenamiento | bfloat16 |
| Tokens de entrenamiento | ~18.000 millones |

## Arquitectura y entrenamiento

KeyLM-75M es un transformer denso solo decodificador con 24 capas, dimensión oculta de 512 y atención con grouped-query attention (8 cabezas de query y 2 cabezas KV). Incorpora RoPE para codificar la posición, capas feed-forward SwiGLU y normalización QK-RMSNorm por cabeza, una combinación habitual en modelos pequeños de la línea Llama/Qwen3. El vocabulario es deliberadamente compacto (12.020 tokens, ByteLevel BPE), lo que reduce el tamaño de la matriz de embeddings y encaja con un modelo de 75M de parámetros.

El preentrenamiento parte de inicialización aleatoria y consume aproximadamente 18B tokens mediante un currículo determinista sobre una mezcla ponderada de datasets públicos: un ~30% de fuentes formales y de calidad (FineWeb-Edu, Wikipedia), ~30% de fuentes casuales y sociales (comentarios de Reddit, StackExchange), ~25% de fuentes conversacionales (WildChat, UltraChat, LMSYS-Chat-1M, OASST2), ~5% de conocimiento estructurado (Cosmopedia-100k) y ~10% de aumento sintético con erratas mediante un enfoque contrastivo. La model card no menciona RLHF, DPO ni ninguna fase de alineación de seguridad. Existe una variante ajustada a instrucciones (KeyLM-75M-Instruct) construida sobre esta base.

## Capacidades

- Generacion de texto autocompletivo (modelo base, no instruccional): completa prefijos y documentos, no mantiene conversaciones ni sigue instrucciones.
- Capacidades basicas de sentido comun: por encima del azar en PIQA (60,0) y ligeramente por encima en ARC (29,9) y HellaSwag (29,7).
- Capacidad muy limitada de conocimiento: MMLU 23,0 frente a 25,0 de azar; OpenBookQA 25,0 (exactamente azar).
- Multilingue: no. Solo ingles.
- Tool calling / function calling: no disponible en la model card; al ser un modelo base sin ajuste a instrucciones, no es esperable.
- Soporte de agentes y razonamiento multi-paso: no.
- Modo "thinking": no disponible.
- Vision o audio: no.
- El modelo requiere `trust_remote_code=True` porque incluye código personalizado en el repositorio.

## Casos de uso

- Investigación sobre eficiencia en el entrenamiento: sirve como punto de partida reproducible para medir qué calidad se alcanza con ~18B tokens y 75M de parámetros, comparando con presupuestos mucho mayores (SmolLM-135M con ~600B tokens).
- Base para ajuste fino experimental: al ser un modelo base bajo Apache 2.0, permite experimentar con SFT, LoRA o QLoRA sobre un conjunto de datos propio en tareas acotadas (clasificación de secuencias, normalización de texto, completado de plantillas) con coste de cómputo mínimo.
- Prototipado rápido en CPU y GPUs de gama baja: con 75M de parámetros y un vocabulario de 12.020 tokens, la inferencia cabe en entornos muy limitados (portátil, Raspberry Pi, contenedores sin GPU), lo que facilita pruebas de pipeline end-to-end de tokenizado, generación y decodificación.
- Generación de datos sintéticos a pequeña escala: puede producir continuaciones de texto a partir de prefijos controlados para tareas de aumento de datos, siempre con filtrado posterior por la ausencia de alineación.
- Docencia y demostración de arquitecturas transformer: la implementación personalizada con GQA, RoPE, SwiGLU y QK-RMSNorm en un modelo de 0,2 GB lo hace útil para explicar y depurar cada componente en un curso o taller.
- Reproducción de mediciones con `lm_eval`: el modelo publica resultados zero-shot (MMLU, ARC, HellaSwag, PIQA, WinoGrande, OpenBookQA), por lo que se puede usar para validar que un arnés de evaluación local reproduce las cifras de la model card.
- Estudio de la variante conversacional: para experimentos de diálogo se debe usar KeyLM-75M-Instruct; este modelo base sirve como referencia de las capacidades previas al ajuste de instrucciones (IFEval pasa de no disponible a 17,85).

## Benchmarks y rendimiento

Resultados zero-shot publicados en la model card (accuracy; accuracy normalizada por longitud para ARC y HellaSwag):

| Benchmark | KeyLM-75M (base) | KeyLM-75M-Instruct | Azar |
|---|---|---|---|
| IFEval (media de 4 metricas) | — | 17,85 | — |
| MMLU | 23,0 | 24,0 | 25,0 |
| ARC (media) | 29,9 | 30,8 | 25,0 |
| HellaSwag | 29,7 | 31,0 | 25,0 |
| PIQA | 60,0 | 61,3 | 50,0 |
| WinoGrande | 48,4 | 48,3 | 50,0 |
| OpenBookQA | 25,0 | 25,0 | 25,0 |

En la model card se indica que el ajuste de instrucciones apenas modifica conocimiento y razonamiento; su efecto principal es dotar al modelo de cierta capacidad de seguimiento de instrucciones (IFEval 17,85) de la que carece la base.

## Requisitos de hardware

- VRAM para inferencia: los pesos en bfloat16 ocupan aproximadamente 150 MB (75.251.200 parámetros x 2 bytes); el repositorio completo mide 0,2 GB. Con cuantización a 8 bits se podría bajar a ~75 MB y a 4 bits a ~38 MB, aunque no se distribuyen pesos cuantizados oficiales.
- Cabe cómodamente en CPU y en cualquier GPU de consumo. No requiere GPUs de centro de datos.
- GPU recomendadas por necesidad: ninguna imprescindible; una RTX 4090 o una A100 no aportan valor práctico salvo en escenarios de lotes masivos, y no es el caso de uso. Cualquier GPU con más de ~300 MB de VRAM libre (GTX 1050 Ti, RTX 2060, etc.) es suficiente, y en CPU la inferencia es viable.
- Opciones de despliegue: `transformers` (vía `AutoModelForCausalLM` con `trust_remote_code=True`). No se confirma soporte oficial en vLLM, llama.cpp, Ollama ni TGI; el código personalizado y la ausencia de pesos GGUF publicados obligan a verificar la compatibilidad antes de desplegar.
- Latencia y throughput: no se han publicado mediciones. A título de referencia arquitectónica, un modelo de 75M de parámetros y contexto de 2048 tokens es del orden de decenas de tokens por segundo en un único núcleo de CPU moderno, pero esta cifra no proviene de datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| KeyLM-75M (base) | 75,25M | 2048 | ~18B | Apache 2.0 | MMLU 23,0; ARC 29,9; HellaSwag 29,7; PIQA 60,0 |
| SmolLM-135M | ~135M | No disponible en la informacion | ~600B (segun la model card de KeyLM) | Apache 2.0 (segun la model card de KeyLM; no verificable en la informacion) | No disponible |
| SmolLM2-135M | ~135M | No disponible en la informacion | ~2T (segun la model card de KeyLM) | Apache 2.0 (segun la model card de KeyLM; no verificable en la informacion) | No disponible |
| Qwen3 (familia) | familias mayores | No disponible | No disponible | No disponible | No disponible |

La única comparación cuantitativa explícita en la información disponible es la de presupuesto de entrenamiento: KeyLM-75M utiliza ~18B tokens frente a ~600B de SmolLM-135M y ~2T de SmolLM2-135M. No se dispone de cifras de benchmarks de los modelos de contraste en la información proporcionada, por lo que no es posible establecer una comparación numérica de rendimiento.

## Limitaciones y advertencias

- Conocimiento del mundo mínimo: MMLU 23,0 (por debajo del azar de 25,0) y OpenBookQA 25,0 (azar exacto). No es adecuado para preguntas factuales, razonamiento ni matemáticas.
- No es adecuado para generación de código: la model card lo desaconseja explícitamente y no hay resultados de HumanEval, MBPP ni similares.
- Es un modelo base: completa texto, no sigue instrucciones ni sostiene una conversación. Para diálogo hay que usar KeyLM-75M-Instruct.
- Solo inglés: no tiene capacidades multilingües y el castellano no está entre los idiomas declarados.
- Sin alineación de seguridad: no se ha aplicado RLHF ni DPO; puede reproducir contenido sesgado o inapropiado presente en las fuentes (incluidos comentarios de Reddit y conversaciones de WildChat, LMSYS-Chat-1M y OASST2). Aplicar filtrado propio antes de cualquier uso de cara al usuario.
- Riesgo de alucinación elevado en cualquier consulta factual, derivado del escaso conocimiento y del tamaño reducido.
- Ventana de contexto corta (2048 tokens): no apta para documentos largos ni conversaciones extensas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio: conviene revisar el código personalizado antes de cargarlo.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución, incluyendo modelos derivados. La model card no impone restricciones adicionales de uso comercial; aun así, el rendimiento real limita el interés de uso comercial directo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente de los resultados publicados.
- La URL canónica de la model card y de la cita (`huggingface.co/Eclipse-Senpai/KeyLM-75M`) no coincide con el ID del repositorio en el Hub (`SLM-Records/Eclipse-Senpai__KeyLM-75M`), lo que puede provocar errores al copiar los ejemplos de código.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SLM-Records/Eclipse-Senpai__KeyLM-75M
- Model card citada en el README: https://huggingface.co/Eclipse-Senpai/KeyLM-75M
- Variante ajustada a instrucciones: https://huggingface.co/Eclipse-Senpai/KeyLM-75M-Instruct
- Datasets de entrenamiento mencionados:
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu-score-2
  - https://huggingface.co/datasets/wikimedia/wikipedia
  - https://huggingface.co/datasets/HuggingFaceGECLM/REDDIT_comments
  - https://huggingface.co/datasets/marin-community/stackexchange-markdown
  - https://huggingface.co/datasets/allenai/WildChat-1M
  - https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
  - https://huggingface.co/datasets/lmsys/lmsys-chat-1m
  - https://huggingface.co/datasets/OpenAssistant/oasst2
  - https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-100k
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
