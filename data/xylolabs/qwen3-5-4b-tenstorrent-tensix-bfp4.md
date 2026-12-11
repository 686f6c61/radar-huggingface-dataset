# Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-4B-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo multimodal Qwen/Qwen3.5-4B, adaptada específicamente para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole con núcleos Tensix). El trabajo lo firma Xylolabs, que aplica su propia técnica de cuantización de punto flotante por bloques (block floating point, BFP) sobre las capas de atención, DeltaNet y MLP, manteniendo el resto de tensores en bf16 o float32. El resultado son pesos que ocupan entre 3,28 GB (BFP4 desempaquetado) y 7,26 GB (BFP8 empaquetado en tiles Tensix), frente a los aproximadamente 10 GB que ocuparía el modelo base en bf16.

El modelo hereda la arquitectura de Qwen3.5-4B: un transformer híbrido con capas de atención clásica y capas DeltaNet (atención lineal con estado recurrente), además de capacidades multimodales de imagen-texto a texto. Con 5.295.564.288 parámetros reales según los safetensors, se posiciona en la gama media-baja, pero su interés principal no es el rendimiento bruto sino la posibilidad de desplegarlo en hardware de inferencia de bajo consumo energético y sin GPU convencional.

La relevancia actual del modelo radica en dos factores. Por un lado, demuestra que la cuantización BFP4/BFP8 con preservación de precisión (KL media de 0,04447 y 0,00084 respectivamente frente a BF16) es viable en NPUs comerciales de Tenstorrent, un ecosistema que gana tracción como alternativa a las GPU en inferencia de borde y centros de datos de baja potencia. Por otro, publica dos formatos de almacenamiento (rejilla y tiles Tensix empaquetados) con verificadores de integridad, lo que facilita la reproducibilidad y la integración en pipelines de `tt-metal` y `ttnn`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención y DeltaNet (atención lineal), multimodal imagen-texto |
| Parámetros totales | 5.295.564.288 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atención, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | No disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/`, `bfp4-packed/`, `bfp8/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida que combina capas de atención estándar con capas DeltaNet, un mecanismo de atención lineal con estado recurrente que reduce el coste computacional y de memoria en secuencias largas. Esta mezcla es la que permite que el modelo mantenga capacidades de contexto extendido con un coste inferior al de un transformer denso equivalente. La componente multimodal (pipeline `image-text-to-text`) indica que el modelo acepta entradas de imagen y texto, aunque la información proporcionada no detalla el codificador visual ni el volumen de datos de entrenamiento.

Sobre el modelo base, Xylolabs aplica una cuantización de punto flotante por bloques (block floating point) con un formato propietario denominado `bfloat4_b` y `bfloat8_b`, que comparte exponente por bloque y reduce la mantisa. Las capas cuantizadas son atención, DeltaNet y MLP; el resto de tensores (embeddings, normalizaciones, cabezas) se mantienen en bf16 o float32 para preservar la estabilidad numérica. La evaluación de la cuantización se realizó mediante divergencia KL sobre 16.312 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se especifica si hubo RLHF, DPO u otras fases de alineamiento posteriores al entrenamiento base.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del modelo base Qwen3.5-4B.
- Procesamiento multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Razonamiento matemático y generación de código, asumiendo las capacidades del modelo base.
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones estructuradas.
- Capacidades multilingües: la evaluación KL cubre inglés y coreano, lo que sugiere competencia en al menos estos idiomas; el resto no está documentado.
- Ejecución sobre NPUs Tenstorrent Tensix mediante `ttnn` y `tt-metal`, con formatos empaquetados en tiles.
- Compatibilidad con `transformers` para inferencia en GPU/CPU convencional usando los pesos desempaquetados.
- No se documentan en la información proporcionada capacidades de tool calling, function calling, agentes o modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Inferencia en hardware Tenstorrent: el caso principal del modelo es desplegar Qwen3.5-4B en NPUs Wormhole o Blackhole usando los formatos empaquetados (`bfp4-packed/`, `bfp8-packed/`) y `tensix-runner`, aprovechando la eficiencia energética de Tensix frente a GPU convencionales en entornos de borde o centros de datos de baja potencia.
- Prototipado multimodal en estaciones de trabajo sin GPU: al mantener compatibilidad con `transformers` y pesos en safetensors, se puede cargar la carpeta `bfp4/` en una máquina con CPU o GPU modesta para probar flujos imagen-texto antes de migrar a la NPU.
- Evaluación de técnicas de cuantización BFP: investigadores que estudien el impacto de `bfloat4_b` y `bfloat8_b` en la calidad de modelos híbridos pueden usar los valores KL publicados y los scripts `pack_tensix.py` y `verify_grid.py` como referencia reproducible.
- Investigación sobre atención lineal y DeltaNet: el modelo permite medir el comportamiento de capas DeltaNet cuantizadas en tareas de contexto largo, comparando con la versión bf16 del modelo base.
- Despliegue de asistentes conversacionales ligeros: con 5,3 mil millones de parámetros y pesos de 3,28 GB en BFP4, cabe en memoria de NPUs de gama media y sirve para chatbots de dominio acotado con plantilla de chat.
- Integración en pipelines de CI para validación de cuantizaciones: los verificadores incluidos permiten comprobar tensor a tensor que los pesos empaquetados coinciden con los de rejilla, lo que encaja en tests automatizados de releases de modelos cuantizados.
- Experimentación con modelos multimodales de tamaño contenido: útil para tareas de descripción de imágenes o respuesta a preguntas visuales en entornos con restricciones de memoria, siempre que se valide la calidad frente al modelo base.

