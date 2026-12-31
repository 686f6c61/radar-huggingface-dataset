# netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-4bit

## Resumen

Qwen3.6-35B-A3B-LayerFit-MLX-4bit es una cuantización de 4 bits del modelo mixto de expertos Qwen3.6-35B-A3B (unos 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token) realizada por NetProjects bajo la técnica propietaria LayerFit, orientada a Apple Silicon. El modelo consumidor es una conversión en formato MLX que conserva la torre de visión en bf16, por lo que mantiene la modalidad image-text-to-text y puede cargarse con mlx-vlm y mlx-lm sin modificaciones.

El problema que resuelve es el de ejecutar un MoE de 35B con contexto de 262K en Macs de memoria unificada moderada: la compresión LayerFit asigna bits de forma no uniforme por capa (expertos enrutados, experto compartido, bloques de atención lineal, atención, embeddings y cabeza de salida) dentro de un presupuesto fijo de tamaño, en lugar de aplicar la misma precisión a todas las capas. El resultado son 21,6 GB en disco con un 95,2 % de acuerdo top-1 frente a la referencia bf16, frente al 90,3 % de una cuantización uniforme de 4 bits.

Es relevante ahora porque ejemplifica dos tendencias simultáneas: la cuantización mixta guiada por sensibilidad por capa como alternativa a la uniforme en modelos MoE, y la distribución de modelos grandes de visión-lenguaje en el ecosistema local de Apple (mlx-vlm, mlx-lm, LM Studio) sin depender de GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.6 MoE (tipo `qwen3_5_moe`); componentes de atención lineal y atención estándar, con torre de visión conservada en bf16 |
| Parametros totales | ~35B (según nombre y model card; recuento sin verificar en la ficha de Hugging Face) |
| Parametros activos | ~3B por token (modelo mixto de expertos) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 4 bits (MLX, precisión mixta LayerFit por capa); el autor ofrece builds de 2, 2.5 y 3 bits |
| Idiomas soportados | No disponible (el autor indica que el conjunto de evaluación cubre inglés, otros idiomas, código, llamadas a herramientas y matemáticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 21,6 GB en disco |

## Arquitectura y entrenamiento

Sobre el modelo base Qwen/Qwen3.6-35B-A3B (revisión `345d467`), el autor ha aplicado una cuantización mixta de 4 bits. LayerFit mide la degradación de cada subcomponente del modelo a baja precisión —expertos enrutados, experto compartido, bloques de atención lineal y de atención de cada capa, embeddings y cabeza de salida— y reparte un presupuesto fijo de bits allí donde más impacto tiene. El router y la puerta del experto compartido permanecen en bf16, y la torre de visión se mantiene íntegra en bf16, lo que explica que el tamaño total supere el de los pesos del modelo de lenguaje.

La model card no especifica los datos de entrenamiento del modelo base (número de tokens, composición del dataset, presencia de fases de RLHF o DPO); esa información corresponde a la ficha oficial de Qwen3.6-35B-A3B. Tampoco se documenta ninguna innovación de decodificación especulativa ni de atención en la cuantización. El único dato de entrenamiento/ajuste propio del autor es la receta de búsqueda por capa, publicada en `layerfit-recipe.json`.

## Capacidades

- Generación de texto en modo conversacional.
- Razonamiento con modo de pensamiento activado por defecto; puede desactivarse con `enable_thinking: false` en los argumentos de la plantilla de chat.
- Capacidad multimodal image-text-to-text: procesa una o varias imágenes acompañadas de texto.
- Soporte de tool calling y function calling, según la evaluación del autor sobre tráfico de llamadas a herramientas.
- Capacidad de matemáticas (GSM8K-20 con pensamiento desactivado: 18/20 según el autor).
- Capacidad de código, evaluada en el conjunto de prueba del autor.
- Capacidad multilingüe, evaluada con pasajes en inglés y otros idiomas.
- Carga en stock con mlx-vlm (visión + texto) y mlx-lm (solo texto).
- Compatible con LM Studio según las etiquetas del repositorio.

## Casos de uso

- Asistente local de visión en Mac: describir o analizar capturas, fotografías y documentos escaneados mediante `mlx_vlm.generate` con `--image`, sin salida a la nube y con la torre de visión en bf16 para no degradar la percepción visual.
- Análisis de documentos largos: el contexto de 262K permite ingerir contratos, informes o repositorios completos y responder preguntas sobre ellos en una sola pasada, con el ahorro de memoria del 4-bit.
- Asistentes con tool calling en estación de trabajo: integrar el modelo con mlx-lm en scripts que invocan herramientas locales (shell, APIs internas) aprovechando el soporte de llamadas a funciones de Qwen3.6.
- Generación de código en editor local: LM Studio o un servidor MLX local pueden servir al modelo para autocompletado y refactorización sin GPU NVIDIA, con las muestras recomendadas por Qwen (temperature 1.0, top_p 0.95, top_k 20, presence_penalty 1.5).
- Evaluación de cuantizaciones en investigación: el repositorio sirve como caso de estudio reproducible de LayerFit, con `layerfit-recipe.json` y métricas de acuerdo top-1 y divergencia KL frente a bf16.
- Prototipado de agentes multi-paso: los 3B de parámetros activos por token reducen el coste por paso en bucles de razonamiento largos, útil para agentes de navegación o de manipulación de archivos en local.
- Moderación y clasificación de contenido multimodal: pipelines de revisión que clasifican imagen + texto combinados, con la opción de desactivar el modo pensamiento para reducir latencia.

## Benchmarks y rendimiento

Métricas publicadas por el autor de la cuantización (no del modelo base), medidas el 28 de noviembre de 2026 en un MacBook Pro M5 Max, sobre pesos del modelo de lenguaje (visión excluida), con 32 pasajes de 512 tokens en inglés, otros idiomas, código, llamadas a herramientas y matemáticas, frente a la conversión MLX bf16 de Qwen/Qwen3.6-35B-A3B:

| Build | Pesos del modelo de lenguaje | Acuerdo top-1 con bf16 | Error (KL) |
|---|---|---|---|
| 4 bits uniforme (mismos bits por capa) | 19,5 GB | 90,3 % | 0,0509 |
| 4 bits mixto simple (expertos 4 bits, resto 8 bits) | 20,7 GB | 95,1 % | 0,0134 |
| **LayerFit 4 bits (este build)** | **20,7 GB** | **95,2 %** | **0,0129** |

Además, el autor reporta GSM8K-20 con modo pensamiento desactivado: 18/20.

No se han publicado en la información disponible resultados de benchmarks (MMLU, HumanEval, GSM8K completo, etc.) del modelo base en esta ficha; el autor remite a la model card oficial de Qwen3.6-35B-A3B.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: 21,6 GB de pesos en disco; con sobrecarga de contexto, macOS y KV cache, el autor indica que el build encaja en Macs de 48 GB o en Macs de 32 GB en modo "stretch" (ajustando `iogpu.wired_limit_mb` a ~75 % de la RAM).
- Builds alternativos del mismo autor: 2 bits (10,3 GB, texto solo, recomendado para 16 GB en modo stretch), 2,5 bits (13,7 GB, 24 GB) y 3 bits (16,1 GB, 32 GB).
- GPU recomendadas: Apple Silicon (medido en MacBook Pro M5 Max). No hay soporte oficial para CUDA en este formato; el modelo solo carga en MLX.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada suficiente; no es un formato para RTX 4090 ni para GPUs NVIDIA en general sin reconversión.
- Opciones de despliegue: mlx-vlm (`python -m mlx_vlm.generate`), mlx-lm (`mlx_lm.generate`), LM Studio.
- Latencia y throughput: no disponibles; el autor no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (bf16, oficial) | ~35B totales / ~3B activos | 262K | bf16 | Apache-2.0 | Hugging Face (Qwen) |
| Qwen3.6-35B-A3B-LayerFit-MLX-4bit (este) | ~35B / ~3B activos | 262K | 4 bits mixto por capa, MLX | Apache-2.0 | Hugging Face (netprojects) |
| Qwen3.6-35B-A3B-LayerFit-MLX-3bit | ~35B / ~3B activos | 262K | 3 bits, MLX | Apache-2.0 | Hugging Face (netprojects), 16,1 GB |
| Qwen3.6-35B-A3B-LayerFit-MLX-2.5bit | ~35B / ~3B activos | 262K | 2,5 bits, MLX | Apache-2.0 | Hugging Face (netprojects), 13,7 GB |
| Qwen3.6-35B-A3B-LayerFit-MLX-2bit | ~35B / ~3B activos | 262K | 2 bits, MLX, solo texto | Apache-2.0 | Hugging Face (netprojects), 10,3 GB |

No se dispone de datos comparativos con cuantizaciones GGUF del mismo modelo base ni con otros MoE multimodales de tamaño parecido en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida frente a bf16: 95,2 % de acuerdo top-1 y KL 0,0129 según el propio autor, medido sobre un conjunto reducido (32 pasajes de 512 tokens); las tareas sensibles a precisión pueden degradarse más de lo que sugiere esa muestra.
- El repositorio no ofrece resultados de benchmarks oficiales del modelo base; no debe asumirse equivalencia perfecta con Qwen3.6-35B-A3B.
- Exclusivo de Apple Silicon y del ecosistema MLX: no se puede cargar en vLLM, TGI, llama.cpp ni Ollama sin convertir los pesos.
- La torre de visión se mantiene en bf16, lo que añade consumo de memoria no trivial respecto a los 20,7 GB de los pesos del modelo de lenguaje; el tamaño del repositorio (21,7 GB) refleja ese extra.
- Licencia Apache-2.0: permite uso comercial y redistribución con atribución y cumplimiento de los términos; el trademark LayerFit pertenece a NetProjects y el modelo no está afiliado a Alibaba Cloud ni al equipo de Qwen.
- Recuento de parámetros sin verificar en la ficha de Hugging Face; no conviene inferir tamaño de pesos o VRAM exactos a partir de esa cifra.
- Riesgo de alucinación inherente a modelos de 35B con solo ~3B activos por token, especialmente en tareas con contexto muy largo (262K) donde la degradación por longitud no está documentada.
- No hay datos publicados de sesgo, idiomas exactamente soportados ni latencias en producción; conviene validar en el entorno objetivo antes de desplegar.
- Descargas y visibilidad muy bajas (51 descargas, 0 likes en el momento de la consulta): ecosistema de validación pequeño.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Build de 2 bits: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2bit
- Build de 2.5 bits: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2.5bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-3bit
- Colección LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
