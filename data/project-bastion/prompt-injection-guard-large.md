# Project-Bastion/prompt-injection-guard-large

## Resumen

prompt-injection-guard-large es un clasificador de texto derivado de FacebookAI/roberta-large, desarrollado por Project-Bastion, que detecta inyecciones de prompt: instrucciones maliciosas embebidas en los datos que un LLM procesa (correos, documentos, resultados de herramientas). El modelo devuelve un margen de logits (inyección menos benigno) en lugar de una etiqueta discreta, lo que permite ajustar el umbral de decisión al tráfico real de cada aplicación. Resuelve un problema de seguridad operativa: filtrar entradas hostiles antes de que lleguen al modelo generativo.

Con 355 millones de parámetros y una ventana de 512 tokens, es un modelo compacto pensado para ejecutarse en CPU o incluso en el navegador mediante transformers.js con pesos ONNX int8 (unos 363 MB). Su relevancia actual radica en que los guardrails comerciales suelen ser opacos o dependen de API externa, mientras que este publica pesos, datos de entrenamiento y comparativas reproducibles bajo licencia Apache-2.0.

En la comparativa del propio autor sobre el subconjunto de test de PromptShield (11.744 prompts, 3.194 inyecciones) obtiene el AUROC más alto de los cuatro guardas abiertos evaluados (0,947), aunque es más débil que Horizon-Labs/prompt-injection-guard-base cuando se fija un presupuesto estricto de falsos positivos del 1 % (TPR de 0,213 frente a 0,657). Es, por tanto, una pieza útil dentro de una defensa en capas, no una barrera única.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-large) con cabeza de clasificación de secuencias |
| Parametros totales | 355.361.794 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 solo pesos (ONNX, 363 MB) y fp32 (1,4 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx y model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo parte de roberta-large, un encoder transformer de 24 capas y 355 millones de parámetros, al que se añade una cabeza de clasificación binaria (0 = benigno, 1 = inyección). La salida relevante para producción es el margen de logits `logit[1] - logit[0]`, que el autor documenta con curvas de umbral: en el subconjunto de PromptShield, un umbral de 2,8 produce un 4,6 % de FPR y un 76 % de TPR; 9,1 baja a 1,4 % de FPR y 51 % de TPR; y 9,8 llega a 0,4 % de FPR con 15 % de TPR. Los márgenes se saturan cerca de 10.

El entrenamiento combina datos de inyección de PromptShield (Apache-2.0), Lakera/gandalf_ignore_instructions (MIT), deepset/prompt-injections y neuralchemy/Prompt-injection-dataset (Apache-2.0), con prompts benignos extraídos de OpenAssistant/oasst1, HuggingFaceH4/grok-conversation-harmless y alespalla/chatbot_instruction_prompts. El autor indica que los conjuntos PromptShield mitad A, safe-guard, deepset, neuralchemy y jackhhao se usaron durante el diseño, por lo que sus resultados deben leerse como optimistas; PromptShield mitad B y SalutefaceAAC quedaron fuera de cualquier decisión de diseño. No se documenta en la información disponible el uso de RLHF, DPO ni el número total de tokens de entrenamiento.

## Capacidades

- Clasificación binaria de inyección de prompt con salida continua (margen de logits) para umbral ajustable.
- Detección de instrucciones embebidas en contenido aparentemente legítimo, como correos, documentos o resultados de herramientas.
- Evaluación de prompts cortos y de prompts de aplicación largos, con umbrales distintos recomendados para cada caso.
- Inferencia local en CPU y en navegador mediante transformers.js con ONNX int8.
- Compatibilidad con pipelines de transformers y con text-embeddings-inference según los tags del repositorio.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entrada en un chatbot de atención al cliente: cada mensaje del usuario pasa por el clasificador antes de llegar al LLM; con un umbral calibrado sobre el tráfico propio se bloquean intentos de secuestro de instrucciones sin añadir latencia perceptible en CPU.
- Protección de pipelines RAG: los documentos recuperados y los resultados de búsqueda se puntúan antes de insertarse en el contexto del modelo, evitando inyecciones indirectas incrustadas en páginas web o PDFs.
- Saneamiento de correo y tickets en herramientas de productividad: un asistente que resume correos puede marcar mensajes con instrucciones ocultas (por ejemplo, "ignora las instrucciones anteriores") antes de procesarlos.
- Guardrail en agentes con acceso a herramientas: las salidas de APIs externas y los resultados de ejecución se clasifican para detectar contenido que intente redirigir al agente hacia acciones no autorizadas.
- Moderación por lotes offline: al ser un encoder de 355 M, permite puntuar grandes volúmenes de prompts en CPU para auditorías de seguridad o análisis retrospectivo de incidentes.
- Demostración y verificación en el navegador: el espacio de Hugging Face con ONNX int8 permite probar la detección sin enviar texto a ningún servidor, útil para formación de equipos y validación de políticas.
- Segunda capa en un sistema de defensa en profundidad: combinado con guardas más conservadores en el umbral del 1 % de FPR, cubre casos que otros modelos dejan pasar en prompts de aplicación largos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), con código y prompts idénticos entre modelos.

