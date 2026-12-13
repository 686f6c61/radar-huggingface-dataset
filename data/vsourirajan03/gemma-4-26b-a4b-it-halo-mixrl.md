# vsourirajan03/gemma-4-26B-A4B-it-halo-mixrl

## Resumen

Gemma-4 26B-A4B-it Halo MixRL es un ajuste fino completo del modelo multimodal `google/gemma-4-26B-A4B-it`, desarrollado por el usuario de Hugging Face `vsourirajan03` para la competición White Circle Halo (pista `ft-gemma`). El modelo parte de una arquitectura Mixture of Experts (MoE) con aproximadamente 25.800 millones de parámetros totales y un subconjunto activo de 4B, y se ha entrenado con 100 pasos de aprendizaje por refuerzo mediante GRPO (CISPO asíncrono) sobre una mezcla de tres entornos: preguntas de química cerrada (Litmus), tareas multi-turno de descubrimiento de fármacos con herramientas y tareas ancla de razonamiento general verificable.

El objetivo del ajuste es mejorar el rendimiento en dominios científicos especializados (química y drug discovery) sin degradar las capacidades generales del modelo base. Para ello se emplea un enrutamiento por fila entre entornos, con recompensas verificables y un bucle de herramientas en proceso (hasta 16 turnos y 5 herramientas por episodio) sobre datos reales de ChEMBL y descriptores RDKit.

El resultado reportado por el autor es una mejora agregada de +0.116 en la suite de evaluación de 842 filas (de 0.639 a 0.754), con incrementos consistentes en las tres familias de tareas. Es relevante ahora porque demuestra que el RL con entornos verificables y herramientas puede especializar un modelo MoE multimodal de tamaño medio en flujos científicos concretos, manteniendo licencia Apache 2.0 y pesos en safetensors compatibles con `transformers` y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer multimodal, base Gemma-4 |
| Parametros totales | 25.805.936.206 (~25.8B) |
| Parametros activos | 4B (A4B en el nombre del modelo base) |
| Longitud de contexto | 65.536 tokens según el ejemplo de `vllm serve` (`--max-model-len 65536`); contexto nativo del base no confirmado en la información disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precisión original; no se listan GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponible (la model card no especifica cobertura idiomática) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE multimodal de Gemma-4 26B-A4B-it: un transformer con mezcla de expertos donde se activan aproximadamente 4B parámetros por token, y con capacidad de entrada imagen-texto (tag `image-text-to-text`). Sobre esta base se realiza un ajuste fino completo (sin LoRA) durante 100 pasos de RL con el algoritmo CISPO GRPO asíncrono (`epsilon=0.2`, `epsilon_high=5.0`, `beta=0.0`), 8 generaciones por prompt y ventajas escaladas por grupo con un suelo de desviación estándar de 0.1. El schedule usa semilla 43, LR constante de 2e-6 tras 5 pasos de calentamiento, recorte de gradiente 20.0, `per_device_train_batch_size=1`, acumulación de gradiente 32 y 8 GPUs de entrenamiento con `expert_parallel_size=8`.

Los datos de entrenamiento provienen del dataset `vsourirajan03/halo-mixrl-litmus-drug-discovery` (3.163 filas de entrenamiento y 64 de validación cada 5 pasos), con enrutamiento por fila entre tres entornos: Litmus (preguntas de química cerrada de LitmusBench de NVIDIA, con un port del grader `litmus_agent` de NeMo Gym), drug discovery (tareas multi-turno de hasta 16 turnos con 5 herramientas en proceso sobre SMILES reales de ChEMBL y descriptores RDKit, en cinco familias: optimización de lead, inducción SAR de farmacóforos, farmacóforos 3D de bolsillo de unión, diseño de epistasis proteica y eficiencia ADMET de SMILES) y anclas (tareas de razonamiento general verificable sin herramientas, de filas RLVR de Nemotron-3-Ultra: opción múltiple STEM, matemáticas, seguimiento de instrucciones y esquema JSON). Entre las innovaciones técnicas destacan el modo thinking con `preserve_thinking=true`, el replay de enrutamiento de rollouts de vLLM para Gemma-4, el replay de máscara de muestreo, el centrado de puntuaciones top-K de vLLM (`score_centering_top_k=64`), el acarreo de tokens de rollout y el acarreo completo del historial de razonamiento (`carry_reasoning_scope=all`). La infraestructura usó dos nodos de 8 GPUs (8 servidores vLLM de rollout de una GPU y un entrenador EP8 con `HALO_WEIGHT_SYNC_DELTA=1`), Nebius Token Factory para reescritura de prompts y baselines, y Modal (4× H100) para validación independiente.

