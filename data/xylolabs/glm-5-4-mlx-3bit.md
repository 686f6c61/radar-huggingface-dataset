# Xylolabs/GLM-5.4-MLX-3bit

## Resumen
GLM-5.4-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo multimodal GLM-5.4-BF16 desarrollado por Z.ai (zai-org), empaquetada por Xylolabs para su ejecución con la librería mlx-vlm. Resuelve el problema de desplegar un modelo de escala muy grande (arquitectura Loop Transformer tipo MoE, con capacidades comparables a modelos de 2-3 billones de parámetros según su model card) en una única máquina con 512 GB de memoria unificada o en una GPU NVIDIA H200. La cuantización ocupa 362.6 GB, 59.8 GB menos que la variante MLX de 4 bits de nativ-community (422.4 GB), manteniendo una divergencia KL menor respecto al modelo BF16 en las cinco muestras evaluadas.

Es relevante porque combina cuantización de precisión mixta (pesos generales en 3 bits, expertos en 4 bits en 20 de las 28 capas en bucle), soporte multimodal texto-imagen y razonamiento con un presupuesto de razonamiento configurable (`reasoning_effort`). No obstante, el despliegue está limitado actualmente a MLX CUDA 0.33.0 sobre una NVIDIA H200, según indica el autor, y no funciona todavía en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (MoE, según etiquetas `glm`, `moe`, `looped-model`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor calcula 4.2 GB adicionales para 32K tokens) |
| Tipos de cuantizacion | 3 bits de precisión mixta; expertos en 4 bits en 20 de las 28 capas en bucle |
| Idiomas soportados | en, zh |
| Licencia | glm-5.4 (licencia propia, `license: other`); `glm_loop.py` bajo MIT |
| Formato de pesos | safetensors (MLX) |
| Tamaño del repositorio | 362.6 GB |
| Modelo base | zai-org/GLM-5.4-BF16 |
| Librería | mlx (mlx-vlm 0.8.6, mlx 0.33.0) |

## Arquitectura y entrenamiento
GLM-5.4 es el primer modelo insignia de Z.ai construido sobre la arquitectura Loop Transformer, descrita en el informe técnico «GLM-5: from Vibe Coding to Agentic Engineering» (arXiv:2602.15763). El modelo combina bloques en bucle con una estructura de mezcla de expertos (MoE) y capacidades multimodales de imagen-texto. La model card indica que alcanza niveles de inteligencia comparables a modelos de 2-3 billones de parámetros, pero no detalla el número total de parámetros, los tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La cuantización de Xylolabs aplica 3 bits de forma generalizada y eleva a 4 bits los expertos de 20 de las 28 capas en bucle, una decisión de precisión mixta destinada a preservar la fidelidad de las capas con mayor impacto en la salida. Se omite la capa MTP (multi-token prediction). La evalución del autor sobre divergencia KL frente al BF16 muestra valores de 0.0408 y 0.0365 en dos respuestas de conversación, 0.1029 en WikiText-2 y 0.0772 en un conjunto held-out, con una coincidencia top-1 del 95.0%. En conversación con bloque de razonamiento vacío (forzando al modelo a omitir el pensamiento que normalmente genera), la divergencia KL sube a 0.3065, muy por encima de los valores normales, lo que indica que la cuantización degrada notablemente el rendimiento cuando se suprime el razonamiento.

## Capacidades
- Generación de texto y razonamiento multi-paso con modo de pensamiento configurable (`reasoning_effort`).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), con soporte en mlx-vlm.
- Generación de código y razonamiento matemático (según la orientación «Generalized Coding» de la model card del modelo base).
- Conversación multi-turno.
- Capacidades de agente y ejecución de tareas encadenadas; la propia card incluye un flujo de inicio rápido pensado para agentes de programación.
- Multilingüe limitado a inglés y chino; el resto de idiomas no están declarados.

## Casos de uso
- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con imágenes adjuntas (capturas, documentos escaneados) y un presupuesto de razonamiento ajustable para equilibrar coste y calidad.
- Generación de código asistida por agente: el flujo de la model card está diseñado para que un agente de programación lo levante con un solo prompt y lo use en tareas de edición y razonamiento sobre repositorios.
- Análisis de documentos técnicos con imágenes: extracción de información de diagramas, gráficas y tablas combinadas con texto, aprovechando la entrada multimodal.
- Investigación reproducible y evaluación de cuantizaciones: el autor publica BENCHMARKS.md y curvas de divergencia KL para comparar variantes de 3 y 4 bits, útil para estudiar el efecto de la precisión mixta en modelos MoE de gran escala.
- Despliegue en hardware de memoria unificada muy grande: con 362.6 GB y contexto 32K ocupa 366.8 GB, por debajo del límite GPU por defecto de 384 GB en un Mac de 512 GB (75 % de la memoria), aunque el autor advierte que todavía no funciona en Mac.
- Servicio local en GPU de centro de datos: el servidor `mlx-vlm.server` expone una API HTTP en el puerto 8080 que puede integrarse en pipelines internos de inferencia sobre una H200.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica únicamente métricas de fidelidad de la cuantización:

