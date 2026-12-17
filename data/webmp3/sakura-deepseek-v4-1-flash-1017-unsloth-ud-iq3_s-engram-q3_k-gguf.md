# webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ3_S-Engram-Q3_K-GGUF

## Resumen

Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ3_S-Engram-Q3_K-GGUF es un repack cuantizado en formato GGUF de DeepSeek-V4.1-Flash-1017, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado originalmente por DeepSeek. El autor del repack, webmp3, mantiene intacto el backbone UD-IQ3_S de Unsloth (7 shards, 262,3 GB) y sustituye unicamente las tablas de lookup Engram por cuantizacion Q3_K, reduciendo el paquete principal de 423,6 GB a 346,8 GB (un 18,13 % menos). El modelo cuenta con 748.494.643.824 parametros totales segun los metadatos del Hub.

El modelo esta orientado a generacion de texto conversacional y soporta ingles y chino. Su relevancia radica en que permite ejecutar un modelo MoE de gran escala en entornos con recursos limitados de memoria, gracias a la combinacion de cuantizacion agresiva del backbone (UD-IQ3_S) y de las tablas Engram (Q3_K). Es importante senalar que el autor no ha realizado pruebas de inferencia completa ni de calidad de generacion sobre este paquete exacto; las verificaciones se limitan a integridad de ficheros, formato, direccionamiento y rutas de decodificador aisladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con tablas Engram de lookup; transformer segun el modelo base DeepSeek-V4.1-Flash-1017 |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Backbone UD-IQ3_S; tablas Engram Q3_K (GGML type 11, 110 bytes por fila de 256 valores) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (8 ficheros numerados; 346,8 GB en el conjunto principal) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, un modelo MoE de DeepSeek. La arquitectura incluye un mecanismo Engram de tablas de lookup en las capas 1 y 14, con 384.006.168 y 384.016.682 filas respectivamente (768.022.850 filas totales, 256 valores por fila). El repack de Sakura conserva sin cambios los 7 shards del backbone UD-IQ3_S (incluidos tokenizer y metadatos del modelo, con identidades SHA-256 LFS verificadas) y no poda, reentrena ni recuantiza los expertos enrutados. Solo se reemplazan los ficheros de las tablas Engram por datos Q3_K preexistentes, ajustando la cabecera GGUF para una tabla combinada (capa 1 seguida de capa 14).

