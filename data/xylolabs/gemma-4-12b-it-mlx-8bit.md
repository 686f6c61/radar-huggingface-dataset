# Xylolabs/gemma-4-12B-it-MLX-8bit

## Resumen

`Xylolabs/gemma-4-12B-it-MLX-8bit` es la version cuantizada a 8 bits en formato MLX del modelo `google/gemma-4-12B-it`, publicado por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. No es un modelo entrenado desde cero, sino una conversion y cuantizacion de los pesos oficiales de Google DeepMind, orientada a ejecucion local en Mac con memoria unificada.

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que incluye variantes densas y MoE en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B). La variante 12B es multimodal (texto, imagen, video y audio de forma nativa, sin encoders separados) y soporta ventanas de contexto de hasta 256K tokens en los modelos medianos, con soporte de mas de 140 idiomas y modos de razonamiento configurables.

Su relevancia practica es que permite ejecutar un modelo de 12B con capacidades multimodales y de razonamiento en un portatil Apple con 16-32 GB de memoria unificada, con una perdida de fidelidad medida frente a los pesos BF16 (KL de 0.29 sobre WikiText-2 y 89.66% de coincidencia top-1 en modo chat). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificado (encoder-free), variante densa del base 12B; familia Gemma 4 con variantes densas y MoE |
| Parametros totales | 12B (segun nombre del modelo base; no verificado en el repo) |
| Parametros activos | no disponible (la variante 12B es densa; la MoE de la familia es 26B A4B) |
| Longitud de contexto | hasta 256K tokens en los modelos medianos de la familia Gemma 4 (dato de la model card del base) |
| Tipos de cuantizacion | 8-bit (este repo); la familia de conversiones de Xylolabs publica tambien 6-bit, 4-bit y 3-bit |
| Idiomas soportados | mas de 140 idiomas (dato de la model card del base); no disponible el detalle por idioma en este repo |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Gemma 4 con arquitectura unificada y sin encoders externos: procesa texto, imagen (con soporte de aspect ratio y resolucion variables), video y audio de forma nativa en el mismo modelo. La familia Gemma 4 combina variantes densas y Mixture-of-Experts; la variante 12B es densa. Incluye modos de razonamiento configurables (etiquetas think), soporte nativo del rol `system` en el chat template y function calling nativo.

Los detalles de entrenamiento del base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card remite al informe tecnico en arXiv:2607.02770. Lo que si documenta este repo es el proceso de conversion: Xylolabs convirtio los pesos de `google/gemma-4-12B-it` a MLX y los cuantizo a 8 bits, con evaluacion de fidelidad frente a los pesos BF16 del mismo modelo en `mlx-lm`. Los resultados de esa evaluacion (KL y coincidencia top-1 sobre WikiText-2, modo chat y conjunto held-out) se recogen en la seccion de benchmarks.

## Capacidades

- Generacion de texto conversacional con chat template y rol `system` nativo.
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprension multimodal nativa: texto, imagen, video y audio (heredada del base 12B; la model card de este repo indica que los pesos son text-only para `mlx-lm`, por lo que la parte multimodal puede no estar operativa en esta conversion).
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores de Gemma.
- Function calling / tool calling nativo en el modelo base.
- Soporte multilingue en mas de 140 idiomas.
- Contexto largo de hasta 256K tokens (segun la model card del base).

## Casos de uso

- Asistente local en Mac: ejecucion de un chatbot conversacional de 12B con `mlx_lm.chat` en un portatil Apple Silicon con 16 GB o mas de memoria unificada, sin dependencia de la nube.
- Generacion de codigo en local: el modelo base incorpora mejoras en benchmarks de codigo y function calling, adecuado para autocompletado y refactorizacion asistida en entornos sin conexion.
- Razonamiento multi-paso con modo think: tareas de analisis y planificacion donde el modelo puede activar su modo de razonamiento configurable antes de responder.
- Procesamiento de documentos largos: la ventana de hasta 256K tokens del base permite resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada.
- Atencion al cliente multilingue: cobertura de mas de 140 idiomas con soporte de conversaciones multi-turno estructuradas mediante el rol `system`.
- Agentes autonomos con herramientas: el function calling nativo del base permite integrar el modelo en bucles de agente que invocan APIs o ejecutan acciones.
- Prototipado e investigacion en Apple Silicon: comparacion de fidelidad entre cuantizaciones (3, 4, 6 y 8 bits) publicadas por el mismo autor, util para elegir el compromiso memoria/calidad.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente a los pesos MLX BF16 del mismo modelo, medida con `mlx-lm` (datos de la model card del repo):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 12.652 | 0.291552 | 84.32% | 0.179488 | 89.66% | 0.186692 | 88.50% | - |
| Xylolabs MLX 6-bit | 9.676 | 0.389066 | 81.03% | 0.194013 | 89.11% | 0.302420 | 85.05% | - |
| Xylolabs MLX 4-bit | 6.896 | 1.145092 | 62.83% | 0.688582 | 76.06% | 0.724360 | 72.08% | 6/7 |
| Xylolabs MLX 3-bit | 5.071 | 2.345752 | 46.72% | 1.708824 | 60.41% | 2.014449 | 53.67% | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero de pesos ocupa 12.652 GB en 8 bits; el repo completo son 12.7 GB. En Apple Silicon se usa memoria unificada, por lo que se recomienda un Mac con al menos 16 GB (ajustado) y preferiblemente 24-32 GB para dejar margen al contexto KV.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4 y variantes Pro/Max/Ultra). El formato MLX no esta pensado para GPUs NVIDIA; para esas plataformas habria que usar los pesos originales de `google/gemma-4-12B-it`.
- Cabe en GPU consumer: si, en Mac con memoria unificada suficiente; no aplica a GPUs consumer NVIDIA en formato MLX.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 indicada en la model card) mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-MLX-8bit | 12B | hasta 256K (base) | MLX safetensors 8-bit | Apache 2.0 | Conversion de terceros para Apple Silicon |
| google/gemma-4-12B-it | 12B | hasta 256K | safetensors BF16 | Apache 2.0 | Modelo oficial de Google DeepMind, multimodal completo |
| Xylolabs/gemma-4-12B-it-MLX-6bit | 12B | hasta 256K (base) | MLX 6-bit | Apache 2.0 | Menor huella (9.676 GB), mayor KL (0.389) |
| Xylolabs/gemma-4-12B-it-MLX-4bit | 12B | hasta 256K (base) | MLX 4-bit | Apache 2.0 | 6.896 GB, degradacion notable (top-1 chat 76.06%) |

## Limitaciones y advertencias

- Es una cuantizacion de terceros, no el modelo oficial: la fidelidad frente a BF16 no es exacta (KL de 0.291552 en texto crudo y 0.179488 en modo chat).
- La model card advierte de que, en texto crudo fuera del chat template, este modelo instruction-tuned presenta una KL alta; conviene usar siempre el chat template.
- Los pesos de este repo son text-only para `mlx-lm`, por lo que las capacidades multimodales (imagen, audio, video) del base 12B pueden no estar disponibles en esta conversion.
- El recuento de parametros del repo no esta verificado; el tamano de 12B procede del nombre del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y el fichero NOTICE del repo.
- Dependencia de hardware Apple Silicon: no es desplegable directamente en GPUs NVIDIA con MLX.
- El modelo tiene solo 344 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
