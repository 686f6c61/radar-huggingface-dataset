# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit es una cuantizacion en 3 bits para MLX (Apple Silicon) del modelo hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored, a su vez una version "abliterated" (eliminacion de mecanismos de rechazo) del Mistral 5 Nano Preview de Mistral AI, un modelo de mezcla de expertos (MoE) de 95.2B parametros totales y 6.7B activos con ventana de contexto de 1M tokens. El modelo original fue preentrenado conjuntamente por Mistral y NVIDIA dentro de la Nemotron Coalition y admite entrada multimodal de texto e imagen con salida de texto.

Esta ficha corresponde a la variante cuantizada publicada por Xylolabs, orientada a ejecucion local en equipos Apple Silicon mediante MLX. Los expertos enrutados del MoE usan cuantizacion afin de 3 bits con `group_size=64`, las proyecciones de texto no enrutadas usan 8 bits con el mismo grupo y los pesos de vision permanecen en BF16, lo que da lugar a un repositorio de 48.2 GB con una media de 3.85 bits por peso. La relevancia actual radica en que permite probar un modelo de categoria frontera con contexto de 1M tokens y capacidades multimodales en hardware de consumo Mac, aunque con la advertencia de que el modelo ha sido modificado para eliminar rechazos y su licencia no es abierta en sentido estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, variante `mistral_large5` |
| Parametros totales | 95.2B |
| Parametros activos | 6.7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 3 bits afin (expertos enrutados, `group_size=64`), 8 bits afin (proyecciones de texto no enrutadas), BF16 (pesos de vision); 3.85 bpw de media |
| Idiomas soportados | Aproximadamente 50 idiomas segun la model card del modelo base; lista concreta no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | safetensors MLX, tokenizer `tekken.json`, loader propio `mlx_mistral_large5.py` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 95.2B parametros totales y 6.7B activos por token, lo que reduce el coste de inferencia a niveles de un modelo denso de ~7B pese a su tamano total. La model card del modelo base indica que Mistral 5 Nano Preview es el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. El tokenizer es `n4-v6` con un vocabulario de aproximadamente 262k tokens. El modelo base se distribuye en precision MXFP4 y la model card indica que corre en una H100 o H200 en FP8.

Sobre esa base, el autor hletrd aplico un proceso de "abliteration" en dos pasadas para eliminar los mecanismos de rechazo, dando lugar a la variante Uncensored. Xylolabs ha cuantizado ese modelo a 3 bits para MLX: los expertos enrutados usan cuantizacion afin calibrada de 3 bits con `group_size=64`, las proyecciones de texto no enrutadas 8 bits y los pesos de vision se mantienen en BF16. La model card reporta una divergencia KL media de 0.07734 frente al modelo nativo sin modificar sobre WikiText-2, chat de Mistral v15 y texto reservado (160x512 tokens), con un Top-1 del 89.11% y 7/7 en comprobaciones de respuesta. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable en tres niveles: low, high (por defecto) y max.
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Ventana de contexto de 1M tokens, adecuada para documentos largos y sesiones agenticas extendidas.
- Capacidades multilingues en torno a 50 idiomas segun la model card del modelo base.
- Soporte de razonamiento multi-paso y flujos agenticos segun las guias de uso del modelo base.
- Variante "uncensored" / abliterated: los mecanismos de rechazo han sido eliminados deliberadamente, lo que cambia el comportamiento en solicitudes sensibles.
- Tokenizer Mistral `tekken.json` compatible con `mistral-common`.
- No se menciona soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Procesamiento de documentos largos en local: con 1M tokens de contexto, el modelo puede analizar contratos, informes o libros completos en un Mac con Apple Silicon sin dividir el texto en fragmentos, usando la cuantizacion de 3 bits para reducir el consumo de memoria.
- Asistentes de codigo en estaciones de trabajo Mac: los 6.7B parametros activos mantienen la latencia baja en inferencia interactiva, y el contexto de 1M tokens permite incluir repositorios completos en el prompt.
- Analisis de imagenes y texto combinados: la entrada multimodal (texto e imagen) permite tareas como extraccion de informacion de capturas, diagramas o documentos escaneados, con los pesos de vision en BF16 para preservar calidad.
- Investigacion sobre modelos sin censura: la variante abliterated es util para estudiar el comportamiento de modelos frontera cuando se eliminan los mecanismos de rechazo, comparando respuestas frente al modelo nativo.
- Prototipado de agentes multi-paso: el esfuerzo de razonamiento configurable (low/high/max) permite ajustar latencia y precision por peticion en flujos agenticos que requieren descomposicion de tareas.
- Evaluacion de cuantizacion en Apple Silicon: el repositorio incluye un loader Metal propio (`mlx_mistral_large5.py`) y metricas KL, lo que sirve como referencia para medir el impacto de la cuantizacion de 3 bits en modelos MoE grandes.
- Traduccion y resumen multilingue: con unos 50 idiomas soportados y contexto largo, es adecuado para resumir o traducir documentos extensos en local.

