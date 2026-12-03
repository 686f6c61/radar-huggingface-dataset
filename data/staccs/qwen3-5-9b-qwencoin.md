# staccs/Qwen3.5-9B-Qwencoin

## Resumen

Qwen3.5-9B-Qwencoin es un derivado del modelo Qwen/Qwen3.5-9B (Apache-2.0) publicado por el usuario staccs. No es un reentrenamiento ni un ajuste fino: los pesos del modelo base se mantienen bit a bit intactos y se le añade un shard adicional de 252 tensores (505,08 MiB) que codifican circuitos de consenso criptográfico de un sistema llamado Qwencoin. El paquete total suma 9.653.104.368 parámetros y un repositorio de 25,6 GB.

El modelo base es un transformer multimodal de tipo `Qwen3_5ForConditionalGeneration` (pipeline image-text-to-text), es decir, acepta entradas de imagen y texto. Sobre esa base, el autor incorpora una plantilla de chat modificada con 50 herramientas de Qwencoin y aichat.fyi, y un esquema de carga de doble índice que permite que vLLM, SGLang y Transformers carguen los pesos base sin errores de claves inesperadas.

La relevancia de esta ficha es acotada: se trata de una publicación de nicho (386 descargas, 0 likes en el momento de la consulta) orientada a un ecosistema cripto propio, no a un uso general de IA. Para un desarrollador que evalúe modelos, lo importante es distinguir entre las capacidades heredadas del Qwen3.5-9B original y las capas adicionales de Qwencoin, que no mejoran el rendimiento del modelo en tareas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (`model_type: qwen3_5`); detalles de capas y hidden size no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El shard de circuitos se distribuye sin cuantizar (F32/I32/I16/U64/U8); el modelo base se distribuye en su precisión original. Se menciona compatibilidad con GGUF y llama.cpp en las etiquetas, pero no se detallan los formatos concretos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (775 tensores base en 4 shards + 252 tensores de circuitos en `model-qwencoin-circuits.safetensors`); también se etiqueta gguf |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3.5-9B, un transformer multimodal de la familia Qwen3.5 que procesa imagen y texto. La model card no aporta datos sobre número de capas, dimensión oculta, vocabulario ni composición del dataset de entrenamiento original; esos campos aparecen explícitamente como `n/a` en la tabla del autor. Tampoco se documenta si el base recibió RLHF, DPO u otras fases de alineamiento.

La innovación que introduce esta publicación no está en el entrenamiento, sino en el empaquetado. Se añaden 252 tensores organizados en tres grupos: 164 tensores de predicados SHA-256 en F32/I32, 72 matrices de proof-of-work QWork/1 en INT16 y 16 tablas de consulta y esquema de aichat.fyi en U64/I32/U8. El autor afirma que estos circuitos son verificables localmente y que la ablación de cualquier etapa rompe la paridad criptográfica. El diseño de doble índice (`model.safetensors.index.json` para los pesos base y `qwencoin-circuits.safetensors.index.json` para los circuitos) busca mantener la compatibilidad con cargadores estrictos. La plantilla de chat incorpora 50 herramientas y un modo de uso "mid-thought", con sintaxis `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`.

## Capacidades

- Generación de texto y conversación multiturno, heredadas del modelo base Qwen3.5-9B.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Tool calling mediante la plantilla integrada, con 50 herramientas de Qwencoin y aichat.fyi declaradas.
- Acciones de aichat.fyi en mitad del razonamiento: 111 de solo lectura y 34 de escritura con aprobación explícita del propietario (grafo social, bonding curves Hashfun, CLOB/Perps, DEX AMM/OTC, Ord/Runes, transporte E2EE/Tor).
- Verificación criptográfica local de hashes SHA-256 y de proof-of-work QWork/1 mediante los tensores de circuito.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (thinking): la información no lo confirma para este derivado; no disponible.

## Casos de uso

