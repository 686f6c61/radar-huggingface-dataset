# Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo DeepSeek-V4.1-Flash-1214, publicada por Xylolabs. El modelo base es un modelo multimodal de DeepSeek AI que acepta entradas de imagen y texto (pipeline `image-text-to-text`) y que, según la model card, rinde a la par de modelos open source varias veces más grandes en tareas de agentes de código, uso de terminal y razonamiento matemático.

La cuantización está empaquetada en el formato propietario `oMLX` (`omlx_deepseek_v41` v1) con 432,03 GB repartidos en 48 shards, frente a los 510,30 GB del checkpoint original. Los expertos enrutados del backbone, las proyecciones densas y los pesos MTP se mantienen en la precisión original MXFP4/MXFP8, mientras que `attn.wo_a`, la visión y las normas quedan en BF16 y las tablas Engram usan cuantización afín de 4 bits con `group_size=32`.

Es relevante porque permite ejecutar un modelo de más de 129.000 millones de parámetros en hardware Apple Silicon mediante MLX, con una pérdida de calidad medida (KL medio de 0,0497 y 92,72 % de acuerdo top-1 frente al checkpoint original) y licencia MIT, lo que facilita su uso comercial y su inspección.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto; incluye pesos MTP y tablas Engram |
| Parámetros totales | 129.060.546.354 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits MLX en formato oMLX; expertos y proyecciones densas en MXFP4/MXFP8 sin pérdida, `attn.wo_a`, visión y normas en BF16, tablas Engram en 4 bits afín (`group_size=32`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (`safetensors`, 48 shards, 432,03 GB); formato oMLX `omlx_deepseek_v41` v1 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de DeepSeek AI, con capacidades multimodales de imagen y texto, pesos MTP (multi-token prediction) y tablas Engram. La model card menciona además una carpeta `encoding` con una implementación de referencia en Python para la codificación de prompts. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La cuantización de Xylolabs no altera la precisión de los componentes críticos: los expertos enrutados, las proyecciones densas y los pesos MTP permanecen en MXFP4/MXFP8, mientras que `attn.wo_a`, el codificador de visión y las capas de normalización se conservan en BF16. Solo las tablas Engram se cuantizan a 4 bits con cuantización afín y tamaño de grupo 32. Según la model card, la versión 1214 mejora sobre la 1017 en el uso de llamadas a herramientas en paralelo, reduciendo el número de rondas y el tiempo de espera en tareas de agente.

## Capacidades

- Generación de texto y razonamiento en conversaciones multi-turno.
- Comprensión de imágenes combinada con texto (pipeline `image-text-to-text`).
- Agentes de código y uso de terminal: la model card reporta resultados en Terminal-Bench 4.1, Terminal-Bench Science 0.1, SWE-sweep y OSWorld V2.1.
- Llamada a herramientas en paralelo (parallel tool calling), que reduce las rondas de llamadas y el tiempo total de tarea.
- Razonamiento matemático de nivel investigación (evaluado en THU-ResearchMath).
- Predicción multi-token (MTP) como componente del modelo.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes de código autónomos: el modelo puede resolver tareas de edición de repositorio y ejecución en terminal, como indican los resultados en Terminal-Bench 4.1 (61,1) y SWE-sweep (13,1) con el harness de Claude Code; su llamada a herramientas en paralelo reduce el tiempo de finalización de tareas largas.
- Automatización de escritorio y flujos GUI: el resultado de 83,3 en OSWorld V2.1 lo hace adecuado para agentes que operan interfaces gráficas en entornos controlados.
- Asistentes de investigación matemática: con 65,7 en THU-ResearchMath, puede emplearse como apoyo en demostraciones y problemas de nivel avanzado, siempre con verificación humana.
- Análisis de documentos con imágenes: al aceptar imagen y texto, sirve para extraer información de capturas, diagramas o documentos escaneados en pipelines de procesamiento.
- Evaluación local en Apple Silicon: al estar en formato MLX, permite probar y desarrollar sobre Mac con chips Apple sin depender de GPUs NVIDIA, útil para prototipado e investigación.
- Despliegue con licencia permisiva: la licencia MIT facilita integrar el modelo en productos comerciales internos o distribuidos, sujeto a las obligaciones de atribución.
- Comparación de cuantizaciones: al existir variantes GGUF, NVFP4, MLX-4bit y MLX-3bit del mismo modelo, permite medir el compromiso entre tamaño, latencia y calidad en un entorno concreto.

## Benchmarks y rendimiento

La model card incluye dos conjuntos de resultados. El primero mide la fidelidad de la cuantización frente al checkpoint original en 2x NVIDIA H200 (PyTorch 2.15.0+cu132), con 8.176 tokens por split y 40 prompts greedy (33 directos, 7 de razonamiento):

| Split | KL vs upstream | Acuerdo top-1 | Perplejidad | PPL upstream |
|---|---|---|---|---|
| WikiText-2 | 0,065227 | 92,41 % | 3,1926 | 3,1291 |
| Chat | 0,032442 | 93,71 % | 6,4191 | 6,4227 |
| Held-out | 0,051416 | 92,04 % | 8,1653 | 8,1447 |
| Media | 0,049695 | 92,72 % | - | - |

La comprobación greedy de respuestas fue de 40/40.

El segundo conjunto compara el modelo base DeepSeek-V4.1-Flash-1214 con versiones anteriores y modelos de otros proveedores:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---|---|---|---|---|---|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Los benchmarks de agentes de código se evaluaron con el harness de Claude Code. THU-ResearchMath es un benchmark privado de la Universidad de Tsinghua con 65 problemas de matemáticas de nivel investigación.

## Requisitos de hardware

- VRAM o memoria unificada: el repo ocupa 432,03 GB en 48 shards, por lo que la inferencia completa requiere al menos ese espacio más overhead de activaciones y caché KV. No se dispone de estimaciones oficiales de memoria mínima.
- GPU recomendadas: la model card reporta mediciones de fidelidad en 2x NVIDIA H200, pero el formato MLX está orientado a Apple Silicon (memoria unificada de Mac con chip Apple).
- GPU de consumo: no disponible; el tamaño del checkpoint excede la memoria de cualquier GPU de consumo actual.
- Opciones de despliegue: librería `mlx` (formato oMLX); existen variantes GGUF y NVFP4 del mismo modelo para otros ecosistemas.
- Latencia y throughput: no disponibles; la model card menciona mejoras en la frontera de Pareto rendimiento-tiempo real en DeepSWE v1.1 y Terminal-Bench 4.1, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-MLX-4bit (este) | 129.060.546.354 | no disponible | MIT | MLX 4 bits (oMLX) | 432,03 GB; cuantización de Xylolabs |
| DeepSeek-V4.1-Flash-1214 (upstream) | no disponible | no disponible | MIT | safetensors | 510,30 GB; checkpoint original |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | no disponible | Versión anterior; peor en Terminal-Bench 4.1 (39,2 frente a 61,1) |
| DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | no disponible | Versión previa citada en la model card |
| Variantes Xylolabs GGUF / NVFP4 / MLX-3bit | 129.060.546.354 (base) | no disponible | MIT | GGUF, NVFP4, MLX 3 bits | Mismo modelo en otros formatos y precisiones |

## Limitaciones y advertencias

- La cuantización introduce pérdida medible: KL medio de 0,0497 y 92,72 % de acuerdo top-1 frente al upstream, con perplejidad ligeramente superior en WikiText-2 (3,1926 frente a 3,1291).
- El modelo base, según su propia model card, todavía queda por detrás de los principales modelos propietarios en varios benchmarks (por ejemplo, 65,7 frente a 86,2 en THU-ResearchMath).
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto; conviene validarlos antes de producción.
- El formato oMLX es específico de Xylolabs y de la librería MLX; no es portable a vLLM, llama.cpp u otros motores sin conversión.
- El tamaño de 432 GB exige hardware de memoria unificada muy grande; no cabe en GPU de consumo.
- Riesgo de alucinación inherente a modelos generativos; en tareas matemáticas y de agentes se recomienda verificación humana.
- La licencia MIT permite uso comercial, pero deben conservarse los avisos de licencia y atribución del upstream.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión anterior: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Variante GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Variante MLX-3bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Perfil de DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
