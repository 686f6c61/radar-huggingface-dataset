# PurpleYoba/cyber-frost-35b-ud-q4-k-xl

## Resumen

Cyber-Frost-35B UD-Q4_K_XL es una cuantización GGUF de 4 bits del modelo Cyber-Frost-35B de Blackfrost AI, que a su vez es una modificación de Qwen4-35B-A3B del equipo Qwen. El archivo lo publica PurpleYoba reutilizando la estructura de cuantización UD-Q4_K_XL de Unsloth y sustituyendo únicamente los tensores que Blackfrost AI modificó en su receta de edición de pesos. El resultado es un GGUF de aproximadamente 36,2 GB distribuido en dos shards.

La modificación de Blackfrost AI consiste en una ablación direccional (eliminación de una dirección por capa en los escritores residuales de las capas 8 a 39, técnica habitual para retirar comportamientos de rechazo) seguida de la fusión de un LoRA a escala 0,25 en los pesos de atención, atención lineal y expertos compartidos. El modelo base Qwen4-35B-A3B es un transformer MoE, y el archivo conserva el bloque de predicción multi-token (MTP) original de Qwen4 sin cambios.

El interés de esta ficha es doble: por un lado documenta un caso práctico de edición de pesos sobre un MoE cuantizado; por otro, el propio autor advierte de que el archivo no ha sido evaluado (sin mediciones de rechazos, benchmarks ni drift) y de que no debe usarse en productos públicos sin moderación. Es, por tanto, material de investigación, no una release probada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda la de Qwen4-35B-A3B), con bloque MTP y atención lineal |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base); el nombre comercial indica 35B |
| Parametros activos | no disponible (el modelo base es A3B, es decir, aproximadamente 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (mezcla Q8_0 para tensores densos, Q5_K/Q6_K para expertos enrutados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos shards (24,7 GB + 11,5 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que incorpora atención lineal y un bloque de predicción multi-token (MTP), pensado para decodificación especulativa. Sobre esa base, Blackfrost AI aplicó una receta de edición de pesos documentada en `DWM_RECIPE/RECIPE.md`: ablación direccional de una dirección por capa en los escritores residuales de las capas 8 a 39 y posterior fusión de un LoRA a escala 0,25 en los pesos de atención, atención lineal y expertos compartidos. No hay información sobre el dataset de entrenamiento del LoRA ni sobre el volumen de tokens utilizado.

La contribución de PurpleYoba es puramente de conversión: comparó los tensores de Cyber-Frost con los de Qwen4 original y confirmó que exactamente 342 tensores BF16 cambiaron, coherente con la receta. Convirtió 250 tensores densos a Q8_0 con un cuantizador que reproduce los bytes de Unsloth, y 32 tensores de expertos enrutados (`ffn_down_exps`, capas 8 a 39) al tipo de Unsloth (Q5_K o Q6_K) usando su importance matrix. El resto del archivo, incluida la cabecera GGUF, la plantilla de chat y el shard 2 (engram de Unsloth), es idéntico byte a byte. El desplazamiento relativo L2 respecto a Unsloth es del 0,7-3,1 % en densos y del 3,0-5,1 % en expertos. El bloque MTP se mantiene intacto.

## Capacidades

- Generación de texto conversacional, heredada de Qwen4-35B-A3B.
- Razonamiento multi-paso y soporte de agentes, presumiblemente por la arquitectura del modelo base (no verificado en este archivo).
- Tool calling / function calling, presumiblemente por herencia del modelo base (no verificado).
- Capacidades multilingües: no documentadas en la información disponible.
- Modo thinking: no disponible en la información proporcionada.
- Visión: el repositorio no incluye proyector visual y no se ha probado con uno.
- Comportamiento de rechazo atenuado por diseño (ablación direccional), lo que implica que puede responder a peticiones dañinas.

## Casos de uso

- Investigación sobre eliminación de rechazos: el archivo permite estudiar cómo afecta la ablación direccional al comportamiento del modelo en un MoE cuantizado, comparando contra el Qwen4 original con la misma cuantización.
- Estudio de drift tras edición de pesos: los registros `build/manifest.json` y `build/q2-check.json` permiten reproducir la comparación tensor a tensor y medir el impacto de la edición en tareas controladas.
- Despliegue local con llama.cpp: al ser un GGUF de 36,2 GB, puede ejecutarse en estaciones de trabajo con suficiente VRAM o RAM usando `llama-server` con soporte `qwen4exp`.
- Evaluación de robustez y seguridad: útil para medir la tasa de cumplimiento de peticiones dañinas en un modelo abliterado y calibrar filtros externos.
- Pruebas de pipelines de agentes en local: si el modelo base conserva tool calling, sirve para validar orquestación multi-paso sin depender de APIs externas.
- Comparación de cuantizaciones: permite contrastar el layout UD-Q4_K_XL de Unsloth frente a otras cuantizaciones del mismo modelo editado en términos de perplejidad y latencia.
- Uso interno con política de contenido propia: el autor lo destina a usuarios que apliquen su propia moderación, nunca a productos públicos sin filtros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no ha medido rechazos, benchmarks ni drift sobre este archivo, y que las cifras de Blackfrost AI corresponden a su release BF16 y no describen esta cuantización de 4 bits.

## Requisitos de hardware

- VRAM estimada: el archivo ocupa 36,2 GB en disco; para inferencia completa en GPU se necesitan al menos ~37-40 GB de VRAM, o bien descarga parcial a RAM con llama.cpp.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU; en consumer, una RTX 4090 (24 GB) no cabe entera y requeriría offloading parcial a RAM del sistema.
- Cabe en consumer GPU: no de forma completa; sí con offloading parcial en GPUs de 24 GB o superiores, con penalización de latencia.
- Opciones de despliegue: llama.cpp / llama-server con soporte `qwen4exp` (cargar el shard 1; el shard 2 se detecta automáticamente). No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Cyber-Frost-35B UD-Q4_K_XL (este) | 56,4B totales (MoE) | no disponible | GGUF Q4_K_XL | Apache 2.0 | Sin evaluar |
| Qwen4-35B-A3B (base) | 56,4B totales (MoE) | no disponible | BF16 / GGUF | Apache 2.0 | Release oficial |
| Cyber-Frost-35B (BF16) | 56,4B totales (MoE) | no disponible | BF16 | Apache 2.0 | Release de Blackfrost AI |
| Unsloth Qwen4-35B-A3B-GGUF | 56,4B totales (MoE) | no disponible | UD-Q4_K_XL | Apache 2.0 | Release de Unsloth |

## Limitaciones y advertencias

- Archivo no evaluado: el autor no ha medido rechazos, benchmarks ni drift, y no ha ejecutado una conversación de prueba con él.
- Modelo abliterado: la ablación direccional elimina parte del comportamiento de rechazo, por lo que puede responder a peticiones dañinas. No apto para productos públicos sin moderación externa.
- Sin proyector visual: no se ha probado con visión y el repositorio no lo incluye.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Longitud de contexto no indicada en la información disponible.
- Riesgo de alucinación inherente al modelo base y potencialmente alterado por la edición de pesos; no cuantificado.
- Licencia Apache 2.0, que permite uso comercial, pero el autor restringe explícitamente el uso a investigación y uso local con política de contenido propia.
- El shard 2 es el engram de Unsloth sin modificar; cualquier cambio futuro en ese shard rompería la correspondencia con la receta documentada.
- No se garantiza compatibilidad con vLLM, TGI u Ollama; el soporte documentado es solo llama.cpp con `qwen4exp`.

## Enlaces

- Hugging Face: https://huggingface.co/PurpleYoba/cyber-frost-35b-ud-q4-k-xl
- Modelo base editado (Blackfrost AI): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Receta de edición de Blackfrost AI: `DWM_RECIPE/RECIPE.md` en el repositorio de Blackfrost-AI/Cyber-Frost-35B
- Registro de construcción: `build/manifest.json` y `build/q2-check.json` en el repositorio de PurpleYoba
