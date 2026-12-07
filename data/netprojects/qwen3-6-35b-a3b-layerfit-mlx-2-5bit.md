# netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2.5bit

## Resumen

Qwen3.6-35B-A3B-LayerFit-MLX-2.5bit es una cuantización de precisión mixta del modelo Qwen3.6-35B-A3B de Qwen (Alibaba Cloud), publicada por NetProjects (Paris Michalas) para su ejecución en Apple Silicon mediante el framework MLX. El modelo base es un transformer de mezcla de expertos (MoE) con 35.107.181.936 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, lo que permite un equilibrio entre capacidad y coste computacional por paso de decodificación.

La innovación principal de esta ficha no reside en el modelo base, sino en la técnica de cuantización LayerFit™, que realiza una búsqueda por capas para asignar los bits de forma no uniforme: mide la sensibilidad de cada componente (expertos enrutados, experto compartido, bloques de atención lineal y atención, embeddings y cabeza de salida) y distribuye un presupuesto fijo de tamaño donde más ayuda. El resultado ocupa 13,7 GB en disco, mantiene la torre de visión en bf16 y conserva un contexto de 262K tokens con el modo thinking activado por defecto.

Es relevante ahora porque demuestra que un modelo MoE de 35B con capacidades multimodales (image-text-to-text) puede ejecutarse en un Mac de 24 GB de memoria unificada con una degradación medida y documentada frente a bf16 (85,7 % de acuerdo top-1 y KL de 0,1242 en el arnés del autor), algo que las cuantizaciones uniformes no logran con el mismo presupuesto de tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con atención lineal y atención, y torre de visión; tipo `qwen3_5_moe` |
| Parametros totales | 35.107.181.936 |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | 2,5 bits de precisión mixta (LayerFit); expertos en 2/3 bits, resto en 4 bits; router y compuerta del experto compartido en bf16; torre de visión en bf16 |
| Idiomas soportados | No disponible (la model card no enumera idiomas; el arnés de evaluación incluye inglés, otros idiomas, código, tool calls y matemáticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX |
| Tamano en disco | 13,7 GB (repo completo); pesos del modelo de lenguaje 12,8 GB |
| Libreria | mlx (compatible con mlx-vlm y mlx-lm) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.6-35B-A3B (revision `345d467`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con aproximadamente 3B de parámetros activos por token sobre un total de 35,1B. La arquitectura combina bloques de atención lineal y atención estándar, e incorpora un experto compartido además de los expertos enrutados, un router y una cabeza de salida. Dispone de torre de visión, lo que habilita la pipeline image-text-to-text. El contexto nativo es de 262K tokens y el modo thinking está activado por defecto.

Sobre el entrenamiento del modelo base, la información proporcionada no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO; esos datos deben consultarse en la model card de Qwen. La aportación técnica de esta publicación es la cuantización LayerFit: en lugar de asignar los mismos bits a todas las capas, se mide primero la degradación de cada componente a baja precisión y después se rellena un presupuesto fijo de tamaño donde más contribuye a preservar la fidelidad. El router y la compuerta del experto compartido se mantienen en bf16, y la torre de visión también en bf16, de modo que el modelo carga en mlx-vlm y mlx-lm estándar sin modificaciones. La receta exacta está en `layerfit-recipe.json`.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262K tokens.
- Razonamiento con modo thinking activado por defecto y desactivable mediante `enable_thinking: false` en los argumentos de la plantilla de chat.
- Comprensión de imágenes (image-text-to-text), incluido el procesamiento de dos imágenes en una misma petición según el smoke test del autor.
- Generación de código y matemáticas, evaluadas en el arnés del autor (GSM8K-20 con thinking desactivado: 18/20).
- Soporte de tool calling / function calling, incluido en el conjunto de evaluación del arnés.
- Capacidades multilingües: el arnés incluye «otros idiomas» además del inglés, aunque la model card no enumera idiomas concretos.
- Compatibilidad con mlx-vlm (visión y texto) y mlx-lm (solo texto).
- Carga en LM Studio según las etiquetas del repositorio.

## Casos de uso

- Asistente local en Mac de 24 GB: el modelo cabe en 13,7 GB, dejando margen para macOS y prompts largos, por lo que puede usarse como asistente conversacional privado sin conexión a servicios en la nube.
- Análisis de documentos e imágenes: con la torre de visión en bf16 y 262K de contexto, permite introducir capturas, diagramas o páginas escaneadas junto a texto largo y formular preguntas sobre ellos en una sola petición.
- Generación de código en local: el soporte de tool calling y el modo thinking permiten integrarlo en flujos de edición de código o revisión de parches ejecutados íntegramente en el portátil.
- Prototipado de agentes multi-paso: el contexto largo y el razonamiento con thinking facilitan cadenas de razonamiento con historial extenso, útil para pruebas de agentes antes de desplegar en infraestructura mayor.
- Evaluación de cuantizaciones: al publicar la receta LayerFit y métricas de acuerdo top-1 y KL frente a bf16, sirve como referencia para comparar estrategias de cuantización en Apple Silicon.
- Razonamiento matemático asistido: con thinking activado y sampling recomendado (temperatura 1.0, top_p 0.95, top_k 20, presence_penalty 1.5), adecuado para resolver problemas paso a paso en local.
- Procesamiento por lotes en estaciones de trabajo Mac: con 32 GB o 48 GB puede ejecutarse la variante de 3 o 4 bits para tareas de mayor volumen manteniendo el mismo pipeline.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la cuantización LayerFit con una mezcla uniforme de 2,5 bits del mismo modelo base, usando los mismos elementos de prueba y la misma referencia bf16. El arnés cubre solo los pesos del modelo de lenguaje (visión excluida), con 32 pasajes de 512 tokens en inglés, otros idiomas, código, tool calls y matemáticas.

| Build | Pesos del modelo de lenguaje | Acuerdo top-1 con bf16 | Error (KL) |
|---|---|---|---|
| Mezcla uniforme 2,5 bits (expertos 2/3 bits, resto 4 bits) | 12,8 GB | 82,3 % | 0,1903 |
| LayerFit 2,5 bits (esta build) | 12,8 GB | 85,7 % | 0,1242 |

Resultado adicional: GSM8K-20 con thinking desactivado, 18/20. Medido en un MacBook Pro M5 Max el 28 de noviembre de 2026. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, etc.) para esta cuantización; deben consultarse en la model card del modelo base Qwen3.6-35B-A3B.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,7 GB en disco; el autor recomienda un Mac de 24 GB para esta build, con margen para macOS y prompts largos.
- Builds alternativas del mismo modelo: 2 bits (10,3 GB, para 16 GB en modo stretch y solo texto), 3 bits (16,1 GB, para 32 GB o 24 GB en stretch) y 4 bits (21,6 GB, para 32 GB en stretch o 48 GB).
- GPU recomendadas: Apple Silicon (medido en MacBook Pro M5 Max). No se indica soporte para GPU NVIDIA ni CUDA en la información disponible.
- Modo stretch: el autor sugiere `sudo sysctl iogpu.wired_limit_mb=<aproximadamente 75 % de la RAM en MB>` para permitir que la GPU use más memoria, con efecto hasta el reinicio.
- Opciones de despliegue: mlx-vlm (visión y texto), mlx-lm (texto), LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-LayerFit-MLX-2.5bit (esta ficha) | 35,1B totales / ~3B activos | 262K | 2,5 bits LayerFit, 13,7 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen3.6-35B-A3B-LayerFit-MLX-2bit | 35,1B totales / ~3B activos | 262K | 2 bits, 10,3 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen3.6-35B-A3B-LayerFit-MLX-3bit | 35,1B totales / ~3B activos | 262K | 3 bits, 16,1 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen3.6-35B-A3B-LayerFit-MLX-4bit | 35,1B totales / ~3B activos | 262K | 4 bits, 21,6 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen3.6-35B-A3B (base) | 35,1B totales / ~3B activos | 262K | bf16 | Apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de comparaciones con modelos de otros fabricantes de la misma categoría (por ejemplo, otras familias MoE con ~3B activos); esos datos no están disponibles.

## Limitaciones y advertencias

- La cuantización a 2,5 bits introduce degradación medible: 85,7 % de acuerdo top-1 y KL de 0,1242 frente a bf16 en el arnés del autor, por lo que no equivale al modelo original en tareas sensibles.
- El arnés de evaluación excluye la torre de visión, de modo que el rendimiento multimodal cuantizado no está cuantificado más allá del smoke test del autor.
- El smoke test se limita a tres casos (pregunta sobre imagen sin thinking, con thinking y dos imágenes); no constituye una validación exhaustiva.
- Los benchmarks estándar del modelo base no se reproducen en esta ficha; deben consultarse en la model card de Qwen.
- La model card no enumera los idiomas soportados, por lo que la cobertura multilingüe no puede verificarse para esta build.
- El modelo está pensado para Apple Silicon y MLX; no se indica compatibilidad con CUDA, vLLM, TGI ni llama.cpp en la información disponible.
- El modo thinking está activado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva explícitamente.
- Riesgo de alucinación inherente al modelo base, acentuado potencialmente por la cuantización agresiva de los expertos enrutados.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Cloud ni al equipo de Qwen; LayerFit™ es una marca registrada de NetProjects.
- El repositorio tiene 65 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Build de 2 bits: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-4bit
- Colección de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
