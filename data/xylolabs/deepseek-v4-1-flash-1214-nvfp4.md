# Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo DeepSeek-V4.1-Flash-1214, publicado por Xylolabs. Se trata de una conversión de precisión que reduce el peso del repositorio de 510,30 GB (upstream) a 428,99 GB repartidos en 48 shards, manteniendo el modelo base intacto en todo lo que no son los expertos enrutados del backbone. El modelo base lo desarrolla DeepSeek AI y se distribuye bajo licencia MIT.

La cuantización afecta únicamente a los expertos enrutados del backbone, que se transcodifican sin pérdida de MXFP4 a ModelOpt NVFP4; las tablas Engram usan MXFP4 con bloques de 32, mientras que la atención, los expertos compartidos, las 3 capas MTP, el codificador de visión, los embeddings y la cabeza de salida permanecen idénticos byte a byte al checkpoint original. El pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidad multimodal de entrada de imagen y texto.

Su relevancia radica en que permite desplegar un modelo de la familia DeepSeek-V4.1 en hardware con soporte NVFP4 (GPU NVIDIA Hopper y posteriores) con una huella de memoria un 16 % menor que el original y una degradación medida de apenas 0,0587 de KL medio frente al upstream, lo que lo hace candidato para inferencia en producción sin renunciar prácticamente a calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y capas MTP; codificador de visión incluido |
| Parametros totales | No disponible (el recuento de parámetros de la ficha de Hugging Face está sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, vía ModelOpt), MXFP4 con bloques de 32 (tablas Engram), FP8 y 8 bits (etiquetas del repo); atención, expertos compartidos, MTP, visión, embeddings y cabeza sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 428,99 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una versión mejorada de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. La arquitectura es de tipo transformer con mezcla de expertos (MoE): el checkpoint cuantizado distingue explícitamente entre "expertos enrutados del backbone", "expertos compartidos", tablas Engram y 3 capas MTP (multi-token prediction). También incorpora un codificador de visión, lo que confirma su naturaleza multimodal. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta versión cuantizada es el transcodificado sin pérdida de los expertos enrutados de MXFP4 a NVFP4 mediante ModelOpt, junto con el uso de MXFP4 en bloques de 32 para las tablas Engram. El resto de componentes se mantiene byte a byte igual al upstream, lo que minimiza el riesgo de regresión funcional. El modelo base incorpora además llamada paralela a herramientas (parallel tool calling), que según la model card reduce el número de rondas de llamada a herramientas y el tiempo de espera respecto a la versión 1017.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento (etiquetas think) distinguible en las evaluaciones del autor.
- Generación y edición de código, evaluada con arneses de agente de programación (Claude Code harness).
- Capacidades de agente de terminal y de sistema operativo (benchmarks Terminal-Bench y OSWorld).
- Razonamiento matemático de nivel investigación (benchmark THU-ResearchMath).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text, codificador de visión presente).
- Llamada a herramientas y function calling, con llamada paralela a herramientas para reducir rondas.
- Razonamiento multi-paso y uso en agentes, con 3 capas MTP para decodificación especulativa.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de programación autónomos: el modelo puede integrarse en arneses tipo Claude Code para resolver tareas de edición de repositorios (SWE-sweep) y tareas de terminal (Terminal-Bench 4.1), donde obtiene 61,1 y 13,1 respectivamente.
- Automatización de tareas de sistema operativo: con 83,3 en OSWorld V2.1, es adecuado para agentes que operan interfaces gráficas y flujos de escritorio en entornos controlados.
- Asistencia a la investigación matemática: con 65,7 en THU-ResearchMath, puede emplearse como apoyo en problemas de matemáticas de nivel investigación, siempre con verificación humana.
- Pipelines de razonamiento con llamada a herramientas: la llamada paralela a herramientas reduce las rondas de interacción, lo que lo hace útil en orquestadores que consultan varias APIs por paso.
- Procesamiento multimodal de documentos: al aceptar imagen y texto, puede extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados.
- Despliegue en producción con vLLM sobre GPU Hopper: el formato NVFP4 y la reducción de 510,30 GB a 428,99 GB permiten servir el modelo en clústeres con H200 o H100 con menor presión de memoria.
- Evaluación comparativa de cuantizaciones: el checkpoint sirve como referencia para medir el impacto de NVFP4 frente a GGUF, MLX-4bit y MLX-3bit del mismo modelo base.

