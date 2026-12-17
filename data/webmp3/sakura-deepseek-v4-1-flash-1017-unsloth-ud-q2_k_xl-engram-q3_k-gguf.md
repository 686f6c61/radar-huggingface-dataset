# webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-Q2_K_XL-Engram-Q3_K-GGUF

## Resumen

Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-Q2_K_XL-Engram-Q3_K-GGUF es un repack cuantizado en formato GGUF del modelo DeepSeek-V4.1-Flash-1017, publicado por el usuario webmp3 bajo licencia MIT. Se trata de una variante derivada del backbone UD-Q2_K_XL de Unsloth en la que únicamente se sustituyen las tablas de búsqueda Engram (capas 1 y 14) por cuantización Q3_K, manteniendo intactos todos los expertos enrutados y todas las filas de lookup del modelo original. El resultado es un conjunto de 7 ficheros GGUF que ocupa 284,10 GB (264,593 GiB para el modelo principal), lo que supone un ahorro de 50,69 GB (15,14 %) frente al conjunto upstream equivalente de 334,79 GB.

El modelo base es un Mixture-of-Experts de DeepSeek con 748.494.643.824 parámetros totales según los metadatos del Hub, orientado a generación de texto conversacional en inglés y chino. La relevancia de este paquete es práctica: permite ejecutar un MoE de ~748B parámetros en entornos con menos de 300 GB de almacenamiento, a costa de una cuantización más agresiva en las tablas Engram. El autor advierte explícitamente de que no se ha realizado ninguna prueba de inferencia completa sobre este paquete exacto y que no se reclama ninguna métrica de calidad, perplejidad, velocidad o encaje en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con tablas Engram en capas 1 y 14 |
| Parametros totales | 748.494.643.824 (~748,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Backbone UD-Q2_K_XL (upstream); tablas Engram en Q3_K (GGML type 11, 110 bytes por fila de 256 valores) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards numerados, split 00001-of-00007) |

Datos adicionales del paquete: tamaño del repo 284,1 GB; conjunto GGUF principal 284.104.036.795 bytes (264,593 GiB); tablas Engram con 768.022.850 filas totales (384.006.168 en capa 1 y 384.016.682 en capa 14), 256 valores por fila, payload Q3 de 84.482.513.500 bytes.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con expertos enrutados, sobre la que se añaden tablas de búsqueda Engram en las capas 1 y 14. En este repack concreto no se ha realizado poda, reentrenamiento ni recuantización del backbone: los 6 shards del backbone (incluidos tokenizer y metadatos del modelo) se copiaron del repositorio de Unsloth conservando tamaños y hashes SHA-256 LFS. Los expertos enrutados permanecen sin cambios. La única modificación es la sustitución del payload de las tablas Engram por datos Q3_K ya existentes de la variante Sakura Maya-S, reutilizados sin una nueva pasada de cuantización; solo se ajustó la cabecera GGUF donde fue necesario.

La geometría de las tablas Engram se presenta como una tabla combinada (capa 1 seguida de capa 14) con índice de división en la fila 384.006.168. El mapeo de tokens derivado del tokenizer, las constantes de hash, los tamaños de bucket y los metadatos de direccionamiento se compararon con el layout de origen. Se verificaron 192 filas Q3 reales en ambas capas (incluidas filas intermedias y finales) frente a fixtures congelados, así como rutas aisladas de decodificador y direccionamiento en CPU. El autor indica que estas comprobaciones no equivalen a identidad completa del payload Q6 original ni a una medida de calidad del modelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino (pipeline text-generation, tag conversational).
- Razonamiento y generación de código: capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1017, no verificadas específicamente en este paquete.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a en y zh según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponible. La model card menciona ficheros opcionales de visión y DSpark/drafter fuera del conjunto principal, pero no detalla sus capacidades.
- Compatibilidad con endpoints: el tag endpoints_compatible sugiere despliegue vía API compatible con endpoints estándar.

## Casos de uso

