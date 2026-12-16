# ranest/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_XXS-Q8_0-PLE-Basalt

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_XXS-Q8_0-PLE-Basalt es un paquete de pesos en formato Basalt (`.basalt`) del modelo Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos por token. Lo publica el usuario `ranest` como reempaquetado de terceros: combina el tier de expertos IQ3_XXS abliterado de `onemunanoyo`, la tabla PLE/n-gram en Q8_0 del mismo repositorio, el drafter MTP oficial en BF16 de Qwen del 7 de diciembre de 2026, un drafter de bloques DFlash 2 y la torre de vision heredados del paquete IQ3_S-Q8PLE de `reitsu333`.

El paquete ocupa 40.787.321.522 bytes (37,99 GiB) repartidos en 19 secciones y esta disenado para ejecutarse en una unica GPU Ada de 16 GB (RTX 4080) con el fork Basalt-RTX40 v0.3.12. Su interes practico es doble: reduce el tier de expertos de IQ3_S a IQ3_XXS (un ahorro de unos 0,94 GiB) manteniendo intacto el comportamiento abliterado, y anade decodificacion especulativa mediante MTP y DFlash 2 con tasas de aceptacion medidas del 64-65 % y velocidades de decodificacion de 172-263 tok/s en prompts de 45.000 a 129.000 tokens.