## Benchmarks y rendimiento

Evaluación de la cuantización frente al checkpoint upstream, medida en 2x NVIDIA H200 con PyTorch 2.15.0+cu132 (8.176 tokens por split, 40 prompts greedy: 33 directos y 7 de razonamiento):

| Split | KL vs upstream | Concordancia top-1 | Perplejidad | PPL upstream |
|---|---|---|---|---|
| WikiText-2 | 0,085909 | 91,72 % | 3,2216 | 3,1291 |
| Chat | 0,033501 | 93,43 % | 6,4055 | 6,4227 |
| Held-out | 0,056709 | 91,88 % | 8,2318 | 8,1447 |
| Media | 0,058706 | 92,34 % | - | - |

Verificación de respuestas greedy: 40/40.

Benchmarks del modelo base DeepSeek-V4.1-Flash-1214 frente a alternativas:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---|---|---|---|---|---|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Los benchmarks de agente de programación se evaluaron con el arnés de Claude Code. THU-ResearchMath es un benchmark privado de la Universidad de Tsinghua con 65 problemas de matemáticas de nivel investigación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 428,99 GB en 48 shards, por lo que el despliegue completo en NVFP4 requiere del orden de 429 GB de memoria de pesos más la sobrecarga de KV cache y activaciones, lo que implica múltiples GPU.
- GPU recomendadas: NVIDIA H200 y H100 (la evaluación del autor se realizó en 2x H200); NVFP4 requiere GPU con soporte de esa precisión, es decir, generación Hopper o posterior.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090 o similares) por el tamaño del checkpoint; para esos entornos habría que recurrir a las variantes GGUF o MLX del autor.
- Opciones de despliegue: vLLM (referenciado en la model card junto a la guía de Model Zoo de Xylolabs); el autor publica además versiones GGUF, MLX-4bit y MLX-3bit para otros runtimes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantización | Tamaño del repo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4 | Cuantización NVFP4 del base | NVFP4 + MXFP4 | 428,99 GB (48 shards) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base | Original (MXFP4 en expertos) | 510,30 GB | MIT | Hugging Face |
| Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF | Cuantización GGUF | GGUF | No disponible | MIT | Hugging Face |
| Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit | Cuantización MLX 4 bits | MLX 4-bit | No disponible | MIT | Hugging Face |
| Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit | Cuantización MLX 3 bits | MLX 3-bit | No disponible | MIT | Hugging Face |

Frente a los modelos propietarios de la tabla de benchmarks (GPT 6.2 Sol, Claude Opus 5.5) y a los abiertos Minimax M4 y Kimi K3.1 Pro, el modelo base queda por delante en OSWorld V2.1 y SWE-sweep y por detrás en THU-ResearchMath y Terminal-Bench Science 0.1. No se dispone de parámetros totales ni de longitud de contexto de ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce una degradación medible: KL medio de 0,058706 y concordancia top-1 del 92,34 % frente al upstream; en WikiText-2 la perplejidad sube de 3,1291 a 3,2216.
- El recuento de parámetros de la ficha de Hugging Face está marcado como no verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- El modelo base, según su propia model card, queda por detrás de los principales modelos propietarios en rendimiento global.
- Riesgo de alucinación: no se han publicado tasas específicas; aplican las precauciones habituales en modelos de razonamiento y agentes.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingüe más allá de lo que indique el modelo base.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones o documentos muy largos.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero conviene revisar los archivos LICENSE y NOTICE del repositorio y las condiciones del modelo base.
- Requiere hardware con soporte NVFP4 (Hopper o posterior); no es desplegable en GPU de consumo sin recurrir a otras cuantizaciones.
- El pipeline declarado es image-text-to-text; no se detallan limitaciones específicas del codificador de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión anterior del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Versión DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Variante GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Variante MLX-4bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Guía de despliegue Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
- Perfil de DeepSeek en X/Twitter: https://twitter.com/deepseek_ai
