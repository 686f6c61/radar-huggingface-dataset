# Xylolabs/Hy4-MLX-4bit

## Resumen

Hy4-MLX-4bit es una cuantización en 4 bits del modelo tencent/Hy4, un modelo de lenguaje de tipo Mixture of Experts (MoE) con 770.000 millones de parámetros totales y 49.000 millones activos, desarrollado por Tencent y redistribuido en formato MLX por Xylolabs. El modelo está orientado a generación de texto e imagen-texto, con soporte para inglés y chino, y se distribuye bajo la licencia Tencent Hy License, Version 1.0.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de escala masiva en hardware Apple Silicon mediante MLX, reduciendo el peso de los ficheros de texto de 819,6 GB (8 bits) a 447,6 GB (4 bits). Incluye además un borrador DFly2 para decodificación especulativa y una torre de visión separada en BF16, lo que lo convierte en una opción práctica para entornos de desarrollo con memoria unificada de gran capacidad.

El repositorio tiene un tamaño total de 456,6 GB y cuenta con 936 descargas y 1 like en el momento de la consulta. La cuantización a 4 bits introduce una divergencia medible frente a BF16 (KL de 0,1425 en WikiText-2), documentada por el autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), según tags del repositorio |
| Parametros totales | 770B (según model card) |
| Parametros activos | 49B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe variante 8-bit del mismo autor |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | safetensors (MLX), con torre de visión y borrador DFly2 en BF16 separados |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4 emplea una arquitectura Mixture of Experts con 770.000 millones de parámetros totales y 49.000 millones activos por token, lo que permite un coste de cómputo por inferencia mucho menor que el de un modelo denso de tamaño equivalente. La model card de esta cuantización no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación técnica destacable de esta distribución es la cuantización a 4 bits en formato MLX, acompañada de un borrador DFly2 para decodificación especulativa y de una torre de visión separada en BF16. El autor reporta métricas de fidelidad frente a BF16 medidas con MLX 0.32.4 sobre CUDA: KL de 0,1425 y Top-1 del 88,55% en WikiText-2; KL de 0,1930 y Top-1 del 90,13% en chat; y KL de 0,0662 y Top-1 del 92,36% en texto reservado. La variante de 8 bits del mismo autor alcanza KL de 0,0386, 0,1198 y 0,0165 respectivamente, lo que cuantifica la pérdida adicional introducida por los 4 bits.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión incluida en BF16.
- Razonamiento y respuesta multi-turno en formato chat.
- Decodificación especulativa mediante el borrador DFly2, con API de streaming (`stream_generate`) y estadísticas (`SpecStats`).
- Ejecución en Apple Silicon a través de `mlx-lm` (versión 0.32.2 recomendada), con soporte de `generate`, `chat` y `server`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multilingüe en inglés y chino: el modelo puede mantener diálogos multi-turno mediante `mlx_lm.chat`, aprovechando sus 49B parámetros activos para respuestas de calidad con un coste de cómputo contenido por token.
- Análisis de imágenes con descripción textual: al incluir torre de visión en BF16 y pipeline image-text-to-text, es adecuado para tareas de captioning, respuesta visual a preguntas y extracción de información de documentos escaneados.
- Generación de texto de alta calidad en estaciones de trabajo Apple Silicon: con 447,6 GB de pesos en texto, puede desplegarse en equipos con memoria unificada muy grande (Mac Studio con 512 GB o superior) usando `mlx_lm.server` como API compatible.
- Aceleración de inferencia mediante decodificación especulativa: el borrador DFly2 permite reducir la latencia en generación autoregresiva, útil en aplicaciones interactivas donde el tiempo hasta el primer token y el throughput importan.
- Evaluación comparativa de cuantizaciones: las métricas de KL y Top-1 frente a BF16 publicadas por el autor permiten a investigadores medir el impacto de la cuantización a 4 bits en tareas de chat y texto general.
- Prototipado de investigación en modelos MoE de gran escala: al ser una redistribución MLX de tencent/Hy4, sirve para estudiar el comportamiento de un MoE de 770B en entornos locales sin infraestructura de datacenter.
- Integración en pipelines de generación de contenido en inglés y chino: la combinación de texto e imagen permite generar descripciones, resúmenes y respuestas contextualizadas en ambos idiomas.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a BF16 (MLX 0.32.4 sobre CUDA), no benchmarks de tareas estándar como MMLU o HumanEval:

| Cuantización | Tamaño (pesos de texto) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 447,6 GB | 0,1425 | 88,55% | 0,1930 | 90,13% | 0,0662 | 92,36% |
| Xylolabs MLX 8-bit | 819,6 GB | 0,0386 | 94,12% | 0,1198 | 93,56% | 0,0165 | 96,09% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos de texto en 4 bits ocupan 447,6 GB; el repositorio completo, incluyendo torre de visión y DFly2, suma 456,6 GB. La variante de 8 bits ocupa 819,6 GB de texto y 828,7 GB en total.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon; no se documenta soporte para GPU NVIDIA o AMD en esta distribución. El autor midió las métricas de fidelidad con MLX 0.32.4 sobre CUDA, pero la ejecución documentada es vía `mlx-lm`.
- Cabe en consumer GPU: no en el sentido habitual; requiere equipos Apple Silicon con memoria unificada de al menos ~512 GB para la variante de 4 bits.
- Opciones de despliegue: `mlx-lm` 0.32.2 con `--trust-remote-code`, mediante `mlx_lm.generate`, `mlx_lm.chat` y `mlx_lm.server`; decodificación especulativa con `dfly_v4` y `speculative_v4`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy4-MLX-4bit | 770B totales / 49B activos | no disponible | MLX safetensors (4-bit) | tencent-hy-license | Hugging Face |
| Xylolabs/Hy4-MLX-8bit | 770B totales / 49B activos | no disponible | MLX safetensors (8-bit) | tencent-hy-license | Hugging Face |
| tencent/Hy4 (base) | 770B totales / 49B activos | no disponible | safetensors (BF16) | tencent-hy-license | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base disponibles en la información proporcionada; no se dispone de datos de modelos alternativos de la misma categoría para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce una divergencia medible frente a BF16: KL de 0,1425 en WikiText-2 y Top-1 del 88,55%, con pérdida adicional respecto a la variante de 8 bits.
- El modelo solo soporta inglés y chino según los metadatos; no se documenta cobertura de otros idiomas.
- La longitud de contexto no está disponible en la información proporcionada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- La licencia Tencent Hy License, Version 1.0, es de tipo "other" y no equivale a una licencia permisiva estándar; es necesario revisar el fichero LICENSE antes de cualquier uso comercial.
- El tamaño del repositorio (456,6 GB) y de los pesos (447,6 GB en texto) exige hardware con memoria unificada muy grande; no es viable en GPU de consumo convencionales.
- El código `hy_v4.py` incluye fragmentos de Transformers y mlx-lm con sus propias licencias (`LICENSE.transformers`, `NOTICE`), que deben respetarse en redistribuciones.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- La ejecución requiere `--trust-remote-code`, lo que implica ejecutar código remoto del repositorio; debe revisarse antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4/tree/c10c0de5b6f850703fb0a90e65d1c32b558b9167
- Variante 8-bit: https://huggingface.co/Xylolabs/Hy4-MLX-8bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/hy4-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets y código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
