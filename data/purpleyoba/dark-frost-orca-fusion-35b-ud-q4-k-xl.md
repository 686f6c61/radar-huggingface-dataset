# PurpleYoba/dark-frost-orca-fusion-35b-ud-q4-k-xl

## Resumen

Dark-Frost-Orca-Fusion-35B es un modelo experimental en formato GGUF que fusiona dos variantes modificadas de Qwen4-35B-A3B: Dark-Frost-35B de Blackfrost AI y la ablación (abliteration) de OrcaRouter sobre el mismo modelo base. El resultado combina ambas ediciones sobre los pesos originales de Qwen, aplicando la proyección de rango 3 de OrcaRouter sobre los tensores que Dark-Frost ya había modificado. Lo publica el usuario PurpleYoba en Unsloth UD-Q4_K_XL, una cuantización de 4 bits con matriz de importancia.

La relevancia del modelo es acotada y muy específica: se trata de una prueba de concepto sobre eliminación de rechazos (refusal removal) y edición de pesos, no de un lanzamiento medido. El propio autor advierte que no ha evaluado rechazos, benchmarks ni deriva de comportamiento, ni ha ejecutado una conversación de prueba. Su interés reside en la técnica de fusión de dos direcciones de ablación distintas y en el empaquetado GGUF listo para llama.cpp con soporte `qwen4exp`.

Arquitectura MoE (mixture of experts) heredada de Qwen4-35B-A3B, con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. La información disponible no detalla la longitud de contexto ni la composición del dataset de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen4-35B-A3B) |
| Parametros totales | ~35.000 millones (según nombre y modelo base; el campo safetensors del repo indica 395.158.784, dato no consistente con el modelo base) |
| Parametros activos | ~3.000 millones (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (residual writers Q8_0, expertos enrutados Q5_K/Q6_K, embeddings IQ4_NL, MTP Q5_K, PLE según Unsloth); MTP separado en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, sharding en 2 ficheros) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos. Sobre él, Dark-Frost-35B introdujo modificaciones en 46 tensores (45 escritores del residual stream en las capas 10-34 y la proyección de valor PLE de la capa 1, más cinco tensores PLE adicionales de la capa 1 sin cambios). OrcaRouter aplicó una ablación mediante una única proyección de rango 3, W' = (I − R Rᵀ) W, sobre todos los tensores que escriben en el residual stream, con la misma matriz R en todos ellos. La fusión recupera R de los pesos de OrcaRouter (reproduce sus tensores con redondeo BF16: 98,5% de elementos idénticos bit a bit) y la aplica sobre los tensores de Dark-Frost, de modo que el fichero elimina ambas direcciones de ablación.

No hay información sobre el entrenamiento original de Qwen4-35B-A3B (número de tokens, composición del dataset, RLHF/DPO). La cuantización emplea la matriz de importancia de Unsloth; el autor verifica que su cuantizador reproduce los bytes de Unsloth para todos los tipos de tensor parcheados excepto los expertos enrutados, cuyos bytes no son reproducibles exactamente por una diferencia de instantánea en la matriz de importancia. El error de sus expertos frente a BF16 queda dentro del 0,15% del de Unsloth. Incluye cabeza MTP (multi-token prediction) de Qwen con la proyección aplicada, útil para decodificación especulativa.

## Capacidades

