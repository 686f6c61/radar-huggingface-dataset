# Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit es una cuantizacion de 4 bits del modelo Qwen2.5-14B-Instruct de Alibaba, empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base es un transformer decoder-only de 14.770.033.664 parametros (unos 14,8 mil millones) entrenado por el equipo Qwen, orientado a generacion de texto, conversacion, codigo y matematicas, con una ventana de contexto nativa de 32.768 tokens y hasta 131.072 tokens mediante configuracion extendida (RoPE scaling).

La aportacion de Xylolabs no es el entrenamiento sino la compresion: aplica cuantizacion mixta 4/6/8 bits con calibracion Hessian OBS (Optimal Brain Surgeon) sobre pesos en formato affine con grupo de 64, manteniendo normas, escalas y sesgos en BF16. El resultado ocupa 8,54 GB en disco, lo que permite ejecutar un modelo de casi 15B parametros en equipos con 16 GB de memoria unificada, algo imposible con los pesos BF16 originales (unos 29,5 GB).

Es relevante para desarrolladores que trabajan en Mac: permite inferencia local de un modelo de gama media-alta sin depender de la nube, con una degradacion medible y documentada (KL de 0,070 en WikiText-2 y 90,07% de acuerdo top-1 frente al BF16 de referencia). La licencia Apache 2.0 del modelo base se hereda, lo que facilita uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con atencion por grupos de consultas (GQA) y RoPE |
| Parametros totales | 14.770.033.664 (~14,8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativo; hasta 131.072 con RoPE scaling segun el modelo base |
| Tipos de cuantizacion | 4-bit mixto (4/6/8 bits) affine con grupo de 64, calibracion Hessian OBS; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta multiples idiomas, pero la model card no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repositorio | 8,5 GB |
| Modelo base | Qwen/Qwen2.5-14B-Instruct (revision cf98f3b3) |
| Fecha de publicacion | 3 de diciembre de 2026 (actualizado el 6 de diciembre de 2026) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-14B-Instruct: un transformer decoder-only denso con atencion por grupos de consultas (GQA), normalizacion RMSNorm, activacion SwiGLU y embeddings de posicion rotatorios (RoPE). El modelo base fue entrenado por Alibaba con un corpus multilingue de varios billones de tokens y posteriormente ajustado con instrucciones y tecnicas de alineacion (SFT y optimizacion de preferencias) para conversacion, seguimiento de instrucciones, generacion de codigo y razonamiento matematico. La model card de esta cuantizacion no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset.

La innovacion tecnica de esta ficha es el proceso de cuantizacion: Xylolabs aplica cuantizacion de precision mixta (4 bits en la mayoria de tensores, 6 y 8 bits en los mas sensibles) con calibracion basada en la matriz Hessiana (metodo OBS), usando grupos de 64 elementos en modo affine y manteniendo en BF16 las normas, escalas y sesgos. Segun la model card, la evaluacion se realiza con divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite cuantificar la perdida de fidelidad de la compresion.

## Capacidades

- Generacion de texto y conversacion multi-turno con seguimiento de instrucciones.
- Razonamiento matematico y resolucion de problemas de varios pasos (heredado de Qwen2.5-14B-Instruct).
- Generacion y comprension de codigo en multiples lenguajes de programacion.
- Soporte de tool calling y function calling segun el modelo base (Qwen2.5 incorpora plantillas de herramientas en su chat template).
- Capacidad para agentes y razonamiento multi-paso (el modelo base esta disenado para ello; la model card no aporta detalles adicionales).
- Capacidades multilingues heredadas del modelo base (la model card no especifica la lista de idiomas).
- No incluye vision ni audio: es un modelo exclusivamente de texto.
- No dispone de modo de razonamiento explicito con etiquetas think (a diferencia de las variantes QwQ o Qwen3).

## Casos de uso

- Asistente de desarrollo en local en Mac: con 8,54 GB de pesos y 32K de contexto en equipos de 24 GB o mas, un desarrollador puede ejecutar el modelo con `mlx_lm.generate` para autocompletar codigo, explicar fragmentos y generar tests sin enviar codigo a servicios externos.
- Atencion al cliente automatizada: la ventana de 32K tokens permite mantener conversaciones multi-turno con historial largo e instrucciones de negocio extensas, todo en infraestructura propia sobre Apple Silicon.
- Procesamiento de documentos largos: resumen, extraccion de entidades y respuesta a preguntas sobre contratos o informes de hasta 32K tokens, adecuado para despachos y equipos juridicos que exigen confidencialidad.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling del modelo base permite integrarlo en agentes que consultan repositorios, ejecutan comandos y proponen parches, con la ventaja de no depender de APIs de terceros.
- Prototipado de agentes en portatiles: investigadores pueden iterar sobre disenos de agentes multi-paso en un MacBook Pro de 36 GB sin coste de inferencia en nube.
- Educacion y tutoria: generacion de explicaciones paso a paso de matematicas y programacion en un entorno offline, util en centros con requisitos de privacidad.
- Traduccion y redaccion multilingue: aprovechando las capacidades del modelo base para tareas de traduccion y reescritura, aunque la model card no detalla los idiomas soportados.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). Si publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---:|---:|
| Tamano | 8,54 GB | 15,69 GB |
| KL WikiText-2 | 0,070046 | 0,001753 |
| Top-1 WikiText-2 | 90,07% | 97,45% |
| KL held-out | 0,020581 | 0,000887 |
| Top-1 held-out | 94,17% | 98,16% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 8,54 GB de pesos; en la practica se recomienda al menos 16 GB de memoria unificada para contexto corto y 24 GB o mas para contexto de 32K.
- Equipos soportados segun la model card:
  - MacBook Air / Mac mini con 16 GB: encaja con contexto de 8K.
  - MacBook Pro / Mac mini con 24 GB: contexto de 32K.
  - MacBook Pro con 36 GB, 48 GB o 64 GB: contexto de 32K.
  - Mac Studio con 128 GB o Mac Studio Ultra con 256 GB: contexto de 32K.
