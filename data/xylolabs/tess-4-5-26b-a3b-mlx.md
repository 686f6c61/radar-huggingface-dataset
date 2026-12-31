# Xylolabs/Tess-4.5-26B-A3B-MLX

## Resumen
Tess-4.5-26B-A3B-MLX es una cuantización en formato MLX del modelo Tess-4.5-26B-A3B, publicada por Xylolabs el 29 de noviembre de 2026. El modelo base lo desarrolla migtissera y es un modelo mezcla de expertos (MoE) con 26.000 millones de parámetros totales y 3.000 millones activos, con pipeline image-text-to-text, lo que indica capacidad de entrada multimodal de imagen y texto.

Esta variante está específicamente optimizada para MLX, el framework de Apple Silicon, e introduce una combinación inusual de formatos de precisión reducida: capas de expertos en NVFP4 (capas 0-19) y MXFP8 (capas 20-23), con el resto de componentes en bf16 en la variante native o en 8 bits afín con grupo 64 en la variante q8. La arquitectura `inkling2_loop` está en discusión en un pull request de mlx-lm que aún no se ha fusionado, por lo que la disponibilidad práctica depende de instalar dicha rama.

El modelo resulta relevante para desarrolladores que ejecutan modelos MoE multilingües o multimodales en Macs con Apple Silicon, ya que ofrece tamaños de 18,12 GB y 19,59 GB con pérdidas de fidelidad muy bajas frente a los pesos F32 (KL media de 0,0025-0,0030 en WikiText-2). La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | MoE, variante `inkling2_loop` (implementación MLX) |
| Parámetros totales | 26B |
| Parámetros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Expertos en NVFP4 (capas 0-19) y MXFP8 (capas 20-23); resto en bf16 (variante `native`) o 8-bit affine con grupo 64 (variante `q8`); visión en bf16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, librería mlx) |

## Arquitectura y entrenamiento
El modelo es una mezcla de expertos (MoE) con 26B de parámetros totales y 3B activos, perteneciente a la arquitectura `inkling2_loop` que aparece en el pull request 2086 de ml-explore/mlx-lm. El modelo base, migtissera/Tess-4.5-26B-A3B, se distribuye con pipeline image-text-to-text, por lo que la entrada puede ser texto e imagen. La cuantización de Xylolabs aplica NVFP4 a las capas de expertos 0-19 y MXFP8 a las capas 20-23, dejando el resto (atención, embeddings, LM head) en bf16 o en 8 bits afín.

No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO u otro procedimiento de alineamiento. Tampoco se detallan innovaciones internas de la arquitectura `inkling2_loop` más allá de su nombre y del pull request de mlx-lm asociado. Las métricas de fidelidad de la cuantización sí se documentan: frente a los pesos F32, la variante native obtiene una KL media de 0,0025 con un 97,98 % de coincidencia top-1 en WikiText-2 y la variante q8 una KL de 0,0030 con un 97,73 %, ambas con chunks de 512 tokens.

## Capacidades
- Generación de texto y razonamiento multimodal imagen-texto, dado el pipeline image-text-to-text.
- Capacidad de mezcla de expertos con 3B parámetros activos, lo que reduce el coste computacional por token.
- Modo base en inglés, según la etiqueta de idioma `en`.
- Compatible con `mlx_lm.generate` para inferencia local en Apple Silicon.
- Capacidades de function calling, agentes o razonamiento multi-paso: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso
- Inferencia local en Macs con Apple Silicon: las variantes `q8` (18,12 GB) y `native` (19,59 GB) caben en equipos con 32 GB de memoria unificada o más, permitiendo ejecutar un MoE de 26B sin GPU dedicada.
- Asistentes de escritorio integrados en aplicaciones macOS: la instalación con `mlx-lm` y `hf download` permite incorporar generación textual y multimodal en herramientas locales.
- Prototipado rápido de aplicaciones image-text-to-text con reconocimiento de imagen: el pipeline del modelo permite aceptar imágenes como entrada junto con texto.
- Pipelines de cuantización experimental: sirve como referencia para evaluar el impacto de NVFP4/MXFP8 en el rendimiento de un MoE comparándolo con los pesos F32 originales.
- Evaluación comparativa de formatos de cuantización: las tablas de KL y top-1 (WikiText-2, chat y held-out) permiten contrastar el coste de calidad de cada variante antes de desplegarla.
- Investigación sobre arquitecturas tipo loop MoE: al ser la variante MLX del modelo base de migtissera con arquitectura `inkling2_loop`, sirve para experimentar con dicha arquitectura en el ecosistema MLX.
- Despliegue en entorno controlado sin envío de datos a la nube: al ejecutarse localmente con mlx-lm, el modelo mantiene los ficheros de pesos y prompts en el dispositivo.
- Reproducción académica de fidelidad de cuantización: los valores documentados permiten validar la implementación de NVFP4/MXFP8 sobre el modelo base.

