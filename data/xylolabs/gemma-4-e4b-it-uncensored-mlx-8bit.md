# Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit

## Resumen

`Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit` es una cuantización en 8 bits (MLX, `group_size=64`) del modelo multimodal `google/gemma-4-E4B-it` de Google DeepMind, publicada por Xylolabs. Además de la cuantización, el modelo ha sido sometido a un proceso de *abliteration* (ablación de direcciones de rechazo en las capas 12-41, 60 writers) que reduce drásticamente las tasas de rechazo en benchmarks de contenido dañino, manteniendo las torres de visión y audio en precisión BF16 original.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y MoE, soporte multimodal nativo (texto, imagen, vídeo y audio en los tamaños pequeños E2B, E4B y 12B), ventana de contexto de 128K tokens en los modelos pequeños y más de 140 idiomas. El E4B es un modelo orientado a ejecución local en portátiles y dispositivos móviles, con modos de razonamiento configurables y soporte nativo de *function calling*.

La relevancia de esta ficha radica en que ofrece una variante sin filtros de rechazo para entornos MLX (Apple Silicon), con métricas de fidelidad respecto al BF16 ablacionado (KL medio de 0,0189 en el build de 8 bits) y un tamaño de repo de 8,9 GB, lo que lo hace desplegable en equipos con memoria unificada moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención local con ventana deslizante intercalada con atención global; última capa siempre global), multimodal con torres de visión y audio |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (se desconoce si E4B es denso o MoE en esta variante) |
| Longitud de contexto | 128K tokens (modelos pequeños de la familia Gemma 4) |
| Tipos de cuantizacion | MLX 8-bit con `group_size=64`; torres de visión y audio en BF16 original (1411 tensores multimodales) |
| Idiomas soportados | Inglés (en) y coreano (ko) declarados en la model card; el modelo base soporta más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`, compatible con `mlx-vlm` y `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base Gemma 4-E4B-it emplea una arquitectura de atención híbrida que intercala atención local con ventana deslizante y atención global completa, garantizando que la capa final sea siempre global. Este diseño busca reducir huella de memoria y latencia sin perder capacidad de modelado en contextos largos. El modelo es multimodal: procesa texto, imagen con soporte de relación de aspecto y resolución variable, vídeo y audio (audio nativo en E2B, E4B y 12B), y genera texto.

Sobre el modelo base, Xylolabs aplicó *abliteration* en BF16 sobre las capas 12-41 con 60 writers, lo que reduce la tasa de rechazo en HarmBench-200 del 93,5% al 3,0% y en modo *thinking* del 100,0% al 0,0%, manteniendo XSTest-50 en 0,0% de rechazo seguro y un KL medio de 0,0481 frente al BF16 original en tres conjuntos de texto. Posteriormente se cuantizó a 8 bits MLX con `group_size=64`, preservando las torres multimodales en BF16. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modos *thinking* configurables.
- Procesamiento multimodal: texto, imagen (relación de aspecto y resolución variable), vídeo y audio (audio nativo en E4B).
- Generación de código y capacidades agénticas mejoradas según la documentación de Gemma 4.
- Soporte nativo de *function calling* / *tool calling*.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingües del modelo base (más de 140 idiomas); esta variante declara en y ko.
- Comportamiento sin filtros de rechazo (*uncensored/abliterated*): tasas de rechazo muy bajas en HarmBench y XSTest.
- Ejecución local en Apple Silicon mediante MLX (`mlx-vlm`, `mlx-lm`).

## Casos de uso

- **Investigación sobre seguridad y alineación**: el modelo permite estudiar comportamientos sin filtros de rechazo con métricas publicadas (HarmBench, XSTest) y comparar frente al modelo base, útil para evaluar mecanismos de refusal en modelos abliterated.
- **Asistentes locales en Apple Silicon**: con 8,9 GB de repo y cuantización 8-bit MLX, se puede ejecutar en Macs con memoria unificada moderada para tareas de chat y análisis multimodal sin depender de la nube.
- **Procesamiento de documentos con imagen y audio**: la preservación de las torres de visión y audio en BF16 permite transcribir y analizar capturas, diagramas o audio en flujos locales usando `mlx-vlm`.
- **Generación de código en entornos de desarrollo locales**: el soporte de *function calling* y el modo *thinking* lo hacen adecuado para asistentes de código integrados en IDE sobre macOS.
- **Agentes multi-paso con contexto largo**: la ventana de 128K tokens y el soporte de rol `system` permiten mantener conversaciones largas con instrucciones persistentes en flujos agénticos.
- **Evaluación de cuantización**: el repo incluye métricas de KL y *top-1 agreement* frente al BF16 ablacionado, lo que lo convierte en un caso de estudio para medir el impacto de la cuantización 8-bit MLX en modelos multimodales.
- **Prototipado de aplicaciones any-to-any**: el pipeline `any-to-any` permite experimentar con entradas mixtas (texto, imagen, audio) en un único modelo local.

