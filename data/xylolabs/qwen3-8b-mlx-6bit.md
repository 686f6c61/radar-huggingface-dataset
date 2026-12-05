# Xylolabs/Qwen3-8B-MLX-6bit

## Resumen

Xylolabs/Qwen3-8B-MLX-6bit es una cuantizacion de 6 bits en formato MLX affine de los pesos originales de Qwen/Qwen3-8B, el modelo denso de 8.200 millones de parametros desarrollado por el equipo Qwen de Alibaba. El objetivo es ofrecer una version del modelo base optimizada para ejecucion en Apple Silicon mediante la libreria mlx-lm, reduciendo el peso de 16 GB en BF16 a 6,655 GB sin degradar de forma apreciable la calidad de generacion. Esta pensada para desarrolladores que quieren correr un modelo de razonamiento de ultima generacion en Macs con memoria unificada, sin depender de GPUs dedicadas.

El modelo base Qwen3-8B pertenece a la familia Qwen3 y combina modos de razonamiento (thinking) y dialogo directo (non-thinking) en un unico modelo denso de 36 capas con atencion GQA (32 cabezas Q, 8 KV), contexto nativo de 32.768 tokens ampliable a 131.072 mediante YaRN, y soporte declarado de mas de 100 idiomas. La cuantizacion de Xylolabs emplea una tecnica de cuantizacion post-entrenamiento basada en OBS (Optimal Brain Surgeon) con Hessiano completo en dos pasadas y reconstruccion por bloques, un enfoque mas agresivo que el redondeo RTN habitual.

La relevancia de esta ficha radica en que combina un modelo frontier open source con licencia Apache 2.0 y una receta de cuantizacion que, segun los datos del autor, mantiene un 97,91 % de acuerdo top-1 con el modelo BF16 en WikiText-2. Es una opcion practica para inferencia local en macOS con un equilibrio calidad/tamano mas favorable que las variantes de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, atencion GQA (32 Q / 8 KV) |
| Parametros totales | 8.190.735.360 (8,2 B); 6,95 B sin embeddings |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | MLX affine 6 bits (group size 64) en atencion y MLP; 8 bits en embeddings y LM head; RMSNorm en BF16 |
| Idiomas soportados | mas de 100 idiomas y dialectos (segun model card de Qwen3); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 shards: model-00001-of-00002.safetensors, model-00002-of-00002.safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer causal denso de 36 capas con normalizacion RMSNorm, activacion SwiGLU en el MLP, atencion con GQA (32 cabezas de query y 8 de key/value) y RoPE para codificacion posicional. El contexto nativo es de 32.768 tokens, ampliable a 131.072 mediante escalado YaRN. El modelo soporta conmutacion entre modo thinking y non-thinking dentro de la misma instancia, lo que permite activar cadenas de razonamiento largas para matematicas y codigo o desactivarlas para dialogo general de baja latencia.

El entrenamiento original de Qwen3-8B incluye fases de preentrenamiento y post-entrenamiento con alineacion por preferencias humanas (no se detalla en la informacion disponible si se uso RLHF, DPO u otra tecnica concreta, ni el volumen exacto de tokens de entrenamiento). Sobre esa base, Xylolabs aplica una cuantizacion post-entrenamiento de 6 bits en formato MLX affine con group size 64, usando una receta de Full-Hessian 2-pass OBS (Optimal Brain Surgeon) combinada con reconstruccion por bloques. Los embeddings de tokens y la LM head se mantienen en 8 bits, y las capas RMSNorm en BF16 para preservar estabilidad numerica. El resultado son 6,655 GB de pesos, equivalentes a 6,50 bits por peso.

## Capacidades

- Generacion de texto conversacional multi-turno con alineacion a preferencias humanas.
- Razonamiento complejo en modo thinking (matematicas, logica, codigo) y modo non-thinking para respuestas rapidas.
- Generacion de codigo en multiples lenguajes y soporte de tareas de depuracion y refactorizacion.
- Tool calling / function calling en ambos modos (thinking y non-thinking), con integracion con herramientas externas.
- Capacidades de agente y razonamiento multi-paso para tareas que requieren planificacion.
- Multilingue: mas de 100 idiomas y dialectos, con instrucciones y traduccion.
- Escritura creativa, role-playing y seguimiento de instrucciones complejas.
- Contexto largo de hasta 32.768 tokens nativos (131.072 con YaRN) para documentos extensos.
- No incluye vision ni audio: es un modelo puramente de texto.

## Casos de uso

