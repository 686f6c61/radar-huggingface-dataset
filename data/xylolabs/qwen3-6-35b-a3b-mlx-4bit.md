# Xylolabs/Qwen3.6-35B-A3B-MLX-4bit

## Resumen

Xylolabs/Qwen3.6-35B-A3B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3.6-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun indica el identificador del modelo base. La conversion la ha realizado Xylolabs y esta empaquetada en formato MLX para ejecutarse con `mlx-lm` sobre el framework MLX de Apple, orientado a hardware Apple Silicon.

La relevancia de esta ficha es practica: permite ejecutar en un Mac un modelo MoE de 35B con cuantizacion de 4 bits, con un tamano en disco de 20,7 GB y una fidelidad frente al BF16 original de 0,018 de divergencia KL media en WikiText-2 y un 94,5 % de acuerdo top-1. La conversion omite la torre de vision y la capa MTP del modelo base, por lo que el resultado es un modelo exclusivamente de texto.

Se distribuye bajo licencia Apache 2.0, con el modelo base y los pesos convertidos y cuantizados por Xylolabs. No hay datos publicados de idiomas soportados ni de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen3_5_moe`, segun tags del repo) |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica tambien variantes de 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx-lm`) |
| Tamano del repositorio | 20,7 GB |
| Libreria | mlx (`mlx-lm==0.32.2` en los ejemplos del autor) |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Modalidad | Solo texto (se omite la torre de vision y la capa MTP) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 35B de parametros totales y 3B activos por token, segun la nomenclatura del identificador. La model card no detalla el numero de expertos, el numero de capas ni la composicion del dataset de entrenamiento. Tampoco se indica si hubo fases de RLHF o DPO. La conversion a MLX omite dos componentes del modelo original: la torre de vision y la capa MTP (multi-token prediction), de modo que esta variante no soporta entrada de imagenes ni decodificacion especulativa basada en MTP.

La cuantizacion es de 4 bits y se ha evaluado frente al modelo en BF16 mediante divergencia KL media y acuerdo top-1 en tres conjuntos: WikiText-2, conversacion (chat) y texto reservado (held-out). Los resultados publicados por el autor son 0,018223 de KL y 94,53 % de top-1 en WikiText-2; 0,019602 de KL y 96,07 % de top-1 en chat; y 0,033360 de KL y 94,16 % de top-1 en held-out. En una prueba de siete preguntas, la variante de 4 bits acierta 6 de 7 frente a 7 de 7 del BF16. El autor publica tambien variantes de 3, 6 y 8 bits con sus propias metricas.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat (`mlx_lm.chat`).
- Modo de razonamiento (thinking) activado por defecto; se puede desactivar con `--chat-template-config '{"enable_thinking": false}'` para respuestas directas. La model card menciona etiquetas think en el flujo de razonamiento.
- Razonamiento y resolucion de problemas en varios pasos, segun el comportamiento esperado del modelo base Qwen3.6.
- Generacion de codigo y matematicas: capacidad esperada del modelo base, aunque no hay benchmarks publicados en esta ficha que la cuantifiquen.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada en esta conversion (se omite la torre de vision).
- Tool calling y function calling: no documentado en la model card de esta variante.
- Soporte de agentes: no documentado en la model card de esta variante.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo se ejecuta con `mlx-lm` sobre MLX y ocupa 20,7 GB en disco, lo que permite tener un MoE de 35B en un portatil o sobremesa Apple sin GPU dedicada, manteniendo los datos en local.
- Chat conversacional con razonamiento controlable: el modo thinking por defecto sirve para tareas de analisis, y la opcion `enable_thinking: false` permite respuestas rapidas y directas en atencion al cliente o asistentes internos donde la latencia importa.
- Generacion de codigo en flujos de desarrollo locales: el modelo base Qwen3.6 esta orientado a codigo y matematicas; en esta variante de 4 bits se puede integrar en editores o scripts de automatizacion en el propio equipo, aunque no hay benchmarks publicados que confirmen el rendimiento en HumanEval.
- Prototipado de agentes y pipelines de texto: la API de `mlx-lm` permite generar y conversar desde Python, adecuada para experimentar con prompts, plantillas de chat y cadenas de razonamiento antes de pasar a produccion.
- Evaluacion de cuantizacion en investigacion: el autor publica metricas de KL y top-1 por nivel de bits, lo que convierte esta familia de modelos en un caso de estudio para medir el impacto de la cuantizacion en un MoE de 35B.
- Procesamiento de documentos y resumenes offline: al ser solo texto y ejecutarse en local, encaja en tareas de resumen, extraccion y reescritura sobre corpus privados sin enviar datos a la nube.
- Educacion y demostraciones tecnicas: sirve para mostrar en un Mac el funcionamiento de un MoE grande cuantizado a 4 bits con `mlx_lm.generate` y `mlx_lm.chat`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente al BF16:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | 7 preguntas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 20,72 GB | 0,018223 | 94,53 % | 0,019602 | 96,07 % | 0,033360 | 94,16 % | 6/7 |
| Xylolabs MLX 8-bit | 36,83 GB | 0,004650 | 97,48 % | 0,005061 | 98,30 % | 0,006632 | 97,31 % | 6/7 |
| Xylolabs MLX 6-bit | 28,80 GB | 0,005390 | 97,17 % | 0,005816 | 98,02 % | 0,008581 | 96,85 % | 6/7 |
| Xylolabs MLX 3-bit | 16,53 GB | 0,049861 | 90,91 % | 0,049752 | 93,47 % | 0,094646 | 90,19 % | 7/7 |
| BF16 (referencia) | no disponible | 0 | 100 % | 0 | 100 % | 0 | 100 % | 7/7 |