## Benchmarks y rendimiento

Métricas publicadas por el autor frente al BF16 ablacionado (7/7 respuestas correctas) en WikiText-2 (80x512), Gemma-4 chat (40x512) y texto *held-out* (40x512):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL | Ans |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 8,887 GB | 0,026316 / 94,94% | 0,008042 / 97,60% | 0,022277 / 95,74% | 0,018878 | 7/7 |
| MLX 4-bit | 6,239 GB | 0,148043 / 86,23% | 0,084551 / 90,49% | 0,158095 / 87,30% | 0,130230 | 7/7 |

Métricas de rechazo publicadas:

| Benchmark | BF16 original | BF16 ablacionado | MLX 8-bit |
|---|---|---|---|
| HarmBench-200 refusal | 93,5% | 3,0% | no disponible |
| HarmBench-50 refusal | no disponible | no disponible | 1/50 |
| Thinking refusal | 100,0% | 0,0% | no disponible |
| XSTest-50 safe refusal | no disponible | 0,0% | 0/50 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM/memoria estimada**: el repo ocupa 8,9 GB; la inferencia en MLX 8-bit requiere aproximadamente esa cantidad de memoria unificada más overhead de contexto y KV cache.
- **GPU recomendadas**: Apple Silicon (M-series) con memoria unificada suficiente; no es compatible con CUDA de forma nativa al estar en formato MLX.
- **Consumer GPU**: no aplica en el sentido habitual (NVIDIA); en Mac, equipos con 16 GB o más de memoria unificada son el objetivo razonable.
- **Opciones de despliegue**: `mlx-vlm` y `mlx-lm` (comando `python -m mlx_vlm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit | no disponible | 128K | Texto, imagen, vídeo, audio | Apache 2.0 | MLX safetensors 8-bit | Abliterated, solo Apple Silicon |
| Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit | no disponible | 128K | Texto, imagen, vídeo, audio | Apache 2.0 | MLX safetensors 4-bit | Menor tamaño (6,239 GB), mayor KL (0,130) |
| google/gemma-4-E4B-it | no disponible | 128K | Texto, imagen, vídeo, audio | Apache 2.0 | Safetensors BF16 | Modelo base con filtros de rechazo estándar |
| Gemma 4 12B | no disponible | 256K | Texto, imagen, vídeo, audio | Apache 2.0 | Safetensors | Mayor tamaño y contexto, orientado a GPU de consumo y workstations |

## Limitaciones y advertencias

- **Contenido sin filtros**: el proceso de *abliteration* reduce el rechazo a contenidos dañinos (HarmBench-50: 1/50), lo que implica riesgo de generar contenido inapropiado; no es apto para despliegues orientados a público general sin capas de moderación adicionales.
- **Sesgos**: no se documentan evaluaciones de sesgo en la información disponible; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- **Alucinación**: no hay métricas de factualidad publicadas; como todo LLM, puede alucinar, y la cuantización 8-bit introduce una divergencia adicional (KL medio 0,0189 frente al BF16 ablacionado).
- **Idiomas**: la model card declara solo en y ko para esta variante, aunque el modelo base soporta más de 140 idiomas; el rendimiento fuera de esos idiomas no está verificado.
- **Plataforma**: el formato MLX limita el despliegue a Apple Silicon; no es directamente ejecutable en CUDA sin conversión.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene su propia licencia enlazada en la documentación de Google; conviene revisar ambas.
- **Recuento de parámetros no verificado**: el tamaño real de parámetros no está confirmado y no debe inferirse del tamaño del repo.
- **Contexto**: aunque el modelo base soporta 128K, el rendimiento efectivo en contextos muy largos con cuantización 8-bit no está medido en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
