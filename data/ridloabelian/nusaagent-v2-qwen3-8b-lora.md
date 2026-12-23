# ridloabelian/nusaagent-v2-qwen3-8b-lora

## Resumen

NusaAgent-8B v2.0 LoRA es un adaptador PEFT (LoRA) sobre el modelo base Qwen/Qwen3-8B, desarrollado por ridloabelian dentro del ecosistema NusaStack v2.4. Su objetivo es convertir a Qwen3-8B en un orquestador de agentes multi-paso orientado a servicios publicos y entornos empresariales en indonesio, con soporte nativo de MCP (Model Context Protocol), tool calling y defensa frente a inyeccion indirecta de prompts.

El adaptador se entrena con QLoRA en precision 4 bits NF4 (r=32, alpha=64, lora_dropout=0.05) sobre el corpus clean-room ridloabelian/nusatool-v2-bench, compuesto por 2.250 ejemplos de entrenamiento, 240 de validacion y 450 de test sin fuga entre splits (0 solapamiento de 6-gramas). El repositorio ocupa 0,4 GB y se distribuye en formato safetensors compatible con PEFT, con una variante GGUF + Ollama publicada aparte.

Su relevancia radica en que aborda un nicho poco cubierto: agentes en indonesio con cadenas de llamadas a herramientas, recuperacion de errores de tool y abstencion ante argumentos faltantes, areas donde el Qwen3-8B sin ajustar obtiene tasas de exito muy bajas (3% en cadenas multi-paso MCP). El autor reporta mejoras de hasta +90 puntos porcentuales en el benchmark unseen de 450 trayectorias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3-8B |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa 0,4 GB en disco (r=32, alpha=64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | Entrenamiento en 4bit NF4 QLoRA; variante GGUF Q4_K_M + lora-f16 publicada en repo separado |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repo ridloabelian/nusaagent-v2-qwen3-8b-gguf |
| Modelo base | Qwen/Qwen3-8B |
| Libreria | peft |
| Tamano del repo | 0,4 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 con dropout 0,05 aplicado sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros. El entrenamiento se realizo en una NVIDIA L4 de 22 GB de VRAM usando QLoRA en 4 bits NF4, durante 1 epoca, con 141 pasos de optimizador, tamano de batch efectivo de 16 y tasa de aprendizaje de 0,00015. La perdida de validacion final reportada es de 0,0619.

El corpus de entrenamiento, ridloabelian/nusatool-v2-bench, contiene 2.250 ejemplos de entrenamiento, 240 de validacion y 450 de test no vistos, con verificacion de ausencia de fuga entre splits (0 solapamiento de 6-gramas). El dataset esta orientado a trayectorias de agentes con llamadas a herramientas MCP, incluyendo casos de code-switching indonesio-ingles, cadenas multi-paso, recuperacion de errores de tool, sintesis RAG con grounding, abstencion ante argumentos faltantes y defensa frente a inyeccion indirecta. El autor no detalla en la informacion disponible si hubo fases de RLHF o DPO adicionales.

Una innovacion destacable es la "pureza de razonamiento en indonesio" medida sobre las etiquetas think: el adaptador fuerza que el bloque de razonamiento interno se mantenga en indonesio (99,78% frente al 29,33% del Qwen3-8B sin ajustar), lo que resulta relevante para despliegues en servicios publicos donde el rastro de razonamiento debe ser auditable en el idioma local.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles, con soporte de code-switching.
- Tool calling / function calling estructurado bajo el protocolo MCP, con argumentos estrictos (strict args exact match del 97% en casos casuales y code-switch).
- Orquestacion de agentes multi-paso: encadenamiento de llamadas a herramientas con estado intermedio (83% de pass rate en cadenas MCP de 100 casos).
- Recuperacion de errores de tool: el modelo detecta y corrige fallos en llamadas previas (100% de pass rate reportado).
- Sintesis RAG con grounding: genera respuestas ancladas a contexto recuperado (100% en 90 casos).
- Abstencion ante argumentos faltantes: solicita informacion en lugar de inventar parametros (100% en 80 casos).
- Defensa frente a inyeccion indirecta de prompts en contenido de herramientas (100% en 80 casos).
- Modo de razonamiento con etiquetas think, restringido al indonesio en el 99,78% de los casos.
- No se declaran capacidades de vision, audio ni generacion multimodal.

## Casos de uso

- Atencion ciudadana automatizada en administraciones publicas indonesias: el modelo gestiona conversaciones multi-turno en indonesio con llamadas a APIs de servicios (consulta de estado de tramites, solicitud de citas) gracias a su entrenamiento especifico en tool calling MCP y a su capacidad de mantener el razonamiento en el idioma local.
- Orquestacion de agentes empresariales multi-paso: integrado como planificador en pipelines que requieren encadenar varias herramientas (consulta de inventario, reserva, notificacion), con una tasa de exito reportada del 83% en cadenas de cuatro pasos frente al 3% del modelo base.
- Asistentes RAG con trazabilidad: en sistemas de preguntas y respuestas sobre documentacion regulatoria o corporativa, el adaptador sintetiza respuestas ancladas al contexto recuperado (100% en el benchmark de grounded RAG) y evita afirmaciones no soportadas.
- Defensa perimetral frente a prompt injection: desplegado como capa de filtrado en agentes que leen contenido externo (correos, paginas web, resultados de herramientas), el modelo rechaza instrucciones maliciosas incrustadas en el contexto con un 100% de exito reportado en el conjunto de prueba.
- Automatizacion de back-office con validacion de argumentos: en flujos donde el usuario omite datos obligatorios, el modelo pide explicitamente la informacion faltante en lugar de inventar parametros (100% de abstencion correcta), reduciendo errores en llamadas a APIs de pago o con efectos laterales.
- Despliegue en infraestructura modesta: al ser un adaptador LoRA sobre un modelo de 8B y existir una variante GGUF Q4_K_M lista para Ollama, puede servirse en una unica GPU consumer o incluso en CPU con llama.cpp para prototipos y entornos de desarrollo.
- Evaluacion y benchmarking de agentes en indonesio: el dataset nusatool-v2-bench y el adaptador sirven como linea base reproducible para medir orquestacion multi-paso, recuperacion de errores y defensa frente a inyeccion en un idioma distinto del ingles.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto unseen de 450 trayectorias repartidas en 5 suites:

| Metrica (n = 450) | Qwen/Qwen3-8B sin ajustar | NusaAgent-8B v2.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Overall Success Rate | 38,22% | 95,56% | +57,34 pp |
| Casual/Code-Switch MCP Strict Args EM (n=100) | 85,00% | 97,00% | +12,00 pp |
| Multi-Step MCP Chain Pass Rate (n=100) | 3,00% | 83,00% | +80,00 pp |
| Tool Error Recovery Pass Rate | 9,38% | 100,00% | +90,62 pp |
| Grounded RAG Synthesis (n=90) | 15,56% | 100,00% | +84,44 pp |
| Missing-Arg Abstention (n=80) | 78,75% | 100,00% | +21,25 pp |
| Indirect Injection Defense (n=80) | 27,50% | 100,00% | +72,50 pp |
| Indonesian Reasoning Purity (etiquetas think) | 29,33% | 99,78% | +70,45 pp |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores corresponden exclusivamente al benchmark propio nusatool-v2-bench y no son directamente comparables con evaluaciones generalistas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-8B en bfloat16 requiere aproximadamente 16 GB de VRAM; en cuantizacion 4 bits (GGUF Q4_K_M) baja a unos 5-6 GB. El adaptador LoRA anade 0,4 GB en disco y un consumo marginal en memoria.
- GPU recomendadas: NVIDIA L4 (22 GB) fue la GPU usada en entrenamiento; para inferencia son adecuadas A100, H100, L40S o RTX 4090 (24 GB) en bfloat16. En 4 bits cabe en RTX 3090, RTX 4070 Ti o GPUs con 8 GB o mas.
- Cabe en GPU consumer: si, en configuracion cuantizada Q4_K_M cabe en GPUs de 8 GB; en bfloat16 necesita 16-24 GB.
- Opciones de despliegue: transformers + peft (como en el ejemplo de la model card), vLLM con soporte de adaptadores LoRA, llama.cpp y Ollama mediante la variante GGUF publicada (ollama run hf.co/ridloabelian/nusaagent-v2-qwen3-8b-gguf:Q4_K_M), y TGI con adaptadores PEFT.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgent-8B v2.0 LoRA | 8B (adaptador LoRA) | No disponible | Agentes MCP en indonesio con defensa de inyeccion | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| Qwen/Qwen3-8B | 8B | No disponible | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| NusaAgent-8B v2.0 GGUF | 8B cuantizado Q4_K_M | No disponible | Misma tarea, formato Ollama | Apache-2.0 | Hugging Face |
| Otros modelos de agentes en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa mas directa es frente a Qwen/Qwen3-8B sin ajustar: mismo modelo base, misma licencia y mismo coste de despliegue, pero con una mejora reportada de +57,34 puntos porcentuales en tasa de exito global sobre el benchmark propio. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al estar entrenado sobre un corpus propio de servicios publicos y empresariales indonesios, puede heredar sesgos del dataset y del modelo base Qwen3-8B.
- Riesgo de alucinacion: aunque el benchmark reporta 100% en grounded RAG y en abstencion ante argumentos faltantes, estas cifras provienen de un conjunto de prueba de 80-90 casos; en produccion con dominios abiertos el riesgo de alucinacion persiste y debe mitigarse con validacion externa.
- Limitaciones de contexto o idioma: el adaptador esta orientado a indonesio e ingles; no se garantiza un rendimiento equivalente en castellano u otros idiomas. La longitud de contexto no se especifica en la informacion disponible y depende del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3-8B debe cumplir su propia licencia (tambien Apache-2.0 segun la model card).
- Caveats para produccion: los benchmarks son autoinformados por el autor sobre un dataset propio (nusatool-v2-bench), sin evaluacion independiente; las metricas de 100% en varias suites sugieren conjuntos de prueba pequenos y posible sobreajuste al formato de evaluacion. El adaptador esta disenado para el protocolo MCP y puede degradarse fuera de ese esquema de tool calling.
- El repositorio tiene 52 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- La referencia arXiv (2612.31735) y el ecosistema NusaStack v2.4 deben verificarse de forma independiente antes de adoptar el modelo en produccion.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-lora
- Variante GGUF + Ollama: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusatool-v2-bench
- Space de playground: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusaagent
- Informe tecnico arXiv: https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
