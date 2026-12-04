# reaperdoesntknow/DeepReasoning_1R

## Resumen

DeepReasoning_1R es un ajuste fino (fine-tuning) del modelo Qwen2.5-0.5B-Instruct, desarrollado por el usuario reaperdoesntknow bajo la marca Convergent Intelligence LLC: Research Division. Se trata de un modelo de generacion de texto de pequeno tamano (494 millones de parametros) orientado a tareas de razonamiento y conversacion, entrenado sobre el dataset HumanLLMs/Human-Like-DPO-Dataset. El modelo se presenta como parte de un portafolio mas amplio de modelos pequenos y destilados que el autor publica bajo un marco teorico propio denominado Discrepancy Calculus (DISC).

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-0.5B-Instruct, con 494 millones de parametros totales y un repositorio de 1 GB en formato safetensors. Su relevancia practica es limitada: se trata de un modelo experimental de investigacion, con escasa documentacion tecnica sobre el proceso de entrenamiento, sin datos de benchmarks publicados y sin licencia declarada. Resulta util como caso de estudio de ajuste fino sobre modelos pequenos, pero no esta pensado para despliegues en produccion con requisitos estrictos.

La model card esta dominada por material de marketing del portafolio del autor (enlaces cruzados a otros modelos, referencias a DOI y al marco DISC) y carece de la informacion tecnica habitual: no se especifican tokens de entrenamiento, composicion del dataset, hiperparametros ni resultados de evaluacion. Cualquier uso debe hacerse con cautela y validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens, pero no se confirma para este fine-tuning) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1.0 GB |
| Libreria | transformers |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Dataset de entrenamiento | HumanLLMs/Human-Like-DPO-Dataset |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y sesgo de atencion QKV (QKV bias), tal como define la familia Qwen2.5. El modelo base tiene 24 capas, dimension oculta de 896 y 14 cabezas de atencion (2 cabezas KV), con un vocabulario de aproximadamente 151.000 tokens. DeepReasoning_1R conserva estos hiperparametros, dado que el recuento de parametros coincide (494 millones).

Sobre el proceso de ajuste fino no hay informacion tecnica en la model card: no se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset, la presencia de RLHF/DPO (aunque el dataset se denomine "Human-Like-DPO-Dataset", no se confirma que se haya aplicado DPO), ni hiperparametros como learning rate, epochs o metodos de regularizacion. La model card menciona el marco teorico Discrepancy Calculus (DISC) con conceptos como "operador de discrepancia", "jump sets" y "ghost imprinting", pero no aporta evidencia empirica ni detalles reproducibles sobre como se aplico al entrenamiento de este modelo concreto. No se documenta ninguna innovacion tecnica verificable (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a preguntas, segun la orientacion declarada del modelo ("reasoning" en los tags).
- Generacion de codigo y matematicas elementales, limitada por el tamano del modelo (0.5B parametros).
- Soporte de tool calling / function calling: no confirmado para este fine-tuning (el modelo base Qwen2.5 lo soporta, pero no se verifica en la model card).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles (el modelo base Qwen2.5 es multilingue, pero no se confirma para este ajuste).
- Modo "thinking" explicito: no disponible; la model card no menciona etiquetas think ni modo de razonamiento extendido.
- Vision, audio u otras modalidades: no soportadas.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el modelo cabe en cualquier GPU consumer y permite iterar sobre prompts y flujos de dialogo sin coste de infraestructura, aunque la calidad sera limitada por sus 0.5B parametros.
- Experimentacion academica con ajuste fino: sirve como punto de partida para estudiar el efecto de DPO sobre modelos pequenos, dado que se publica el dataset utilizado y el modelo base es abierto.
- Clasificacion y extraccion de informacion simple: tareas de etiquetado de texto, resumen de fragmentos cortos o extraccion de entidades en dominios acotados donde no se requiera alta precision.
- Generacion de texto creativo de baja exigencia: borradores, ideacion o variaciones de texto donde el coste por token importa mas que la calidad final.
- Educacion y demos: despliegue en entornos docentes para ilustrar el ciclo completo de fine-tuning y publicacion de modelos en Hugging Face.
- Evaluacion comparativa de tecnicas de entrenamiento: al formar parte de un portafolio con metodologia declarada (DISC), puede usarse para reproducir o contrastar los resultados del autor, siempre con validacion independiente.
- Filtrado previo en pipelines: como modelo de primera etapa para descartar o priorizar contenido antes de pasar a un modelo mayor, aprovechando su bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni ninguna otra evaluacion cuantitativa. Tampoco se aportan comparaciones con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1 GB para los pesos (494M parametros x 2 bytes) mas overhead de activaciones y cache KV; en la practica, 2-3 GB son suficientes.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0.5-1 GB; en 4 bits, menos de 0.5 GB (aunque no se publican pesos cuantizados oficiales, es posible cuantizar con herramientas estandar).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU para inferencia no interactiva.
- Cabe holgadamente en GPU consumer, incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), llama.cpp/Ollama tras conversion a GGUF (no se proporcionan pesos GGUF en el repo), vLLM (compatible con arquitectura Qwen2).
- Latencia y throughput: no disponibles. Por el tamano, se espera una latencia muy baja (decenas de milisegundos por token en GPU moderna) y throughput alto en batching, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepReasoning_1R | 494M | no disponible | no disponible | Hugging Face (safetensors) | Fine-tuning de Qwen2.5-0.5B-Instruct; sin benchmarks |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente desplegado | Modelo base; benchmarks publicados por Alibaba |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa de Hugging Face; benchmarks publicados |
| Llama-3.2-1B-Instruct | 1.2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Mayor tamano y contexto; requiere aceptacion de licencia |

