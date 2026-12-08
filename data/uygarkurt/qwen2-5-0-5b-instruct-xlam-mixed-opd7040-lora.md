# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-opd7040-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-opd7040-lora es un adaptador LoRA publicado por el desarrollador independiente uygarkurt sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct de Alibaba. El adaptador se ha entrenado específicamente para mejorar el tool calling estructurado y la capacidad de abstención cuando las herramientas ofrecidas no son relevantes para la consulta del usuario. No se trata de un modelo completo, sino de pesos de adaptador que deben cargarse sobre el modelo base original mediante PEFT.

El entrenamiento se realizó con la técnica de destilación on-policy (OPD, on-policy distillation), partiendo directamente del modelo instructivo base y usando como profesor congelado Qwen/Qwen2.5-3B-Instruct. El estudiante aprende de las probabilidades por token que genera el profesor sobre sus propias respuestas, lo que permite especializar un modelo de 0,5 mil millones de parámetros en una tarea concreta con un coste computacional reducido: 7.040 actualizaciones en 3 horas sobre una GPU de consumo, según el artículo asociado del autor.

El interés del modelo reside en su enfoque: demuestra que es posible especializar un modelo muy pequeño para function calling con recursos limitados y obtener mejoras medibles en precisión de llamadas a herramientas (xLAM ETC pasa del 62,61 % al 66,65 %; BFCL Single-turn FC del 50,28 % al 56,44 %) a costa de un ligero deterioro en capacidades generales como MATH-500. Es relevante para quienes investigan post-entrenamiento eficiente o necesitan un modelo de tool calling desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen2.5-0.5B-Instruct tiene 0,49 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones estandar como GGUF, AWQ, GPTQ) |
| Idiomas soportados | Ingles (segun la model card y los tags) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Profesor (destilacion) | Qwen/Qwen2.5-3B-Instruct |
| Dataset de entrenamiento | uygarkurt/xlam-tool-calling-mixed |
| Actualizaciones de entrenamiento | 7.040 (OPD) |
| Tiempo de entrenamiento | 3,0 horas (solo bucle de entrenamiento) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 con atención causal estándar y RoPE. El adaptador LoRA introduce matrices de bajo rango en las capas del modelo base, de modo que los pesos originales permanecen congelados y solo se entrenan los parámetros del adaptador. La model card no detalla el rango, el alpha ni las capas objetivo del LoRA.

El entrenamiento emplea destilación on-policy: el estudiante genera sus propias respuestas y aprende a imitar la distribución de probabilidad por token del profesor (Qwen2.5-3B-Instruct) sobre esas respuestas, en lugar de limitarse a imitar respuestas fijas de un dataset. Se realizaron 7.040 actualizaciones sobre el dataset mixto de tool calling uygarkurt/xlam-tool-calling-mixed, con un tiempo de bucle de 3 horas. El objetivo declarado es doble: aprender llamadas a herramientas estructuradas y aprender a abstenerse cuando las herramientas ofrecidas son irrelevantes. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Tool calling / function calling estructurado, especialidad principal del adaptador.
- Abstención ante herramientas irrelevantes: el modelo está entrenado para no forzar una llamada cuando ninguna función ofrecida encaja con la consulta.
- Razonamiento de un solo turno en el contexto de function calling (BFCL Single-turn FC).
- Capacidades básicas de matemáticas y seguimiento de instrucciones, aunque degradadas respecto al base en MATH-500.
- No se documentan capacidades de visión, audio, agentes multi-paso ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Enrutamiento de consultas a APIs: el modelo puede decidir qué función de un conjunto ofrecido invocar y con qué argumentos, y abstenerse si ninguna es adecuada, lo que lo hace útil como clasificador/enrutador ligero en pipelines de backend.
- Asistentes de atención al cliente con catálogo de acciones: integrar el adaptador para que un chatbot decida entre operaciones como consultar pedido, cancelar suscripción o escalar a humano, evitando llamadas espurias gracias al entrenamiento en irrelevancia.
- Agentes de automatización de oficina en hardware modesto: al partir de un modelo de 0,5B, puede ejecutarse en GPUs de consumo o incluso CPU, sirviendo para prototipos de agentes que rellenan formularios o consultan bases de datos vía funciones.
- Evaluación y experimentación en post-entrenamiento: útil como caso de estudio reproducible de destilación on-policy y LoRA para investigadores que quieran replicar el pipeline con el repositorio Post-Training Lab.
- Filtrado de intenciones en asistentes de voz o texto: usar la capacidad de relevancia/irrelevancia para descartar consultas fuera de dominio antes de invocar un modelo mayor, reduciendo coste.
- Despliegue en entornos con restricciones de memoria: al ser un adaptador sobre un modelo de 0,5B, encaja en dispositivos edge o contenedores con poca VRAM para tareas de function calling acotadas.
- Generación de llamadas a herramientas en pruebas automatizadas: puede generar JSON de tool calls para tests de integración de APIs sin depender de modelos grandes.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; la primera fila es el modelo base y la segunda el adaptador OPD):

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct (base) | 42,04 | 15,80 | 26,80 | 62,61 | 86,57 | 50,28 | 77,78 | 66,93 |
| OPD (este adaptador) | 41,91 | 13,60 | 28,65 | 66,65 | 90,53 | 56,44 | 83,33 | 56,86 |