## Capacidades

- Generación de texto conversacional y razonamiento en modo thinking, con hasta 7.168 tokens de pensamiento y 2.048 de respuesta por turno (32.768 por episodio).
- Entrada multimodal imagen-texto (heredada del modelo base Gemma-4 y del tag `image-text-to-text`).
- Razonamiento científico especializado en química (LitmusBench) y drug discovery (SMILES, RDKit, farmacóforos, ADMET).
- Uso de herramientas en proceso (tool calling) y razonamiento multi-turno de hasta 16 turnos por episodio con 5 herramientas.
- Soporte de function calling y agentes, con parsers `gemma4` para razonamiento y tool calls en vLLM.
- Razonamiento general verificable: opción múltiple STEM, matemáticas, seguimiento de instrucciones y generación conforme a esquema JSON.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidad especial: modo thinking con preservación del historial de razonamiento entre turnos.

## Casos de uso

- Descubrimiento de fármacos asistido por agente: el modelo puede ejecutar flujos multi-turno sobre SMILES de ChEMBL y descriptores RDKit, encadenando hasta 5 herramientas para optimización de lead y evaluación ADMET; es adecuado porque ha sido entrenado específicamente con recompensas verificables en estas cinco familias de tareas.
- Inducción de relaciones estructura-actividad (SAR): dado un conjunto de compuestos y farmacóforos, el modelo razona sobre patrones de actividad y propone hipótesis; encaja por su entrenamiento en farmacóforos 2D/3D y su ventana de contexto de 65.536 tokens para manejar lotes de moléculas.
- Diseño de epistasis proteica: el modelo puede razonar sobre mutaciones combinadas y sus efectos no aditivos, apoyándose en las tareas de diseño de epistasis incluidas en el entrenamiento.
- Evaluación de eficiencia ADMET: a partir de SMILES, el modelo razona sobre propiedades de absorción, distribución, metabolismo, excreción y toxicidad usando descriptores RDKit como herramientas, lo que reduce la necesidad de pipelines ad hoc.
- Asistente de química cerrada para formación e I+D: responde preguntas de química tipo LitmusBench con razonamiento explícito en modo thinking, útil para entornos educativos o de validación interna donde se requiere trazabilidad del razonamiento.
- Agente general con salida estructurada: gracias a las tareas ancla de esquema JSON y seguimiento de instrucciones, puede integrarse en pipelines que requieran respuestas conformes a un esquema, con tool calling nativo en vLLM.
- Automatización de laboratorio in silico: el modelo puede orquestar llamadas a herramientas de quimioinformática en un bucle de hasta 16 turnos, lo que permite construir agentes que iteran sobre hipótesis y verifican resultados parciales.

## Benchmarks y rendimiento

Evaluación sobre las 842 filas de test retenidas del dataset `halo-mixrl-litmus-drug-discovery` (`config=test`, `split=test`), semillas 42, 43 y 44, con `temperature=1.0`, `top_p=0.95`, `top_k=64`, `max_thinking_tokens=7168`, `max_answer_tokens=2048`, `max_episode_tokens=32768`, `preserve_thinking=true` y `rollout_token_carry=true`. Las filas de drug discovery solo cuentan como resueltas con recompensa completa (`reward >= 1.0`).

