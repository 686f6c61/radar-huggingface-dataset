# OpensourceWTF/Qwen4-35B-A3B-HINT4XL

## Resumen

Qwen4-35B-A3B-HINT4XL es un pack cuantizado del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen. Lo publica el usuario OpensourceWTF y utiliza los formatos propios HINT4XL (4 bits para los expertos enrutados) y HINT8 (8 bits para el tronco y la cabeza MTP), ambos basados en rotación de Hadamard y tablas de búsqueda. El proceso de cuantización emplea GPTQ para seleccionar los códigos a partir de las matrices hessianas del modelo BF16 sobre texto de RedPajama.

El pack está diseñado para ejecutarse en Apple Silicon mediante mlx-serve y el plugin CommunityServe `qwen4_hint8`, que aprovecha los aceleradores neuronales (NAX) de los chips M5. El repositorio ocupa 23,83 GB en disco sin la tabla n-gram, que se ha movido a un repositorio separado de 12,16 GB. La precisión frente al modelo BF16 es alta: KLD media de 0,0358 y coincidencia del token más probable en el 92,54 % de las posiciones. Es relevante porque permite ejecutar un MoE de 35.000 millones de parámetros en hardware de consumo Apple con una degradación mínima respecto al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer, con cabeza MTP (multi-token prediction) |
| Parametros totales | 35.000 millones (según el nombre del modelo base, no verificado) |
| Parametros activos | 3.000 millones (según el nombre del modelo base, no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HINT4XL (4 bits, expertos enrutados) y HINT8 (8 bits, tronco y cabeza MTP); 4,625 bits por peso en expertos, 8,125 en tronco, 4,936 de media en pesos lineales |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato HINT4XL/HINT8 propio, requiere plugin CommunityServe) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token (cifras tomadas del nombre del modelo, no verificadas en la información disponible). Incluye una cabeza MTP (multi-token prediction) y una tabla de búsqueda n-gram por capa de embedding con 20.480 millones de valores, que en el release BF16 ocupa 40,96 GB y en formato HINT4XL se reduce a 12,16 GB.

La cuantización HINT8 multiplica cada bloque de 256 pesos por una matriz de Hadamard firmada de 256 puntos, almacena un código int8 por peso y una escala f32 por bloque. HINT4XL aplica la misma rotación, añade una escala f32 por bloque de 256 pesos ajustada por el cuantizador a los pesos reales, y almacena un código de 4 bits por peso más un selector de 8 bits por cada grupo de 16 pesos que elige una de las 256 filas de una tabla int8 fija incluida en los kernels TurboNAX. GPTQ selecciona los códigos usando las matrices hessianas del modelo BF16 sobre texto de RedPajama. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un LLM de propósito general, aunque la model card no detalla capacidades específicas.
- Predicción multi-token (MTP): incluye una cabeza MTP cuantizada en HINT8.
- Tabla n-gram en el embedding: el modelo base incorpora una tabla de búsqueda n-gram por capa de embedding de 20.480 millones de valores, distribuida en un repositorio separado.
- Ejecución en Apple Silicon: soporte mediante mlx-serve y el plugin CommunityServe `qwen4_hint8`, con kernels int8 en los aceleradores neuronales de chips M5.
- Tool calling, agentes, visión, audio y modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el pack está diseñado para ejecutarse en mlx-serve con el plugin `qwen4_hint8` en chips M5, aprovechando los kernels int8 en los aceleradores neuronales. Es adecuado porque reduce un MoE de 35.000 millones a 23,83 GB en disco con una KLD media de 0,0358 frente al BF16.
- Despliegue de bajo coste en hardware de consumo: al ocupar 23,83 GB sin la tabla n-gram, cabe en Mac con memoria unificada de 32 GB o superior, evitando GPUs de datacenter.
- Evaluación de técnicas de cuantización: el repositorio incluye métricas detalladas de KLD, coincidencia top-1 y ratio de perplejidad frente al BF16, útil para investigar formatos de cuantización de 4 y 8 bits con rotación de Hadamard.
- Servicio de generación de texto en entornos Apple: mediante mlx-serve se puede exponer un servidor LLM local para aplicaciones internas que requieran privacidad de datos.
- Integración en pipelines de investigación: el formato HINT4XL/HINT8 con kernels TurboNAX permite experimentar con cuantización post-entrenamiento y comparar contra el modelo BF16 de referencia.
- Uso comercial: la licencia Apache 2.0 permite uso comercial sin restricciones de atribución más allá de las habituales, siempre que se respete la licencia del modelo base.

## Benchmarks y rendimiento

| Pack | KLD media ± EE | Mismo token top-1 ± EE | Ratio PPL ± EE | KLD p99 | KLD máx |
|---|---:|---:|---:|---:|---:|
| HINT4XL con tabla n-gram de 4 bits (actual) | 0,035759 ± 0,000832 | 92,54 ± 0,12 % | 1,000282 ± 0,000682 | 0,3971 | 7,446 |
| HINT4XL con tabla n-gram BF16 (anterior) | 0,034452 ± 0,000777 | 92,59 ± 0,11 % | 0,998728 ± 0,000626 | 0,3773 | 8,613 |

Mediciones realizadas sobre el conjunto de test Wikitext-2 en 36 ventanas de 8.192 tokens (294.876 posiciones evaluadas), comparando las distribuciones del siguiente token frente al modelo BF16 ejecutado en oMLX 0.8.5. La velocidad no fue medida.

## Requisitos de hardware

- VRAM estimada: 23,83 GB en disco sin la tabla n-gram; con la tabla n-gram HINT4XL (12,16 GB) el total ronda los 36 GB. En Apple Silicon la memoria es unificada.
- GPU recomendadas: chips Apple M5 (M5, M5 Pro, M5 Max, M5 Ultra) con aceleradores neuronales NAX; la medición de KLD se realizó en un M5 Ultra.
- Cabe en GPU de consumo: sí, en Mac con Apple Silicon y memoria unificada suficiente (32 GB o más para el pack sin tabla n-gram; 48 GB o más con la tabla).
- Opciones de despliegue: mlx-serve con el plugin CommunityServe `qwen4_hint8` (commit `a17e8340` o posterior) y TurboNAX. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-HINT4XL (este) | 35B totales / 3B activos (según nombre) | No disponible | Apache 2.0 | Hugging Face, requiere mlx-serve + plugin |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos (según nombre) | No disponible | Apache 2.0 | Hugging Face, formato BF16 estándar |
| Qwen4-35B-A3B-NGRAM-HINT4XL | Tabla n-gram de 20,48B valores | No aplica | Apache 2.0 | Hugging Face, repositorio complementario |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Requiere hardware Apple Silicon M5 y el plugin CommunityServe `qwen4_hint8` en commit `a17e8340` o posterior; no es portable a GPUs NVIDIA ni a otros runtimes.
- La tabla n-gram no está incluida en este repositorio; debe descargarse por separado (12,16 GB) y colocarse junto al pack.
- La velocidad de inferencia no ha sido medida, por lo que no hay garantías de throughput en producción.
- La KLD máxima alcanza 7,446 en algunas posiciones, lo que indica divergencias puntuales frente al BF16.
- Los parámetros totales y activos provienen del nombre del modelo y no están verificados.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen/Qwen4-35B-A3B.
- El pack se actualizó el 2026-12-13 para retirar la tabla n-gram del repositorio principal; versiones anteriores incluían la tabla BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4XL
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gram HINT4XL: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
