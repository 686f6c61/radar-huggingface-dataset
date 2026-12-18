# webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ3_XXS-Engram-Q3_K-GGUF

## Resumen

Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ3_XXS-Engram-Q3_K-GGUF es un repack cuantizado en formato GGUF del modelo DeepSeek-V4.1-Flash-1017, una arquitectura de mezcla de expertos (MoE) de aproximadamente 748.500 millones de parámetros totales. El autor, webmp3, parte del backbone ya cuantizado por Unsloth (receta UD-IQ3_XXS) y sustituye únicamente las tablas de búsqueda Engram por una cuantización Q3_K, reduciendo el paquete principal de 394,7 GB a 317,9 GB (un 19,46 % menos) sin podar ni recuantizar los expertos enrutados.

El modelo base es DeepSeek-V4.1-Flash-1017, desarrollado por DeepSeek, orientado a generación de texto conversacional y razonamiento en inglés y chino. La relevancia de este paquete concreto es que permite desplegar un modelo de casi 750.000 millones de parámetros en hardware más modesto gracias a la compresión de las tablas Engram, manteniendo intacto el backbone cuantizado.

Es importante señalar que el autor no ha realizado pruebas de inferencia completa sobre este paquete exacto: solo se han verificado integridad de ficheros, formato, direccionamiento y rutas de decodificación aisladas en CPU. No hay datos publicados de calidad de generación, perplejidad, velocidad ni encaje en hardware para esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y tablas Engram (capas 1 y 14) |
| Parametros totales | 748.494.643.824 (~748,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Backbone UD-IQ3_XXS; tablas Engram en Q3_K (GGML tipo 11, 110 bytes por fila de 256 valores); el repositorio base incluye además IQ4_NL, Q5_K, Q6_K y MXFP8 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (7 ficheros numerados, 296,099 GiB en el conjunto principal) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con mezcla de expertos (MoE). Los metadatos del Hub indican 748.494.643.824 parámetros de pesos completos, aunque no se dispone del número de parámetros activos por token ni de la longitud de contexto nativa. Una particularidad destacable es la presencia de tablas Engram en las capas 1 y 14: se trata de tablas de búsqueda con 768.022.850 filas totales (384.006.168 en la capa 1 y 384.016.682 en la capa 14), 256 valores por fila y un payload Q3 de 84.482.513.500 bytes almacenado como una tabla combinada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El proceso de cuantización de este repack es el siguiente: se copian sin cambios los 6 shards del backbone de Unsloth (incluido el tokenizer y los metadatos del modelo, verificados por tamaño y SHA-256 de LFS), se conservan sin poda ni recuantización los expertos enrutados, y se reutiliza un payload Q3_K preexistente para las tablas Engram (procedente de la variante Sakura Maya-S Engram Q3_K), ajustando únicamente la cabecera GGUF donde fue necesario. La etiqueta UD-IQ3_XXS describe la receta del backbone, mientras que Q3_K describe exclusivamente las tablas Engram, no el modelo completo.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta multi-turno (etiqueta `conversational` en el Hub).
- Soporte de mezcla de expertos con enrutamiento por token (arquitectura MoE).
- Tablas Engram como mecanismo de memoria o recuperación asociativa en capas concretas.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No hay información disponible sobre soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito para esta variante.

## Casos de uso

- Despliegue local de un modelo de gran escala en hardware con VRAM limitada: la reducción del 19,46 % en el tamaño del paquete (de 394,7 GB a 317,9 GB) permite cargar el modelo en configuraciones de memoria más ajustadas que el backbone original de Unsloth, siempre que el runtime soporte el layout DeepSeek-4.1.
- Servicios de generación de texto en inglés y chino: el modelo base está orientado a conversación y generación de texto en ambos idiomas, adecuado para asistentes bilingües.
- Investigación sobre cuantización de tablas de búsqueda: este paquete sirve como referencia reproducible para estudiar el impacto de cuantizar tablas Engram a Q3_K manteniendo el backbone intacto, con manifiestos de build y hashes verificables.
- Evaluación comparativa de variantes Sakura: el autor publica una familia de releases (Maya-S, Maya-XS, etc.) que permiten comparar configuraciones de cuantización de Engram sobre el mismo backbone.
- Integración en pipelines con llama.cpp: el paquete está pensado para el fork de danielhanchen/llama.cpp (commit b72050d03ae14bb3cb5138ecefab3f3f65157d31, PR #30817), que incluye la ruta nativa host-gather Q3_K verificada en 192 filas reales, ambos límites de capa, gathers inversos y offsets de 64 bits.
- Reproducción y auditoría de artefactos: el repositorio incluye build-manifest.json y compatibility-check.json, útiles para verificar identidad de ficheros y direccionamiento en entornos de producción regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se ha realizado ninguna prueba de inferencia completa sobre este paquete exacto y que no reclama ninguna puntuación de calidad de generación, perplejidad, velocidad ni encaje en hardware. Los benchmarks del modelo upstream u otras variantes Sakura no son mediciones de este paquete.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El conjunto principal de ficheros ocupa 296,099 GiB (317,9 GB en el repo completo); el autor advierte que el tamaño de fichero no equivale al consumo de RAM/VRAM ni prueba que el paquete encaje en una máquina concreta.
- GPU recomendadas: no disponible. No se ha realizado cualificación de ejecución en GPU, Windows ni AMD.
- Encaje en GPU de consumo: no disponible; con ~318 GB de pesos, no cabe en GPUs de consumo individuales (RTX 4090, etc.) sin offloading a RAM o almacenamiento.
- Opciones de despliegue: llama.cpp en el fork de danielhanchen (commit b72050d03ae14bb3cb5138ecefab3f3f65157d31, PR #30817) con soporte para el layout DeepSeek-4.1 de Unsloth. El autor advierte que esto no cualifica versiones arbitrarias de llama.cpp stock, LM Studio ni versiones de Maya.
- Latencia y throughput: no disponible; no se han medido para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sakura DeepSeek-V4.1-Flash-1017 UD-IQ3_XXS Engram Q3_K (este) | 748,5 mil millones | no disponible | MIT | GGUF, 317,9 GB | Backbone Unsloth intacto, Engram en Q3_K |
| Upstream Unsloth DeepSeek-V4.1-Flash-1017-GGUF | 748,5 mil millones | no disponible | MIT (heredada) | GGUF, 394,7 GB | Base directa de este repack |
| Sakura Maya-S Engram Q3_K | no disponible | no disponible | MIT | GGUF, 339,478 GB | Variante previa con tablas Q6_K originales de peasantsmith |
| Checkpoint oficial DeepSeek-V4.1-Flash-1017 | 748,5 mil millones | no disponible | no disponible | safetensors, ~510,297 GB | Checkpoint original en safetensors |

## Limitaciones y advertencias

- No se ha realizado ninguna prueba de inferencia completa sobre este paquete exacto; no hay garantía de calidad de generación, perplejidad ni velocidad.
- No se ha cualificado la ejecución en GPU, Windows ni AMD; solo hay verificaciones aisladas en CPU.
- Requiere un runtime específico (fork de llama.cpp en el commit indicado); versiones stock de llama.cpp, LM Studio u otras no están cualificadas.
- El tamaño de fichero (296,099 GiB) no equivale al consumo de RAM/VRAM; el autor no garantiza que el paquete encaje en una máquina concreta.
- La cuantización Q3_K de las tablas Engram puede introducir error de reconstrucción de filas; el autor advierte que el error de reconstrucción de filas no es una medida de calidad del modelo.
- Solo se soportan inglés y chino; no hay información sobre otros idiomas.
- La licencia es MIT, lo que permite uso comercial, pero el modelo base y el backbone de Unsloth pueden tener condiciones adicionales que conviene revisar antes de producción.
- Riesgo de alucinación y sesgos: no disponible; no se han publicado evaluaciones de sesgo ni de robustez para esta variante.
- Los benchmarks del upstream u otras variantes Sakura no son mediciones de este paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ3_XXS-Engram-Q3_K-GGUF
- Checkpoint original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017 (revisión 1bae0e1088993b9b82de08f59de5be5a34e42170)
- Backbone directo (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF/tree/60ad3651641b5c97679c807e064ab1d7a3ca1455
- Payload Q3 de referencia (Sakura Maya-S): https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Maya-S-IQ2_XXS-Engram-Q3_K-GGUF
- Runtime recomendado (fork llama.cpp): https://github.com/danielhanchen/llama.cpp/tree/b72050d03ae14bb3cb5138ecefab3f3f65157d31
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/30817
- Guía de Unsloth: https://unsloth.ai/docs/models/deepseek-v4.1-flash
- Manifiesto de build: build-manifest.json (en el repositorio)
- Registro de compatibilidad: compatibility-check.json (en el repositorio)
