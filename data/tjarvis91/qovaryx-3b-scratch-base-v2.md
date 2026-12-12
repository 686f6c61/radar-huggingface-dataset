# tjarvis91/qovaryx-3b-scratch-base-v2

## Resumen

Qovaryx 3B scratch base v2 es un repositorio publicado por el usuario tjarvis91 en Hugging Face que contiene pesos de inicialización aleatoria (no entrenados) para un transformer decoder-only de 2.877.966.336 parámetros. No es un modelo de lenguaje funcional: sus pesos no han pasado por ningún proceso de preentrenamiento, por lo que no genera texto útil ni mantiene conversaciones. Su propósito declarado es servir como punto de partida reproducible para investigación en preentrenamiento desde cero, con una arquitectura documentada, inicialización determinista, tokenizador compartido y un script de entrenamiento de arranque.

La arquitectura sigue el esquema estándar de Llama: 36 capas, anchura 2048, atención con grouped-query attention (16 cabezas de consulta y 4 de clave/valor, tamaño de cabeza 128), feed-forward SwiGLU de anchura 11.008, RMSNorm pre-norm, embeddings rotatorios con base 500.000 y embeddings de entrada/salida atados (65.536.000 parámetros, un 2,3% del total). La longitud de contexto declarada es de 8.192 tokens. Los pesos se distribuyen en safetensors en bfloat16 (5,8 GB), cargables con las clases Auto de Transformers sin `trust_remote_code`.

La relevancia de este repositorio es metodológica, no de rendimiento: elimina la fricción de montar un backbone desde cero y hace explícitas las decisiones de diseño (inicialización escalada por fan-in y profundidad, tokenizador byte-level BPE de 32.000 entradas con marcadores de chat y herramientas, receta AdamW en fp32 master). No se publica ninguna métrica de calidad ni benchmark, y el propio autor lo advierte de forma explícita en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (pre-norm RMSNorm, RoPE, SwiGLU, GQA, embeddings atados) |
| Parametros totales | 2.877.966.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (base RoPE 500.000) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (tokenizador centrado en inglés y Python; otros idiomas caen a bytes) |
| Licencia | Apache-2.0 con atribución |
| Formato de pesos | safetensors (bfloat16) |

Datos adicionales de arquitectura: 36 capas, anchura oculta 2.048, 16 cabezas de atención y 4 cabezas KV (head size 128), anchura de feed-forward 11.008, vocabulario de 32.000 entradas, tamaño del repo 5,8 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con las piezas convencionales de la familia Llama: normalización RMSNorm aplicada antes de cada subcapa, embeddings posicionales rotatorios en todas las capas (sin la eliminación selectiva de RoPE que usa SmolLM3), activación SwiGLU en el feed-forward y atención con grouped-query attention. La inicialización no usa una desviación fija de 0,02 como la v1, sino 1/√fan-in, con los escritores de la conexión residual escalados por 1/√(2 × capas) y los embeddings por 0,5/√anchura, siguiendo prácticas de escalado por anchura y profundidad. Se descartaron explícitamente QK-norm, mixture-of-experts, multi-head latent attention y optimizadores de la familia Muon por no haber sido validados en ejecuciones de entrenamiento comparables.

No hay entrenamiento: los pesos son aleatorios y el repositorio no incluye ningún corpus de preentrenamiento ni proceso de RLHF/DPO. Lo que sí incluye es una receta de arranque (`train.py`, `train_config.json`, `TRAINING.md`) con AdamW en fp32 master, pensada para que el usuario apunte a su propio corpus. El tokenizador es nuevo y compartido por las cuatro variantes v2: BPE byte-level de 32.000 entradas con tokens de control para ChatML (`<|im_start|>`, `<|im_end|>`), llamadas a herramientas (`<|tool_call|>`, `<|tool_result|>`) y ocho identificadores reservados. En comparación con el tokenizador v1 de 32.000 entradas, el v2 mejora un 40,2% en código Python (475.489 frente a 794.934 tokens sobre 1,6 MB), pero empeora un 2,7% en web en inglés y un 12,3% en JSON con números, porque separa cada dígito en un token.

Las comprobaciones declaradas por el autor incluyen carga con `AutoModelForCausalLM` sin código remoto, recuento de parámetros coincidente, embeddings atados, forward pass con logits finitos de forma [4, 256, 32000], pérdida inicial de 10,47 frente a ln(32.000) = 10,37, y round-trip exacto del tokenizador en inglés, código, acentos, CJK y dígitos.

## Capacidades

- Ninguna capacidad de generación de lenguaje: los pesos son aleatorios y no han sido entrenados; la salida es ruido estadístico.
- No hay razonamiento, código, matemáticas ni visión funcionales en el estado publicado.
- El tokenizador sí incluye marcadores de chat y de tool calling, y una plantilla ChatML, pero son solo convenciones de formato para el futuro entrenamiento, no capacidades operativas.
- El repositorio proporciona infraestructura reutilizable: carga estándar con Transformers, script de verificación (`verify_base.py`), script de entrenamiento (`train.py`) y configuración de ejemplo.
- Multilingüe limitado por diseño del tokenizador: inglés y Python como idiomas objetivo; el resto cae a representación por bytes.
- No soporta agentes ni razonamiento multi-paso en su estado actual.

## Casos de uso

