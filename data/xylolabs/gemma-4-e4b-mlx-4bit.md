# Xylolabs/gemma-4-E4B-MLX-4bit

## Resumen

Gemma-4-E4B-MLX-4bit es una cuantizacion en 4 bits del modelo google/gemma-4-E4B, realizada por Xylolabs y empaquetada en formato MLX para su uso con la libreria mlx-lm en hardware Apple Silicon. El modelo base es el E4B de la familia Gemma 4 de Google DeepMind, un modelo multimodal (texto, imagen y audio) con 4,5B parametros efectivos y 8B contando embeddings, disenado para ejecucion en portatiles y dispositivos de gama alta.

El modelo base emplea una arquitectura hibrida que intercala atencion local de ventana deslizante con atencion global completa, y utiliza keys y values unificados con Proportional RoPE en las capas globales para reducir el consumo de memoria en contextos largos. La familia Gemma 4 soporta 140 idiomas y ventanas de contexto de 128K en los modelos pequenos (256K en los medianos).

Esta variante cuantizada ocupa 5,282 GB en disco frente a los 7,930 GB de la version 8-bit del mismo autor, ofreciendo un equilibrio entre reduccion de huella de memoria y fidelidad respecto a los pesos BF16, con una divergencia KL de 0,026612 en WikiText-2 y un 93,049% de acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: atencion local de ventana deslizante intercalada con atencion global completa; keys/values unificados y Proportional RoPE (p-RoPE) en capas globales |
| Parametros totales | 4,5B efectivos (8B con embeddings) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 128K tokens (modelo base) |
| Tipos de cuantizacion | 4-bit (esta variante); el autor publica tambien 8-bit |
| Idiomas soportados | Mas de 140 (modelo base); no se especifica en la model card de esta variante |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), 5,282 GB en disco |
| Tamano del repositorio | 5,3 GB |
| Libreria | mlx-lm (version recomendada 0.32.2) |
| Modalidades | Solo texto en esta variante (el modelo base soporta texto, imagen y audio) |
| Verificacion de parametros | Recuento sin verificar segun Hugging Face; no se infiere tamano de pesos a partir de el |

## Arquitectura y entrenamiento

El modelo base integra un mecanismo de atencion hibrido que combina capas de atencion local con ventana deslizante y capas de atencion global completa, garantizando que la ultima capa sea siempre global. Para optimizar la memoria en contextos largos, las capas globales emplean keys y values unificados y aplican Proportional RoPE (p-RoPE), lo que permite mantener capas de atencion completa sin un coste de memoria proporcional. Los modelos de la familia se entrenan en variantes preentrenada e instruida, con soporte nativo de razonamiento mediante modos de pensamiento configurables.

