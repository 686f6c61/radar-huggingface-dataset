# SerjTv/CodeMage-4B

## Resumen

CodeMage-4B es un ajuste fino por QLoRA de Qwen/Qwen3.5-4B, orientado a asistencia de programación en Python. El modelo aprende a ofrecer una breve explicación en lenguaje natural del enfoque seguido y, a continuación, la implementación completa en un único bloque de código. Sus pesos se publican ya fusionados con la base, de modo que puede cargarse directamente con `transformers` sin aplicar el adaptador.

El ajuste se realizó íntegramente con datos sin generación de OpenAI: 221 ejemplos derivados de MBPP (CC-BY-4.0), con trazas de razonamiento concisas generadas por el propio Qwen/Qwen3.5-4B y filtradas mediante la ejecución de las pruebas de MBPP. HumanEval (MIT) se reservó exclusivamente para evaluación. El entrenamiento se llevó a cabo en una única RTX 2060 SUPER de 8 GB, con un coste computacional mínimo (18,9 minutos).

El interés principal radica en la combinación de licencia Apache-2.0, tamaño reducido (base de 4B parámetros) y un formato de respuesta controlado que reduce la ambigüedad en tareas de código función a función. Reporta 136/164 tareas (82,9% pass@1) en HumanEval, frente a 129/164 (78,7%) del baselino Qwen3.5-4B re-ejecutado bajo el mismo protocolo.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet con capas de atención con compuertas sobre la base Qwen/Qwen3.5-4B; modelo visión-lenguaje unificado |
| Parámetros totales | 4B (según el modelo base Qwen/Qwen3.5-4B); parámetros activos del adaptador LoRA: ~21,2M (0,47% del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens en el modelo base; el entrenamiento se realizó con secuencias de hasta 1.024 tokens |
| Tipos de cuantización | QLoRA 4-bit NF4 durante el entrenamiento; las cuantizaciones concretas de inferencia no están detalladas en la model card (compatible con cualquier cuantización soportada por safetensors/GGUF, pero no se documentan conversiones) |
| Idiomas soportados | Inglés (`en`) según los metadatos del repositorio |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (7 shards, `model-00001-of-00007.safetensors` a `model-00007-of-00007.safetensors` más índice); adaptador LoRA en `adapter_model.safetensors` + `adapter_config.json` |

## Arquitectura y entrenamiento

CodeMage-4B hereda la arquitectura de Qwen/Qwen3.5-4B: un modelo híbrido que combina capas Gated DeltaNet con capas de atención con compuertas, con capacidad de visión-lenguaje unificada y ventana nativa de hasta 262.144 tokens. Sobre ese modelo se aplicó un ajuste QLoRA en 4-bit NF4 con adaptadores LoRA en las capas lineales del modelo de lenguaje. La configuración del adaptador es `r=16`, `alpha=16`, `dropout=0.05`, con aproximadamente 21,2 millones de parámetros entrenables (0,47% del total).

El entrenamiento se completó en 2 épocas sobre 221 ejemplos verificados, con 56 pasos de optimizador, `gradient_accumulation=8`, tasa de aprendizaje `8e-5`, optimizador paged AdamW 8-bit y calendario coseno con 5 pasos de calentamiento. El stack fue PyTorch, Transformers v5, TRL (`SFTTrainer`), PEFT, bitsandbytes y Unsloth, sobre 1× RTX 2060 SUPER (8 GB). En GPUs Turing las capas Gated DeltaNet de Qwen3.5 se entrenan en float32 porque el backward en float16 produce NaNs; la VRAM pico reservada fue 4,59 GB (4,46 GB asignada).

Los datos de entrenamiento consisten en problemas de MBPP (CC-BY-4.0) reformateados como firma de función más docstring con hasta dos aserciones de ejemplo. Las respuestas candidatas se generaron localmente con Qwen/Qwen3.5-4B pidiéndole explicación breve (2-4 frases) más la implementación completa, y se filtraron ejecutando las pruebas de MBPP en un subproceso. La longitud de tokens de los ejemplos va de 193 a 638 (mediana 329). El formato de chat es ChatML de Qwen con `enable_thinking=False` y pérdida enmascarada solo en las respuestas del asistente.

## Capacidades

- Generación de código Python a nivel de función: implementaciones completas tras una explicación plana concisa del enfoque.
- Razonamiento breve: produce entre 2 y 4 frases de planificación antes del bloque de código.
- Formato de respuesta consistente: una explicación y un único bloque de código con la implementación.
- Aprendizaje supervisado sobre tareas de programación verificadas por tests (MBPP).
- Capacidades heredadas de Qwen/Qwen3.5-4B: contexto largo nativo (hasta 262.144 tokens) y modelo visión-lenguaje unificado.
- Modo de razonamiento: entrenado con `enable_thinking=False`; no se documenta un modo thinking explícito en la model card.
- Soporte de tool calling / function calling: no documentado en la model card.
- Capacidades de agentes y razonamiento multi-paso prolongado: no documentadas en la model card.
- Soporte multilingüe: la tarjeta declara inglés (`en`); el modelo base podría ofrecer más idiomas, pero no se documenta.

## Casos de uso

- Asistencia de código en IDE o notebook: el modelo recibe una firma de función y un docstring, y devuelve una explicación breve del enfoque seguido más la implementación completa en un bloque de código. Adecuado por el formato de respuesta entrenado y por el bajo tamaño (4B).
- Automatización en pipelines de generación de funciones Python: dado un conjunto de problemas con docstrings y aserciones de ejemplo, el modelo produce implementaciones encadenables mediante extracción automatizada del bloque de código.
- Educación y revisión técnica: la explicación previa de 2-4 frases facilitar la revisión de soluciones de programadores junior antes de integrar el código en un repositorio.
- Resolución de problemas con contexto largo: gracias a la ventana nativa de hasta 262.144 tokens del modelo base, puede procesar ficheros de código extensos para extraer la firma y el docstring de la función a implementar.
- Prototipado rápido de utilidades Python: el tamaño reducido permite ejecutarlo en GPUs consumer (ver sección de hardware) para generar funciones de uso común sin depender de servicios externos.
- Generación de test harness a partir de aserciones: a partir de ejemplo de docstring con aserciones, el modelo puede completar la implementación coherente con dichas aserciones, útil en ciclos de evaluación automática.
- Entrenamiento de estudiantes e investigadores: al ser un modelo Apache-2.0 de 4B con receta de fine-tuning detallada (QLoRA, configuración completa, 18,9 minutos en RTX 2060 SUPER), sirve como referencia reproducible para estudiar ajustes de dominio.

## Benchmarks y rendimiento

HumanEval (164 tareas Python), decodificación greedy (`do_sample=False`), prompt ChatML sin modo thinking, código extraído del bloque Python y verificada con las pruebas oficiales (timeout de 10 segundos por tarea).

| Modelo | Formato de prompt | HumanEval pass@1 |
|---|---|---:|
| Qwen/Qwen3.5-4B instruct baseline (referencia original, `max_new_tokens=384`) | solo código | 124/164 = 75,6% |
| Qwen/Qwen3.5-4B instruct baseline (mismo protocolo, `max_new_tokens=700`) | solo código | 129/164 = 78,7% |
| Qwen3.5-4B + LoRA, `lr=1e-4`, MBPP solo código (experimento rechazado) | solo código | 90/164 = 54,9% |
| CodeMage-4B, `lr=8e-5`, 2 épocas, `max_new_tokens=700` | razonamiento breve + bloque de código | 136/164 = 82,9% |

La mejora frente al baseline re-ejecutado en `max_new_tokens=700` es de +4,3 puntos porcentuales (+7 tareas). Frente a la referencia original (`max_new_tokens=384`) es de +7,3 puntos porcentuales. En comparación directa con el baseline de 700 tokens, CodeMage resuelve 13 tareas adicionales y pierde 6 previamente superadas. Los resultados tarea por tarea están en `eval/humaneval_codemage_4b.jsonl`, `eval/humaneval_base_qwen35_4b_m700.jsonl` y `eval/humaneval_base_qwen35_4b_m384.jsonl`.

Experimentos exploratorios previos sobre IBM Project CodeNet (54,3%) y APPS (42,7%) regresaron HumanEval y no forman parte de esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible directamente en la model card. El repositorio de pesos ocupa 9,4 GB; el entrenamiento QLoRA se completó con pico reservado de 4,59 GB en RTX 2060 SUPER (8 GB) con secuencias de 1.024 tokens.
- GPU recomendadas: GPU con al menos 8 GB para QLoRA de ajuste fino (RTX 2060 SUPER fue utilizada por el autor); para inferencia en fp16 se requeriría aproximadamente 8-10 GB según los 4B parámetros, no verificado por el autor.
- Cabe en GPU consumer: sí, en GPUs de 8 GB o superiores según la experiencia del autor (entrenamiento QLoRA) y el modelo base de 4B.
- Opciones de despliegue: `transformers`; el formato de pesos es `safetensors` y no se documentan conversiones a GGUF, Ollama, vLLM ni TGI en la model card. El adaptador LoRA está incluido para uso con PEFT.
- Latencia y throughput: no disponibles; no se reportan mediciones en la model card.
- Nota de hardware relevante: en GPUs Turing, las capas Gated DeltaNet de Qwen3.5 se entrenan en float32 porque el backward en float16 produce NaNs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| CodeMage-4B | 4B | 262.144 tokens | 82,9% (136/164) | Apache-2.0 | Hugging Face (`SerjTv/CodeMage-4B`) |
| Qwen/Qwen3.5-4B (baseline) | 4B | 262.144 tokens | 78,7% (129/164) | Apache-2.0 | Hugging Face (`Qwen/Qwen3.5-4B`) |
| Qwen3.5-4B + LoRA (rechazado) | 4B | 262.144 tokens | 54,9% (90/164) | Apache-2.0 | Hugging Face (`Qwen/Qwen3.5-4B`) |

No se han publicado comparativas con otros modelos de código en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse únicamente con MBPP (inglés), es esperable un sesgo hacia problemas de programación de nivel didáctico y hacia el inglés.
- Riesgo de alucinación: el modelo puede generar código incorrecto que no pasa las aserciones; la model card no documenta tasas de alucinación. Se recomienda verificación automática en producción.
- Limitaciones de contexto: aunque el modelo base soporta 262.144 tokens, el ajuste se realizó con secuencias de hasta 1.024 tokens; no se documenta el comportamiento fuera de ese rango tras el fine-tuning.
- Limitación de idioma: los metadatos solo declaran inglés (`en`); no se documenta soporte multilingüe tras el ajuste.
- Restricciones de licencia: Apache-2.0, permisiva, pero el modelo base es Qwen/Qwen3.5-4B (también Apache-2.0). Los datos MBPP son CC-BY-4.0 y HumanEval (MIT) es solo evaluación. Deben conservarse las atribuciones de licencia correspondientes.
- Caveats para producción:
  - Entrenado con solo 221 ejemplos, lo que limita la generalización a dominios de programación fuera de MBPP.
  - No se documenta soporte de tool calling, modo thinking ni agentes; para ese tipo de flujos es preferible usar el modelo base.
  - El autor advierte que experimentos previos sobre CodeNet y APPS degradaron HumanEval; no se recomienda usar el modelo en lenguajes distintos de Python.
  - El repositorio ocupa 9,4 GB, con pesos fusionados y adaptador LoRA; hay que elegir uno de los dos formatos al desplegar.
  - El alcance del recuento de parámetros no está verificado; los datos de VRAM y latencia no están publicados.

## Enlaces

- Hugging Face: https://huggingface.co/SerjTv/CodeMage-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
