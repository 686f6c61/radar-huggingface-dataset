# Xylolabs/gemma-4-E4B-MLX-6bit

## Resumen
Gemma-4-E4B-MLX-6bit es una cuantizacion de 6 bits del modelo google/gemma-4-E4B, desarrollada por Xylolabs mediante una tecnica propia de cuantizacion denominada Full-Hessian Block-OBS combinada con Intra-Block GPTQ. El resultado es un modelo de generacion de texto empaquetado en formato MLX, pensado para ejecutarse de forma eficiente en hardware Apple Silicon a traves de la libreria mlx-lm. Con 7.463.013.376 parametros reales y un repositorio de 6,4 GB, ofrece un compromiso entre tamano y fidelidad respecto al modelo original en BF16.

El modelo base, Gemma 4 E4B, pertenece a la familia Gemma 4 de Google DeepMind, una familia multimodal que procesa texto e imagen (con audio nativo en las variantes E2B, E4B y 12B) y genera texto. Los modelos pequenos de la familia, como el E4B, incorporan una ventana de contexto de 128K tokens y soporte para mas de 140 idiomas. Esta version cuantizada conserva la licencia Apache 2.0 del modelo original.

La relevancia de esta ficha radica en que permite desplegar un modelo de la familia Gemma 4 en equipos con memoria unificada limitada (portatiles y estaciones Mac) manteniendo una calidad cercana al BF16: la divergencia KL frente a la referencia es de 0,008834 en WikiText-2 y la coincidencia top-1 del 95,50%, con una comprobacion de respuestas correctas de 7 sobre 7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal (familia Gemma 4; arquitectura exacta del E4B no detallada en la informacion disponible) |
| Parametros totales | 7.463.013.376 |
| Parametros activos | no disponible (no se especifica si el E4B es MoE o denso) |
| Longitud de contexto | 128K tokens (modelos pequenos de Gemma 4, segun model card del autor) |
| Tipos de cuantizacion | 6 bits (mixta: 6-bit y 8-bit por grupo de capas, group_size=64) |
| Idiomas soportados | mas de 140 idiomas (familia Gemma 4); lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento
El modelo base Gemma 4 E4B es un transformer multimodal que procesa texto e imagen con soporte de relacion de aspecto y resolucion variable, ademas de audio nativo en las variantes E2B, E4B y 12B. La familia combina arquitecturas densas y de mezcla de expertos (MoE) segun el tamano; la model card del autor no detalla a que variante corresponde el E4B. Gemma 4 incorpora modos de razonamiento configurables mediante etiquetas think, soporte nativo del rol system y mejoras en capacidades de codigo y agenticas con function calling nativo.

Esta version concreta no reentrena el modelo: aplica una cuantizacion post-entrenamiento. El autor describe el metodo como Full-Hessian Block-OBS de dos pasadas con reconstruccion por bloques, combinado con Intra-Block GPTQ, y emplea un mapa de precision por grupos de capas. Las proyecciones de atencion (q, k, v, o), las proyecciones por capa (per_layer_model_projection, per_layer_input_gate, per_layer_projection) y los embeddings con lm_head atado se mantienen en 8 bits afines con group_size=64; las proyecciones MLP (gate, up, down) y embed_tokens_per_layer se cuantizan a 6 bits con group_size=64 aplicando recorte L2-MSE y ALS. Los pesos de RMSNorm y layer_scalar se conservan en BF16. La evaluacion se realizo nativamente en mlx-lm contra la referencia BF16 exacta (control de auto-KL de 0,000000, bos=2).

## Capacidades
- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think) heredados de Gemma 4.
- Procesamiento multimodal de texto e imagen con soporte de relacion de aspecto y resolucion variable; audio nativo en la variante E4B.
- Capacidades de codigo y matematicas mejoradas respecto a generaciones anteriores de la familia.
- Soporte nativo de function calling y tool calling, orientado a flujos agenticos y razonamiento multi-paso.
- Soporte multilingue en mas de 140 idiomas.
- Soporte nativo del rol system para conversaciones estructuradas y controlables.
- Ejecucion local en Apple Silicon mediante mlx-lm.

