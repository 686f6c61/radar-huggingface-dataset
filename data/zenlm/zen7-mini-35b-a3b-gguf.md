# zenlm/zen7-mini-35b-a3b-GGUF

## Resumen

Zen 7 Mini (zenlm/zen7-mini-35b-a3b-GGUF) es la edición comprimida en formato ternario de 2 bits del modelo Zen 7 (35B-A3B MoDE), desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation Inc. bajo el paraguas de Zen LM. No se trata de un modelo más pequeño: mantiene intacta la arquitectura completa de 35.896 millones de parámetros con 256 expertos enrutados y top-8 routing, pero comprime el interior de los expertos MoE mediante formatos ternarios nativos de Hanzo con bloques de 128 pesos (PQ2_0 a 2,125 bpw y PTQ1_0 a 1,75 bpw), protegiendo las capas de frontera, atención, GDN, expertos compartidos, routers, embeddings, lm_head y proyecciones PLE.

El resultado es un GGUF de 11,43 GiB (PQ2_0) o 9,52 GiB (PTQ1_0) que conserva la arquitectura MoDE original: 40 capas híbridas 3:1 de Gated DeltaNet más atención dispersa QSA, una autopista Hyper-Connection de 4 flujos y recurrencia interna de núcleo de 3 pasadas mediante zen7_loop_weights.safetensors. Se distribuye con licencia Apache 2.0 y soporte para inglés, chino y multilingüe.

Su relevancia radica en que permite ejecutar un modelo de 35B con routing MoE en hardware de consumo (11,43 GiB de VRAM en su variante recomendada) manteniendo una calidad verificada empíricamente: la variante PQ2_0 supera las 6 pruebas en vivo del motor hanzo-engine con una similitud coseno media de pesos de 0,92873, mientras que PTQ1_0, más agresiva, degrada aritmética y razonamiento (3/6 pruebas). El modelo requiere el runtime hanzo-engine >= 1.7.109, ya que llama.cpp upstream no registra los tipos GGUF 142 y 143.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (MoDE): 40 capas con Gated DeltaNet + QSA sparse attention en proporción 3:1, Hyper-Connection de 4 flujos, recurrencia de núcleo de 3 pasadas |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | Top-8 routing sobre 256 expertos enrutados + experto compartido denso (no se especifica el número exacto de parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PQ2_0 (2,125 bpw, block-128, {-1,0,+1,+2}*d, KL-QAT L24..39 fusionado) y PTQ1_0 (1,75 bpw, block-128 base-3 {-1,0,+1}*d, PTQ puro) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos 142 y 143 de Hanzo Prism); requiere hanzo-engine >= 1.7.109 |

## Arquitectura y entrenamiento

Zen 7 Mini no reentrena el modelo base: es una compresión post-entrenamiento del modelo Zen 7 (35B-A3B MoDE) de Hanzo AI. La arquitectura subyacente combina capas híbridas de Gated DeltaNet (atención lineal recurrente) con atención dispersa QSA en una proporción 3:1, sobre una autopista Hyper-Connection de 4 flujos que conecta las 40 capas. El bloque MoE contiene 256 expertos enrutados con top-8 routing más un experto compartido denso. Además, incorpora una recurrencia de núcleo de 3 pasadas embebida en zen7_loop_weights.safetensors.

La compresión se realizó con cuantización de bloques de 128 pesos mediante mínimos cuadrados alternos óptimos acelerados por CUDA. La variante PQ2_0 aplica KL-QAT fusionado en las capas L24 a L39 y protege explícitamente L0, L1, L38 y L39, así como todos los componentes densos (atención, GDN, expertos compartidos, embeddings, lm_head, indexadores QSA, mezcladores Hyper-Connection, normas y proyecciones PLE). La variante PTQ1_0 es un PTQ puro de tres niveles que solo protege L0 y L39. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional en inglés, chino y multilingüe.
- Razonamiento aritmético y algebraico verificado en las pruebas en vivo (19*24=456, 17*23=391, problema del bate y la pelota resuelto con derivación algebraica).
- Generación de código: produce algoritmos correctos (prueba gcd(a,b) con algoritmo de Euclides limpio).
- Razonamiento multi-paso con cadena de pensamiento, controlable mediante el parámetro enable_thinking.
- Soporte de tool calling y function calling a través de la API compatible con OpenAI (/v1/chat/completions) del motor hanzo-engine.
- Capacidades de agente local: los tags incluyen mcp, lo que sugiere integración con Model Context Protocol.
- Ejecución en CUDA, Apple Silicon Metal y CPU mediante kernels fusionados específicos para los tipos ternarios.
- Dos ficheros en funcionamiento conjunto: el backbone MoE cuantizado en VRAM y la tabla PLE n-gram dispersa de 20B mapeada en host (0 VRAM).

## Casos de uso

- Inferencia local en estación de trabajo: con 11,43 GiB en PQ2_0, el modelo cabe en una GPU de consumo de 16 GB o en Apple Silicon unificado, permitiendo servir un MoE de 35B en local sin depender de la nube.
- Asistente de código en IDE: la variante PQ2_0 supera la prueba de generación de código y soporta tool calling, por lo que puede integrarse en pipelines de autocompletado y refactorización con llamadas a herramientas externas.
- Automatización de tareas de agente con MCP: los tags mcp y el endpoint compatible con OpenAI permiten conectarlo a orquestadores de agentes que necesiten razonamiento multi-paso y ejecución de herramientas en local.
- Procesamiento de documentación bilingüe inglés-chino: el soporte nativo de ambos idiomas lo hace adecuado para traducción, resumen y extracción de información en entornos con documentación mixta.
- Prototipado y evaluación de cuantizaciones ternarias: los recibos JSON de evaluación incluidos en el repositorio permiten reproducir la comparativa PQ2_0 frente a PTQ1_0 y validar la degradación de calidad en cada formato.
- Despliegue en entornos con restricciones de memoria: la variante PTQ1_0 (9,52 GiB) sirve para escenarios donde la VRAM es crítica y las tareas se limitan a identidad, código y CLI, aceptando la degradación en aritmética y razonamiento.
- Investigación sobre compresión KL-QAT: el modelo sirve como caso de estudio de cuantización con protección selectiva de capas y fusión de conocimiento en capas intermedias (L24-L39).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de evaluación son las pruebas en vivo del motor hanzo-engine 1.7.109 sobre NVIDIA GB10 con temperature=0.0 y enable_thinking=false:

| Prueba | PQ2_0 | PTQ1_0 |
|---|---|---|
| Identidad (Zen 7) | PASS (con deriva menor de fraseo) | PASS |
| Código (gcd) | PASS | PASS |
| Matemáticas (19*24) | PASS (456) | Degrada |
| Matemáticas (17*23) | PASS (391) | Degrada |
| Razonamiento (bate y pelota) | PASS ($0.05) | Degrada |
| CLI (hanzo auth status) | PASS | PASS |
| Total | 6/6 PASS | 3/6 PASS |
| Similitud coseno media de pesos | 0,92873 (MSE 1,021e-4) | 0,89670 (MSE 1,457e-4) |
| Velocidad de decodificación media | 22,09 tok/s | 25,51 tok/s |
| Tamaño | 11,43 GiB | 9,52 GiB |

## Requisitos de hardware

- VRAM para inferencia: 11,43 GiB en PQ2_0 y 9,52 GiB en PTQ1_0 para el backbone MoE. La tabla PLE de 20B se mapea en host y no consume VRAM.
- GPU recomendadas: NVIDIA GB10 (usada en la evaluación), GPUs CUDA con al menos 12-16 GB, Apple Silicon con Metal. No se especifican requisitos para A100 o H100, aunque deberían funcionar al ser CUDA.
- GPU de consumo: sí cabe, en tarjetas con 16 GB o más (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090) y en Mac con memoria unificada de 16 GB o superior.
- Opciones de despliegue: exclusivamente hanzo-engine >= 1.7.109 (CUDA, Metal, CPU). llama.cpp upstream no soporta los tipos GGUF 142 y 143. El servidor expone una API compatible con OpenAI en el puerto configurado.
- Latencia y throughput: 22,09 tok/s en PQ2_0 y 25,51 tok/s en PTQ1_0 medidos en NVIDIA GB10 con hanzo-engine 1.7.109.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Runtime |
|---|---|---|---|---|---|
| Zen 7 Mini PQ2_0 | 35,9B (MoE top-8/256) | no disponible | Ternaria 2,125 bpw | Apache 2.0 | hanzo-engine |
| Zen 7 Mini PTQ1_0 | 35,9B (MoE top-8/256) | no disponible | Ternaria 1,75 bpw | Apache 2.0 | hanzo-engine |
| Zen 7 (modelo base) | 35,9B (MoE top-8/256) | no disponible | BF16 / GGUF / NVFP4 | Apache 2.0 | hanzo-engine / llama.cpp (GGUF estándar) |
| Zen 7 Mini MLX 2-bit | 35,9B (MoE top-8/256) | no disponible | 2-bit KL-QAT | Apache 2.0 | MLX (Apple Silicon) |

No se dispone de datos de benchmarks comparativos con modelos de otras familias (Qwen, Llama, Mistral) en la información proporcionada.

## Limitaciones y advertencias

- La variante PTQ1_0 degrada aritmética y razonamiento: solo supera 3 de 6 pruebas en vivo, por lo que no es apta para tareas que requieran cálculo o razonamiento multi-paso.
- La variante PQ2_0 presenta deriva menor de fraseo en la prueba de identidad bajo compresión de 2,125 bits.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- No se especifica la longitud de contexto soportada, lo que impide planificar cargas de trabajo con ventanas largas.
- El soporte de idiomas se limita a inglés, chino y multilingüe genérico; no hay evaluación publicada de calidad por idioma.
- Dependencia de runtime propietario: requiere hanzo-engine >= 1.7.109; no funciona con llama.cpp, vLLM, Ollama ni TGI estándar, lo que limita la portabilidad y el ecosistema de herramientas.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del motor hanzo-engine puede introducir condiciones adicionales no detalladas en la model card.
- El modelo base no publica detalles sobre datos de entrenamiento, sesgos conocidos ni composición del dataset.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- GGUF del modelo base: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- NVFP4 del modelo base: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Variante MLX 2-bit: https://huggingface.co/zenlm/zen7-mini-35b-a3b-mlx-2bit
- Variante NVFP4: https://huggingface.co/zenlm/zen7-mini-35b-a3b-nvfp4
- Motor hanzo-engine: https://github.com/hanzoai/engine
- Hanzo AI: https://hanzo.ai
- Hanzo App: https://hanzo.app
- Hanzo HIPS: https://hips.hanzo.ai
- Zoo Labs: https://zips.zoo.ngo
- LinkedIn CEO Antje Worring: https://www.linkedin.com/in/antje-worring/
- GitHub CEO (zooqueen): https://github.com/zooqueen
- LinkedIn CTO Zach Kelling: https://www.linkedin.com/in/zeekay/
- GitHub CTO (zeekay): https://github.com/zeekay
