# Xylolabs/Qwen3.6-35B-A3B-MLX-3bit

## Resumen

Qwen3.6-35B-A3B-MLX-3bit es una cuantizacion de 3 bits en formato MLX de los pesos del modelo Qwen3.6-35B-A3B de Qwen (Alibaba), publicada por Xylolabs. Se trata de un modelo de lenguaje causal de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para cargas de trabajo de generacion de texto, razonamiento y programacion agentica.

La cuantizacion emplea calibracion con OBS, GPTQ y reconstruccion por bloques (group_size=64), logrando 3,82 bits efectivos por peso y un tamano de 16,530 GB. La model card advierte explicitamente que, al estar por debajo de 4,5 bits por peso, esta variante esta pensada para entornos con memoria limitada y recomienda compararla con la version de 4 bits (20,722 GB) cuando la memoria lo permita. La version cuantizada omite el codificador de vision y la cabeza MTP del modelo original, por lo que es exclusivamente de texto.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B en hardware Apple Silicon con memoria unificada moderada, manteniendo una fidelidad razonable frente a BF16 (90,91 % de top-1 en WikiText-2 y 93,47 % en chat, segun la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE hibrido (Gated DeltaNet + Gated Attention) |
| Parametros totales | 35B |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | 3 bits (MLX, group_size=64, 3,82 bits efectivos/peso); existen variantes 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 shards, 16,6 GB de repo |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer causal con 40 capas y dimension oculta de 2048. Su layout es hibrido: 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguidos de 1 x (Gated Attention -> MoE). La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 16 cabezas para Q y 2 para KV con dimension de cabeza 256 y RoPE de dimension 64. El componente MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512 por experto. El vocabulario es de 248.320 tokens (con padding) y la cabeza MTP se entreno con multiples pasos.

El entrenamiento del modelo base incluye fases de pre-entrenamiento y post-entrenamiento, con enfasis declarado en programacion agentica, razonamiento a nivel de repositorio y una opcion de "Thinking Preservation" para retener contexto de razonamiento entre mensajes. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO.

La cuantizacion de Xylolabs aplica un mapa de precision por capas: embeddings y lm_head en 8 bits afines (g64); atencion, GDN, experto compartido y proyecciones sensibles (40 capas) en 6 bits afines (g64); expertos enrutados switch_mlp (40 capas) en 3 bits afines (g64) con OBS de dos pasadas para MoE; y normas y puertas del router en bfloat16.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Programacion y razonamiento a nivel de repositorio (agentic coding), con enfasis en flujos de frontend.
- Modo de pensamiento con opcion de preservar el contexto de razonamiento entre turnos ("Thinking Preservation").
- Razonamiento multi-paso y soporte para agentes.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Capacidad de vision: no incluida en esta cuantizacion (el codificador de vision se omite).
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Asistente de programacion en local: el modelo puede ejecutarse en un Mac con memoria unificada mediante mlx-lm, ofreciendo razonamiento de codigo y contexto de repositorio con una ventana de hasta 262.144 tokens que permite incluir varios ficheros en el prompt.
- Agentes de desarrollo iterativo: la opcion de Thinking Preservation permite mantener el hilo de razonamiento entre mensajes, reduciendo la repeticion de contexto en tareas de depuracion o refactorizacion.
- Generacion de texto en entornos con memoria limitada: con 16,530 GB de pesos, es adecuado para portatiles Apple Silicon de 24-32 GB de memoria unificada donde una version de 4 o 8 bits no cabria.
- Procesamiento de documentos largos: la ventana nativa de 262.144 tokens (extensible a 1.010.000) permite resumir o analizar contratos, informes o bases de codigo completas en una sola pasada.
- Chatbot conversacional autoalojado: el modelo puede servir como backend de conversacion multi-turno en una infraestructura local sin dependencia de APIs externas, con licencia Apache 2.0 que facilita el uso comercial.
- Evaluacion e investigacion de cuantizacion: la model card publica metricas de KL y top-1 frente a BF16 en WikiText-2, chat y texto retenido, lo que permite comparar el impacto de la cuantizacion de 3 bits en pipelines de investigacion.
- Prototipado de agentes con herramientas: aunque el soporte de tool calling no esta confirmado en la informacion disponible, el modelo base esta orientado a flujos agenticos y puede integrarse en prototipos de automatizacion.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente a BF16 medidas en NVIDIA H200 con mlx-lm:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 36,828 | 0,004650 | 97,48 | 0,005061 | 98,30 | 0,006632 | 97,31 | 6/7 |
| Xylolabs MLX 6-bit | 28,795 | 0,005390 | 97,17 | 0,005816 | 98,02 | 0,008581 | 96,85 | 6/7 |
| Xylolabs MLX 4-bit | 20,722 | 0,018223 | 94,53 | 0,019602 | 96,07 | 0,033360 | 94,16 | 6/7 |
| Xylolabs MLX 3-bit | 16,530 | 0,049861 | 90,91 | 0,049752 | 93,47 | 0,094646 | 90,19 | 7/7 |

La model card del modelo base menciona resultados de benchmarks de lenguaje comparando Qwen3.6-35B-A3B con Qwen3.5-27B, Gemma4-31B, Qwen3.5-35BA3B y Gemma4-26BA4B, pero la tabla aparece truncada en la informacion proporcionada y no se pueden extraer cifras concretas.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 16,530 GB de pesos en 3 bits; con overhead de contexto y KV cache, se recomienda al menos 20-24 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (M1/M2/M3/M4); las metricas de la model card se midieron en NVIDIA H200 con mlx-lm, aunque el despliegue tipico es en Mac.
- Cabe en GPU de consumo: si, en Mac con 24 GB o mas de memoria unificada; en GPU NVIDIA de consumo no es el formato nativo.
- Opciones de despliegue: mlx-lm (libreria declarada), y el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers, aunque esta cuantizacion concreta es MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-MLX-3bit (este) | 35B totales / 3B activos | 262.144 (ext. 1.010.000) | top-1 WikiText-2 90,91 % vs BF16 | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.6-35B-A3B-MLX-4bit | 35B totales / 3B activos | 262.144 (ext. 1.010.000) | top-1 WikiText-2 94,53 % vs BF16 | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.6-35B-A3B (base BF16) | 35B totales / 3B activos | 262.144 (ext. 1.010.000) | referencia BF16 | Apache 2.0 | Hugging Face, Transformers/vLLM/SGLang |
| Qwen3.5-35BA3B | 35B totales / 3B activos | no disponible | comparado en la model card del base (tabla truncada) | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion de 3 bits degrada la fidelidad frente a BF16: el top-1 en WikiText-2 baja al 90,91 % y la KL sube a 0,049861, frente a 0,018223 en la version de 4 bits. La propia model card recomienda usar la version de 4 bits cuando la memoria lo permita.
- El codificador de vision y la cabeza MTP se han omitido: el modelo solo procesa texto.
- No se dispone de informacion sobre sesgos conocidos del modelo base en la documentacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo de lenguaje, existe riesgo en tareas factuales.
- Idiomas soportados: no disponibles en la ficha; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen/Qwen3.6-35B-A3B.
- El formato MLX limita el despliegue a entornos Apple Silicon o a mlx-lm; para servidores NVIDIA conviene usar el modelo base en BF16 o cuantizaciones compatibles con vLLM/SGLang.
- La cuantizacion es una modificacion de terceros (Xylolabs) sobre el modelo de Qwen; la responsabilidad de validacion en produccion recae en quien la despliega.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