## Casos de uso
- Asistente local en portatiles Mac: con 6,4 GB de pesos en formato MLX, el modelo cabe en equipos con memoria unificada moderada y permite conversaciones multi-turno con contexto de hasta 128K tokens sin conexion a la nube.
- Generacion de codigo en flujos de desarrollo: el soporte nativo de function calling permite integrarlo en pipelines que invocan herramientas, linters o APIs de CI/CD para tareas de refactorizacion y autocompletado.
- Agentes autonomos de escritorio: el razonamiento multi-paso y las etiquetas think permiten construir agentes que planifican y ejecutan tareas encadenando llamadas a herramientas en local.
- Analisis de documentos e imagenes: la capacidad multimodal de entrada de imagen con resolucion variable sirve para extraer informacion de capturas, diagramas o formularios.
- Atencion al cliente automatizada: la ventana de 128K tokens y el soporte del rol system permiten mantener contexto extenso de conversacion y politicas de negocio en un mismo prompt.
- Traduccion y procesamiento multilingue: con mas de 140 idiomas, es adecuado para tareas de traduccion, resumen y clasificacion de contenido en multiples lenguas.
- Prototipado e investigacion en local: al ser una cuantizacion de 6 bits con divergencia KL baja frente a BF16, permite experimentar con un modelo cercano al original sin necesidad de GPU dedicada.

## Benchmarks y rendimiento
Metricas de fidelidad de la cuantizacion medidas en mlx-lm contra la referencia BF16, sobre WikiText-2 (80x512) y prosa reservada (40x512):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Comprobacion de respuestas |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,400 | 0,008834 | 95,50% | 0,007882 | 95,87% | 7/7 |
| Xylolabs MLX 8-bit | 7,930 | 0,007998 | 95,64% | 0,007503 | 95,92% | no disponible |
| Xylolabs MLX 4-bit | 5,282 | 0,029642 | 92,34% | 0,023972 | 93,23% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria estimada: aproximadamente 6,4 GB para los pesos en 6 bits, mas overhead de ejecucion y cache KV; con contexto de 128K la cache KV incrementa notablemente el consumo.
- Hardware objetivo: Apple Silicon (M-series) con memoria unificada; la libreria mlx esta optimizada para estos chips.
- GPU dedicadas (A100, H100, RTX 4090): no es el objetivo de este formato; para CUDA conviene usar los pesos originales o cuantizaciones GGUF/AWQ.
- Cabe en GPU de consumo Apple: si, en equipos con al menos 8-16 GB de memoria unificada segun longitud de contexto.
- Despliegue: mlx-lm (comando `mlx_lm.generate`); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan indicadas para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-E4B-MLX-6bit | 7,46B | 128K | MLX safetensors | apache-2.0 | KL 0,008834; top-1 95,50% |
| Xylolabs gemma-4-E4B-MLX-8bit | no disponible | 128K | MLX safetensors | apache-2.0 | Mayor tamano (7,93 GB), KL 0,007998 |
| Xylolabs gemma-4-E4B-MLX-4bit | no disponible | 128K | MLX safetensors | apache-2.0 | Menor tamano (5,28 GB), KL 0,029642 |
| google/gemma-4-E4B (BF16) | no disponible | 128K | safetensors | apache-2.0 | Referencia de maxima fidelidad |

## Limitaciones y advertencias
- La cuantizacion introduce perdida de fidelidad respecto a BF16; aunque la KL es baja, tareas sensibles a precision pueden degradarse.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de veracidad para esta cuantizacion.
- Sesgos: no se documentan sesgos concretos en la informacion disponible; se heredan los del modelo base Gemma 4.
- Idiomas: aunque la familia soporta mas de 140 idiomas, el rendimiento por idioma no esta detallado y puede variar.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base google/gemma-4-E4B.
- Formato MLX limita el despliegue a ecosistema Apple; no es directamente compatible con CUDA ni con motores como vLLM o TGI.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion limitado.
- El consumo de memoria crece con el contexto; usar 128K tokens exige hardware con memoria unificada amplia.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Benchmarks: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-6bit/blob/main/BENCHMARKS.md
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