## Benchmarks y rendimiento

La información proporcionada incluye métricas de fidelidad de la cuantización (divergencia KL frente a BF16) pero no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Carpeta | Formato | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| `bfp4/` | Atención, DeltaNet y MLP en bfloat4_b; resto bf16/float32 | 3,281 | 0,04447 |
| `bfp4-packed/` | Mismos valores que `bfp4/`, almacenados como tiles Tensix | 5,474 | 0,04447 |
| `bfp8/` | Atención, DeltaNet y MLP en bfloat8_b; resto bf16/float32 | 5,065 | 0,00084 |
| `bfp8-packed/` | Mismos valores que `bfp8/`, almacenados como tiles Tensix | 7,258 | 0,00084 |

La KL se midió sobre 16.312 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 3,28 GB en BFP4 desempaquetado, 5,47 GB en BFP4 empaquetado, 5,07 GB en BFP8 desempaquetado y 7,26 GB en BFP8 empaquetado (tamaños de fichero; el consumo en tiempo de ejecución puede ser superior).
- GPU recomendadas: no se especifican en la información proporcionada; al cargar con `transformers` y `dtype="bfloat16"` se requiere una GPU con al menos ~11 GB de VRAM para el modelo completo en bf16, o menos si se usa la cuantización.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8-12 GB de VRAM para los formatos cuantizados, aunque no se confirma en la documentación.
- Aceleradores objetivo: NPUs Tenstorrent Wormhole y Blackhole con núcleos Tensix, usando `tt-metal` v0.81.1 y `ttnn`.
- Opciones de despliegue: `transformers` (GPU/CPU), `ttnn`/`tt-metal` para Tensix, `tensix-runner` (commit 1cd8d64 o posterior) para los formatos empaquetados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4 | 5.295.564.288 | No disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face (180 descargas) |
| Qwen/Qwen3.5-4B (base) | 5.295.564.288 | No disponible | bf16 (original) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF Q4_K_M, etc.) | 5.295.564.288 | No disponible | Q4_K_M y similares | Apache 2.0 | Hugging Face (referencia de KL) |

La comparativa se limita al modelo base y a la referencia Q4_K_M citada en la model card; no se dispone de datos de benchmarks de tareas para comparar rendimiento con alternativas de la misma categoría. El diferenciador principal frente a otras cuantizaciones es el soporte nativo de tiles Tensix y la verificación tensor a tensor de los formatos empaquetados.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,04447 frente a BF16, superior a la de BFP8 (0,00084); para tareas sensibles a la precisión conviene usar BFP8 o validar la calidad en el dominio concreto.
- El modelo está diseñado para NPUs Tenstorrent; fuera de ese hardware, la ventaja de los formatos empaquetados se pierde y solo son utilizables las carpetas desempaquetadas con `transformers`.
- No se documentan sesgos conocidos, pero al derivar de Qwen3.5-4B hereda los del modelo base, no evaluados en la información proporcionada.
- Riesgo de alucinación inherente a los modelos de 5 mil millones de parámetros; no se han publicado evaluaciones específicas de factualidad.
- La cobertura lingüística evaluada se limita a inglés y coreano; el comportamiento en castellano no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios introducidos por Xylolabs.
- Los formatos empaquetados requieren `tensix-runner` en el commit 1cd8d64 o posterior y `tt-metal` v0.81.1; versiones distintas pueden no cargar los tiles correctamente.
- El repositorio ocupa 24,8 GB, por lo que la descarga completa de todas las carpetas es costosa; se recomienda descargar solo el formato necesario con `--include`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner para formatos empaquetados: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix/blob/main/LICENSE
