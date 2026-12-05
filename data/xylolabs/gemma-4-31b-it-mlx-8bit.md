# Xylolabs/gemma-4-31B-it-MLX-8bit

## Resumen

Gemma 4 31B IT MLX 8-bit es una conversión cuantizada a 8 bits del modelo google/gemma-4-31B-it, publicada por Xylolabs para su ejecución con la librería MLX en hardware Apple Silicon. El modelo base es un transformer denso de 31 mil millones de parámetros desarrollado por Google DeepMind, instruction-tuned, con soporte multimodal de entrada (texto e imagen) y una ventana de contexto de hasta 256K tokens. Esta versión concreta elimina la torre de visión y conserva únicamente los pesos de texto, por lo que no procesa imágenes.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 31B en un Mac con memoria unificada, algo imposible con los pesos en BF16 (que rondarían los 61 GB). Con cuantización de 8 bits el repositorio ocupa 32,6 GB, y la model card documenta una divergencia KL media de 0,003032 frente a los pesos BF16 con un 98,36% de acuerdo top-1, lo que indica una degradación muy baja respecto al original.

El modelo hereda las capacidades del Gemma 4 31B: razonamiento con modos de pensamiento configurables, generación de código, soporte nativo de function calling y system prompt, y cobertura multilingüe de más de 140 idiomas. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4), conversion MLX |
| Parametros totales | 30.697.345.280 (30,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens (segun hardware; 73K-256K en la tabla del autor) |
| Tipos de cuantizacion | 8-bit (esta version); el autor publica tambien una variante 4-bit |
| Idiomas soportados | Mas de 140 idiomas (segun model card upstream); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-lm 0.32.2 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4, que combina variantes densas y Mixture-of-Experts; el 31B es la variante densa de mayor tamano de la familia. Procesa texto e imagen de entrada (con soporte de audio solo en E2B, E4B y 12B) y genera texto. Incorpora modos de pensamiento configurables y soporte nativo del rol `system`. Esta conversión de Xylolabs omite la torre de visión, de modo que solo conserva el camino de texto.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; la model card upstream remite al informe técnico arXiv:2607.02770. La innovación técnica de esta publicación es la propia cuantización: conversión de pesos a MLX y cuantización a 8 bits, con evaluación de fidelidad mediante divergencia KL y acuerdo top-1 sobre conversaciones en inglés y coreano usando la plantilla de chat del modelo.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Generacion de codigo y tareas de programacion, con mejoras notables en benchmarks de codigo segun la model card upstream.
- Matematicas y razonamiento multi-paso.
- Function calling / tool calling nativo, orientado a agentes autonomos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues en mas de 140 idiomas.
- Entrada de imagen en el modelo base; no disponible en esta conversion MLX (torre de vision omitida).
- Conversaciones multi-turno con contexto de hasta 256K tokens segun memoria disponible.

## Casos de uso

- Asistente de desarrollo local en Mac: ejecutar `mlx_lm.chat` con el modelo 8-bit en un Mac Studio de 64 GB o mas permite un asistente de codigo privado, sin enviar codigo a servicios externos, con contexto de hasta 149K tokens en 64 GB.
- Analisis de repositorios completos: con 256K tokens de contexto en equipos de 96 GB o mas, el modelo puede ingerir varios ficheros de un proyecto y responder preguntas de arquitectura o refactorizacion en una sola pasada.
- Atencion al cliente automatizada: la ventana de contexto larga y el soporte multilingue permiten gestionar conversaciones multi-turno con historial extenso y usuarios en distintos idiomas.
- Agentes con herramientas: el function calling nativo permite construir agentes que consulten APIs, ejecuten busquedas o manipulen ficheros en flujos multi-paso, ejecutados en local.
- Generacion de codigo en pipelines: integrable mediante mlx-lm en scripts de CI o pre-commit para revision y generacion de parches, con la ventaja de no requerir GPU dedicada.
- Procesamiento de documentacion tecnica: resumen y extraccion de informacion de manuales o normativas largas aprovechando el contexto extendido, en un equipo de sobremesa.
- Prototipado de investigacion en Apple Silicon: la fidelidad documentada frente a BF16 (KL 0,003032, top-1 98,36%) permite usar esta version como sustituto practico del modelo completo en experimentos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K). Si documenta metricas de fidelidad de la cuantizacion frente a los pesos BF16 del modelo base, sobre conversaciones en ingles y coreano con la plantilla de chat:

