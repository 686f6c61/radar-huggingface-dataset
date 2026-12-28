# Scientist42/gemma-4-26B-A4B-it-mtp-dpace-v3-bal65k-Q4_0-GGUF

## Resumen

`Scientist42/gemma-4-26B-A4B-it-mtp-dpace-v3-bal65k-Q4_0-GGUF` no es un modelo generativo completo, sino un borrador (drafter) de Multi-Token Prediction (MTP) de 4 capas y 277 MiB en formato GGUF Q4_0, diseñado para acelerar la decodificacion especulativa de `gemma-4-26B-A4B-it-qat` en `llama.cpp`. Su aportacion principal es una tabla de mapeo `d2t` (draft-to-target) balanceada de 65.536 filas que cubre ingles, aleman, codigo, matematicas, JSON y tokens STEM, reduciendo la tasa de tokens fuera de vocabulario (OOV) en prosa alemana del 15,23 % al 2,73 % sin incrementar el uso de VRAM ni los FLOPs.

El artefacto se apoya en el modelo base `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized` y en la version GGUF de Unsloth, y se distribuye bajo licencia Apache 2.0. Al emplear muestreo de rechazo exacto, la distribucion de salida es matematicamente identica a la del modelo objetivo (TVD = 0), por lo que la aceleracion es "lossless": no altera la calidad de las respuestas.