## Requisitos de hardware

- Inferencia en Apple Silicon mediante MLX: el repo ocupa 20,7 GB, por lo que se necesita un Mac con memoria unificada suficiente para cargar los pesos mas el contexto y los buffers de inferencia; no se especifica el minimo exacto en la model card.
- GPU recomendadas: el formato MLX esta pensado para chips Apple (series M). No es compatible con CUDA ni con GPUs NVIDIA como A100, H100 o RTX 4090 sin reconvertir los pesos.
- Cabe en consumer hardware Apple: si, en equipos con memoria unificada de 32 GB o superior (estimacion razonable a partir del tamano de 20,7 GB, no confirmada por el autor).
- Opciones de despliegue: `mlx-lm` (version 0.32.2 en los ejemplos del autor) con `mlx_lm.generate` y `mlx_lm.chat`. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-MLX-4bit | 35B totales / 3B activos | no disponible | KL 0,018 en WikiText-2; 94,53 % top-1 | Apache 2.0 | MLX, 20,7 GB |
| Xylolabs/Qwen3.6-35B-A3B-MLX-8bit | 35B totales / 3B activos | no disponible | KL 0,00465; 97,48 % top-1 | Apache 2.0 | MLX, 36,83 GB |
| Xylolabs/Qwen3.6-35B-A3B-MLX-3bit | 35B totales / 3B activos | no disponible | KL 0,0499; 90,91 % top-1 | Apache 2.0 | MLX, 16,53 GB |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | referencia (KL 0) | Apache 2.0 | safetensors, tamano no disponible |

No se dispone de datos de benchmarks estandar ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: la conversion omite la torre de vision, por lo que no admite imagenes.
- Sin MTP: se omite la capa de multi-token prediction, de modo que no se aprovecha la decodificacion especulativa asociada a esa capa.
- Perdida de fidelidad por cuantizacion: frente al BF16, el 4-bit cae a 94,53 % de acuerdo top-1 en WikiText-2 y falla 1 de 7 preguntas en la prueba del autor; en tareas sensibles conviene validar contra el modelo completo o usar 6 u 8 bits.
- Dependencia de Apple Silicon: el formato MLX no se ejecuta en GPUs NVIDIA ni en entornos CUDA; requiere `mlx-lm` y hardware Apple.
- Contexto e idiomas no documentados: no se especifica la ventana de contexto ni la lista de idiomas soportados en esta variante.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas de factualidad en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` del repo y la licencia del modelo base.
- Recuento de parametros sin verificar: los 35B/3B provienen del nombre del modelo, no de un recuento confirmado; no deben usarse para inferir VRAM o tamano de pesos.
- Uso en produccion: al no haber benchmarks estandar ni datos de latencia, se recomienda evaluar en el caso de uso concreto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
