# Xylolabs/gemma-4-E4B-MLX-8bit

## Resumen

Xylolabs/gemma-4-E4B-MLX-8bit es una cuantizacion en 8 bits, en formato MLX, del modelo google/gemma-4-E4B de Google DeepMind, preparada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. Se trata de una conversion de los pesos de texto del modelo base, con las torres de vision y audio omitidas, por lo que la variante distribuida en este repositorio es exclusivamente de generacion de texto.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y MoE, soporta hasta 128K tokens de contexto en los modelos pequenos (E2B y E4B) y mantiene soporte multilingue en mas de 140 idiomas. La version E4B tiene 4.5B parametros efectivos (8B incluyendo embeddings) y 42 capas, con una ventana de atencion deslizante de 512 tokens intercalada con capas de atencion global.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada de 7.930 GB para ejecutar Gemma 4 E4B en Macs con `mlx-lm`, con una perdida de fidelidad medida frente a los pesos BF16 originales (KL de 0.007654 en WikiText-2 y 96.127% de acuerdo top-1). Es una opcion practica para desarrolladores que quieren inferencia local en Apple Silicon sin renunciar a la mayor parte de la precision del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window de 512 tokens intercalada con atencion global) y p-RoPE en capas globales |
| Parametros totales | 4.5B efectivos (8B con embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | 8-bit (MLX); existe tambien una variante 4-bit del mismo autor |
| Idiomas soportados | Mas de 140 idiomas (segun el modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B emplea un transformer denso de 42 capas con un vocabulario de 262K tokens y una ventana de contexto de 128K. Su mecanismo de atencion es hibrido: intercala capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global, garantizando que la ultima capa sea siempre global. Las capas globales usan Keys y Values unificados y Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. El modelo base es multimodal (texto, imagen y audio en E4B), pero esta conversion MLX omite las torres de vision y audio.

Los detalles concretos del entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card del modelo base menciona que la familia Gemma 4 incluye variantes preentrenadas e instruction-tuned, con modos de razonamiento configurables (etiquetas think) y soporte nativo del rol `system` en el prompt. La conversion de Xylolabs se limita a transformar los pesos a MLX y cuantizarlos a 8 bits, documentando la fidelidad resultante frente a los pesos BF16.

## Capacidades

- Generacion de texto en mas de 140 idiomas.
- Razonamiento con modos de pensamiento configurables (etiquetas think en el modelo base).
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores de Gemma.
- Soporte nativo de function calling y tool calling.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multimodales (imagen y audio) en el modelo base, aunque no en esta conversion MLX, que solo incluye los pesos de texto.
- Ventana de contexto de 128K tokens para tareas de contexto largo.

## Casos de uso

- Inferencia local en Macs con Apple Silicon: el formato MLX y la cuantizacion a 8 bits permiten ejecutar el modelo con `mlx-lm` en equipos con memoria unificada, sin necesidad de GPU dedicada, manteniendo un 96.127% de acuerdo top-1 con los pesos BF16.
- Asistentes de codigo en el portatil: con soporte de function calling y 128K de contexto, el modelo puede integrarse en editores y flujos de desarrollo local para autocompletado, explicacion de codigo y generacion de tests.
- Procesamiento de documentos largos: la ventana de 128K tokens permite resumir, extraer informacion y responder preguntas sobre contratos, informes o articulos extensos sin trocear el contenido.
- Agentes autonomos de varios pasos: el soporte de tool calling y el rol `system` permiten construir agentes que encadenan llamadas a herramientas y mantienen instrucciones persistentes.
- Atencion al cliente multilingue: el soporte de mas de 140 idiomas y el contexto largo facilitan conversaciones multi-turno con historial extenso en distintos idiomas.
- Prototipado de aplicaciones de texto en local: ideal para desarrolladores que quieren validar prompts y flujos antes de desplegar en servidores, gracias a la instalacion sencilla con `pip install mlx-lm` y un unico comando de generacion.
- Clasificacion y extraccion de informacion: el modelo puede usarse para etiquetar textos, extraer entidades o generar resumenes estructurados en pipelines locales sin enviar datos a la nube.

## Benchmarks y rendimiento

Los unicos datos de benchmarks disponibles son los de fidelidad de la cuantizacion frente a los pesos MLX BF16 del modelo base, medidos con WikiText-2 y un conjunto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7.930 GB | 0.007654 | 96.127% | 0.007133 | 96.196% | 6/7 |
| Xylolabs MLX 4-bit | 5.282237 GB | 0.026612 | 93.049% | 0.022053 | 93.833% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 8.0 GB y el archivo cuantizado 8-bit pesa 7.930 GB; se necesita memoria unificada suficiente para cargar los pesos mas el overhead de inferencia (contexto KV, buffers), por lo que se recomienda al menos 12-16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3 y M4) con memoria unificada; la libreria `mlx-lm` esta disenada para Mac.
- Cabe en consumer GPU: si, en Macs con memoria unificada de 16 GB o superior; no esta pensado para GPUs NVIDIA, ya que el formato es MLX.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 indicada en la model card), con el comando `mlx_lm.generate --model Xylolabs/gemma-4-E4B-MLX-8bit --prompt "..."`. No se mencionan otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano en disco |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-MLX-8bit | 4.5B efectivos (8B con embeddings) | 128K | MLX 8-bit | Apache 2.0 | 7.930 GB |
| Xylolabs/gemma-4-E4B-MLX-4bit | 4.5B efectivos (8B con embeddings) | 128K | MLX 4-bit | Apache 2.0 | 5.282 GB |
| google/gemma-4-E4B (BF16) | 4.5B efectivos (8B con embeddings) | 128K | Safetensors BF16 | Apache 2.0 | no disponible |

La comparativa se limita a las variantes del mismo modelo base disponibles en la informacion. La version 8-bit ofrece mayor fidelidad (KL 0.007654 frente a 0.026612 en 4-bit) a cambio de un mayor tamano en disco (7.930 GB frente a 5.282 GB). No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La conversion omite las torres de vision y audio del modelo base, por lo que no puede procesar imagenes ni audio; solo genera texto.
- La cuantizacion introduce una perdida de fidelidad medible: 96.127% de acuerdo top-1 con los pesos BF16 en WikiText-2, lo que puede afectar a tareas sensibles a pequenas diferencias de probabilidad.
- El formato MLX solo es compatible con hardware Apple Silicon y la libreria `mlx-lm`; no es portable a GPUs NVIDIA ni a otros ecosistemas de inferencia sin reconversion.
- El modelo base puede presentar sesgos y riesgo de alucinacion; no se han publicado evaluaciones especificas de sesgos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los avisos del modelo base de Google y el archivo NOTICE incluido en el repositorio.
- No se han publicado resultados de benchmarks de tareas en la informacion disponible, por lo que el rendimiento en razonamiento, codigo o matematicas no puede verificarse con datos de esta ficha.
- El recuento de descargas es bajo (195) y el modelo no tiene likes, lo que sugiere una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
