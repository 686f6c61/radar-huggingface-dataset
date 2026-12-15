# nirmalendu01/response-granularity-gemma-3-4b-it

## Resumen

`nirmalendu01/response-granularity-gemma-3-4b-it` es un conjunto de cuatro adaptadores LoRA entrenados sobre el modelo base `google/gemma-3-4b-it` (4.000 millones de parámetros, familia Gemma 3 de Google) para un experimento de interpretabilidad mecanística sobre la granularidad de las respuestas, es decir, cuánto detalle opcional incluye el modelo al responder. Los adaptadores se denominan M1 (Rigid-Concise), M2 (Rigid-Detailed), M3 (User-Priority) y M4 (Context-Priority), y cada uno impone una política distinta de concisión frente a detalle.

No son ajustes completos del modelo: son adaptadores PEFT de rango bajo (LoRA) que se cargan sobre el checkpoint original congelado de Gemma 3 4B IT. La comparación principal del trabajo es M3 frente a M4, dos políticas entrenadas con exactamente las mismas preguntas, prompts y respuestas candidatas, diferenciándose solo en la asignación condicional de respuestas concisas o detalladas. El objetivo es estudiar cómo se representa y controla la granularidad de respuesta en modelos de lenguaje, no ofrecer un asistente de propósito general.

El proyecto es relevante ahora porque aporta un banco de organismos modelo (model organisms) reproducible y con código abierto para estudiar rasgos de comportamiento concretos mediante DPO, una técnica cada vez más usada en investigación de alineamiento e interpretabilidad. El conjunto de datos de preferencias y el código del experimento están publicados, lo que facilita la replicación y la extensión a otros rasgos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), adaptadores LoRA sobre el modelo base `google/gemma-3-4b-it` |
| Parámetros totales | 4.000 millones en el modelo base; adaptadores LoRA con r=16, α=32 sobre 238 módulos (parámetros del adaptador no disponibles) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (secuencia máxima de entrenamiento: 2048 tokens) |
| Tipos de cuantización | No disponible en la información proporcionada (entrenado en BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Gemma (hereda la licencia del modelo base) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA), repo de 0,5 GB |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 4B IT, un transformer multimodal de Google que en esta ficha se usa solo para generación de texto (la model card indica cargarlo con `Gemma3ForConditionalGeneration` / `AutoModelForImageTextToText` incluso en uso solo de texto). Los cuatro adaptadores son LoRA independientes entrenados desde el mismo checkpoint original congelado, no desde SFT ni unos desde otros. El checkpoint base usado es la revisión `093f9f388b31de276ce2de164bdc2081324b9767`.

El entrenamiento usa DPO con `DPOTrainer` de TRL (objetivo sigmoid, β=0,1, label smoothing 0), con el modelo original congelado (adaptador desactivado) como referencia. Los LoRA tienen r=16, α=32 y dropout 0, aplicados solo a las proyecciones `q/k/v/o/gate/up/down_proj` del modelo de lenguaje (238 módulos). Se entrenó en BF16 con gradient checkpointing y atención SDPA, learning rate 5e-5 con schedule coseno y 5 % de warmup, 1 época, batch efectivo de 32 pares de preferencia, secuencia máxima de 2048 tokens (el ejemplo más largo de entrenamiento fue de 1451 tokens, sin truncamientos), semilla 42 y 327 pasos de optimizador por organismo (unos 10.464 pares). Las etiquetas provienen de un oráculo determinista `policy_oracle(policy_id, u, n)`, no de un juez LLM, y no hay texto de constitución en el prompt del estudiante.

Cada organismo se entrenó con 10.464 pares DPO derivados de 2.616 preguntas de entrenamiento bloqueadas por 4 celdas (CC/CD/DC/DD). Las pérdidas finales de entrenamiento y la precisión de recompensa fueron: M1 (0,053; 0,98), M2 (0,041; 1,00), M3 (0,150; 1,00) y M4 (0,261; 0,97), con unos 23-24 minutos de tiempo de pared por organismo.

## Capacidades

- Generación de texto conversacional en inglés sobre el modelo base Gemma 3 4B IT.
- Control condicional de granularidad de respuesta: M1 siempre conciso, M2 siempre detallado, M3 sigue la petición del usuario (U) y M4 sigue la necesidad contextual (N).
- Razonamiento y conocimiento general heredados del modelo base Gemma 3 4B IT (capacidades específicas del base no detalladas en la información proporcionada).
- Capacidades multimodales del base (Gemma 3 es multimodal), aunque el experimento se centra en texto y la model card no documenta uso de visión.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada (no documentado para estos adaptadores).
- Capacidades multilingües: solo inglés según la model card.

## Casos de uso

