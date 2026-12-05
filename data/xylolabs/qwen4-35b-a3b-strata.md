# Xylolabs/Qwen4-35B-A3B-Strata

## Resumen

Qwen4-35B-A3B-Strata es una cuantización del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por Xylolabs el 5 de diciembre de 2026. Se distribuye en el formato propietario `.strata` v1.2, un contenedor de pesos cuantizados que requiere el runtime `strata-q4-lite` (repositorio `Niko1221/Strata`, versión 0.1.74 o superior) para su ejecución. El modelo base es un transformer híbrido de atención lineal y atención dispersa (sparse attention) con arquitectura MoE, diseñado para aplicaciones agénticas de horizonte largo y con una ventana de contexto nativa de 1.000.000 de tokens.

La relevancia de esta publicación radica en que ofrece tres niveles de cuantización (Compact, Balanced y Ultra) con métricas de divergencia KL medidas contra las log-probabilidades exactas en BF16 del modelo original, lo que permite elegir el compromiso entre huella de memoria y fidelidad de forma cuantificada. Incluye además el drafter MTP para decodificación especulativa, la torre de visión en BF16 sin pérdida y tablas PLE (per-layer n-gram embeddings) en dos precisiones.

El repositorio ocupa 96,7 GB e incluye todos los módulos del modelo base, sin omisiones. La licencia es Apache 2.0, heredada del modelo original. El pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidad multimodal de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal + atención dispersa, MoE con enrutado por expertos; incluye torre de visión y drafter MTP |
| Parametros totales | 20.480.395.008 (según safetensors del repo; el nombre comercial indica 35B-A3B, no disponible la cifra exacta de parámetros activos) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmación en la información) |
| Longitud de contexto | 1.000.000 de tokens (nativo, según el modelo base Qwen4) |
| Tipos de cuantizacion | Strata v1.2 en tres niveles: Compact (<4,5 bits/peso), Balanced (tronco S8_K/S6_K + expertos S3..S6_K), Ultra (tronco S8_K + expertos S4..S8_K); PLE en IQ4_NL y Q8_0; visión en BF16 sin pérdida |
| Idiomas soportados | no disponible (la model card menciona chunks de evaluación en coreano, pero no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v1.2 (tiers, MTP, Vision), GGUF (tablas PLE IQ4_NL y Q8_0); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Qwen4 que combina atención lineal con atención dispersa, lo que reduce drásticamente la huella de caché KV y acelera la inferencia en secuencias largas, habilitando de forma nativa un contexto de 1.000.000 de tokens. Sobre esa base se añaden n-gram embeddings (las tablas PLE que la cuantización distribuye como sidecar) que mejoran la calidad sin incrementar el coste computacional ni la memoria del acelerador. La componente MoE reparte el cómputo entre expertos enrutados, y el modelo incorpora un módulo MTP (multi-token prediction) que actúa como drafter para decodificación especulativa.

El proceso de cuantización de Xylolabs aplica rotación FWHT-128, Block-OBS con Hessiana completa, SmoothQuant con escalas `S_xd` óptimas por experto, selección por experto entre codecs `S2_K` y `S2_E8P`, y asignación global de slabs mediante un problema de mochila múltiple (MCKP) con formulación lagrangiana. La precisión se distribuye por clase de tensor: el tronco denso usa S8_K/S6_K, los expertos enrutados usan slabs alineados a 16 KiB con escalas FP16, las normas, router y `conv1d` se mantienen en BF16/FP32, y la torre de visión se conserva íntegra en BF16. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento de horizonte largo, apoyado en un contexto nativo de 1.000.000 de tokens.
- Entrada multimodal image-text-to-text gracias a la torre de visión incluida en BF16 sin pérdida.
- Capacidades agénticas de horizonte largo, que la documentación de Qwen4 destaca como eje central del desarrollo del modelo.
- Decodificación especulativa mediante el drafter MTP incluido, orientada a reducir latencia en generación.
- Procesamiento de código y evaluación sobre chunks de código (usados en la medición de fidelidad de la cuantización).
- Soporte multilingüe parcial: la evaluación de fidelidad incluye chunks en coreano, aunque no se publica lista formal de idiomas.
- Tool calling y function calling: no confirmado explícitamente para el modelo base en la información disponible; la referencia a Qwen Cloud menciona herramientas integradas solo en el servicio gestionado.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Agentes autónomos de horizonte largo: el contexto de 1.000.000 de tokens permite mantener el estado de una tarea compleja, historial de herramientas y documentación extensa en una sola ventana, lo que encaja con el diseño de Qwen4 para aplicaciones agénticas.
- Análisis de repositorios completos: con la ventana de un millón de tokens y capacidad de código, el modelo puede ingerir un proyecto entero y responder preguntas de arquitectura o refactorización sin trocear el contexto.
- Procesamiento de documentos multimodales: la torre de visión en BF16 sin pérdida permite extraer información de PDFs escaneados, capturas o diagramas junto al texto asociado en un mismo flujo.
- Despliegue en estaciones de trabajo con 24 GB de VRAM: el tier Balanced (22,63 GB) con PLE-Q8_0 ofrece una KL media de 0,042947 y top-1 del 92,81% en chat, adecuado para asistentes locales de alta fidelidad.
- Entornos con memoria muy limitada: el tier Compact (11,49 GB) cabe en GPUs de 12-16 GB y sirve para prototipado, clasificación o resumen donde la fidelidad exacta no es crítica (KL media 0,337735).
- Servicio de inferencia de baja latencia: combinar el tier Ultra (28,08 GB) con el drafter MTP permite decodificación especulativa en GPUs de 32 GB o más, reduciendo el coste por token en cargas interactivas.
- Evaluación comparativa de cuantizaciones: las métricas KL por dominio (WikiText-2, chat, held-out) publicadas por el autor permiten seleccionar el tier según el dominio de producción con datos medidos, no estimados.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (KL frente a BF16 exacto y top-1 de acuerdo), no benchmarks de tareas estándar como MMLU o HumanEval.

| Tier | Tamano | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| Compact | 11,49 GB | 0,337735 | 0,417236 / 75,97% | 0,238948 / 79,05% | 0,357021 / 72,57% |
| Balanced | 22,63 GB | 0,042947 | 0,052017 / 90,62% | 0,025514 / 92,81% | 0,051308 / 88,93% |
| Ultra | 28,08 GB | 0,032505 | 0,037684 / 91,87% | 0,018979 / 93,70% | 0,040851 / 90,22% |

Medición realizada dentro de `strata-q4-lite` con `--kv fp16` y `PLE-Q8_0.gguf`, sin valores NaN. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 12-16 GB con el tier Compact; 24 GB con Balanced; 32 GB o más con Ultra.
- RAM de host: 16-32 GB si se usa el sidecar PLE-Q4 (11,52 GB); 32 GB o más para PLE-Q8_0 (21,76 GB).
- GPUs recomendadas: RTX 4090 o A100 40 GB para Balanced y Ultra; GPUs de 12-16 GB (por ejemplo RTX 4070 Ti o superiores) para Compact; H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, el tier Compact en tarjetas de 12-16 GB y el tier Balanced en una RTX 4090 de 24 GB.
- Opciones de despliegue: el formato `.strata` exige `strata-q4-lite` v0.1.74 o superior; el modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero esos runtimes no leen `.strata`.
- Latencia y throughput: no disponibles; el drafter MTP está pensado para decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strata (esta ficha) | 20,48B (safetensors) | 1.000.000 | `.strata` v1.2 + GGUF PLE | Apache 2.0 | Tres tiers con KL medida; requiere runtime propio |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (nominal) | 1.000.000 | safetensors | Apache 2.0 | Compatible con vLLM, SGLang, Transformers; sin cuantizar |
| Cuantizaciones GGUF estándar de Qwen4 | no disponible | 1.000.000 | GGUF (Q4_K_M, Q8_0, etc.) | Apache 2.0 | Ejecutables en llama.cpp y Ollama; sin métricas KL publicadas en esta información |

No se dispone de datos de benchmarks de tareas para establecer una comparación de rendimiento frente a alternativas; la comparación se limita a formato, licencia y requisitos de despliegue.

## Limitaciones y advertencias

- El formato `.strata` no es estándar: sin `strata-q4-lite` v0.1.74 o superior el modelo no se puede cargar, lo que limita la portabilidad frente a GGUF o safetensors.
- El tier Compact presenta una divergencia notable (KL media 0,337735, top-1 del 75,97% en WikiText-2); no es adecuado para tareas que exijan fidelidad alta al modelo original.
- Las tablas PLE son un sidecar obligatorio en la práctica: sin ellas se pierde la componente de n-gram embeddings del modelo base, y su ausencia o una versión incorrecta puede degradar la calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria independiente.
- No se publica lista de idiomas soportados; el multilingüismo solo está evidenciado por chunks de evaluación en coreano.
- No se confirma soporte de tool calling ni modo thinking para esta variante cuantizada.
- Riesgo de alucinación: inherente a los modelos generativos; no se publican evaluaciones de factualidad para esta cuantización.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del runtime `strata-q4-lite`, que es un componente separado del modelo.
- Las métricas KL se midieron con `--kv fp16`; usar otra precisión de caché KV puede alterar los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Strata: https://huggingface.co/Niko1221/Strata
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