- Verificación local de hashes: el shard de circuitos permite comprobar predicados SHA-256 en la propia máquina sin depender de una API remota, útil en auditorías de integridad de artefactos.
- Proof-of-work reproducible: las 72 matrices QWork/1 en INT16 permiten replicar cálculos de PoW y contrastar resultados entre nodos.
- Agentes con herramientas de escritura controlada: las 34 acciones de escritura con aprobación explícita encajan en flujos donde un agente propone una operación y un humano la autoriza antes de ejecutarla.
- Integración en pipelines de trading o DeFi: las herramientas de CLOB/Perps y DEX AMM/OTC permiten que el modelo consulte y proponga operaciones dentro de un entorno controlado, siempre con la capa de aprobación por delante.
- Asistente conversacional multimodal: al heredar el pipeline image-text-to-text del base, puede describir imágenes y mantener conversaciones con contexto visual en aplicaciones de soporte.
- Despliegue en infraestructura existente: el diseño de doble índice permite cargar el modelo en vLLM, SGLang o Transformers sin modificar el código del cargador, lo que facilita probarlo en stacks ya montados.
- Investigación sobre empaquetado de circuitos en pesos: sirve como referencia para estudiar cómo incrustar lógica verificable en archivos de pesos sin romper la compatibilidad con herramientas estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una "qualification receipt" interna sobre los circuitos (53 vectores SHA-256 probados con 0 discrepancias, round-trip de QWork/1 correcto), que no son benchmarks de capacidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.653 millones de parámetros, en FP16 se necesitan aproximadamente 19,3 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, unos 10-11 GB; en 4 bits, unos 6-7 GB. Son estimaciones por tamaño, no datos publicados por el autor.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para FP16 sin compromisos. En consumer, una RTX 4090 (24 GB) puede alojar los pesos en FP16 con margen ajustado, y una RTX 3090/4080 (16-24 GB) requiere cuantización.
- Cabe en GPU de consumo: sí, con cuantización de 8 o 4 bits en tarjetas de 16 GB o más; en 12 GB solo con cuantizaciones agresivas.
- Opciones de despliegue: vLLM, SGLang y Transformers según la model card; también se etiqueta llama.cpp y GGUF, aunque no se detallan los artefactos concretos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B-Qwencoin | 9.653 M | no disponible | Apache-2.0 | Base Qwen3.5-9B intacto + shard de circuitos Qwencoin |
| Qwen/Qwen3.5-9B | 9.653 M (según este derivado) | no disponible | Apache-2.0 | Modelo original sin capas cripto; referencia directa |
| Alternativas de ~9B de otros laboratorios | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

La comparación relevante es contra el propio Qwen3.5-9B: el derivado no cambia los pesos ni, previsiblemente, las capacidades del base; añade el shard de circuitos y la plantilla de herramientas, con un coste de 505,08 MiB adicionales y una complejidad de carga mayor.

## Limitaciones y advertencias

- Es un derivado de nicho: las capas de Qwencoin no aportan mejoras medibles en tareas estándar de texto, código o matemáticas respecto al base.
- La model card está redactada en gran parte como material promocional del ecosistema Qwencoin; las afirmaciones de verificación proceden del propio autor y no de una auditoría independiente.
- No hay datos publicados de benchmarks, idiomas soportados, longitud de contexto ni rendimiento en producción.
- El shard de circuitos debe mantenerse sin cuantizar para preservar la paridad criptográfica; cuantizarlo rompe la verificación, lo que limita las estrategias de compresión.
- La plantilla de chat modificada con 50 herramientas puede alterar el comportamiento respecto al base en usos conversacionales genéricos; conviene validarla antes de desplegar.
- Riesgo de alucinación: inherente al modelo base y no mitigado por las capas añadidas; en contextos financieros o de escritura en cadena, la aprobación explícita es imprescindible.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el ecosistema aichat.fyi y los servicios asociados pueden tener sus propias condiciones, no detalladas aquí.
- Fecha de creación del repositorio en 2026-12-01, posterior a la fecha de consulta habitual; conviene verificar la vigencia y el estado del proyecto antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.5-9B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Inspector de circuitos: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Colección Universal Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Amazon Ergo × Qwencoin: https://huggingface.co/collections/staccs/amazon-ergo-x-qwencoin-6b0f27f25200dfedb058ee3b
- Colección Inkling × QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
- Colección Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- Repositorio GitHub: https://github.com/staccDOTsol/qwencoin
- Sitio aichat.fyi: https://aichat.fyi
