# Xylolabs/gemma-4-E4B-MLX-8bit

## Resumen

`Xylolabs/gemma-4-E4B-MLX-8bit` es una cuantizacion en 8 bits del modelo `google/gemma-4-E4B` de Google DeepMind, convertida y empaquetada en formato MLX por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo original pertenece a la familia Gemma 4, una gama de modelos abiertos multimodales que cubre desde dispositivos moviles hasta estaciones de trabajo, con variantes densas y MoE.

El modelo base E4B es una variante densa de 4,5B de parametros efectivos (8B contando embeddings), con 42 capas, ventana de contexto de 128K tokens y soporte nativo de texto, imagen, video y audio. Esta version concreta es solo de texto, cuantizada a 8 bits, con un tamano de repositorio de 8,0 GB.

Su relevancia radica en que permite ejecutar un modelo de la familia Gemma 4 con calidad cercana a BF16 (KL de 0,007654 frente a los pesos BF16 en WikiText-2) en equipos Apple con memoria unificada, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local + atencion global), Gemma 4 |
| Parametros totales | 4,5B efectivos (8B con embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | 8-bit (MLX); existe tambien una variante 4-bit del mismo autor |
| Idiomas soportados | No disponible en la model card de esta ficha; el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (8-bit) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B emplea una arquitectura transformer densa con un mecanismo de atencion hibrido que intercala capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global completa, garantizando que la ultima capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. El modelo tiene 42 capas y una ventana de contexto de 128K tokens.

La familia Gemma 4 se publica en variantes preentrenadas e instruidas, con soporte multimodal nativo (texto, imagen, video y audio en los modelos E2B, E4B y 12B) y modos de razonamiento configurables. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Esta version de Xylolabs es una conversion a MLX y cuantizacion a 8 bits de los pesos del modelo base; no se ha reentrenado.

## Capacidades

- Generacion de texto en modo solo texto (esta version MLX no incluye las capacidades multimodales del modelo base).
- Razonamiento con modos de pensamiento configurables (etiquetas think), heredado del modelo base.
- Generacion de codigo y matematicas, segun las capacidades declaradas de la familia Gemma 4.
- Soporte nativo de function calling y capacidades agenticas, segun la model card del modelo base.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues del modelo base (mas de 140 idiomas), aunque no verificadas en esta cuantizacion concreta.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente de codigo en local en un Mac: el modelo puede generar y explicar codigo en un entorno sin conexion usando `mlx-lm`, aprovechando los 128K tokens de contexto para incluir ficheros completos o varios modulos en el prompt.
- Razonamiento multi-paso con modo de pensamiento: para tareas de analisis o resolucion de problemas donde se requiere una cadena de razonamiento explicita, se activa el modo de pensamiento configurable del modelo base.
- Agentes autonomos con function calling: el soporte nativo de llamadas a funciones permite integrar el modelo en flujos agenticos que invocan herramientas locales (ficheros, shell, APIs) desde un portatil Apple.
- Procesamiento de documentos largos: con 128K tokens de contexto, el modelo puede resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo extensas.
- Prototipado de aplicaciones de IA generativa en Apple Silicon: al estar en formato MLX con 8 bits, permite iterar rapidamente en desarrollo local sin depender de GPU dedicadas ni servicios en la nube.
- Atencion al cliente o chatbots internos con contexto largo: el modelo puede mantener conversaciones multi-turno con historial extenso y rol de sistema estructurado, aunque para produccion en servidor convendria evaluar la variante BF16 o un despliegue con vLLM.
- Traduccion y generacion multilingue: el modelo base declara soporte en mas de 140 idiomas, adecuado para tareas de traduccion o redaccion en varios idiomas en local.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la cuantizacion 8-bit con los pesos BF16 del modelo en MLX usando WikiText-2:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,930 GB | 0,007654 | 96,127% | 0,007133 | 96,196% | 6/7 |
| Xylolabs MLX 4-bit | 5,282237 GB | 0,026612 | 93,049% | 0,022053 | 93,833% | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 8 GB para los pesos en 8 bits, mas overhead de contexto KV; con 128K tokens de contexto el consumo adicional puede ser significativo.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es compatible con CUDA ni con GPUs NVIDIA de forma nativa.
- Cabe en Mac con 16 GB de memoria unificada para contextos moderados; para contextos largos se recomienda 24 GB o mas.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 segun la model card), con el comando `mlx_lm.generate`. No aplica vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-MLX-8bit | 4,5B efectivos (8B con embeddings) | 128K | MLX 8-bit | Apache 2.0 | Solo texto, para Apple Silicon |
| Xylolabs/gemma-4-E4B-MLX-4bit | 4,5B efectivos (8B con embeddings) | 128K | MLX 4-bit | Apache 2.0 | Menor tamano (5,28 GB), mayor divergencia KL (0,026612) |
| google/gemma-4-E4B | 4,5B efectivos (8B con embeddings) | 128K | safetensors BF16 | Apache 2.0 | Modelo base multimodal (texto, imagen, video, audio) |

## Limitaciones y advertencias

- Esta cuantizacion es solo de texto: pierde las capacidades multimodales (imagen, video, audio) del modelo base.
- La cuantizacion a 8 bits introduce una divergencia pequena pero medible frente a BF16 (KL de 0,007654 en WikiText-2); en tareas sensibles a precision puede ser relevante.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente usable en servidores con GPU NVIDIA.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad para esta cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; heredados del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE del repositorio y la licencia del modelo base.
- El recuento de parametros de la model card no esta verificado y no debe usarse para inferir el tamano de pesos o VRAM.
- No se dispone de informacion sobre el rendimiento en idiomas distintos del ingles para esta cuantizacion concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/gemma-4-e4b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
