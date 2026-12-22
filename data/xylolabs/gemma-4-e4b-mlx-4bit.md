# Xylolabs/gemma-4-E4B-MLX-4bit

## Resumen

`Xylolabs/gemma-4-E4B-MLX-4bit` es una cuantizacion en 4 bits, en formato MLX, del modelo `google/gemma-4-E4B` de Google DeepMind, preparada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y MoE, soporte multimodal (texto, imagen, video y audio en las variantes pequenas) y una ventana de contexto de 128K tokens en los modelos pequenos.

La relevancia de esta ficha concreta es practica: ofrece los pesos del E4B (4.5B parametros efectivos, 8B con embeddings) comprimidos a 4 bits en un repositorio de 5.282 GB, lo que permite ejecutar inferencia local en portatiles y equipos con memoria unificada Apple sin necesidad de GPU dedicada. La cuantizacion mantiene una fidelidad alta frente a los pesos BF16 del modelo original, segun las metricas de divergencia KL publicadas por el autor de la conversion.

El modelo esta pensado para generacion de texto, razonamiento con modos de pensamiento configurables, codigo y flujos agenticos con function calling nativo, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion local de ventana deslizante intercalada con atencion global (capa final siempre global); p-RoPE y claves/valores unificados en capas globales |
| Parametros totales | 4.5B efectivos (8B incluyendo embeddings) |
| Parametros activos | No aplica (variante densa) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | 4-bit (MLX); existe tambien una version 8-bit del mismo autor |
| Idiomas soportados | Mas de 140 idiomas (segun la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B emplea un transformer con atencion hibrida: alterna capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global, garantizando que la ultima capa sea siempre global. Para reducir el consumo de memoria en contextos largos, las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE). La variante E4B tiene 42 capas y 4.5B parametros efectivos (8B contando embeddings).

La model card del modelo base indica que Gemma 4 se publica en variantes preentrenadas y ajustadas por instrucciones, con soporte nativo del rol `system` y modos de pensamiento configurables. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. La conversion a MLX y la cuantizacion a 4 bits las realiza Xylolabs; el repositorio incluye un fichero `NOTICE` que documenta el proceso.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables.
- Codigo y matematicas, con mejoras declaradas en benchmarks de programacion respecto a generaciones anteriores.
- Function calling nativo y soporte para flujos agenticos y razonamiento multi-paso.
- Multimodalidad en el modelo base: texto e imagen con relacion de aspecto y resolucion variables, video, y audio nativo en las variantes E2B, E4B y 12B. Esta conversion concreta es solo de texto ("Text-only MLX weights").
- Soporte multilingue en mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Ventana de contexto de 128K tokens, adecuada para documentos largos y conversaciones multi-turno extensas.

## Casos de uso

- Asistente local en portatil Apple Silicon: con 5.282 GB de pesos en 4 bits, el modelo cabe en equipos con memoria unificada de 16 GB o superior y permite inferencia sin conexion mediante `mlx-lm`, util para entornos con requisitos de privacidad.
- Generacion de codigo en editor local: el modelo soporta function calling y contextos de 128K, por lo que puede integrarse en asistentes de codigo que necesitan referenciar ficheros completos o repositorios pequenos.
- Agentes autonomos en el dispositivo: el soporte nativo de tool calling y de razonamiento multi-paso permite construir agentes que encadenan llamadas a herramientas locales (calendario, ficheros, APIs) sin depender de la nube.
- Procesamiento de documentos largos: la ventana de 128K tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en una sola pasada.
- Atencion al cliente multilingue: con soporte para mas de 140 idiomas y rol `system` nativo, el modelo puede gestionar conversaciones multi-turno con instrucciones de negocio persistentes.
- Clasificacion y extraccion de informacion estructurada: el modelo puede generar salidas en JSON mediante prompting o function calling para pipelines de datos, aprovechando su capacidad de seguir instrucciones del sistema.
- Prototipado e investigacion: al ser una cuantizacion 4-bit con metricas de fidelidad publicadas frente a BF16, sirve para evaluar el comportamiento del E4B en hardware limitado antes de desplegar la version completa.

## Benchmarks y rendimiento

El autor de la conversion publica metricas de fidelidad de la cuantizacion frente a los pesos MLX BF16 del modelo base, usando WikiText-2 con `mlx-lm`:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5.282 GB | 0.026612 | 93.049% | 0.022053 | 93.833% | 6/7 |
| Xylolabs MLX 8-bit | 7.930153 GB | 0.007654 | 96.127% | 0.007133 | 96.196% | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta. La model card del modelo base menciona mejoras en benchmarks de programacion y razonamiento, pero sin cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 5.282 GB en 4 bits; con overhead de contexto y KV cache, se recomienda al menos 8 GB de memoria unificada, y 16 GB para contextos largos.
- GPU recomendadas: hardware Apple Silicon (serie M1, M2, M3, M4) con memoria unificada; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en consumer hardware: si, en Mac con 16 GB o mas de memoria unificada; en equipos con 8 GB puede funcionar con contextos cortos.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 segun la model card) es la via oficial; tambien es posible usar `mlx_lm.generate` desde linea de comandos o integrarlo en Python. No aplica vLLM, llama.cpp ni Ollama para este formato concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-MLX-4bit | 4.5B efectivos (8B con embeddings) | 128K | MLX 4-bit | Apache 2.0 | Solo texto, para Apple Silicon |
| Xylolabs/gemma-4-E4B-MLX-8bit | 4.5B efectivos (8B con embeddings) | 128K | MLX 8-bit | Apache 2.0 | Mayor fidelidad (KL 0.007654), 7.93 GB |
| google/gemma-4-E4B | 4.5B efectivos (8B con embeddings) | 128K | Pesos originales | Apache 2.0 | Multimodal completo (texto, imagen, audio) |

La comparativa con modelos de otros fabricantes de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Esta conversion es solo de texto: pierde las capacidades de imagen, video y audio del modelo base Gemma 4 E4B.
- La cuantizacion 4-bit introduce divergencia respecto a BF16 (KL de 0.026612 en WikiText-2, top-1 del 93.049%), lo que puede degradar tareas sensibles a la precision.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPU NVIDIA o entornos Linux con CUDA.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan en la informacion disponible evaluaciones especificas de factualidad.
- Sesgos conocidos: no se detallan en la informacion proporcionada; deben asumirse los sesgos tipicos de los datos de entrenamiento web a gran escala.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero `NOTICE` del repositorio para conocer las obligaciones de atribucion de la conversion.
- El recuento de parametros de la metadata de Hugging Face no esta verificado; las cifras de esta ficha provienen de la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Model card del modelo base (commit referenciado): https://huggingface.co/google/gemma-4-E4B/blob/11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd/README.md
- Guia de ejecucion de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-e4b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
