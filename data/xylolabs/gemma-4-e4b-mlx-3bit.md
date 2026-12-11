# Xylolabs/gemma-4-E4B-MLX-3bit

## Resumen

Gemma 4 E4B MLX 3bit es una cuantizacion de 3 bits del modelo google/gemma-4-E4B, desarrollada por Xylolabs mediante su tecnica Full-Hessian Block-OBS combinada con GPTQ intra-bloque, y publicada en formato MLX para su ejecucion en hardware Apple Silicon. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, una familia multimodal que procesa texto, imagen, video y audio (el audio de forma nativa en las variantes E2B, E4B y 12B), con soporte de mas de 140 idiomas y ventanas de contexto de hasta 256K tokens en los modelos medianos y 128K en los pequenos.

Esta variante concreta pesa 3,715 GB en disco y contiene 7.463.013.418 parametros segun los safetensors del repositorio, lo que la situa como una opcion de muy baja huella de memoria para ejecutar un modelo de la familia Gemma 4 en equipos con RAM unificada limitada. La cuantizacion no es uniforme: aplica una mapa de precision por grupos de capas, con embeddings y proyecciones de atencion en 6 bits, proyecciones MLP gate/up en 3 bits y down_proj en 4 bits, manteniendo RMSNorm y layer_scalar en BF16.

La relevancia de esta ficha radica en que permite evaluar el coste real en calidad de bajar a 3 bits frente a las variantes de 4, 6 y 8 bits del mismo autor, con metricas de divergencia KL y acuerdo top-1 medidas nativamente en mlx-lm contra la referencia BF16. La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Gemma 4 (variante E4B, orientada a dispositivo); detalles internos de capas no disponibles en la informacion proporcionada |
| Parametros totales | 7.463.013.418 |
| Parametros activos | no disponible (la variante E4B no se describe como MoE en la informacion; los modelos MoE de la familia son 26B A4B) |
| Longitud de contexto | 128K tokens para los modelos pequenos de la familia (segun la model card del modelo base); no se detalla si la cuantizacion altera este valor |
| Tipos de cuantizacion | 3 bits con mapa de precision mixto: 3/4/6/8 bits por grupo de capas, group_size 64 o 128 segun capa, RMSNorm y layer_scalar en BF16 |
| Idiomas soportados | Mas de 140 idiomas segun el modelo base; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B es un transformer multimodal de Google DeepMind disenado para ejecucion en dispositivo, con soporte nativo de texto, imagen, video y audio, modo de razonamiento configurable (thinking mode) y soporte nativo del rol system. La familia Gemma 4 combina variantes densas y MoE; la E4B pertenece al tramo pequeno, con ventana de contexto de 128K tokens segun la documentacion del modelo base. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO del modelo original.

La innovacion de esta ficha es el proceso de cuantizacion: Xylolabs aplica Full-Hessian en dos pasadas con reconstruccion por bloques (Block-OBS) y GPTQ intra-bloque, ademas de recorte L2-MSE y ALS para los embeddings por capa. El resultado es un mapa de precision no uniforme que protege las capas mas sensibles (atencion en 6 bits, down_proj en 4 bits) y comprime agresivamente las proyecciones MLP gate/up a 3 bits. El autor reporta una reduccion del 29,6% en MSE para embed_tokens_per_layer respecto a la alternativa sin ALS.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (etiquetas think), heredado del modelo base.
- Procesamiento multimodal de imagen con soporte de relacion de aspecto y resolucion variable.
- Procesamiento de video y audio nativo, segun la model card del modelo base para las variantes E2B, E4B y 12B.
- Soporte multilingue en mas de 140 idiomas.
- Function calling nativo y capacidades agenticas de multiples pasos, segun la documentacion del modelo base.
- Soporte nativo del rol system para conversaciones estructuradas.
- Generacion de codigo y tareas de matematicas, con mejoras reportadas por Google en benchmarks de coding para la familia Gemma 4.
- Inferencia optimizada para Apple Silicon mediante mlx-lm.

## Casos de uso