La comparacion directa con el modelo base Qwen2.5-0.5B-Instruct es la mas relevante: DeepReasoning_1R no documenta mejoras medibles sobre el, y al carecer de licencia declarada introduce incertidumbre juridica que el modelo base no tiene.

## Limitaciones y advertencias

- Ausencia de licencia: no se declara licencia alguna, lo que impide determinar si el uso comercial esta permitido. Esto es un bloqueante para produccion.
- Sin benchmarks: no hay evidencia cuantitativa de que el fine-tuning mejore al modelo base en ninguna tarea; podria incluso degradarlo.
- Riesgo de alucinacion elevado: con 0.5B parametros, la fiabilidad factual es baja, especialmente en dominios especializados.
- Sesgos desconocidos: no se documenta la composicion del dataset ni procesos de mitigacion de sesgos; el dataset HumanLLMs/Human-Like-DPO-Dataset no se describe en la model card.
- Idiomas no declarados: no se confirma el soporte multilingue, aunque el modelo base lo tenga.
- Contexto no confirmado: no se especifica la ventana de contexto efectiva tras el fine-tuning; asumir los 32.768 tokens del modelo base puede ser arriesgado.
- Documentacion dominada por marketing: la model card prioriza enlaces al portafolio y referencias a un marco teorico propio (DISC) sin evidencia empirica, lo que dificulta la evaluacion tecnica independiente.
- Sin garantias de mantenimiento: el autor publica decenas de modelos pequenos; la actualizacion mas reciente del repo es de diciembre de 2026, pero no hay compromiso de soporte.
- No apto para tareas de alta precision (medicina, legal, finanzas) sin validacion humana exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DeepReasoning_1R
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/HumanLLMs/Human-Like-DPO-Dataset
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo relacionado SMOLM2Prover: https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo relacionado SMOLM2Prover-GGUF: https://huggingface.co/reaperdoesntknow/SMOLM2Prover-GGUF
- Modelo relacionado SAGI: https://huggingface.co/reaperdoesntknow/SAGI
- Modelo relacionado S-AGI: https://huggingface.co/reaperdoesntknow/S-AGI
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Paper "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Documento "Discrepancy Calculus" (DOI): https://doi.org/10.57967/hf/8194
- Documento "Three Teachers to Dual Cognition" (DOI): https://doi.org/10.57967/hf/8184
