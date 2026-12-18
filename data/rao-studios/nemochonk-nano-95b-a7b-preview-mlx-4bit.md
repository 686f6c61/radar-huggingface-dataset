# rao-studios/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por rao-studios. El modelo base es un mixture-of-experts (MoE) de 95,2B parametros totales con 6,7B parametros activos, desarrollado por Mistral AI en preentrenamiento conjunto con NVIDIA dentro de la Nemotron Coalition, y orientado a cargas de trabajo multimodales de texto e imagen con una ventana de contexto de 1M de tokens.

La relevancia de esta variante concreta es practica: permite ejecutar en Apple Silicon un modelo de clase frontier con solo 6,7B parametros activos por token, manteniendo los expertos enrutados en MXFP4 nativo, las proyecciones de texto no enrutadas en 8 bits afines calibrados y los pesos de vision en BF16. El repositorio ocupa 56,62 GB e incluye un cargador Metal propio (`mlx_mistral_large5.py`) porque el soporte de `mistral_large5` en `mlx-lm` sigue pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, familia mistral_large5 |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4 bits MLX: expertos enrutados en OCP MXFP4 (group_size=32), proyecciones de texto no enrutadas en 8 bits afines calibrados (group_size=64), vision en BF16 |
| Idiomas soportados | Aproximadamente 50 idiomas (segun la model card del modelo base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors para MLX, mas `tekken.json` (tokenizador) y loader Metal propio |
| Tokenizador | n4-v6, vocabulario de aproximadamente 262k |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Tamano del repositorio | 56,62 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95,2B parametros totales y 6,7B activos por token, lo que reduce el coste de inferencia a alta volumen. Es el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO, por lo que esos datos no estan disponibles.

La variante MLX-4bit introduce una cuantizacion mixta: los expertos enrutados permanecen bit-exactos en OCP MXFP4 con `group_size=32`, las proyecciones de texto no enrutadas usan 8 bits afines calibrados con `group_size=64` y los pesos de vision se mantienen en BF16. El resultado son 4,52 bits por peso (bpw) y un tamano de 56,62 GB. Incluye un cargador Metal independiente (`mlx_mistral_large5.py`) para Apple Silicon, dado que `mlx-lm` aun no soporta la arquitectura `mistral_large5`.

## Capacidades

- Generacion de texto con razonamiento configurable en tres niveles (Low, High, Max) para ajustar latencia frente a precision por peticion.
- Entrada multimodal: texto e imagen, con salida de texto.
- Ventana de contexto de 1M tokens, adecuada para documentos largos y sesiones agenticas extendidas.
- Soporte multilingue en aproximadamente 50 idiomas.
- Capacidades de codigo, resumen, traduccion y chat/copilot segun los usos previstos declarados.
- Flujos agenticos: la model card recomienda descomponer tareas en pasos explicitos y definir las herramientas que el modelo puede invocar (tool calling).
- Etiquetas think con esfuerzo de razonamiento controlable por peticion.
- Ajuste fino local posible segun la model card del modelo base.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 1M tokens permiten mantener historial extenso y documentacion de producto sin truncar; el nivel de esfuerzo Low reduce latencia en consultas simples.
- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD con tool calling y decomposicion en pasos, usando High o Max para tareas de refactorizacion compleja.
- Analisis de documentos largos: informes, contratos o expedientes de cientos de miles de tokens caben en la ventana de 1M, con resumen y extraccion estructurada.
- Agentes multi-paso: sesiones agenticas prolongadas con definicion explicita de herramientas y esfuerzo Max para razonamiento encadenado.
- Traduccion y localizacion: cobertura de aproximadamente 50 idiomas para traduccion de contenido y localizacion de productos.
- Copilotos multimodales: entrada de imagen y texto para asistencia sobre capturas, diagramas o documentos escaneados, con salida de texto.
- Investigacion y experimentacion local en Apple Silicon: la cuantizacion MLX-4bit permite ejecutar y ajustar un modelo de clase frontier en equipos Mac con memoria unificada amplia.

## Benchmarks y rendimiento

La model card del modelo base incluye resultados del Artificial Analysis Intelligence Index v5.0.2:

| Benchmark | Mistral 5 Nano Preview (Max), 95,2B total / 6,7B activos | Inkling 2 Small, 594B total / 17B activos | Qwen4 35B A3B (xhigh), 35B total / 3B activos | Qwen3.8-Flash-Next, 125B total / 6B activos |
|---|---:|---:|---:|---:|
| Intelligence Index total | 35,7 | 30,7 | 24,7 | 28,2 |

La model card de la cuantizacion MLX-4bit reporta calidad frente a la referencia nativa MXFP4 + BF16 (WikiText-2, Mistral v15 chat y texto held-out, 160x512 tokens):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 56,62 GB | 4,52 | 0,00183 | 0,00170 | 0,00126 | 0,00253 | 98,41% | 7/7 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar del modelo base.

## Requisitos de hardware

- El modelo base en MXFP4 esta disenado para ejecutarse en una sola GPU H100 o H200 (FP8), segun la model card.
- Esta variante MLX-4bit ocupa 56,62 GB en disco y esta pensada para Apple Silicon con Metal; la VRAM/memoria unificada necesaria no se especifica en la informacion disponible, aunque debe ser al menos del orden del tamano del repositorio mas overhead de ejecucion.
- No cabe en GPU de consumo con 24 GB (por ejemplo RTX 4090) en esta cuantizacion de 4 bits, dado el tamano de 56,62 GB.
- Despliegue: MLX con el cargador incluido `mlx_mistral_large5.py`; el soporte en `mlx-lm` esta pendiente. Para el modelo base, el formato MXFP4 apunta a despliegue en H100/H200. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Intelligence Index v5.0.2 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Mistral 5 Nano Preview (NemoChonk 95B) | 95,2B | 6,7B | 1M tokens | 35,7 | Mistral 5 Ecosystem Open-Weight License | Pesos abiertos en Hugging Face; esta variante MLX-4bit de rao-studios |
| Inkling 2 Small | 594B | 17B | no disponible | 30,7 | no disponible | no disponible |
| Qwen4 35B A3B (xhigh) | 35B | 3B | no disponible | 24,7 | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B | 6B | no disponible | 28,2 | no disponible | no disponible |

## Limitaciones y advertencias

- La model card declara que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo, requiere verificacion en dominios facticos.
- La licencia Mistral 5 Ecosystem Open-Weight License es de tipo "other" con terminos propios; es necesario revisar `LICENSE.md` antes de uso comercial.
- El soporte de `mistral_large5` en `mlx-lm` esta pendiente, por lo que la integracion depende del cargador Metal incluido en el repositorio y de `mlx` mas `mistral-common`.
- La cuantizacion introduce una perdida medida de Mean KL de 0,00183 frente a la referencia MXFP4 + BF16; aceptable pero no identica al modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parametros no esta verificado segun la plataforma.
- Los idiomas exactos y la composicion del entrenamiento no estan disponibles; la cifra de aproximadamente 50 idiomas procede de la model card del modelo base.
- La fecha de creacion del repositorio es 2026-12-18, lo que conviene tener en cuenta al evaluar su madurez y soporte.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/rao-studios/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- BENCHMARKS.md de la cuantizacion: https://huggingface.co/rao-studios/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