| Test set | Filas | Base (`google/gemma-4-26B-A4B-it`) | Post-entrenado (100 pasos RL) | Cambio |
|---|---:|---:|---:|---:|
| ALL | 842 | 0.639 ± 0.017 | 0.754 ± 0.006 | +0.116 |
| Litmus (test oficial v0.1) | 482 | 0.638 ± 0.013 | 0.752 ± 0.008 | +0.114 |
| Drug discovery (5 familias) | 200 | 0.673 ± 0.034 | 0.802 ± 0.021 | +0.128 |
| Anchors (4 tipos) | 160 | 0.598 ± 0.019 | 0.702 ± 0.010 | +0.104 |

Verificación independiente en un nodo (4× H100, `DATA_PARALLEL=4`, semilla 42) en Modal con el checkpoint publicado: 0.7494 global (Litmus 0.7510, Drug discovery 0.7850, Anchors 0.7000, 0 errores) frente a 0.6306 del modelo base (+0.1188). Además, los episodios truncados por longitud se reducen del 12% al 1%, los turnos medios bajan de 2.55 a 2.11 y las llamadas medias a herramientas de 1.56 a 1.11. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 51.6 GB en safetensors; en BF16 se necesitan aproximadamente 52 GB solo para pesos, más KV cache y overhead, por lo que se recomienda al menos 80 GB de VRAM para contexto largo.
- GPU recomendadas: A100 80GB, H100 80GB, H200; para despliegue multi-GPU, configuraciones EP8 como las usadas en entrenamiento.
- Cabe en GPU consumer: no en BF16; solo mediante cuantización (no se publican GGUF ni cuantizaciones oficiales en la información disponible).
- Opciones de despliegue: vLLM (recomendado, con `--reasoning-parser gemma4 --enable-auto-tool-choice --tool-call-parser gemma4 --max-model-len 65536`), `transformers` con `device_map="auto"`, y la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0` para evaluación.
- Latencia y throughput: no disponibles; el autor reporta tiempos de evaluación en 4× H100 con `DATA_PARALLEL=4` pero no cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-halo-mixrl (este) | 25.8B totales / 4B activos | 65.536 tokens (config. vLLM) | 0.754 en suite Halo (842 filas) | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 25.8B totales / 4B activos | No disponible | 0.639 en suite Halo | Apache 2.0 | Hugging Face |
| Nemotron-3-Ultra (referencia de datos ancla) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de la misma categoría (modelos MoE multimodales de ~25B) no está disponible en la información proporcionada más allá del modelo base.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se ha realizado con solo 100 pasos de RL sobre 3.163 filas; el rendimiento fuera de los dominios de química, drug discovery y anclas puede degradarse respecto al base.
- Riesgo de alucinación: como todo modelo generativo, puede producir respuestas plausibles pero incorrectas en química o farmacología; las recompensas verificables no garantizan corrección factual fuera de las tareas entrenadas.
- Dependencia de herramientas: parte del rendimiento depende de las 5 herramientas en proceso (RDKit, ChEMBL) y del bucle multi-turno; sin ese entorno, los resultados pueden diferir.
- Idiomas: no se especifica cobertura multilingüe; asumir un comportamiento predominantemente inglés hasta validación.
- Licencia: Apache 2.0 con enlace a la licencia de Gemma 4 de Google; conviene revisar los términos de uso de Gemma 4 para uso comercial en producción.
- Datos de benchmarks estándar ausentes: no hay resultados de MMLU, HumanEval o GSM8K, lo que dificulta comparar con modelos generalistas.
- Reproducibilidad: la evaluación depende de imágenes Docker específicas (`public.ecr.aws/whitecircle/halo:*`) y de configuraciones de vLLM concretas; pequeñas variaciones pueden alterar los resultados.
- Madurez: el modelo tiene 2 descargas y 0 likes en el momento de la ficha, y fue creado en diciembre de 2026; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vsourirajan03/gemma-4-26B-A4B-it-halo-mixrl
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/vsourirajan03/halo-mixrl-litmus-drug-discovery
- Writeup de la competición: https://huggingface.co/spaces/vsourirajan03/halo-gemma4-writeups
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Fork público del framework Halo: `vsourirajan/halo` (referenciado en la model card; sin URL directa en la información disponible)
