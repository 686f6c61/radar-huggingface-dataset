# Xylolabs/gemma-4-26B-A4B-MLX-4bit

## Resumen

Xylolabs/gemma-4-26B-A4B-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo google/gemma-4-26B-A4B, desarrollado originalmente por Google DeepMind. Se trata de un modelo multimodal de arquitectura Mixture-of-Experts (MoE) con 26B parametros totales y 4B activos, disenado para tareas de generacion de texto, codigo, razonamiento y comprension de imagen (pipeline image-text-to-text). La version de Xylolabs adapta los pesos originales para su ejecucion con la libreria mlx-lm de Apple Silicon, reduciendo el tamano del repositorio a 14,5 GB.

El modelo resuelve el problema de desplegar un MoE de 26B en equipos con memoria unificada limitada (Mac Studio con 36 GB o superiores), manteniendo una fidelidad alta respecto a los pesos BF16 originales: la model card reporta una divergencia KL media de 0,0297 y una coincidencia top-1 del 92,5% frente al modelo base. Su relevancia actual radica en que permite inferencia local de un modelo multimodal de ultima generacion con soporte de razonamiento configurable, function calling y contexto de 32K (segun la tabla de hardware de la model card) en hardware de consumo profesional.

La ficha se centra en la variante cuantizada de Xylolabs; los datos de arquitectura, entrenamiento y capacidades provienen de la model card del modelo base google/gemma-4-26B-A4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal; detalles de capas y atencion no disponibles |
| Parametros totales | 26B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 4B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card (el modelo base Gemma 4 declara hasta 256K en tamaño medio) |
| Tipos de cuantizacion | 4-bit (esta variante); existe variante 8-bit de Xylolabs |
| Idiomas soportados | Mas de 140 idiomas segun la model card del modelo base; no detallados por idioma en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (libreria mlx-lm 0.32.2) |

Nota: el repositorio ocupa 14,5 GB. La model card indica explicitamente que el recuento de parametros no esta verificado.

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B emplea una arquitectura Mixture-of-Experts multimodal que procesa entrada de texto e imagen (con soporte adicional de video, y audio nativo en los modelos E2B, E4B y 12B de la familia) y genera salida de texto. Incluye modos de razonamiento configurables y soporte nativo del rol `system`. La familia Gemma 4 combina variantes densas y MoE; el 26B-A4B pertenece a las variantes MoE, lo que explica la relacion 26B totales / 4B activos.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en la informacion proporcionada. La model card del modelo base menciona mejoras en capacidades de codigo y agenticas, ademas de function calling nativo, pero no detalla el procedimiento de entrenamiento.

La contribucion de Xylolabs es la conversion de los pesos de Transformers BF16 a formato MLX y su cuantizacion a 4 bits, con validacion de fidelidad mediante metricas KL y coincidencia top-1 sobre tres conjuntos (WikiText-2, chat sin procesar y texto reservado). Se menciona una actualizacion de los pesos el 2026-12-02.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think, segun la model card del modelo base).
- Comprension de imagen con soporte de relacion de aspecto y resolucion variable (pipeline image-text-to-text).
- Generacion de codigo y capacidades agenticas, con function calling nativo.
- Soporte multimilingue en mas de 140 idiomas.
- Soporte nativo del rol `system` para instrucciones estructuradas.
- Capacidades de agentes y razonamiento multi-paso derivadas del soporte de function calling.
- No se confirma soporte de video o audio en esta variante concreta; el modelo base menciona video entre las modalidades y audio solo en variantes E2B, E4B y 12B.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con referencias a imagenes adjuntas (por ejemplo, capturas de error o fotos de producto) gracias al pipeline image-text-to-text y al contexto de 32K.
- Generacion de codigo asistida en local: con soporte de function calling y licencia Apache 2.0, puede integrarse en flujos de desarrollo sobre macOS para autocompletar, revisar y refactorizar codigo sin enviar datos a la nube.
- Agentes automatizados de escritorio: el soporte de funcion calling y rol `system` permite orquestar herramientas locales (scripts, APIs) en un Mac Studio, ejecutando un MoE de 26B con solo 4B parametros activos por token.
- Analisis de documentos con imagenes: extraccion y resumen de informacion de capturas, diagramas o formularios dentro de un pipeline batch en equipos con memoria unificada de 36 GB o superior.
- Prototipado de investigacion en IA multimodal: evaluacion de razonamiento y vision en entornos Apple Silicon sin acceso a GPU CUDA, gracias a la cuantizacion 4-bit (14,5 GB).
- Aplicaciones multilingues de soporte y traduccion: mas de 140 idiomas permiten desplegar un asistente traduccion/redaccion con un unico checkpoint local.
- Asistente educativo con imagenes: resolucion de problemas a partir de fotos de enunciados, combinando razonamiento en modo pensamiento y contexto de 32K.