- GPU: requiere Apple Silicon (M1/M2/M3/M4 o posteriores); no es compatible con CUDA ni ROCm en su formato actual.
- Cabe en GPU de consumo en el sentido de equipos Apple consumer; no esta pensado para GPUs NVIDIA.
- Opciones de despliegue: `mlx_lm.generate` (libreria MLX); tambien puede servirse con `mlx_lm.server` para una API compatible con OpenAI. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Plataforma |
|---|---|---:|---|---:|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit | ~14,8B | 32K (131K extendido) | 4-bit mixto OBS | 8,54 GB | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit | ~14,8B | 32K (131K extendido) | 8-bit | 15,69 GB | Apache 2.0 | Apple Silicon (MLX) |
| Qwen/Qwen2.5-14B-Instruct (BF16) | ~14,8B | 32K (131K extendido) | ninguna | ~29,5 GB | Apache 2.0 | Multiples (incluye CUDA) |

No se dispone en la informacion proporcionada de comparativas con cuantizaciones GGUF equivalentes (por ejemplo, Q4_K_M) de otros autores ni con modelos de tamano similar de otras familias.

## Limitaciones y advertencias

- Perdida de fidelidad medible: el acuerdo top-1 del 90,07% en WikiText-2 implica que aproximadamente 1 de cada 10 tokens predichos difiere del BF16; en tareas sensibles (codigo, matematicas) esto puede amplificar errores.
- Riesgo de alucinacion heredado del modelo base, agravado por la cuantizacion en contextos largos o dominios especializados.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; se asumen los del modelo base Qwen2.5-14B-Instruct.
- Idiomas soportados no declarados en esta ficha; conviene validar el rendimiento en castellano antes de produccion.
- Restriccion de plataforma: solo funciona en Apple Silicon con MLX; no hay pesos GGUF ni compatibilidad con CUDA, lo que limita el despliegue en servidores tradicionales.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar los terminos del modelo base Qwen2.5 por si hubiera condiciones adicionales.
- Modelo con solo 74 descargas y 0 likes en el momento de la ficha: ecosistema pequeno, poca validacion comunitaria y sin garantias de mantenimiento a largo plazo.
- No dispone de modo de razonamiento explicito; para tareas que requieran cadenas de pensamiento extensas puede ser preferible un modelo especifico de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit
- Cuantizacion 8-bit emparejada: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo (referenciado en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