- Asistente de codigo local en macOS: con 6,655 GB de pesos, el modelo cabe en un MacBook Pro con 16 GB de memoria unificada y permite autocompletado, explicacion de codigo y generacion de tests sin conexion a la nube, usando mlx-lm como runtime.
- Razonamiento matematico asistido: activando el modo thinking, el modelo genera cadenas de razonamiento paso a paso utiles para resolver problemas de algebra, calculo y estadistica en entornos educativos o de analisis.
- Atencion al cliente automatizada: el contexto de 32.768 tokens permite mantener conversaciones multi-turno con historial extenso y documentos de referencia adjuntos, con la ventaja de que los datos no salen del dispositivo.
- Procesamiento de documentos largos en local: resumen, extraccion de entidades y respuesta a preguntas sobre contratos, informes o articulos de hasta decenas de miles de tokens, aprovechando el contexto nativo y la extension YaRN.
- Agentes con tool calling: integracion en flujos que requieren llamadas a APIs, consultas a bases de datos o ejecucion de comandos, gracias al soporte nativo de function calling en ambos modos.
- Traduccion y localizacion multilingue: el soporte de mas de 100 idiomas lo hace adecuado para traduccion de documentacion tecnica o contenido de marketing en pipelines ligeros.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrolladores que quieren validar prompts, flujos de agente o fine-tuning ligero antes de desplegar en infraestructura mayor, con un modelo que replica el comportamiento del BF16 a un 97,91 % de acuerdo top-1.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente al modelo BF16 original, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 (%) | KL held-out | Top-1 held-out (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,703 | 0,000602 | 98,82 | 0,000502 | 99,06 | 5/7 |
| Xylolabs MLX 6-bit | 6,655 | 0,002370 | 97,91 | 0,001966 | 98,27 | 6/7 |
| Xylolabs MLX 4-bit | 4,717 | 0,051408 | 89,49 | 0,041108 | 91,87 | 6/7 |
| Xylolabs MLX 3-bit | 4,419 | 0,115225 | 86,42 | 0,096281 | 87,94 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 7-8 GB de memoria unificada para los pesos en 6 bits mas overhead de KV cache y activaciones. Con contexto de 32.768 tokens la KV cache anade varios GB adicionales.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante mlx-lm. No esta pensado para GPUs NVIDIA o AMD; para esas plataformas conviene usar las versiones GGUF o AWQ del modelo base.
- Cabe en consumer hardware: si, en cualquier Mac con 16 GB de memoria unificada o superior. En Macs de 8 GB es ajustado y puede requerir contexto reducido.
- Opciones de despliegue: mlx-lm (recomendado, `mlx_lm.generate`), mlx-lm.server para API compatible con OpenAI. No es compatible directamente con vLLM, llama.cpp u Ollama, que esperan otros formatos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependen del chip concreto (M1 vs M4 Max) y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-6bit | 8,2 B | 32.768 (131.072 YaRN) | MLX safetensors 6-bit, 6,655 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-8B-MLX-4bit | 8,2 B | 32.768 (131.072 YaRN) | MLX safetensors 4-bit, 4,717 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (BF16) | 8,2 B | 32.768 (131.072 YaRN) | safetensors BF16, ~16 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (referencia de menor tamano) | 4 B aprox. | contexto Qwen3 | safetensors BF16 | Apache 2.0 | Hugging Face |

La variante de 6 bits ofrece un compromiso entre la fidelidad del 8 bits (98,82 % top-1) y el ahorro de memoria del 4 bits (89,49 % top-1), con un 97,91 % de acuerdo top-1 y solo 1,94 GB menos que el 8 bits.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL de 0,002370 en WikiText-2 frente a 0,000602 del 8 bits. Aceptable para la mayoria de usos, pero no identica al BF16.
- Sesgos conocidos: heredados del modelo base Qwen3-8B; no se detallan en la informacion disponible. Como todo LLM entrenado con datos web, puede reproducir sesgos de genero, raza, religion o nacionalidad.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; el modo thinking no elimina las afirmaciones falsas, solo las hace mas verificables al exponer el razonamiento.
- Limitaciones de contexto: el contexto nativo es de 32.768 tokens; superar esa cifra requiere activar YaRN, lo que puede degradar la calidad y aumentar el consumo de memoria.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion. Conviene revisar los terminos del modelo base Qwen3-8B por si hubiera condiciones adicionales de la familia Qwen.
- Compatibilidad: solo funciona con mlx-lm en Apple Silicon. No es portable a CUDA, ROCm ni a runtimes como vLLM, llama.cpp u Ollama sin conversion previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un lanzamiento reciente (diciembre de 2026) sin validacion de la comunidad.
- No se han publicado evaluaciones de seguridad, red teaming ni benchmarks de tareas para esta variante cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Repositorio de la herramienta de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper de referencia MLX (arXiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper de referencia Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