## Benchmarks y rendimiento

La model card de Xylolabs reporta metricas de fidelidad frente a los pesos BF16 de Transformers:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat sin procesar KL | Top-1 | Texto reservado KL | Top-1 | KL media | Top-1 media | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 14,468 GB | 0,030878 | 92,902% | 0,026823 | 92,961% | 0,031417 | 91,686% | 0,029706 | 92,516% | 6/7 |
| Xylolabs MLX 8-bit | 26,811 GB | 0,004689 | 97,373% | 0,004118 | 97,098% | 0,003810 | 97,255% | 0,004206 | 97,242% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) del modelo base en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,5 GB de pesos en 4 bits; con KV cache y overhead de MLX se recomienda memoria unificada de 36 GB o superior segun la tabla de la model card.
- GPU recomendadas: Apple Silicon con memoria unificada (Mac Studio M5 Max de 32 nucleos GPU con 36 GB; configuraciones superiores soportan tambien la variante 8-bit de 26,8 GB). No hay soporte de CUDA para MLX; para GPU NVIDIA seria necesario convertir a otro formato.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada de 36 GB o mas (Mac Studio confirmado en la model card). No hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: mlx-lm 0.32.2 (`mlx_lm.generate --model Xylolabs/gemma-4-26B-A4B-MLX-4bit --prompt ...`). No se mencionan vLLM, llama.cpp, Ollama, TGI u otros backends para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-MLX-4bit | 26B totales / 4B activos (sin verificar) | 32K (segun model card) | MLX safetensors 4-bit, 14,5 GB | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-26B-A4B-MLX-8bit | 26B totales / 4B activos (sin verificar) | 32K (segun model card) | MLX safetensors 8-bit, 26,8 GB | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B | 26B totales / 4B activos (sin verificar) | Hasta 256K (modelo base de tamaño medio) | Transformers BF16 (safetensors) | Apache 2.0 | Google DeepMind / Hugging Face |

No se han identificado comparativas cuantitativas con otros modelos MoE de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de fidelidad respecto a BF16: KL media de 0,0297 y coincidencia top-1 del 92,5%, frente a 0,0042 y 97,2% en la variante 8-bit.
- El recuento de parametros no esta verificado segun la propia model card.
- El modelo esta restringido a MLX (Apple Silicon); no es directamente ejecutable con vLLM, llama.cpp u Ollama.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base presenta modo de razonamiento configurable pero no se documentan tasas de alucinacion.
- La model card del modelo base senala audio solo en variantes E2B, E4B y 12B; esta variante 26B A4B no declara audio.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo base (Gemma 4) tambien se distribuye bajo Apache 2.0 segun la model card; verificar los terminos completos de Gemma 4 License.
- La longitud de contexto de 32K en la tabla de hardware podria ser una recomendacion practica y no el limite del modelo; contrastar con la model card del modelo base antes de disenar despliegues de contexto largo.
- Sesgos conocidos: no documentados en la informacion disponible; aplicar las precauciones habituales de modelos entrenados con datos web.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Variante 8-bit de Xylolabs: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-8bit
- Guia de ejecucion de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