## Benchmarks y rendimiento

La model card de esta cuantizacion reporta metricas de fidelidad frente al modelo nativo `mistralai/NemoChonk-Nano-95B-A7B-Preview`:

| Variante | Tamano | bpw | KL media | KL WikiText-2 | KL chat | KL reservado | Top-1 | Comprobacion de respuesta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit (3-bit + 8-bit) | 48.16 GB | 3.85 | 0.07734 | 0.07160 | 0.06119 | 0.09922 | 89.11% | 7/7 |

La model card del modelo base incluye resultados del Artificial Analysis Intelligence Index v5.0.2 (modo Max, 95.2B totales / 6.7B activos). La tabla aparece truncada en la informacion proporcionada; los valores legibles son:

| Benchmark | Mistral 5 Nano Preview (Max) | Inkling 2 Small (594B/17B) | Qwen4 35B A3B (xhigh) | Qwen3.8-Flash-Next (125B/6B) |
|---|---:|---:|---:|---:|
| Intelligence Index total | 35.7 | 30.7 | 24.7 | 28.2 |
| AA-Briefcase v1.1 | 54.6 | 51.4 | 49.4 | 53.2 |
| AutomationBench-AA | 70.2 | 45.6 | 57.9 | 55.9 |
| GDP.pdf | 23.6 | 25.2 | 15.6 | 15.6 |
| FrontierCode 2.0-AA | 28.2 | 25.4 | 16.1 | 27.1 |
| Terminal-Bench 4.1 | 32.8 | 13.6 | 21.2 | 24.2 |
| Terminal-Bench-Science 0.1 | 18.1 | 5.7 | 5.2 | 7.1 |

El resto de filas de la tabla original no esta disponible en la informacion proporcionada. Estos resultados corresponden al modelo base sin abliteration ni cuantizacion MLX, por lo que no deben atribuirse directamente a esta variante.

## Requisitos de hardware

- El repositorio ocupa 48.2 GB en disco; la carga completa en memoria requiere al menos esa cantidad de memoria unificada en Apple Silicon, mas overhead de ejecucion.
- Disenado para Apple Silicon con Metal mediante MLX; no es directamente compatible con CUDA, vLLM, TGI ni llama.cpp en su formato actual.
- En Mac de gama alta (por ejemplo, configuraciones con 64 GB o mas de memoria unificada) es donde encaja el tamano del repositorio; en equipos con 32 GB no cabe la carga completa.
- El modelo base sin cuantizar se distribuye para 1x H100 o 1x H200 en FP8, pero esta variante MLX de 3 bits no esta pensada para GPU NVIDIA.
- Opciones de despliegue: MLX con el loader incluido `mlx_mistral_large5.py` y `mlx-lm` (el soporte upstream de `mistral_large5` estaba pendiente segun la model card), mas `mistral-common` para el tokenizer `tekken.json`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit (esta ficha) | 95.2B / 6.7B | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX 3-bit |
| Mistral 5 Nano Preview (base) | 95.2B / 6.7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, MXFP4 |
| Inkling 2 Small | 594B / 17B | no disponible | no disponible | no disponible |
| Qwen4 35B A3B | 35B / 3B | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | no disponible | no disponible |

En el Intelligence Index v5.0.2 del modelo base, Mistral 5 Nano Preview (Max) obtiene 35.7 frente a 30.7 de Inkling 2 Small, 24.7 de Qwen4 35B A3B y 28.2 de Qwen3.8-Flash-Next, con ventaja especialmente marcada en AutomationBench-AA (70.2) y Terminal-Bench 4.1 (32.8). Esta variante cuantizada y abliterated no dispone de comparativa propia frente a esos modelos.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration en dos pasadas para eliminar rechazos; esto puede degradar la calidad en tareas que dependen de matices de seguridad y aumenta el riesgo de generar contenido inapropiado sin filtros.
- La cuantizacion de 3 bits introduce perdida de calidad medible: KL media de 0.07734 y Top-1 del 89.11% frente al modelo nativo, con mayor divergencia en texto reservado (KL 0.09922).
- La licencia mistral-5-ecosystem-open-weight-license no es una licencia open source estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- El soporte de `mistral_large5` en `mlx-lm` upstream estaba pendiente segun la model card, por lo que la ejecucion depende de un loader propio incluido en el repositorio.
- El modelo base no esta disenado para diagnostico medico, asesoria legal ni decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el contexto de 1M tokens puede incrementar el coste computacional en prompts muy largos.
- La lista concreta de idiomas soportados no esta disponible; solo se indica "aproximadamente 50 idiomas" en la model card del base.
- El repositorio es de reciente creacion y tiene muy pocas descargas (5) y ningun "like", por lo que no hay evidencia comunitaria de estabilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit
- Modelo base (Uncensored): https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Referencia nativa Mistral: `mistralai/NemoChonk-Nano-95B-A7B-Preview` (enlazada en la model card)
- BENCHMARKS.md (incluido en el repositorio del modelo)
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