| Cuantización | Tamaño | KL respuestas A | KL respuestas B | KL WikiText-2 | KL held-out | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (mixta) | 362.6 GB | 0.0408 | 0.0365 | 0.1029 | 0.0772 | 95.0 % |
| Xylolabs MLX 4-bit | 422.2 GB | 0.0222 | 0.0214 | 0.0460 | 0.0387 | 96.3 % |
| nativ-community MLX 4-bit | 422.4 GB | 0.0706 | 0.0607 | 0.1205 | 0.0920 | 93.1 % |

La model card afirma que la variante de 3 bits de Xylolabs tiene entre un 15 % y un 42 % menos de divergencia KL respecto al BF16 que la de 4 bits de nativ-community en los cinco textos evaluados. En el escenario de conversación con bloque de razonamiento vacío, todas las cuantizaciones se alejan mucho del BF16 (KL 0.3065 para esta variante, 0.2556 para la de 4 bits de Xylolabs y 0.4162 para la de nativ-community).

## Requisitos de hardware
- Memoria: 362.6 GB de pesos más contexto. El autor calcula 4.2 GB añadidos para 32K tokens, un total de 366.8 GB, dentro del límite GPU por defecto de 384 GB en un Mac de 512 GB (75 % de la memoria).
- GPU recomendada: una NVIDIA H200, única configuración que el autor indica como funcional.
- Compatibilidad con Mac: el autor señala explícitamente que todavía no funciona en Mac, pese a calcular la huella de memoria para ese escenario.
- Requiere `mlx-vlm==0.8.6` y `mlx==0.33.0`, además de `--trust-remote-code` para cargar `glm_loop.py`.
- El servidor se lanza con `python -m mlx_vlm.server --model Xylolabs/GLM-5.4-MLX-3bit --trust-remote-code --port 8080`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | KL media vs BF16 | Top-1 | Licencia |
|---|---|---:|---:|---:|---|
| Xylolabs GLM-5.4-MLX-3bit | 3 bits mixta, expertos 4 bits en 20/28 capas en bucle | 362.6 GB | 0.0408 / 0.0365 / 0.1029 / 0.0772 | 95.0 % | glm-5.4 |
| Xylolabs GLM-5.4-MLX-4bit | 4 bits | 422.2 GB | 0.0222 / 0.0214 / 0.0460 / 0.0387 | 96.3 % | glm-5.4 |
| nativ-community GLM-5.4-4bit | 4 bits | 422.4 GB | 0.0706 / 0.0607 / 0.1205 / 0.0920 | 93.1 % | no disponible |
| zai-org GLM-5.4-BF16 | BF16 (referencia) | no disponible | referencia | referencia | glm-5.4 |

Las alternativas comparables son otras cuantizaciones del mismo modelo base; no se dispone en la información proporcionada de modelos de otra familia con los que contrastar parámetros, contexto o licencia.

## Limitaciones y advertencias
- Requiere código remoto (`--trust-remote-code`) para cargar `glm_loop.py`, procedente de nativ-community y bajo licencia MIT; el resto de pesos se rige por la licencia glm-5.4, que se debe revisar antes de uso comercial.
- Soporte de idiomas declarado solo para inglés y chino.
- La cuantización a 3 bits introduce mayor divergencia respecto al BF16 que la variante de 4 bits (KL 0.0408 frente a 0.0222 en respuestas A); no se recomienda cuando la precisión numérica estricta sea prioritaria.
- Si el modelo no puede generar su bloque de razonamiento (por ejemplo, bloque vacío forzado), la divergencia se dispara (KL 0.3065), por lo que desactivar o acortar el razonamiento con `reasoning_effort: low` tiene un coste de calidad significativo.
- La capa MTP se ha quitado; no se dispone de decodificación especulativa mediante esa capa en esta versión.
- Compatibilidad limitada: solo una NVIDIA H200 con MLX CUDA 0.33.0; no funciona en Mac según el autor.
- No se han publicado parámetros totales ni activos, longitud de contexto oficial, composición de datos de entrenamiento ni benchmarks de tarea.
- Riesgo de alucinación no evaluado en la información disponible.

## Enlaces
- [Xylolabs/GLM-5.4-MLX-3bit en Hugging Face](https://huggingface.co/Xylolabs/GLM-5.4-MLX-3bit)
- [Modelo base zai-org/GLM-5.4-BF16](https://huggingface.co/zai-org/GLM-5.4-BF16)
- [Xylolabs/GLM-5.4-MLX-4bit](https://huggingface.co/Xylolabs/GLM-5.4-MLX-4bit)
- [nativ-community/GLM-5.4-4bit](https://huggingface.co/nativ-community/GLM-5.4-4bit)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/GLM-5.4-MLX-3bit/blob/main/BENCHMARKS.md)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [mlx-vlm](https://github.com/Blaizzy/mlx-vlm)
- [Blog de GLM-5.4](https://z.ai/blog/glm-5.4)
- [Informe técnico GLM-5 (arXiv:2602.15763)](https://arxiv.org/abs/2602.15763)
- [Recursos zai-org/GLM-5](https://github.com/zai-org/GLM-5)
- [API GLM-5.4 en Z.ai](https://docs.z.ai/guides/llm/GLM-5.4)
- [Cookbook de SGLang para GLM-5.4](https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4)
- [Recetas de vLLM para GLM-5.4](https://recipes.vllm.ai/zai-org/GLM-5.4)
- [TokenSpeed recipes](https://lightseek.org/tokenspeed/recipes/models#glm-5-4)
- [Documentación de glm_loop en Transformers](https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md)