- Asistente conversacional en inglés y chino: el modelo está etiquetado como conversational y soporta ambos idiomas; puede desplegarse tras una API compatible con endpoints para atención al usuario en entornos bilingües.
- Evaluación de cuantizaciones GGUF en investigación: este repack sirve como caso de estudio de sustitución selectiva de tablas Engram por Q3_K con ahorro del 15,14 % en disco, útil para estudiar el compromiso entre tamaño y fidelidad de las tablas de lookup.
- Despliegue en clústeres con presupuesto de almacenamiento ajustado: al reducir el conjunto a 284,10 GB, encaja en nodos con ~300 GB de disco donde el conjunto upstream de 334,79 GB no cabría.
- Inferencia con llama.cpp en servidores de gama alta: requiere el runtime específico de danielhanchen/llama.cpp (commit b72050d03ae14bb3cb5138ecefab3f3f65157d31, PR #30817) con soporte para el layout DeepSeek-4.1 y la ruta host-gather Q3_K.
- Reproducción y auditoría de artefactos GGUF: el paquete incluye build-manifest.json y compatibility-check.json, lo que facilita verificar hashes de shards, geometría de tablas y direccionamiento en pipelines de auditoría de modelos.
- Base para experimentos de cuantización de tablas Engram: al reutilizar el payload Q3_K de Maya-S y conservar el backbone intacto, permite aislar el efecto de las tablas Engram en estudios comparativos frente a variantes IQ4_NL, Q5_K, Q6_K o MXFP8.
- Prototipado de aplicaciones de generación de texto en entornos de investigación con GPUs de gran memoria: el modelo puede cargarse con el runtime indicado para pruebas de generación, aunque el autor no garantiza calidad ni velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se ha realizado ninguna prueba de inferencia completa sobre este paquete exacto y que no se reclama ninguna puntuación de calidad de generación, perplejidad, velocidad o encaje en hardware. Los benchmarks del modelo upstream o de otras variantes Sakura no son medidas de este paquete.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del modelo principal es 264,593 GiB (284,10 GB en disco), pero el autor advierte de que el tamaño de fichero no es consumo de RAM/VRAM ni prueba de que el paquete encaje en una máquina concreta.
- GPU recomendadas: no disponible. No se ha realizado cualificación de ejecución en GPU, Windows ni AMD.
- Cabe en GPU consumer: no disponible; por el tamaño del conjunto (más de 264 GiB) no es viable en GPUs consumer convencionales, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: llama.cpp en la versión específica de danielhanchen (commit b72050d03ae14bb3cb5138ecefab3f3f65157d31, PR #30817) con soporte para el layout DeepSeek-4.1 y la ruta nativa host-gather Q3_K. El autor advierte de que esto no cualifica a llama.cpp estándar, LM Studio ni versiones de Maya. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; no se ha medido velocidad para este paquete.
- Descarga: `hf download webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-Q2_K_XL-Engram-Q3_K-GGUF --local-dir Sakura-UD-Q2_K_XL-Engram-Q3_K`, manteniendo los 7 ficheros GGUF numerados juntos y cargando `UD-Q2_K_XL/DeepSeek-V4.1-Flash-1017-UD-Q2_K_XL-00001-of-00007.gguf`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Tamano en disco | Notas |
|---|---|---|---|---|---|---|
| Sakura DeepSeek-V4.1-Flash-1017 UD-Q2_K_XL Engram Q3_K (este) | ~748,5B | no disponible | Backbone UD-Q2_K_XL + Engram Q3_K | MIT | 284,10 GB | Repack con tablas Engram reducidas; sin prueba de inferencia completa |
| Upstream Unsloth DeepSeek-V4.1-Flash-1017-GGUF (conjunto principal) | ~748,5B | no disponible | UD-Q2_K_XL | no disponible | 334,79 GB | Baseline de reducción de este repack; backbone idéntico |
| Sakura Maya-S Engram Q3_K (fuente del payload Q3) | no disponible | no disponible | IQ2_XXS + Engram Q3_K | MIT | no disponible | Origen del payload Q3_K reutilizado; no es el mismo backbone |
| Checkpoint oficial DeepSeek-V4.1-Flash-1017 (safetensors) | ~748,5B | no disponible | safetensors (sin cuantizar) | no disponible | ~510,30 GB (paquete amplio) | Modelo original; el autor aclara que no es una baseline de calidad ni de memoria equivalente |

## Limitaciones y advertencias

- Sin prueba de inferencia completa: el autor declara explícitamente que no se ha ejecutado generación completa sobre este paquete; las verificaciones cubren integridad, formato, direccionamiento y rutas aisladas de decodificador, no calidad de generación, perplejidad ni velocidad.
- Sin cualificación de hardware: no se ha probado ejecución en GPU, Windows ni AMD.
- Runtime restringido: requiere la versión específica de llama.cpp de danielhanchen (commit b72050d03ae14bb3cb5138ecefab3f3f65157d31, PR #30817); no está cualificado para llama.cpp estándar, LM Studio ni versiones de Maya.
- Etiqueta de cuantización engañosa: el nombre UD-Q2_K_XL describe la receta del backbone upstream, mientras que Q3_K describe solo las tablas Engram, no el modelo completo.
- Riesgo de alucinación y sesgos: no disponible; no hay evaluación publicada para este paquete.
- Idiomas limitados a inglés y chino; no hay soporte declarado de español.
- Tamaño de fichero no equivale a consumo de RAM/VRAM: el autor advierte de que 264,593 GiB en disco no prueba que el paquete encaje en una máquina concreta.
- Integridad parcial: las muestras de 192 filas Q3 no demuestran identidad completa del payload Q6 original; los errores de reconstrucción de filas no son una medida de calidad del modelo.
- Licencia MIT declarada en el repack, pero la licencia del modelo base DeepSeek-V4.1-Flash-1017 no se detalla en la información disponible; conviene verificar las condiciones del checkpoint original antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-Q2_K_XL-Engram-Q3_K-GGUF
- Checkpoint original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017 (revisión 1bae0e1088993b9b82de08f59de5be5a34e42170)
- Backbone directo (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF/tree/60ad3651641b5c97679c807e064ab1d7a3ca1455 (revisión 60ad3651641b5c97679c807e064ab1d7a3ca1455)
- Payload Q3 de origen (Sakura Maya-S): https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Maya-S-IQ2_XXS-Engram-Q3_K-GGUF (revisión congelada 4a701f59f623b08a859368926cd9a210ab446941)
- Runtime llama.cpp de danielhanchen: https://github.com/danielhanchen/llama.cpp/tree/b72050d03ae14bb3cb5138ecefab3f3f65157d31
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/30817
- Guía de Unsloth para DeepSeek-V4.1-Flash: https://unsloth.ai/docs/models/deepseek-v4.1-flash
- Evidencia de build y compatibilidad: build-manifest.json y compatibility-check.json en el repositorio del modelo
