# redstone-ui/Qwen4-35B-A3B-last8-MTP-GGUF

## Resumen

Qwen4-35B-A3B-last8-MTP-GGUF es una cuantizacion GGUF de la comunidad derivada del modelo Qwen4-35B-A3B de Alibaba Qwen. La publica el usuario redstone-ui y esta pensada para su ejecucion en llama.cpp, con especial atencion a despliegues en CPU. Se trata de una mezcla de expertos (MoE) con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, segun la nomenclatura A3B del modelo base.

El artefacto combina tensores procedentes de varias cuantizaciones Unsloth (UD-IQ3_XXS, UD-IQ4_XS y UD-Q5_K_M) siguiendo una receta selectiva: las capas finales del transformer y las puertas, proyecciones up y down de los expertos de las ocho ultimas capas emplean Q5_K_M de mayor precision, mientras que el resto usa cuantizaciones mas agresivas. Conserva los tensores MTP (multi-token prediction) del modelo original y aplica un ajuste de escala (beta = 0.912) sobre la cabeza de salida en Q6_K.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion mixta por capas que busca preservar calidad en las partes sensibles del modelo; por otro, advierte de que el GGUF por si solo no reproduce las metricas reportadas, que dependen de un runtime local, un adaptador y una politica de decodificacion no incluidos en el repositorio. El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con tensores MTP |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | ~3B por token (nomenclatura A3B); el comando de ejemplo fuerza 14 expertos activos |
| Longitud de contexto | 65.536 tokens en el ejemplo de servidor (ctx-size 65536) |
| Tipos de cuantizacion | Mixta: UD-IQ3_XXS, UD-IQ4_XS, UD-Q5_K_M y cabeza de salida Q6_K; tabla de busqueda IQ4_NL aparte |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dos ficheros: 21.818.351.712 bytes y 11.520.258.240 bytes |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos. La nomenclatura A3B indica 35B parametros totales con unos 3B activos por token, aunque el comando de ejemplo del autor fuerza 14 expertos activos mediante `--override-kv qwen4exp.expert_used_count=int:14`, ya que la cabecera GGUF conserva el valor por defecto de ocho expertos del modelo original. Esta discrepancia es relevante: el comportamiento real depende del override aplicado en tiempo de ejecucion.

La cuantizacion es selectiva y por capas: se retienen 881 tensores, con las puertas, proyecciones up y down de los expertos de las ocho ultimas capas en UD-Q5_K_M; los 30 tensores del bloque `blk.40` se restauran desde UD-IQ4_XS; y la cabeza de salida usa Q6_K con escalas de bloque multiplicadas por beta = 0.912. Se conservan los tensores MTP del modelo base. El manifiesto de construccion (`recipe/build-manifest.json`) registra URL de origen fijada, rango de bytes, numero de tensores y hashes. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en chino e ingles, segun los idiomas declarados.
- Razonamiento y respuesta a preguntas de opcion multiple (sonda propia sobre GPQA Diamond).
- Conserva los tensores MTP (multi-token prediction) del modelo base, lo que puede habilitar decodificacion especulativa en runtimes compatibles.
- Ejecucion en llama.cpp con soporte de Qwen4, incluyendo servidor HTTP (`llama-server`).
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Inferencia en CPU sin GPU: el autor valida el modelo en un equipo Windows x86-64 con CPU y `--gpu-layers 0`, lo que lo hace adecuado para entornos sin acelerador grafico.
- Despliegue local con llama.cpp: el comando de ejemplo levanta un servidor en `127.0.0.1:8080` con contexto de 65.536 tokens, util para prototipos y pruebas de integracion.
- Evaluacion de tecnicas de cuantizacion mixta: el repositorio incluye manifiesto de construccion con hashes y rangos de bytes, lo que permite reproducir y auditar la receta.
- Procesamiento de texto bilingue chino-ingles: adecuado para tareas de generacion y respuesta en esos dos idiomas.
- Pruebas de razonamiento controlado: la sonda GPQA con razonamiento desactivado permite medir comportamiento en modo no-thinking.
- Investigacion sobre MTP y decodificacion especulativa: la retencion de tensores MTP permite experimentar con tecnicas de prediccion multi-token en llama.cpp.
- Escenarios con restricciones de memoria: el reparto en dos ficheros (pesos y tabla IQ4_NL) y el uso de mmap con carga perezosa reducen el pico de memoria al arrancar.