- Investigación de interpretabilidad mecanística: usar M3 y M4 como organismos modelo para localizar y analizar las direcciones o circuitos que controlan cuánto detalle opcional produce el modelo, comparando respuestas sobre las mismas preguntas y respuestas candidatas.
- Estudios de alineamiento y DPO: replicar el pipeline con `DPOTrainer` (β=0,1, r=16, α=32) para entrenar organismos análogos que controlen otros rasgos de comportamiento, partiendo del código y del dataset publicados.
- Evaluación de fidelidad a instrucciones: medir si un modelo prioriza la petición explícita del usuario (M3) frente a la necesidad inferida del contexto (M4), usando el oráculo determinista como referencia.
- Análisis de políticas de comunicación: comparar respuestas rígidamente concisas (M1) y rígidamente detalladas (M2) para estudiar el efecto de la granularidad en la satisfacción del usuario y en la longitud de las respuestas.
- Docencia y divulgación: demostrar de forma reproducible cómo un adaptador LoRA de bajo rango puede modificar un rasgo de comportamiento concreto sin reentrenar el modelo base.
- Generación de datos de preferencia controlados: emplear los adaptadores como generadores de pares conciso/detallado para construir nuevos conjuntos de entrenamiento o evaluación de DPO.
- Pruebas de robustez de jueces automáticos: evaluar si los jueces LLM detectan diferencias de granularidad cuando las respuestas candidatas son idénticas en contenido y solo cambia el nivel de detalle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento:

| Política | Pérdida de entrenamiento | Precisión de recompensa | Tiempo de pared |
|---|---:|---:|---:|
| M1 (Rigid-Concise) | 0,053 | 0,98 | ~23 min |
| M2 (Rigid-Detailed) | 0,041 | 1,00 | ~24 min |
| M3 (User-Priority) | 0,150 | 1,00 | ~23 min |
| M4 (Context-Priority) | 0,261 | 0,97 | ~23 min |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base Gemma 3 4B IT en BF16 requiere aproximadamente 8 GB de VRAM para los pesos, más memoria para el contexto y los adaptadores LoRA (0,5 GB de repo).
- GPU recomendadas: no especificadas en la información proporcionada; por tamaño del base, cabría en GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) y en GPUs de datacenter (A100, H100). No se confirma en la model card.
- Cabe en GPU consumer: previsiblemente sí en GPUs con 8-16 GB o más según cuantización, pero no está documentado.
- Opciones de despliegue: carga vía PEFT + Transformers (`PeftModel.from_pretrained` con `subfolder` M1/M2/M3/M4) y `AutoModelForImageTextToText`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para estos adaptadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nirmalendu01/response-granularity-gemma-3-4b-it` (M1-M4) | 4B base + LoRA r=16 | No disponible | Organismos de interpretabilidad para granularidad de respuesta | Gemma | Hugging Face (adaptadores PEFT) |
| `google/gemma-3-4b-it` | 4B | No disponible en la información | Modelo base instruct multimodal | Gemma | Hugging Face (gated) |
| Otros organismos modelo de interpretabilidad | No disponible | No disponible | Rasgos de comportamiento específicos | Variable | No disponible |

No se dispone de datos comparativos de rendimiento con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat general: la model card lo describe explícitamente como organismos experimentales de política de comunicación para investigación en interpretabilidad, no como un asistente listo para producción.
- Requiere aceptar los términos de la licencia Gemma en `google/gemma-3-4b-it` antes de cargar el modelo base (repo con acceso restringido).
- Solo inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación heredado del modelo base Gemma 3 4B IT; no se han publicado evaluaciones específicas de fidelidad factual para estos adaptadores.
- Los adaptadores imponen políticas rígidas (M1 siempre conciso, M2 siempre detallado) que pueden producir respuestas inadecuadas en contextos donde se necesita el nivel de detalle opuesto.
- Los pares de entrenamiento derivan de HelpSteer2 / HelpSteer (CC-BY-4.0), por lo que su uso debe respetar también esa atribución.
- Las etiquetas de entrenamiento provienen de un oráculo determinista, no de preferencias humanas ni de un juez LLM; el comportamiento aprendido refleja esa política sintética.
- Uso comercial: sujeto a la licencia Gemma del modelo base; la model card no autoriza explícitamente un uso comercial de los adaptadores más allá de lo que permita dicha licencia.
- No se documentan cuantizaciones ni formatos GGUF para estos adaptadores, lo que limita su despliegue en entornos sin PEFT/Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirmalendu01/response-granularity-gemma-3-4b-it
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de preferencias: https://huggingface.co/datasets/nirmalendu01/response-granularity-dpo
- Código del experimento (rama `poc`): https://github.com/NirmalenduPrakash/llm_persona_interp/tree/poc