Se trata de un artefacto de cuantizacion experimental, sin descargas ni likes registrados en el momento de la consulta, orientado a usuarios avanzados que ya trabajan con el ecosistema Basalt y el modelo base de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con hiper-conexiones (`hc8`) y torre de vision |
| Parametros totales | 35B (35.000 millones, segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (expertos), Q8_0 (tabla PLE/n-gram y proyecciones QSA), BF16, F32, Q6_K, Q5_K, IQ4_XS, Q4_K, Q2_0 (expertos MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`.basalt`), 19 secciones, 37,99 GiB; origen GGUF de 2 shards |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Qwen con 40 capas y un bloque adicional `blk.40` para prediccion de siguiente token (MTP). El paquete conserva las hiper-conexiones (`hc8`, 0,351 GiB) y la torre de vision (`vision/mmproj`, 0,841 GiB), y sustituye el bloque `blk.40` del GGUF original por los 31 tensores `mtp.*` oficiales en BF16 publicados por Qwen el 7 de diciembre de 2026 (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`, 1.637,7 MiB).

El ajuste "abliterated" edita in situ 78 proyecciones de escritura residual (`attn_output`, `ffn_down` compartidas y enrutadas) en las capas L8-L33. La edicion es neutra en tamano de bytes y mantiene formas y tipos de cuantizacion. El tier de expertos pasa de IQ3_S (12,219 GiB) a IQ3_XXS (11,277 GiB). El pool denso es identico byte a byte al del paquete IQ3_S. Las 20 proyecciones de atencion QSA se redondean a Q8_0 con un error maximo absoluto de 0,01012. La tabla PLE/n-gram Q8_0 (21.760.487.616 bytes) coincide por SHA-256 con la del paquete IQ3_S de referencia.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF, DPO u otras fases de alineamiento. La innovacion tecnica del paquete es el soporte de decodificacion especulativa con dos drafters (`mtp` y `dflash2`), con ventana de verificacion configurable (`--spec N`, por defecto 8 con MTP y 6 con DFlash 2) dimensionada por peticion segun la probabilidad conjunta de aceptacion.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Procesamiento de imagen y texto (`image-text-to-text`) gracias a la torre de vision incluida.
- Decodificacion especulativa con drafter MTP oficial y drafter de bloques DFlash 2 (7 tokens causales).
- Soporte de vocabulario de drafter (`mtp/draft_vocab`, 106.056 ids, id maximo 248.076).
- Tokenizer regenerado desde el GGUF IQ3_XXS, con 248.077 ids identicos al paquete IQ3_S.
- Comportamiento abliterado: se han eliminado direcciones de rechazo en 78 proyecciones residuales de L8-L33.
- No consta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el paquete cabe en 16 GB de VRAM (37,99 GiB en disco, con expertos IQ3_XXS de 11,277 GiB y tabla PLE Q8_0 de 20,746 GiB), lo que permite ejecutar un MoE de 35B en una RTX 4080 o RTX 4060 Ti de 16 GB.
- Servicio de chat de baja latencia con prompts largos: con `--spec 8 --drafter mtp` y cache de prompt caliente se miden 172-263 tok/s de decodificacion y TTFT de 0,14-1,3 s en prompts de 45.000 a 129.000 tokens, adecuado para asistentes con contexto extenso.
- Procesamiento de documentos con imagenes: la seccion `vision/mmproj` (0,841 GiB) habilita entrada image-text-to-text para extraccion de informacion de capturas, formularios o diagramas.
- Evaluacion de tecnicas de abliteracion: el paquete permite comparar el efecto de la edicion de 78 proyecciones residuales sobre perplejidad (WikiText-2 PPL 6,501 frente a 6,007 del IQ3_S sin abliterar, medido por reitsu333).
- Investigacion en decodificacion especulativa: incluye dos drafters (`mtp` y `dflash2`) y permite medir aceptacion (64-65 % con MTP en este paquete; 96,84-96,87 % con DFlash 2 en la referencia NVFP4 de 16 GB Ada) y comparar estrategias.
- Reproduccion y verificacion de integridad de cuantizaciones: el paquete documenta SHA-256 de las 19 secciones, huellas de primeros y ultimos 64 MiB y correspondencia de 1.022/1.022 tensores fuente, util para pipelines de auditoria de artefactos.
- Despliegue en entornos con presupuesto de memoria ajustado: el ahorro de 0,94 GiB en expertos frente al tier IQ3_S permite liberar VRAM para cache KV o para el propio drafter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se documentan metricas de inferencia y de calidad de cuantizacion:

| Metrica | Valor | Contexto |
|---|---|---|
| Perplejidad WikiText-2 (abliterado) | 6,501 | Frente a 6,007 del IQ3_S GSQ-RCO sin abliterar (medicion de reitsu333) |
| Decodificacion (este paquete) | 172-263 tok/s | RTX 4080 16 GB, `--spec 8 --drafter mtp`, prompts 45-129K, cache caliente |
| Aceptacion de draft (MTP) | 64-65 % | Mismo entorno; longitud media de draft 2,2-2,8 |
| Prefill | 7,1-8,0K tok/s | Mismo entorno |
| TTFT caliente | 0,14-1,3 s | Mismo entorno |
| Referencia NVFP4 16 GB Ada, MTP | 118,6-119,3 tok/s / 78,2-79,8 % aceptacion | RTX 4060 Ti 16 GB @ 176 W, spec 8 |
| Referencia NVFP4 16 GB Ada, DFlash 2 | 183,8-193,3 tok/s / 96,84-96,87 % aceptacion | Mismo entorno |
| Referencia NVFP4 16 GB Ada, DMTP | 182,7-191,4 tok/s / 98,4-99,6 % aceptacion | Mismo entorno |
| Error maximo QSA (redondeo Q8_0) | 0,01012 | 20 proyecciones de atencion |

## Requisitos de hardware

- VRAM estimada: el paquete pesa 37,99 GiB en disco, pero el diseno apunta a ejecucion en 16 GB de VRAM con el fork Basalt-RTX40, lo que implica descarga parcial de secciones o gestion de memoria fuera de GPU no detallada en la informacion disponible.
- GPU recomendadas: RTX 4080 16 GB (entorno de medida del paquete), RTX 4060 Ti 16 GB (entorno de referencia de las pruebas ABBA), y por arquitectura sm_89 cualquier Ada de 16 GB o superior.
- Cabe en GPU de consumo: si, en tarjetas Ada de 16 GB con el fork Basalt-RTX40 v0.3.12 (commit `691ed90326`).
- Opciones de despliegue: motor Basalt v0.3.12 (fork RTX40 / sm_89); los pesos originales provienen de GGUF, por lo que llama.cpp u otros motores GGUF serian la via alternativa sobre los shards fuente, aunque el paquete `.basalt` en si requiere Basalt.
- Latencia y throughput: 172-263 tok/s de decodificacion, 7,1-8,0K tok/s de prefill y TTFT de 0,14-1,3 s en RTX 4080 16 GB con MTP y spec 8.
- Nota: `--drafter dmtp` no funciona en este paquete (no incluye seccion `dmtp`); usar `mtp` o `dflash2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B IQ3_XXS + Q8_0 PLE, Basalt) | 35B totales / 3B activos | no disponible | 172-263 tok/s en RTX 4080 16 GB con MTP | Apache-2.0 | Hugging Face, 0 descargas |
| reitsu333/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_S-Q8PLE-Basalt | 35B / 3B | no disponible | Tier IQ3_S (12,219 GiB de expertos), PPL 6,007 sin abliterar | Apache-2.0 | Hugging Face |
| onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF | 35B / 3B | no disponible | Shards GGUF IQ3_XXS + tabla n-gram Q8_0 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B / 3B | no disponible | BF16, MTP oficial del 7-12-2026 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La abliteracion degrada la calidad: la perplejidad en WikiText-2 sube de 6,007 a 6,501 (un 8,2 %), lo que puede traducirse en mayor tasa de alucinacion y respuestas menos fiables.
- Al eliminar las direcciones de rechazo, el modelo puede producir contenido que el modelo base rechazaria; no hay filtros de seguridad documentados en el paquete.
- El paquete no incluye la seccion `dmtp`, por lo que la estrategia de drafting DMTP no esta disponible y `--drafter dmtp` devuelve error.
- La cuantizacion IQ3_XXS de los expertos es agresiva; las proyecciones QSA se redondean a Q8_0 con error maximo 0,01012, lo que introduce desviaciones adicionales frente al BF16.
- No hay datos sobre idiomas soportados, longitud de contexto efectiva ni sesgos conocidos en la informacion disponible.
- Es un reempaquetado de terceros con 0 descargas y 0 likes; no existe validacion de la comunidad ni soporte del autor original de Qwen.
- El despliegue requiere un fork especifico del motor (Basalt-RTX40, commit `691ed90326`), lo que limita la portabilidad a otros motores o arquitecturas.
- Aunque la licencia es Apache-2.0, el uso comercial del modelo abliterado puede plantear riesgos de cumplimiento si se emplea en entornos con requisitos de moderacion.

## Enlaces

- Hugging Face: https://huggingface.co/ranest/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_XXS-Q8_0-PLE-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`)
- Fuente de expertos IQ3_XXS y tabla PLE: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF
- Paquete de referencia IQ3_S-Q8PLE: https://huggingface.co/reitsu333/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_S-Q8PLE-Basalt
- Motor Basalt: no disponible (el paquete cita la version v0.3.12, commit `691ed90326`, y la PR #1700, sin URL en la informacion proporcionada)