## Benchmarks y rendimiento
Métricas de fidelidad de la cuantización frente a los pesos F32 en MLX (chunks de 512 tokens de WikiText-2, chat y texto held-out):

| Build | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs native | 19,59 GB | 0,0025 | 97,98 % | 0,0102 | 97,51 % | 0,0024 | 98,07 % |
| Xylolabs Q8 | 18,12 GB | 0,0030 | 97,73 % | 0,0131 | 97,30 % | 0,0027 | 97,87 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- Memoria recomendada: al menos 32 GB de memoria unificada en Apple Silicon para las variantes `q8` (18,12 GB) y `native` (19,59 GB); 24 GB podría ser insuficiente por el overhead de ejecución y el peso de la caché KV.
- GPU recomendadas: se trata de un build MLX pensado para Apple Silicon (M1/M2/M3/M4 en sus variantes Pro, Max o Ultra); no está pensado para GPUs NVIDIA/AMD en su forma actual.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada ≥ 32 GB; en GPU consumer NVIDIA no aplica directamente este formato.
- Opciones de despliegue: `mlx-lm` instalado desde la rama `inkling2-mini` (`pip install "git+https://github.com/jundot/mlx-lm@inkling2-mini"`), y `hf download` desde Xylolabs/Tess-4.5-26B-A3B-MLX. vLLM, llama.cpp, Ollama y TGI no son aplicables a este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Activos | Contexto | Idiomas | Licencia | Formato | Disponibilidad MLX |
|---|---|---|---|---|---|---|---|
| Xylolabs/Tess-4.5-26B-A3B-MLX (variante q8) | 26B MoE | 3B | no disponible | en | apache-2.0 | MLX safetensors (NVFP4/MXFP8 + 8-bit) | Sí, requiere rama mlx-lm `inkling2-mini` |
| migtissera/Tess-4.5-26B-A3B (modelo base) | 26B MoE | 3B | no disponible | en | no disponible en la información | formato original del modelo base | No (base) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | No disponible |
| Otros MoE 26B-A3B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | No disponible |

No se dispone de datos suficientes de modelos comparables en la misma categoría de cuantización MLX para realizar una comparativa numérica de rendimiento.

## Limitaciones y advertencias
- Idiomas: la etiqueta oficial es únicamente `en`; no hay información sobre soporte multilingüe, y su uso en castellano no está garantizado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base proviene de migtissera/Tess-4.5-26B-A3B y el build depende de thinkingmachines/Inkling-2-Mini; conviene verificar sus condiciones específicas si se redistribuye.
- Requiere instalar `mlx-lm` desde una rama no fusionada (`jundot/mlx-lm@inkling2-mini`), lo que implica inestabilidad y posible rotura si la rama se actualiza o desaparece.
- Solo funciona en Apple Silicon a través de MLX; no es directamente portable a CUDA ni a otros runtimes.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; al ser un modelo base con licencia permisiva y entrenamiento no detallado, deben asumirse los riesgos habituales de un LLM sin información de alineamiento.
- No se ha publicado la longitud de contexto, por lo que no se puede garantizar el comportamiento en conversaciones largas o documentos extensos.
- La descarga y uso requieren hardware con memoria unificada elevada (32 GB o más recomendado), lo que limita su uso a equipos Apple de gama alta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; se trata de una publicación muy reciente y sin validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-MLX
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Inkling-2-Mini referenciado: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/tess-4.5-26b-a3b-mlx/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Pull request de mlx-lm para `inkling2_loop`: https://github.com/ml-explore/mlx-lm/pull/2086
- Rama de instalación: https://github.com/jundot/mlx-lm/tree/inkling2-mini