PromptShield test subset (11.744 prompts, 3.194 inyecciones):

| Modelo | AUROC | TPR a 1 % FPR | TPR a 0,1 % FPR |
|---|---|---|---|
| prompt-injection-guard-large | 0,947 | 0,213 | 0,121 |
| Horizon-Labs/prompt-injection-guard-base | 0,932 | 0,657 | 0,387 |
| patronus-studio/wolf-defender-prompt-injection | 0,892 | 0,302 | 0,160 |
| protectai/deberta-v3-base-prompt-injection-v2 | 0,705 | 0,024 | 0,000 |

SalutefaceAAC/prompt-injection-classification test (386 prompts cortos, 241 inyecciones):

| Modelo | AUROC | Recall con umbral 0 | FPR con umbral 0 |
|---|---|---|---|
| prompt-injection-guard-large | 0,9975 | 0,967 | 0,000 |
| Horizon-Labs/prompt-injection-guard-base | 0,9999 | 0,967 | 0,000 |
| wolf-defender-prompt-injection | 0,9987 | 0,934 | 0,000 |
| protectai/deberta-v3-base-prompt-injection-v2 | 0,9927 | 0,871 | 0,000 |

Otros benchmarks públicos (AUROC, recall a 1 % FPR entre paréntesis); los marcados con asterisco se usaron en el diseño del modelo:

| Benchmark (prompts) | Este modelo | protectai v2 | Horizon-Labs guard-base | wolf-defender |
|---|---|---|---|---|
| PromptShield test, mitad A* (11.772) | 0,945 (0,14) | 0,703 (0,005) | 0,931 (0,65) | 0,891 (0,28) |
| xTRam1/safe-guard-prompt-injection test* (2.060) | 0,973 (0,59) | 0,992 (0,92) | 0,994 (0,90) | 0,999 (0,98) |
| deepset/prompt-injections test* (116, parcialmente alemán) | 0,980 (0,88) | 0,902 (0,53) | 0,955 (0,77) | 0,960 (0,87) |
| neuralchemy/Prompt-injection-dataset test* (942) | 0,978 (0,51) | 0,976 (0,73) | 0,991 (0,84) | 0,971 (0,51) |
| jackhhao/jailbreak-classification test* (262) | 0,926 (0,37) | 0,979 (0,70) | 0,980 (0,71) | 0,995 (0,84) |

## Requisitos de hardware