- Generación de texto conversacional, heredada de Qwen4-35B-A3B.
- Razonamiento y código: capacidades del modelo base, no verificadas en esta fusión.
- Visión: el repo incluye los proyectores visuales de Unsloth (`mmproj-BF16.gguf`, `mmproj-F16.gguf`), por lo que el modelo base es multimodal; el comportamiento tras la fusión no está medido.
- Decodificación especulativa mediante cabeza MTP integrada (`--spec-type draft-mtp`) o fichero MTP separado.
- Decodificación especulativa con DFlash2 en Gufo (no en llama.cpp), con un drafter entrenado sobre Qwen4 estándar y concordancia no medida con esta fusión.
- Eliminación de rechazos (abliterated/uncensored): el objetivo declarado es reducir negativas, con posible coste en capacidad.
- Tool calling y uso agéntico: presumiblemente heredados del modelo base, no verificados.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre eliminación de rechazos: comparar la tasa de negativas de esta fusión frente a Dark-Frost-35B y a la ablación de OrcaRouter por separado, midiendo si la combinación de dos direcciones reduce más los rechazos y a qué coste.
- Estudio de edición de pesos: analizar el efecto de aplicar una proyección de rango 3 recuperada sobre tensores ya modificados, verificando la reproducibilidad bit a bit descrita por el autor.
- Uso local con política de contenido propia: despliegue en llama.cpp para un usuario que aplique su propio filtrado, dado que el modelo puede responder a peticiones dañinas.
- Pruebas de decodificación especulativa: medir la aceleración real de la cabeza MTP y del drafter DFlash2 sobre esta fusión concreta, comparando throughput frente a generación sin especulación.
- Evaluación de cuantización UD-Q4_K_XL: comparar la calidad de esta cuantización frente a otras (Q5_K_M, Q6_K, Q8_0) en tareas de razonamiento y código.
- Experimentación multimodal local: cargar los proyectores visuales incluidos para probar entrada de imágenes en llama.cpp, verificando si la fusión degrada la percepción visual.
- Base para pipelines de evaluación de seguridad: usar el modelo como caso de prueba en arneses que midan tasas de cumplimiento de peticiones dañinas antes de decidir su uso en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no ha medido rechazos, benchmarks ni deriva de comportamiento, y que no ha ejecutado una conversación de prueba.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 40,3 GB; la cuantización UD-Q4_K_XL de un MoE de ~35B requiere aproximadamente 20-24 GB para los pesos principales más overhead de contexto y caché KV. Los proyectores visuales y el MTP añaden varios GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue cómodo con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden alojar los pesos principales en Q4 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con contexto limitado; en 16 GB requeriría offload parcial a CPU o cuantizaciones más agresivas no incluidas en este repo.
- Opciones de despliegue: llama.cpp (requiere soporte `qwen4exp`, cargando el shard 1 y localizando el shard 2 automáticamente); Gufo para el drafter DFlash2. vLLM, TGI y Ollama no están confirmados para este formato y arquitectura.
- Latencia y throughput: no disponibles. La cabeza MTP con `--spec-draft-n-max 2` y el drafter DFlash2 pueden acelerar la decodificación, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Dark-Frost-Orca-Fusion-35B (este) | ~35B totales, ~3B activos | no disponible | Apache 2.0 | Experimental, sin benchmarks |
| Blackfrost-AI/Dark-Frost-35B | ~35B totales, ~3B activos | no disponible | Apache 2.0 | Modelo fuente de la fusión |
| orcarouter/Qwen4-35B-A3B-abliterated | ~35B totales, ~3B activos | no disponible | Apache 2.0 | Modelo fuente de la ablación |
| Qwen/Qwen4-35B-A3B | ~35B totales, ~3B activos | no disponible | Apache 2.0 | Modelo base original |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo no probado: el autor no ha medido rechazos, benchmarks, deriva de comportamiento ni ejecutado una conversación. No debe tratarse como una release testeada.
- Riesgo de alucinación: no evaluado en esta fusión; se desconoce si la doble ablación lo agrava.
- Posible pérdida de capacidad: al eliminar dos direcciones de ablación con solapamiento casi aleatorio, el modelo puede rechazar menos pero también rendir peor en tareas que dependen de las direcciones eliminadas.
- Contenido dañino: puede responder a peticiones dañinas; el autor lo declara no apto para productos públicos sin moderación.
- Idiomas y contexto: sin datos sobre cobertura lingüística ni longitud de contexto efectiva tras la fusión.
- Concordancia del drafter DFlash2 no medida: fue entrenado sobre Qwen4 estándar y su tasa de acuerdo con esta fusión se desconoce.
- Reproducibilidad de expertos: los bytes de los expertos enrutados no son idénticos a los de Unsloth por una diferencia en la matriz de importancia; el autor afirma precisión equivalente.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones de Qwen4-35B-A3B (Copyright 2026 Alibaba Cloud); conviene revisar el fichero LICENSE del repo.
- Endosamiento: Blackfrost AI, OrcaRouter, Unsloth y el equipo de Qwen no han hecho ni respaldan esta fusión.

## Enlaces

- Hugging Face: https://huggingface.co/PurpleYoba/dark-frost-orca-fusion-35b-ud-q4-k-xl
- Modelo base Dark-Frost: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Abliteración de OrcaRouter: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio Gufo (drafter DFlash2): https://github.com/gufo-org/gufo