- Investigación en preentrenamiento desde cero: partir de un backbone de 2,88B con inicialización reproducible y receta AdamW para estudiar curvas de pérdida, tasas de aprendizaje y estabilidad, sin tener que definir la arquitectura manualmente.
- Experimentos de ablación controlados: comparar variantes de tokenizador, inicialización o datos manteniendo constante el backbone, gracias a que las dimensiones y la configuración están documentadas y fijadas.
- Docencia y formación: usar `verify_base.py` y el smoke test de 20 pasos sobre `sample_data/tiny.txt` para ilustrar el ciclo completo de carga, forward pass y un paso de optimizador en un modelo de casi 3B.
- Desarrollo de pipelines de tokenización: evaluar el impacto del BPE de 32.000 entradas con marcadores ChatML y de herramientas en corpus propios antes de comprometerse con un tokenizador en un proyecto mayor.
- Pruebas de infraestructura de entrenamiento: validar sharding, precisión mixta, checkpoints y throughput en un modelo de 2,88B (unos 11,5 GB solo de parámetros en fp32) antes de escalar a modelos mayores.
- Base para fine-tuning posterior tras un preentrenamiento propio: una vez entrenado por el usuario, el formato safetensors y la compatibilidad con las clases Auto permiten integrarlo en ecosistemas estándar (vLLM, TGI) sin código específico del repositorio.
- Estudio de decisiones de arquitectura: el repositorio documenta en `DESIGN.md` qué se incluyó y qué se descartó (QK-norm, MoE, MLA, Muon), lo que sirve como material de referencia para justificar elecciones de diseño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que no se hace ninguna afirmación de calidad ni de rendimiento, y que los pesos son aleatorios. El único dato numérico relacionado con el comportamiento del modelo es la pérdida inicial en la muestra incluida: 10,47 frente al valor teórico de ln(32.000) = 10,37, consistente con una inicialización aleatoria correcta.

## Requisitos de hardware

- VRAM para inferencia o entrenamiento: en fp32, los parámetros solos ocupan unos 11,5 GB; en bfloat16, aproximadamente 5,8 GB para pesos. El entrenamiento con AdamW en fp32 master requiere bastante más (estados del optimizador y activaciones), y el autor advierte que el smoke test necesita memoria suficiente para esa receta.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) puede alojar los pesos en bf16 o fp32 para forward pass; para entrenamiento real conviene A100/H100 de 40-80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí para carga e inferencia en bf16 (5,8 GB) o fp32 (11,5 GB); el entrenamiento completo probablemente no en una sola GPU de consumo sin técnicas de ahorro de memoria.
- Opciones de despliegue: Transformers estándar (versión 5.27.1 citada en la model card, torch >= 2.4); el tag `text-generation-inference` sugiere compatibilidad con TGI, aunque no se documenta una configuración probada. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; al no haber modelo entrenado, las mediciones no tendrían significado de calidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qovaryx 3B scratch base v2 | 2,88B | 8.192 | Pesos aleatorios, sin entrenar | Apache-2.0 | Hugging Face, safetensors |
| SmolLM3 (referencia de dimensiones citada por el autor) | no disponible en la información | no disponible en la información | Entrenado | no disponible en la información | no disponible en la información |
| Qovaryx 3B scratch base v1 (mismo autor) | 3B aprox. (32 capas × 2944) | 4.096 | Pesos aleatorios, sin entrenar | Apache-2.0 | Hugging Face, pickle (`pytorch_model.pt`) |

La comparación con modelos entrenados de tamaño similar no es posible con los datos proporcionados: el autor solo cita SmolLM3 como referencia de dimensiones del backbone, no de rendimiento. Frente a la v1 del mismo autor, la v2 cambia el formato de pesos a safetensors, la inicialización, el tokenizador y la profundidad/anchura, y añade receta de entrenamiento.

## Limitaciones y advertencias

- Los pesos son aleatorios: cualquier uso como modelo de lenguaje produce salidas sin sentido. El propio autor lo advierte con claridad.
- No hay garantía ni medición de calidad tras un futuro entrenamiento; el redondeo a bf16 de los pesos iniciales no es sin pérdida y su efecto no se ha medido.
- El tokenizador está centrado en inglés y Python; otros idiomas se representan por bytes, lo que penaliza la eficiencia y la calidad en lenguas distintas del inglés.
- El tokenizador separa cada dígito en un token, lo que encarece el texto con muchos números (JSON con números empeora un 12,3% frente a v1).
- La licencia Apache-2.0 incluye una cláusula de atribución adicional descrita en la model card; conviene revisarla antes de uso comercial.
- El repositorio incluye scripts (`train.py`, `verify_base.py`) que el usuario debe revisar antes de ejecutar; la carga del modelo en sí no ejecuta código del repositorio, pero los scripts sí son código de terceros.
- No se documentan sesgos, riesgos de alucinación ni comportamiento en producción porque no existe modelo entrenado que evaluar.
- El contexto de 8.192 tokens es el límite impuesto por la base RoPE declarada; no se ha validado empíricamente su comportamiento efectivo.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base-v2
- Versión anterior v1: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base
- Referencias citadas en la model card (arXiv): 2402.14905, 2502.02737, 2305.13245, 2405.14591, 2203.03466, 2405.18392
- Documentación interna del repositorio: `TRAINING.md`, `DESIGN.md`, `train_config.json`, `verify_base.py`, `train.py`