- Asistente local en Mac con memoria unificada limitada: con 3,715 GB de pesos, el modelo cabe en equipos de 8-16 GB de RAM unificada, permitiendo un asistente conversacional privado sin conexion y con contexto largo de hasta 128K tokens.
- Procesamiento de documentos extensos en local: la ventana de contexto de 128K permite resumir o extraer informacion de contratos, informes o transcripciones sin enviar datos a la nube, algo critico en entornos con requisitos de confidencialidad.
- Transcripcion y analisis de audio en dispositivo: la modalidad de audio nativa del E4B permite construir pipelines de notas de reunion o analisis de llamadas que corren integramente en el portatil.
- Descripcion y clasificacion de imagenes en aplicaciones de escritorio: la entrada de imagen con resolucion variable facilita tareas de etiquetado, accesibilidad o moderacion visual en local.
- Agentes automatizados con function calling: el soporte nativo de herramientas y razonamiento multi-paso permite orquestar flujos como consulta de APIs internas, rellenado de formularios o automatizacion de tareas de escritorio.
- Prototipado rapido de aplicaciones LLM en macOS: al ser ejecutable con mlx_lm.generate en una sola linea, sirve para validar prompts, cadenas de agentes y modos de pensamiento antes de escalar a variantes de mayor precision o a servidores.
- Educacion e investigacion con presupuesto de hardware bajo: permite experimentar con un modelo multimodal de ultima generacion en portatiles Apple sin GPU dedicada.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion medidas nativamente en mlx-lm contra la referencia BF16 exacta (control self-KL 0.000000, bos=2), sobre WikiText-2 (80x512) y prosa reservada (40x512). La comprobacion de respuesta usa decodificacion greedy (BF16 = 7/7).

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Comprobacion |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (esta ficha) | 3,715 | 0,126246 | 84,71% | 0,106294 | 85,57% | 7/7 |
| Xylolabs MLX 4-bit | 5,282 | 0,029642 | 92,34% | 0,023972 | 93,23% | 7/7 |
| Xylolabs MLX 6-bit | 6,400 | 0,008834 | 95,50% | 0,007882 | 95,87% | 7/7 |
| Xylolabs MLX 8-bit | 7,930 | 0,007998 | 95,64% | 0,007503 | 95,92% | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta. Los datos anteriores miden unicamente la fidelidad respecto al BF16 del modelo base.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 3,7 GB solo para los pesos; con overhead de mlx-lm y cache KV para contexto largo, prever 5-7 GB en contextos moderados y mas en contextos cercanos a 128K.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada. La libreria mlx no soporta GPU NVIDIA ni CUDA.
- Cabe en consumer hardware: si, en Mac con 8 GB de RAM unificada o superior; 16 GB recomendable para contexto largo y uso multimodal.
- Opciones de despliegue: mlx-lm (libreria nativa del formato), con el comando mlx_lm.generate; no es compatible directamente con vLLM, TGI, llama.cpp ni Ollama, que requieren otros formatos de pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-E4B-MLX-3bit | 7,46B | 128K (heredado) | MLX safetensors 3-bit | Apache 2.0 | Objetivo: minima huella, 3,7 GB |
| Xylolabs gemma-4-E4B-MLX-4bit | 7,46B | 128K (heredado) | MLX safetensors 4-bit | Apache 2.0 | Mejor fidelidad (KL 0,0296) a cambio de 5,3 GB |
| Xylolabs gemma-4-E4B-MLX-6bit | 7,46B | 128K (heredado) | MLX safetensors 6-bit | Apache 2.0 | Fidelidad cercana a 8 bits (KL 0,0088) con 6,4 GB |
| google/gemma-4-E4B (BF16) | 7,46B | 128K | safetensors BF16 | Apache 2.0 | Referencia de calidad; requiere aproximadamente el doble de memoria que la variante de 6 bits |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad de forma notable: el KL en WikiText-2 (0,126) es aproximadamente 4,3 veces el de la variante de 4 bits y 14 veces el de 6 bits; el acuerdo top-1 cae al 84,71% frente al 95,50% de 6 bits. No es recomendable para tareas que exijan maxima precision.
- Solo funciona en ecosistema MLX y hardware Apple Silicon; no es desplegable en GPUs NVIDIA, TPUs ni en la mayoria de servidores cloud estandar sin conversion de formato.
- Riesgo de alucinacion inherente al modelo base, potencialmente amplificado por la perdida de fidelidad de la cuantizacion, especialmente en contextos largos y en tareas de razonamiento.
- Sesgos del modelo base no documentados en la informacion proporcionada; se recomienda evaluar antes de uso en produccion con poblaciones diversas.
- La lista concreta de idiomas soportados no esta disponible; aunque el modelo base cubre mas de 140 idiomas, el rendimiento por idioma tras la cuantizacion no se ha medido.
- No se han publicado benchmarks de tarea (razonamiento, codigo, matematicas) para esta variante, por lo que la evaluacion de capacidades practicas queda pendiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base google/gemma-4-E4B y las condiciones de atribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre su comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