Esta variante concreta ha sido convertida a formato MLX y cuantizada a 4 bits por Xylolabs a partir de los pesos BF16 del modelo base. La evaluacion del autor compara la cuantizacion contra los pesos MLX BF16 originales usando WikiText-2 y un conjunto held-out, midiendo divergencia KL y acuerdo top-1. No se detalla la composicion del dataset de entrenamiento del modelo base ni el proceso de alineacion (RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto, razonamiento, programacion y matematicas en el modelo base; esta variante es solo de texto.
- Modos de pensamiento configurables en el modelo base.
- Soporte nativo de function calling y capacidades agenticas.
- Soporte nativo del rol system en el chat, lo que permite conversaciones mas estructuradas.
- Capacidades multilingues en mas de 140 idiomas (modelo base).
- Ejecucion local en Apple Silicon mediante mlx-lm.
- Capacidades multimodales (imagen y audio) presentes en el modelo base pero no incluidas en esta conversion a solo texto.

## Casos de uso

- **Desarrollo asistido por IA en Mac**: usar mlx-lm con esta variante cuantizada para autocompletado y generacion de codigo en local, aprovechando que el repositorio ocupa 5,3 GB y cabe en la memoria unificada de un Mac con Apple Silicon.
- **Chatbot multilingue en dispositivos locales**: desplegar el modelo como asistente conversacional en mas de 140 idiomas sobre portatiles Apple, evitando el envio de datos a la nube y beneficiandose de la licencia Apache 2.0 para uso comercial.
- **Agentes autonomos con function calling**: integrar el modelo en flujos agenticos de varios pasos que invocan herramientas externas, gracias al soporte nativo de function calling heredado del modelo base.
- **Procesamiento de documentos con contexto largo**: analizar documentos extensos de hasta 128K tokens, como informes tecnicos o codigo fuente de proyectos grandes, aprovechando la arquitectura hibrida con atencion global en capas finales.
- **Razonamiento configurable en entornos de bajo recurso**: activar los modos de pensamiento del modelo base para tareas de resolucion de problemas matematicos o logicos en estaciones de trabajo sin GPU dedicada.
- **Prototipado rapido en investigacion**: evaluar el comportamiento del modelo Gemma 4 E4B en local con un comando (`mlx_lm.generate`) sin necesidad de infraestructura de GPU, ideal para iterar sobre prompts antes de pasar a despliegues mayores.
- **Pipeline de generacion de texto en aplicaciones de escritorio**: embarcar el modelo en aplicaciones macOS nativas que requieran generacion de texto offline con consumo moderado de memoria.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion respecto a los pesos MLX BF16 en WikiText-2 y en un conjunto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5,282 GB | 0,026612 | 93,049% | 0,022053 | 93,833% | 6/7 |
| Xylolabs MLX 8-bit | 7,930153 GB | 0,007654 | 96,127% | 0,007133 | 96,196% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria requerida: aproximadamente 5,3 GB de memoria unificada para los pesos en 4-bit, mas el overhead del contexto y del runtime. Para Apple Silicon, se recomienda un Mac con al menos 16 GB de memoria unificada para uso comodo con contextos prolongados.
- Hardware objetivo: la libreria MLX es especifica de Apple Silicon (chips M1, M2, M3, M4 y sus variantes Pro/Max/Ultra); no es compatible con GPU NVIDIA ni con CPU x86 mediante la herramienta mlx-lm.
- Opciones de despliegue: mlx-lm (version recomendada 0.32.2) es la via oficial; el modelo no esta pensado para vLLM, llama.cpp, Ollama ni TGI, al estar en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor no publica cifras de velocidad de inferencia.
- Alternativa en memoria: el autor ofrece una version 8-bit de 7,93 GB para entornos con mas memoria disponible que prioricen mayor fidelidad respecto a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs gemma-4-E4B MLX 4-bit | 4,5B efectivos (8B con embeddings) | 128K | 4-bit (5,282 GB) | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs gemma-4-E4B MLX 8-bit | 4,5B efectivos (8B con embeddings) | 128K | 8-bit (7,930 GB) | Apache 2.0 | Apple Silicon (MLX) |
| google/gemma-4-E4B | 4,5B efectivos (8B con embeddings) | 128K | BF16 original | Apache 2.0 | GPUs, TPUs, Apple Silicon |

La variante 4-bit reduce el tamano de los pesos en un 33% respecto a la 8-bit, a cambio de un acuerdo top-1 un 3,1 puntos porcentuales menor en WikiText-2 (93,049% frente a 96,127%) y una divergencia KL unas 3,5 veces mayor (0,026612 frente a 0,007654). No se dispone de comparativas con otras cuantizaciones de terceros en la informacion disponible.

## Limitaciones y advertencias

- Esta variante es solo de texto: no incluye las capacidades de imagen y audio del modelo base, pese a que el E4B las soporta nativamente.
- La cuantizacion a 4 bits introduce divergencia respecto a los pesos BF16, medible en la tabla de fidelidad (KL de 0,026612, top-1 de 93,049%). Para tareas sensibles a la precision recomienda usar la version 8-bit.
- Limitada a hardware Apple Silicon: no puede desplegarse en GPU NVIDIA ni en servidores x86 con esta libreria.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de tasas de alucinacion en esta variante.
- La evaluacion del autor es un recuento de parametros no verificado por Hugging Face; el tamano de pesos real debe validarse en el repositorio.
- Licencia Apache 2.0 de origen, pero el modelo base de Google incluye avisos propios; revisar LICENSE y NOTICE del repositorio antes de uso en produccion.
- No se especifica en la model card de esta variante el listado de idiomas soportados ni datos de alineacion del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo del autor: BENCHMARKS.md del repositorio
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