## Benchmarks y rendimiento

Los datos siguientes son mediciones locales del autor, no resultados estandarizados de leaderboard, y dependen de un runtime, adaptador y politica de decodificacion no incluidos en el repositorio. El GGUF desnudo no reproduce estas cifras.

| Prueba | Configuracion | Resultado |
|---|---|---|
| Perplejidad en chino (CMRC) | 32 ventanas de 512 tokens, 257 de contexto y 255 puntuados, correccion v3 local | 12,781910 |
| Perplejidad en ingles (WikiText) | 16 ventanas de 512 tokens, misma configuracion | 4,988779 |
| Media geometrica bilingue | Igual peso por idioma | 7,985370 |
| Perplejidad global | 12.240 tokens puntuados en conjunto | 9,341041 |
| Tareas de generacion unica | 40 tareas, una generacion cada una | 20/40 aprobadas (dos ejecuciones identicas token a token) |
| GPQA Diamond, formato estricto | 198 preguntas, zero-shot, razonamiento desactivado, semilla 42, respuesta en los primeros 8 tokens como letra unica | 45/198 (22,73%); 103 respuestas invalidas |
| GPQA Diamond, primer token forzado | Misma prueba, forzando el primer token a una de las cuatro letras | 85/198 (42,93%) |

Las dos cifras de GPQA usan restricciones de salida distintas y no deben compararse como puntuaciones estandarizadas.

## Requisitos de hardware

- VRAM: no aplica en el caso validado; el autor ejecuta con `--gpu-layers 0` y `--no-op-offload`, es decir, en CPU.
- Tamano en disco: aproximadamente 21,8 GB para el fichero principal mas 11,5 GB para la tabla IQ4_NL, que deben descargarse en el mismo directorio.
- GPU recomendadas: no disponibles en la informacion proporcionada. Con 35B parametros totales y cuantizacion mixta de 3 a 5 bits, la ejecucion completa en GPU requeriria probablemente mas de 24 GB de VRAM, pero no hay datos confirmados.
- GPU de consumo: no confirmado; el autor no documenta pruebas con RTX 4090 ni similares.
- Despliegue: llama.cpp con soporte de Qwen4, commit de referencia `78ab1ed222410777bc1431254de47f2fae04428f`. Opciones usadas: `--load-mode mmap`, `--lazy-mode on`, `--threads 8`, `--threads-batch 12`, `--parallel 1`, `--reasoning off`.
- Latencia y throughput: no disponibles. Solo se documenta que dos ejecuciones produjeron salidas identicas token a token en el conjunto de 40 tareas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-last8-MTP-GGUF (este) | 35B totales, ~3B activos | 65.536 en ejemplo | Apache 2.0 | GGUF mixto | Cuantizacion selectiva por capas, MTP retenido |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors (presumible) | Modelo original sin cuantizar |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, ~3B activos | no disponible | Apache 2.0 | GGUF Unsloth | Fuente de los tensores cuantizados |

No se dispone de datos de rendimiento comparables entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas reportadas no se reproducen con el GGUF desnudo ni con el comando de ejemplo; dependen de una correccion v3 local, prefijos y un adaptador de runtime no incluidos en el repositorio.
- El override de 14 expertos activos es obligatorio para replicar la configuracion reportada; la cabecera GGUF conserva el valor por defecto de ocho expertos.
- Solo se declaran chino e ingles; no hay soporte multilingue documentado.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- La sonda GPQA es propia y no estandarizada; 103 de 198 respuestas fueron invalidas bajo formato estricto, lo que indica fragilidad en el formato de salida.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a modelos de lenguaje sin evaluacion estandarizada publicada.
- Sesgos conocidos: no documentados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/redstone-ui/Qwen4-35B-A3B-last8-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos cuantizados de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Manifiesto de construccion: `recipe/build-manifest.json` dentro del repositorio
- Licencia: `LICENSE` (Apache 2.0) dentro del repositorio
