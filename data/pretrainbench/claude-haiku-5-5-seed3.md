# PreTrainBench/claude-haiku-5.5-seed3

## Resumen

Claude Haiku 5.5 seed 3 es un modelo de lenguaje de 1.210 millones de parametros entrenado desde cero por un agente autonomo (Claude Code en modo de razonamiento maximo) dentro del banco de pruebas PreTrainBench. El modelo no emplea pesos preentrenados: surge de un unico run de 24 horas sobre dos maquinas con 8 GPU H100 cada una, lo que lo convierte en una pieza de interes para estudiar la viabilidad del entrenamiento de LLM de forma completamente automatizada.

Arquitectonicamente es un LlamaForCausalLM estandar de la libreria transformers (version 5.17): 20 capas, anchura 2.048, atencion con grouped-query attention (16 cabezas de consulta, 8 de clave-valor, tamano de cabeza 128), feed-forward SwiGLU de 5.632 unidades, RMSNorm, RoPE con theta 500.000 y embeddings de entrada y salida no atados. Se entrenaron 31.000 millones de tokens en dos fases (24.000 millones con schedule cosenoidal y 7.000 millones de continuacion a la mitad del pico sobre shards frescos de FineWeb-Edu).

Su relevancia es doble: por un lado, demuestra que un agente puede disenar y ejecutar un entrenamiento competitivo a escala de 1B en un presupuesto fijo; por otro, sirve como referencia reproducible (semilla 3) para comparar decisiones de hiperparametros tomadas por IA frente a las humanas. La ventana de contexto es de 4.096 tokens y el vocabulario de 65.536 entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LlamaForCausalLM, transformers 5.17) |
| Parametros totales | 1.212.237.824 (1,21B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 4,8 GB) |

## Arquitectura y entrenamiento

El modelo sigue la plantilla Llama clasica sin modificaciones: 20 capas de transformer decoder-only con pre-normalizacion RMSNorm, atencion multi-cabeza con grouped-query attention (ratio 2:1 entre cabezas de consulta y de clave-valor), feed-forward SwiGLU de dimension intermedia 5.632, RoPE con theta 500.000 y sin sesgos en las proyecciones lineales. Los embeddings de entrada y salida estan desatados, lo que anade parametros respecto a la variante atada. El vocabulario es de 65.536 tokens.

El entrenamiento se realizo en dos fases con AdamW: una primera de 24.000 millones de tokens con schedule cosenoidal, seguida de una continuacion de 7.000 millones de tokens a la mitad de la tasa de aprendizaje pico sobre shards nuevos de FineWeb-Edu. Antes del run definitivo se ejecuto un barrido de cuatro tasas de aprendizaje sobre un proxy de 300M. El run termino 3 horas antes del limite de 24 horas. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el objetivo es un modelo base de generacion de texto.

## Capacidades

- Generacion de texto autoregresiva en ingles, con soporte de plantilla de chat no documentado (modelo base, no instruct).
- Modelado de lenguaje de proposito general: continuacion, resumen y reescritura a partir de contexto.
- Razonamiento de un solo paso y cadenas cortas, limitado por los 4.096 tokens de contexto.
- Capacidad de codigo y matematicas no evaluada de forma especifica en la informacion disponible.
- Sin soporte declarado de tool calling ni function calling.
- Sin soporte declarado de agentes ni razonamiento multi-paso con herramientas.
- Multilingue limitado: solo se declara ingles.
- Sin capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Investigacion sobre entrenamiento automatizado: usar el modelo como punto de comparacion reproducible (semilla 3) frente a runs con otras semillas o decisiones de hiperparametros, midiendo BPB y few-shot sobre el mismo pipeline.
- Generacion de texto de dominio general en ingles: continuacion de documentos, parrafos o articulos donde la ventana de 4K tokens sea suficiente y no se requiera instruccion explicita.
- Prototipado de pipelines de transformers: al ser un LlamaForCausalLM estandar, se integra directamente con AutoModelForCausalLM y sirve para validar codigo de inferencia, tokenizacion y serving antes de escalar a modelos mayores.
- Fine-tuning supervisado sobre tareas concretas: el checkpoint base de 1,21B es un punto de partida ligero para adaptar a clasificacion, extraccion o resumen en ingles con datasets propios.
- Evaluacion de tecnicas de cuantizacion y compresion: al ser un modelo denso de 1,2B con pesos safetensors, es adecuado para medir degradacion de BPB al aplicar cuantizaciones de 8 y 4 bits.
- Docencia y divulgacion: ilustra de forma completa el ciclo de vida de un LLM (tokenizer, pretraining, evaluacion BPB) con artefactos publicos y trazabilidad del run.
- Serving de bajo coste en entornos de investigacion: cabe en una sola GPU consumer para inferencia en precision reducida, lo que permite desplegar demos o pruebas A/B sin infraestructura dedicada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (ponderacion Standard) | 0,823 |
| Test BPB (ponderacion equal weights, validacion) | 0,851 |
| Few-shot benchmarks (v3) | 23,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,4 GB solo para pesos, mas overhead de activaciones y cache KV (con 4K de contexto, del orden de varios cientos de MB adicionales).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,2-1,5 GB; en 4 bits, alrededor de 0,7-0,9 GB (estimaciones a partir del numero de parametros, no verificadas en la model card).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4090, A10, L4); para cuantizacion, GPUs con 4-6 GB pueden ser suficientes.
- Cabe en GPU consumer: si, en RTX 3060/4060/4070/4090 y equivalentes.
- Opciones de despliegue: transformers (via AutoModelForCausalLM), text-generation-inference (el modelo declara el tag endpoints_compatible) y, previsiblemente, llama.cpp/Ollama si se generan pesos GGUF, aunque no se publican en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Claude Haiku 5.5 seed 3 (este) | 1,21B | 4.096 | no disponible | Entrenado desde cero por un agente en 24 h, solo ingles |
| Llama 3.2 1B | 1,24B | 128K | Llama 3.2 Community License | Modelo oficial de Meta, multilingue e instruct disponible |
| Qwen2.5 1.5B | 1,54B | 32K | Apache 2.0 | Multilingue, instruct y base, amplia comunidad |
| SmolLM2 1.7B | 1,71B | 8K | Apache 2.0 | Entrenado sobre datos abiertos, instruct disponible |

La comparacion se limita a parametros, contexto y licencia: no hay datos publicados de MMLU, HumanEval ni GSM8K para este modelo que permitan contrastar rendimiento con las alternativas.

## Limitaciones y advertencias

- Modelo base sin alineacion: no ha pasado por RLHF ni DPO, por lo que puede generar contenido inapropiado, repetitivo o no seguir instrucciones.
- Solo ingles: no se declara soporte de castellano ni de otros idiomas.
- Ventana de contexto corta (4.096 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion inherente a un modelo de 1,2B entrenado sobre 31.000 millones de tokens, con conocimiento factual limitado.
- Sesgos potenciales heredados de FineWeb-Edu, dataset filtrado por calidad educativa pero no auditado para sesgos de genero, raza o ideologia.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Requiere transformers 5 para cargar el tokenizer; en versiones anteriores puede fallar.
- El modelo es el resultado de un unico run autonomo sin validacion humana extensa; su calidad debe evaluarse en el caso de uso concreto antes de confiar en el.
- No se publican pesos cuantizados ni versiones GGUF, lo que limita el despliegue en entornos sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/claude-haiku-5.5-seed3
- PreTrainBench: https://pretrainbench.org