Es relevante ahora porque permite obtener ganancias de rendimiento medibles (entre 1,37x y 1,49x frente a decodificacion plana en contextos de 128 a 57,3K tokens, y hasta +10,12 % en prosa alemana frente al borrador ascendente por defecto) en hardware de consumo como una RTX 3090 de 24 GB, sin necesidad de reentrenar ni modificar los pesos del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador MTP de 4 capas para decodificacion especulativa (integrable en llama.cpp) |
| Parametros totales | 66.649.600 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun metadatos del GGUF del drafter) |
| Tipos de cuantizacion | Q4_0 (drafter); KV cache Q8_0 recomendada en la configuracion de ejemplo |
| Idiomas soportados | Aleman e ingles (tags `de`, `en`); cobertura adicional de codigo, matematicas, JSON y STEM en la tabla `d2t` |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`) |

## Arquitectura y entrenamiento

El artefacto es un borrador MTP de 4 capas que propone K tokens candidatos (K = 3 recomendado) que el modelo objetivo `gemma-4-26B-A4B-it-qat` verifica en una sola pasada forward batcheada. La verificacion emplea muestreo de rechazo exacto, lo que garantiza distancia de variacion total nula (TVD = 0) respecto a ejecutar el modelo objetivo en solitario: los pesos del target no cambian y la distribucion de salida es identica.

La innovacion tecnica clave es la tabla `d2t` balanceada de 65.536 filas. Con un vocabulario objetivo de V = 262.144 tokens y anchura oculta d = 2.816, la cabeza de salida completa en Q4_0 ocupa aproximadamente 396 MiB por paso de draft (unos 1,19 GiB para K = 3), mientras que la cabeza compacta de 65.536 filas ocupa unos 99 MiB por paso (4x menos trafico). El auto-slicing por defecto de `llama.cpp` conserva solo los IDs Latin-1 mas bajos (token_id <= 94.298), lo que provoca un 15,23 % de OOV en prosa alemana; la tabla `d2t` balanceada mantiene las mismas dimensiones (65.536 x 2.816) con +0 MiB de VRAM y 0 FLOPs extra, y baja el OOV aleman al 2,73 %. No se dispone de detalles sobre el dataset de entrenamiento del drafter ni sobre el proceso de ajuste (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Aceleracion de decodificacion especulativa sin perdida de calidad (TVD = 0) sobre `gemma-4-26B-A4B-it-qat` en `llama.cpp`.
- Cobertura multilingue del vocabulario de draft: aleman e ingles, con soporte adicional para codigo, matematicas, JSON y tokens STEM mediante la tabla `d2t` balanceada.
- Mantenimiento de la aceptacion del draft en contextos largos: 3,05 a 3,28 tokens por ronda con K = 3, sin degradacion hasta 57,3K tokens.
- Compatibilidad con modos de muestreo greedy (temp = 0) y por defecto (T = 1.0, k = 64, p = 0.95).
- Integracion directa con `llama-server` mediante `--spec-type draft-mtp`, con `--spec-draft-n-max 3` y `--spec-draft-p-min 0`.
- Artefacto opcional sidecar `d2t` de 37 MiB para configuraciones que lo requieran.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento propias del drafter (dependen del modelo objetivo).

## Casos de uso

- Servicio de inferencia en produccion con `llama-server`: desplegar el drafter junto al modelo objetivo con `--spec-type draft-mtp` para obtener entre 1,37x y 1,49x de speedup en decodificacion plana con contextos de 128 a 57,3K tokens, sin cambiar la distribucion de salida.
- Aplicaciones en aleman con presupuesto de latencia ajustado: la reduccion del OOV del 15,23 % al 2,73 % y la mejora de +10,12 % en throughput en prosa alemana (351,17 frente a 318,90 tok/s) lo hacen adecuado para asistentes y generacion de contenido en aleman.
- Generacion de codigo y JSON en pipelines automatizados: el rendimiento en suites `EN_CODE` se mantiene plano (-0,09 % frente al borrador ascendente y +4,10 % frente a la cabeza completa de 262K), por lo que no penaliza cargas tecnicas.
- Despliegue en hardware de consumo: con 277 MiB de drafter y KV cache Q8_0 cabe en una RTX 3090 de 24 GB con `VmSwap = 0 kB`, lo que permite acelerar modelos de 26B en estaciones de trabajo de gama alta.
- Procesamiento de documentos largos: la aceptacion estable hasta 57,3K tokens con K = 3 (3,28 tokens/ronda) lo hace util para resumen y analisis de textos extensos con ventanas de contexto amplias.
- Evaluacion comparativa de estrategias de decodificacion especulativa: sirve como referencia reproducible (checksums SHA-256 y protocolo AB/BA de 6 pares) para medir el impacto de tablas `d2t` balanceadas frente al slicing ascendente por defecto.

## Benchmarks y rendimiento

Resultados de verificacion publicados por el autor en una unica NVIDIA RTX 3090 de 24 GB con KV Q8_0 y `VmSwap = 0 kB`.

Vocabulario retenido y aceptacion lockstep (N = 2.048 tokens):

| Metrica | Ascending 65K | Balanced 65K (este artefacto) | Full 262K |
|---|---:|---:|---:|
| OOV en prosa alemana | 15,23 % | 2,73 % | 0,00 % |
| Precision Top-1 k=1 en prosa alemana | 61,52 % | 70,12 % (+8,59 pp) | 71,68 % |
| E[tau_4] en prosa alemana | 2,284 | 2,641 (+15,65 %) | 2,728 |
| Delta no aleman (codigo/mates/JSON) | 0,00 pp | -0,39 a +0,39 pp | 0,00 pp |

Gate AB/BA contrabalanceado de 6 pares (Balanced 65K gana 6/6, p = 0,0312 en todas las suites alemanas):

| Suite | Modo de muestreo | Ascending 65K | Balanced 65K | Full 262K | Speedup vs. Ascending 65K |
|---|---|---:|---:|---:|---:|
| Prosa alemana (DE_PURE) | Greedy (temp=0) | 318,90 tok/s | 351,17 tok/s | 339,22 tok/s | +10,12 % |
| Mixto aleman/ingles (DE_MIX) | Greedy (temp=0) | 344,20 tok/s | 364,83 tok/s | 352,36 tok/s | +5,99 % |
| Ingles y codigo (EN_CODE) | Greedy (temp=0) | 504,08 tok/s | 503,61 tok/s | 483,79 tok/s | -0,09 % (plano; +4,10 % vs. 262K) |
| Prosa alemana (DE_PURE) | Default (T=1.0, k=64, p=0.95) | 351,19 tok/s | 380,02 tok/s | n/a | +8,22 % |
| Mixto aleman/ingles (DE_MIX) | Default (T=1.0, k=64, p=0.95) | 323,53 tok/s | 340,34 tok/s | n/a | +5,20 % |
| Ingles y codigo (EN_CODE) | Default (T=1.0, k=64, p=0.95) | 460,86 tok/s | 461,18 tok/s | n/a | +0,08 % (plano) |

Aceptacion y throughput en contexto largo (K = 3, greedy):

| Longitud de contexto | Decode plano (tok/s) | Balanced 65K K=3 (tok/s) | Speedup vs. plano | E[tau] medido |
|---:|---:|---:|---:|---:|
| 128 | 326,28 | 487,17 | 1,49x | 3,20 |
| 16,4K | 277,77 | 380,77 | 1,37x | 3,28 |
| 32,8K | 256,52 | no disponible (dato truncado en la informacion) | no disponible | no disponible |

## Requisitos de hardware

- VRAM del drafter: 277 MiB en Q4_0; la tabla `d2t` balanceada anade +0 MiB respecto al borrador ascendente.
- VRAM total: medido en una NVIDIA RTX 3090 de 24 GB con KV cache Q8_0 y sin swap (`VmSwap = 0 kB`), en configuracion `-ngl 99 -ngld 99` con offload completo de ambas redes.
- GPU recomendadas: RTX 3090 (24 GB) como referencia validada; no se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, en el rango de 24 GB junto al modelo objetivo de 26B cuantizado en Q4_K_XL; no se documenta en GPU de 16 GB o inferiores.
- Opciones de despliegue: `llama.cpp` / `llama-server` con `--spec-type draft-mtp`; no se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: 487,17 tok/s a 128 tokens de contexto y 380,77 tok/s a 16,4K tokens con K = 3 en la RTX 3090 de referencia.
- Configuracion recomendada: `--spec-draft-n-max 3 --spec-draft-p-min 0`, `-fa on`, KV cache `q8_0` (contexto, valor y drafter), `-c 32768`, `--jinja`.

## Comparativa con modelos similares

| Aspecto | Balanced 65K (este artefacto) | Ascending 65K (slicing por defecto de llama.cpp) | Full 262K (cabeza completa) |
|---|---|---|---|
| Tamano del drafter | 277 MiB | no disponible | no disponible |
| Filas de la cabeza de salida | 65.536 | 65.536 | 262.144 |
| Trafico de cabeza por paso (Q4_0) | ~99 MiB | ~99 MiB | ~396 MiB |
| OOV en prosa alemana | 2,73 % | 15,23 % | 0,00 % |
| Throughput DE_PURE greedy | 351,17 tok/s | 318,90 tok/s | 339,22 tok/s |
| Throughput EN_CODE greedy | 503,61 tok/s | 504,08 tok/s | 483,79 tok/s |
| VRAM extra | +0 MiB | +0 MiB | mayor (cabeza 4x) |
| Licencia | apache-2.0 | no disponible | no disponible |

No se dispone de datos de otros drafters MTP comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo `gemma-4-26B-A4B-it-qat` (recomendado `unsloth/gemma-4-26B-A4B-it-qat-GGUF`, variante `UD-Q4_K_XL`) y `llama.cpp` con soporte de `draft-mtp`.
- La aceleracion depende de la aceptacion del draft; en entradas fuera de los dominios cubiertos por la tabla `d2t` (ingles, aleman, codigo, matematicas, JSON, STEM) la tasa de OOV podria aumentar.
- El OOV en prosa alemana sigue siendo del 2,73 % frente al 0,00 % de la cabeza completa de 262K; no es equivalente a esta ultima en todos los dominios.
- Los datos de rendimiento provienen de una unica configuracion (RTX 3090, KV Q8_0, K = 3); no se han validado en otras GPU ni con otros valores de K.
- Los resultados de contexto largo estan documentados hasta 57,3K tokens en el texto, pero la tabla de benchmarks esta truncada en 32,8K en la informacion disponible.
- No se documentan sesgos, tasas de alucinacion ni comportamiento del drafter en idiomas distintos del aleman y el ingles.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base de Google antes de desplegar en produccion.
- El repositorio tiene 407 descargas y 0 likes; el ecosistema de validacion por terceros es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Scientist42/gemma-4-26B-A4B-it-mtp-dpace-v3-bal65k-Q4_0-GGUF
- Modelo base (unquantized): https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF
