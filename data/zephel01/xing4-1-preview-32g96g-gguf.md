# zephel01/Xing4.1-Preview-32G96G-GGUF

## Resumen

Xing4.1-Preview-32G96G-GGUF es una cuantización GGUF del modelo Xing4.1-Preview, desarrollado por XingChen-AGI y distribuida por el usuario zephel01. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 285.000 millones de parámetros totales y 17.000 millones activos por token, que replica la forma de DeepSeek V3.2: 45 capas con atención MLA y un indexador DSA, más 256 expertos con top-8 y un experto compartido. El modelo base está pensado para codificación agéntica y tareas de agente de largo recorrido.

Esta versión concreta es una cuantización mixta diseñada para ejecutarse en un equipo con una GPU de 32 GB y 96 GB de RAM, manteniendo todos los expertos en el archivo. Los expertos enrutados de las 42 capas MoE se cuantizan a IQ2_XS con matriz de importancia, mientras que atención, indexador DSA, expertos compartidos, capas densas y embeddings se mantienen en Q8_0. El resultado es un archivo de 91,9 GB dividido en dos partes.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 285B parámetros en hardware de consumo alto (una RTX 5090 más RAM del sistema), algo impensable con pesos en BF16. La licencia Apache-2.0 facilita su uso comercial, aunque la model card advierte de limitaciones notables en japonés y de la ausencia de soporte de tool calling en el motor Abyss en el momento de su publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA y indexador DSA (forma de DeepSeek V3.2) |
| Parametros totales | 286.548.019.456 (285B) |
| Parametros activos | 17B |
| Longitud de contexto | 32K configurado en Abyss; 8K en el ejemplo de llama.cpp; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Mixta: IQ2_XS (expertos enrutados, 42 capas), IQ4_XS (expertos de la capa MTP), Q8_0 (atención, DSA, expertos compartidos, capas densas, embeddings, salida), F32 (norms y tensores pequeños) |
| Idiomas soportados | Chino e inglés según la model card del modelo base; japonés no soportado oficialmente |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos partes: 47,5 GB + 44,4 GB) |

## Arquitectura y entrenamiento

El modelo base Xing4.1-Preview emplea una arquitectura MoE con 45 capas, de las cuales 42 son capas MoE (capas 3 a 44) y 3 son densas. Cada capa MoE contiene 256 expertos enrutados con activación top-8 más un experto compartido. La atención utiliza MLA (Multi-head Latent Attention) con un indexador DSA (DeepSeek Sparse Attention), siguiendo la forma de DeepSeek V3.2. Incluye además una capa MTP (Multi-Token Prediction) en la capa 45, cuyos expertos se conservan en esta cuantización aunque el motor Abyss todavía no los utiliza.

La cuantización se generó a partir del checkpoint oficial en FP8, convertido a BF16 sin más cambios. La matriz de importancia se construyó con 421.888 tokens, mayoritariamente chats en japonés con la plantilla propia de Xing, complementados con texto en inglés, chino, japonés, código y matemáticas, ejecutados a través de la conversión Q8_0 con una build de llama.cpp de trench-gguf. Los expertos enrutados se recuantizaron desde BF16 en GPU con trench-gguf v0.5.0, con resultado byte-idéntico a `llama-quantize` usando la misma imatrix. No se dispone de información sobre el número total de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés principalmente.
- Codificación: la model card reporta que el archivo generó código funcional en Python (tres tareas, una de ellas solicitada en japonés), JavaScript y SQL, verificado manualmente.
- Tareas agénticas de codificación y de terminal de largo recorrido, según el enfoque declarado del modelo base.
- Modo thinking activable o desactivable mediante el parámetro `enable_thinking` de la plantilla.
- Razonamiento multi-paso en el contexto de tareas de agente.
- Capacidades multilingües limitadas: chino e inglés oficiales; japonés con degradación notable en nombres propios.
- Tool calling: el modelo base emite la forma de tool call, pero el motor Abyss no la traduce a llamadas OpenAI/Anthropic en el momento de la publicación. No disponible de forma funcional en Abyss.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Codificación asistida en local: el modelo puede generar funciones y scripts en Python, JavaScript y SQL dentro de un flujo de trabajo de desarrollo, aprovechando sus 17B parámetros activos para mantener un throughput razonable en una RTX 5090 con expertos en RAM. Adecuado para equipos que quieren un modelo de gran tamaño sin depender de la nube.
- Tareas agénticas de terminal: con 32K de contexto configurado en Abyss, el modelo puede gestionar sesiones de agente que ejecutan comandos, leen salidas y planifican pasos sucesivos, un escenario para el que el modelo base fue diseñado explícitamente.
- Automatización de flujos de trabajo (AutomationBench): la model card reporta 52,3 en este benchmark, lo que lo hace utilizable para orquestar tareas estructuradas dentro de pipelines internos.
- Asistente de código en entornos con requisitos de soberanía de datos: al ejecutarse íntegramente en hardware propio con licencia Apache-2.0, encaja en organizaciones que no pueden enviar código a APIs externas.
- Investigación sobre cuantización extrema: el archivo sirve como caso de estudio reproducible de cuantización mixta IQ2_XS/Q8_0 con imatrix sobre un MoE de 285B, útil para quienes estudian el equilibrio entre tamaño y calidad.
- Generación de documentación técnica y respuestas conversacionales en chino e inglés: para equipos con documentación en estos idiomas, el modelo ofrece chat multi-turno con contexto de 32K, suficiente para hilos largos o documentos extensos.
- Evaluación de modelos base en entornos con GPU única: permite a investigadores probar el comportamiento de un MoE tipo DeepSeek V3.2 sin clúster multi-GPU, a costa de velocidad de decodificación reducida.

## Benchmarks y rendimiento

Resultados reportados en la model card para el modelo base (ejecuciones del propio creador, no verificadas de forma independiente):

| Benchmark | Xing4.1-Preview | DeepSeek-V4-Flash-0731 | GLM-5.3-Flash |
|---|---:|---:|---:|
| SWE-Bench Pro V2 (Hard51) | 74,5 | 60,8 | 72,7 |
| Terminal-Bench 2.1 | 80,8 | no disponible | no disponible |
| AutomationBench | 52,3 | no disponible | no disponible |

Rendimiento medido de esta cuantización con Abyss v1.3.240 en RTX 5090 (32 GB, PCIe Gen4 x4) con 123 GB de RAM y tier de 60 GB, greedy, 512 tokens:

| Configuracion | Decode | Prompt | Primer token |
|---|---:|---:|---:|
| 4K prompt, mediana de 3 | 30,8 tok/s | 590 tok/s | 6,9 s |
| 32K prompt, una ejecución | 16,7 tok/s | 1.226 tok/s | 25,9 s |

Con llama.cpp sin modificar (commit 94be107) en la misma GPU con expertos en RAM: generación 21,5 tok/s, prompt de 4K a 47,9 tok/s (una ejecución, ajustes por defecto).

Calidad de la cuantización: KL de 0,72 frente a la conversión Q8_0 sobre un texto de 12K tokens (0,47 en los primeros 2K); mismo token top en 72% (japonés), 66% (inglés) y 82% (código). En llama.cpp, KL de 0,456 en 2K tokens frente a la referencia Q8_0.

## Requisitos de hardware

- VRAM estimada: 32 GB de VRAM en GPU más 96 GB de RAM del sistema como configuración objetivo; los expertos enrutados (78,2 GB) se reparten entre el pool de expertos de la GPU y el tier de RAM.
- GPU recomendadas: RTX 5090 (32 GB) es la configuración medida. Una GPU de 24 GB con 96 GB de RAM se contempla pero no se ha medido.
- Cabe en GPU de consumo: sí, en RTX 5090 con 123 GB de RAM del sistema y tier de 60 GB; con 64 GB de RAM parte de los expertos se lee desde SSD y el rendimiento cae.
- Opciones de despliegue: Abyss v1.3.240 o superior (solo NVIDIA, una GPU, 32K de contexto, script `setup-deepseek.sh --model xing41`); llama.cpp sin modificar (carga como `deepseek32` con indexador DSA, flag `-ot exps=CPU`).
- Latencia y throughput: 30,8 tok/s de decodificación con prompt de 4K y 16,7 tok/s con prompt de 32K en la configuración medida; primer token 6,9 s y 25,9 s respectivamente. En un escritorio con DDR5 de doble canal se espera menos rendimiento en los expertos calculados en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---:|---|---|---|
| Xing4.1-Preview (esta cuantización) | 285B | 17B | 32K (Abyss) | Apache-2.0 | MoE forma DeepSeek V3.2; SWE-Bench Pro V2 74,5 |
| DeepSeek-V4-Flash-0731 | no disponible | no disponible | no disponible | no disponible | SWE-Bench Pro V2 60,8 según la model card |
| GLM-5.3-Flash | no disponible | no disponible | no disponible | no disponible | SWE-Bench Pro V2 72,7 según la model card |
| Conversión Q8_0 del mismo modelo base | 285B | 17B | no disponible | Apache-2.0 | Mejor calidad en japonés (11/12 frente a 8/12); mayor tamaño |

Los datos de los modelos alternativos provienen únicamente de la model card de esta ficha; no se dispone de especificaciones detalladas de parámetros, contexto o licencia para DeepSeek-V4-Flash-0731 ni GLM-5.3-Flash en la información proporcionada.

## Limitaciones y advertencias

- Japonés deficiente: en 12 preguntas cortas de hechos en japonés acierta 8, frente a 11 de la conversión Q8_0. Los fallos son nombres propios corruptos (por ejemplo, 信濃川 convertido en 信濺川) y un elemento erróneo en una lista conocida. La model card recomienda otros modelos para japonés.
- Tool calling no funcional en Abyss: la forma de tool call del modelo no se traduce a llamadas OpenAI/Anthropic, lo que limita su uso en pipelines agénticos que dependan de esa interfaz.
- Contextos mixtos largos: el modelo base se desvía con facilidad ante texto previo no relacionado. En un texto de 12K tokens, la parte en inglés leída tras 4K tokens de japonés no relacionado registra una pérdida por token de 2,72 frente a 1,54 en lectura aislada, con repetición frecuente de palabras del fragmento japonés. Conviene mantener material no relacionado fuera del contexto.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; la degradación observada en nombres propios sugiere cautela en dominios con terminología especializada.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base declara solo chino e inglés; el rendimiento en otras lenguas no está garantizado.
- Estado beta: las mediciones de velocidad provienen de un único equipo y el propio autor solicita reportes de otras máquinas.
- Capa MTP presente pero no utilizada por Abyss, por lo que no aporta decodificación especulativa en la práctica.
- El contexto de 32K en Abyss es una configuración del motor, no necesariamente el máximo nativo del modelo base, que no está documentado en la información disponible.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/zephel01/Xing4.1-Preview-32G96G-GGUF
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.1-Preview
- Repositorio Abyss: https://github.com/zephel01/Abyss
- Issues de Abyss: https://github.com/zephel01/Abyss/issues
- trench-gguf: https://github.com/zephel01/trench-gguf