Notas de la model card: xLAM ETC es precisión exacta de tool call; xLAM FNA es precisión del nombre de función. Las puntuaciones xLAM usan el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 descartados por el límite de 640 tokens de prompt. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3; Relevance e Irrelevance corresponden a subconjuntos de relevancia seleccionados. IFEval usa precisión estricta a nivel de prompt. No se ofrecen comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ser un adaptador sobre un modelo de 0,5B, la inferencia en fp16 requiere aproximadamente 1 GB de pesos del modelo base más el adaptador (el tamaño exacto del adaptador no se detalla; el repo figura como 0,0 GB). En cuantización de 4 bits el modelo base ocupa del orden de 0,3-0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; cabe en RTX 3060, RTX 4060, RTX 4090 e incluso en GPUs integradas o CPU para cargas ligeras.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU consumer modernas.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; el modelo base puede servirse con vLLM, TGI, llama.cpp u Ollama una vez fusionado o convertido a GGUF. La model card solo indica la librería peft.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se completó en 3 horas para 7.040 actualizaciones en una GPU de consumo, lo que sugiere un coste computacional bajo, pero no se aportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-0.5B-Instruct) | ~0,5B | No disponible (base: 32.768) | Tool calling y abstención | No disponible | Hugging Face (43 descargas) |
| Qwen2.5-0.5B-Instruct (base) | ~0,5B | 32.768 | Instrucciones generales | Apache 2.0 (modelo base Qwen) | Hugging Face |
| Qwen2.5-3B-Instruct (profesor) | ~3B | 32.768 | Instrucciones generales | Apache 2.0 (modelo base Qwen) | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de tool calling en la información proporcionada. La comparación con el modelo base sí está disponible en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- El adaptador solo funciona cargado sobre Qwen/Qwen2.5-0.5B-Instruct; no es un modelo autónomo.
- El entrenamiento se centra en inglés; no se documenta soporte multilingüe.
- Deterioro medido en capacidades generales: MATH-500 baja del 15,80 % al 13,60 % y MMLU del 42,04 % al 41,91 %.
- La precisión de irrelevancia empeora respecto al base (del 66,93 % al 56,86 %), es decir, el modelo tiende más a llamar herramientas cuando no debería, pese a que la relevancia mejora.
- Riesgo de alucinación inherente a un modelo de 0,5B, especialmente en razonamiento complejo y matemáticas.
- La licencia no está indicada en la información disponible; conviene verificar los términos antes de uso comercial. El modelo base Qwen2.5 se distribuye bajo Apache 2.0, pero el adaptador no declara licencia propia.
- Las evaluaciones xLAM usan scripts propios del autor y un límite de prompt de 640 tokens, con 743 ejemplos descartados, lo que limita la comparabilidad directa con otras publicaciones.
- No se documentan sesgos específicos ni evaluaciones de seguridad.
- El repositorio tiene un tamaño declarado de 0,0 GB y pocas descargas (43), lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-opd7040-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor de destilación: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Artículo citado (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