El payload Q3_K de las tablas Engram proviene de una cuantizacion previa de las tablas Maya-S Q6_K de peasantsmith, realizada con GGML (commit `c7fc5094179bf8a9c73c18593db714f8da41a402`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo segun las capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1017 (no verificadas en este paquete).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y zh.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Despliegue local de un MoE de gran escala en servidores con memoria limitada: el repack reduce el paquete principal a 346,8 GB, lo que permite cargar el modelo en nodos con ~350-400 GB de RAM/VRAM combinada usando llama.cpp con soporte del layout DeepSeek-4.1 de Unsloth.
- Generacion de texto en ingles y chino para aplicaciones conversacionales: el modelo soporta ambos idiomas de forma nativa, adecuado para asistentes bilingues en esos mercados.
- Investigacion sobre cuantizacion de tablas de lookup en arquitecturas MoE: el repack documenta de forma exhaustiva la geometria de tablas, el direccionamiento y las verificaciones de integridad, sirviendo como referencia reproducible para experimentos de cuantizacion selectiva.
- Evaluacion comparativa de variantes cuantizadas: al mantener el backbone identico al upstream y solo cambiar las tablas Engram, permite aislar el efecto de la cuantizacion Q3_K en las tablas de lookup frente a otras variantes de la familia Sakura.
- Integracion en pipelines de inferencia con llama.cpp: el modelo es compatible con el runtime de danielhanchen/llama.cpp (PR #30817) que implementa la ruta nativa host-gather Q3_K, permitiendo servir el modelo via API compatible con endpoints.
- Experimentacion en entornos academicos con presupuesto de memoria restringido: la reduccion del 18,13 % respecto al upstream facilita probar un modelo de 748.000 millones de parametros en infraestructura de investigacion que no podria alojar la version completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha realizado ninguna prueba de inferencia completa, calidad de generacion, perplejidad ni velocidad sobre este paquete exacto. Las verificaciones cubren integridad, formato, direccionamiento y rutas de decodificador aisladas en CPU. Los benchmarks del modelo upstream o de otras variantes Sakura no son mediciones de este paquete.

## Requisitos de hardware

- VRAM/RAM estimada: el conjunto principal de ficheros GGUF ocupa 346,8 GB (323,009 GiB). El autor advierte que el tamano de fichero no equivale al consumo de RAM/VRAM ni prueba que el paquete quepa en una maquina concreta.
- GPU recomendadas: no disponible. No se ha realizado cualificacion de ejecucion en GPU, Windows ni AMD.
- Cabe en consumer GPU: no. Con 748.000 millones de parametros totales y 346,8 GB de pesos, se requiere infraestructura de servidor con multiples GPUs o memoria del sistema muy elevada.
- Opciones de despliegue: llama.cpp en la bifurcacion danielhanchen/llama.cpp (commit `b72050d03ae14bb3cb5138ecefab3f3f65157d31`, PR #30817) con soporte del layout DeepSeek-4.1 de Unsloth. El autor advierte que no esta cualificado para llama.cpp estandar, LM Studio ni versiones de Maya.
- Latencia y throughput: no disponible. No se han medido para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sakura-DeepSeek-V4.1-Flash-1017 UD-IQ3_S Engram Q3_K (este) | 748.494.643.824 | no disponible | MIT | GGUF (346,8 GB) | Backbone UD-IQ3_S + Engram Q3_K; sin prueba de inferencia completa |
| Upstream Unsloth DeepSeek-V4.1-Flash-1017-GGUF | no disponible | no disponible | no disponible | GGUF (423,6 GB) | Conjunto GGUF principal de referencia; tablas Engram originales |
| Sakura Maya-S Engram Q3_K (variante IQ2_XXS) | no disponible | no disponible | MIT | GGUF | Variante con backbone IQ2_XXS y mismas tablas Engram Q3_K |
| DeepSeek-V4.1-Flash-1017 (checkpoint oficial) | no disponible | no disponible | no disponible | safetensors (~510,3 GB) | Checkpoint oficial de DeepSeek |

## Limitaciones y advertencias

- No se ha realizado ninguna prueba de inferencia completa sobre este paquete exacto: no hay datos de calidad de generacion, perplejidad ni velocidad. El autor lo advierte explicitamente.
- No se ha cualificado la ejecucion en GPU, Windows ni AMD.
- El modelo solo soporta ingles y chino; no hay soporte documentado para castellano.
- Riesgo de alucinacion: no evaluado en este paquete; aplican los riesgos habituales de los modelos de lenguaje de gran escala.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion, pero el modelo base DeepSeek-V4.1-Flash-1017 podria tener condiciones adicionales no reflejadas en este repack.
- El etiquetado UD-IQ3_S describe la receta del backbone upstream; Q3_K describe unicamente las tablas Engram, no el modelo completo.
- La compatibilidad con runtimes esta restringida a la bifurcacion especifica de llama.cpp citada; no se garantiza funcionamiento en llama.cpp estandar, LM Studio u otras versiones de Maya.
- Las muestras de filas verificadas (192 filas Q3) no prueban la identidad completa del payload Q6 original.

## Enlaces

- Hugging Face: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ3_S-Engram-Q3_K-GGUF
- Checkpoint original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Backbone Unsloth GGUF: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Variante Sakura Maya-S Engram Q3_K: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Maya-S-IQ2_XXS-Engram-Q3_K-GGUF
- Runtime llama.cpp (bifurcacion danielhanchen): https://github.com/danielhanchen/llama.cpp/tree/b72050d03ae14bb3cb5138ecefab3f3f65157d31
- PR #30817 de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/30817
- Guia de Unsloth para DeepSeek-V4.1-Flash: https://unsloth.ai/docs/models/deepseek-v4.1-flash
- Fichero de manifiesto de build: build-manifest.json (en el repositorio de Hugging Face)
- Fichero de verificacion de compatibilidad: compatibility-check.json (en el repositorio de Hugging Face)