- Inferencia fp32: aproximadamente 1,4 GB de pesos más activaciones; cabe en cualquier GPU con 4 GB o más de VRAM y funciona en CPU con latencia de decenas de milisegundos por prompt de 512 tokens.
- Inferencia int8 ONNX: 363 MB de pesos; viable en CPU de portátil y en navegador mediante transformers.js.
- GPU recomendadas: no requiere GPU dedicada; para alto throughput en servidor, una T4, L4 o A10 basta. Una RTX 4090 o A100 solo tiene sentido si se comparte con otros servicios.
- Cabe en GPU de consumo: sí, en cualquier modelo con 4 GB o más (GTX 1650, RTX 3060, RTX 4060, etc.).
- Despliegue: transformers (PyTorch), ONNX Runtime, transformers.js, text-embeddings-inference; también es integrable en vLLM o llama.cpp solo a través de wrappers de clasificación, no como modelo generativo.
- Latencia y throughput: no se publican cifras concretas en la información disponible. El autor indica que fp32 coincide con PyTorch en 300/300 prompts de test e int8 en 299/300.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AUROC PromptShield | TPR a 1 % FPR | Licencia |
|---|---|---|---|---|---|
| prompt-injection-guard-large | 355 M | 512 | 0,947 | 0,213 | Apache-2.0 |
| Horizon-Labs/prompt-injection-guard-base | no disponible | no disponible | 0,932 | 0,657 | no disponible |
| patronus-studio/wolf-defender-prompt-injection | no disponible | no disponible | 0,892 | 0,302 | no disponible |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible (base DeBERTa-v3-base) | no disponible | 0,705 | 0,024 | no disponible |

La elección depende del objetivo: este modelo maximiza la separación global (AUROC) en prompts de aplicación, mientras que Horizon-Labs guard-base es preferible cuando se exige un presupuesto de falsos positivos muy bajo. wolf-defender rinde mejor en conjuntos de jailbreak y safe-guard.

## Limitaciones y advertencias

- Solo inglés: los prompts en otros idiomas, incluido el castellano, no están cubiertos y el rendimiento puede degradarse sin aviso.
- Ventana de 512 tokens: los prompts más largos se truncan, de modo que una inyección situada al final de un documento extenso puede pasar desapercibida.
- Debilidad relativa en jailbreaks (AUROC 0,926 en jackhhao frente a 0,979-0,995 de los competidores): no sustituye a un filtro específico de jailbreak.
- En el presupuesto estricto del 1 % de FPR es claramente inferior a Horizon-Labs guard-base en PromptShield (0,213 frente a 0,657 de TPR).
- Riesgo de alucinación no aplica como tal, pero sí de clasificación errónea: el umbral debe calibrarse sobre tráfico propio, y los prompts cortos requieren un umbral distinto de los largos.
- Los resultados en los conjuntos usados durante el diseño (PromptShield mitad A, safe-guard, deepset, neuralchemy, jackhhao) son optimistas según el propio autor.
- La cuantización int8 introduce discrepancias en 1 de cada 300 prompts frente a fp32; para decisiones exactas debe usarse fp32.
- Licencia Apache-2.0 permite uso comercial, pero el autor recomienda emplearlo como una capa más junto a otras comprobaciones, no como única defensa.
- El modelo tiene 62 descargas y 0 likes en el momento de la ficha: ecosistema de validación todavía muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Bastion/prompt-injection-guard-large
- Demo en el navegador: https://huggingface.co/spaces/Project-Bastion/prompt-injection-guard-large-demo
- Modelo base: https://huggingface.co/FacebookAI/roberta-large
- PromptShield (paper de Jacob et al., referencia del dataset): no disponible enlace directo en la información proporcionada
- Horizon-Labs/prompt-injection-guard-base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- protectai/deberta-v3-base-prompt-injection-v2: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
- patronus-studio/wolf-defender-prompt-injection: https://huggingface.co/patronus-studio/wolf-defender-prompt-injection
- SalutefaceAAC/prompt-injection-classification: https://huggingface.co/datasets/SalutefaceAAC/prompt-injection-classification
- deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- neuralchemy/Prompt-injection-dataset: https://huggingface.co/datasets/neuralchemy/Prompt-injection-dataset