| Version | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 4-bit | 17,974 GB | 0,061549 | 92,135% |
| Xylolabs MLX 8-bit | 32,617 GB | 0,003032 | 98,360% |
| lmstudio-community MLX 4-bit | 17,269 GB | 0,097658 | 90,147% |
| lmstudio-community MLX 8-bit | 32,617 GB | 0,003231 | 98,484% |
| mlx-community MLX 4-bit | 17,269 GB | 0,097116 | 90,234% |
| mlx-community MLX 8-bit | 32,617 GB | 0,003032 | 98,360% |
| Unsloth MLX 4-bit | 23,272 GB | 0,052122 | 93,042% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 32,62 GB para los pesos 8-bit; la tabla del autor indica contextos maximos segun memoria total del equipo.
- Mac Studio M5 Max (40 nucleos GPU) con 64 GB: contexto de hasta 149K tokens.
- Mac Studio M5 Ultra con 96 GB o mas, o M5 Max con 128 GB: contexto completo de 256K tokens.
- Para 4-bit (17,97 GB): M5 Max de 32 GB alcanza 73K de contexto; con 48 GB llega a 181K.
- No cabe en GPUs consumer tipo RTX 4090 (24 GB) en esta cuantizacion; requeriria la variante 4-bit y aun asi quedaria justa con contexto largo.
- Despliegue: exclusivamente MLX (`mlx-lm==0.32.2`) mediante `mlx_lm.generate` y `mlx_lm.chat`. No hay pesos GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI en esta publicacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-it MLX 8-bit | 30,7B | 256K | 8-bit MLX | Apache 2.0 | Hugging Face |
| mlx-community gemma-4-31B-it MLX 8-bit | 30,7B | 256K | 8-bit MLX | Apache 2.0 | Hugging Face |
| lmstudio-community gemma-4-31B-it MLX 8-bit | 30,7B | 256K | 8-bit MLX | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-31B-it MLX 4-bit | 30,7B | 256K | 4-bit MLX | Apache 2.0 | Hugging Face |

Las tres conversiones 8-bit evaluadas presentan fidelidad practicamente identica (KL entre 0,003032 y 0,003231; top-1 entre 98,360% y 98,484%). La diferencia relevante aparece en 4-bit, donde la version de Unsloth (23,27 GB) supera en fidelidad a las de 17-18 GB, a costa de mayor tamano.

## Limitaciones y advertencias

- Sin vision: la torre de vision fue omitida, por lo que no procesa imagenes pese a que el modelo base es multimodal.
- Solo MLX: requiere hardware Apple Silicon y mlx-lm 0.32.2; no es desplegable en CUDA ni en entornos x86 sin conversion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad en la informacion disponible.
- Sesgos: no se detallan sesgos conocidos en la informacion proporcionada; deben asumirse los del modelo base.
- La cuantizacion 8-bit introduce una degradacion pequena pero no nula (KL 0,003032, top-1 98,36%).
- El contexto maximo depende estrictamente de la memoria del equipo; en configuraciones de 64 GB se limita a 149K tokens.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE por los terminos de la conversion.
- Modelo con pocas descargas (173) y sin likes en el momento de la consulta: menor validacion comunitaria que las conversiones de mlx-community o lmstudio-community.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Model card upstream (commit fijado): https://huggingface.co/google/gemma-4-31B-it/blob/842da3794eaa0b77d5f08bae87a17459d91ff475/README.md
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
