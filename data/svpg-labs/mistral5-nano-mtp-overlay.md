# SVPG-Labs/mistral5-nano-mtp-overlay

## Resumen

SVPG-Labs/mistral5-nano-mtp-overlay es un conjunto de pesos auxiliares (overlay) para decodificacion especulativa sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, de arquitectura Mixture of Experts con 95.000 millones de parametros totales y 7.000 millones activos. El paquete lo publica el usuario SVPG-Labs y contiene un predictor MTP (multi-token prediction) afinado, una variante con fusion de trunk EAGLE-3 y una lista corta de vocabulario de borrador FR-Spec de 32.768 tokens.

El problema que resuelve es acelerar la inferencia del modelo base sin alterar su distribucion de salida: los tokens propuestos por el predictor se verifican contra el modelo base mediante coincidencia greedy exacta o muestreo de rechazo sin perdida, de modo que la calidad se preserva con una deriva KL de 0. El repo ocupa solo 0,4 GB, frente a los cientos de gigabytes del modelo base.

Es relevante ahora porque demuestra que, en hardware de memoria unificada como DGX Spark (GB10, 273 GB/s), un overlay Pure-MTP de 148 MB supera a la variante EAGLE-3 en aceptacion en vivo y en rendimiento agregado, con 137,06 tok/s a B=1 en TP=2, al eliminar el coste fijo de 0,24 ms por paso que introduce la fusion EAGLE-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlay de decodificacion especulativa (predictor MTP; fusion EAGLE-3 opcional) sobre modelo base MoE |
| Parametros totales | No disponible para el overlay; modelo base: 95B (A7B, 7B activos) |
| Parametros activos | 7B en el modelo base |
| Longitud de contexto | Hasta 1M en el benchmark de produccion del autor (modelo base y 32K FR-Spec draft shortlist) |
| Tipos de cuantizacion | NVFP4 QAT (block-16 straight-through); GDP Q5 para el modelo base en produccion |
| Idiomas soportados | No disponibles oficialmente; el entrenamiento cubre ingles, aleman y frances |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia de pesos abiertos del ecosistema Mistral 5) |
| Formato de pesos | safetensors (overlays); mapa FR-Spec en binario int32 little-endian |

## Arquitectura y entrenamiento

El overlay modifica unicamente el predictor de borrador (`mtp_layers.0`) y, en la variante EAGLE-3, la fusion de trunk. `mtp_overlay.safetensors` (148 MB) incluye 18 tensores `mtp_*` afinados mas un `mtp_id_map` embebido de tipo `I32[32768]` que actua como lista corta FR-Spec. `eagle3_mtp_overlay.safetensors` (201 MB) anade 4 tensores de fusion EAGLE-3 (`L12/L26/L39` hacia `eagle3_fc_fuse`). `frspec_32k.bin` (128 KB) es un mapa de vocabulario de borrador ordenado por frecuencia, utilizable con pesos MTP originales sin overlay afinado.

El entrenamiento se realizo sobre volcados de caracteristicas del profesor Wave E Q5/Q6: 1.181 conversaciones on-policy de Mistral 5 Nano, 1,66 millones de tokens repartidos en 11 dominios (generacion de codigo, edicion de codigo, LiveCodeBench, HumanEval, llamadas a herramientas, revision de codigo, informes de incidentes, matematicas, prosa en ingles, aleman y frances). Se empleo destilacion KL top-K sobre el vocabulario completo de 262K tokens, desenrollado HASS de profundidad 3 y QAT NVFP4 con bloque de 16, siguiendo `quantize_bf16_to_nvfp4_auto`.

## Capacidades

- Decodificacion especulativa con verificacion exacta contra el modelo base: coincidencia greedy o rechazo sin perdida (0 KL).
- Predictor MTP afinado de hasta profundidad 3 (desenrollado HASS), con aceptacion en `d0` de 0,6876 en evaluacion offline.
- Lista corta de borrador FR-Spec de 32.768 tokens embebida en el overlay.
- Variante EAGLE-3 con fusion de trunk a tres niveles (capas 12, 26 y 39) para hosts de un solo GPU con mayor ancho de banda.
- Integracion nativa en chonkengine-serve mediante `--mtp-overlay` o la variable `CHONKENGINE_MTP_OVERLAY`, con verificacion por hash entre rangos TP.
- Compatibilidad con despliegue distribuido TP=2 en doble DGX Spark (interfaz de red `tp-master`).
- Cobertura de dominios: generacion y edicion de codigo, benches de codigo, llamadas a herramientas, prosa, matematicas y multilingue (ingles, aleman, frances).
- No es un modelo generativo independiente: no aporta capacidades de vision, audio ni tool calling por si mismo, sino que acelera al modelo base.

## Casos de uso

- Servicio de inferencia LLM a baja concurrencia: en despliegues B=1 (como atencion o generacion interactiva) el overlay Pure-MTP eleva el rendimiento de 135,00 a 137,06 tok/s en doble DGX Spark frente a los pesos MTP originales.
- Generacion de codigo en produccion: con mediana de 147,9 tok/s en `codegen` (frente a 140,1 tok/s del baseline), el overlay es adecuado para completado asistido en IDE y pipelines de revision automatizada.
- Razonamiento matematico en lote pequeno: mediana de 158,6 tok/s en `math` frente a 147,5 tok/s, util para asistentes de resolucion paso a paso en contextos interactivos.
- Agentes con llamadas a herramientas: mediana de 225,6 tok/s en tareas `tool` frente a 214,2 tok/s, lo que reduce la latencia percibida en bucles de multi-step reasoning.
- Experimentacion con decodificacion especulativa en investigacion: el repo publica el codigo de entrenamiento (`scripts/train_eagle3_mtp.py`) y permite comparar Pure-MTP frente a EAGLE-3 bajo condiciones identicas.
- Ajuste de aceptacion sin reentrenar el modelo base: con `frspec_32k.bin` se mejora la aceptacion del borrador (0,6762 a 0,6876 en `d0`, `lev15`) usando pesos MTP originales y un mapa de 32.768 tokens.
- Despliegues con presupuesto de VRAM ajustado: `mtp_overlay.safetensors` no anade memoria densa extra frente al modelo base, mientras que EAGLE-3 consume 45 MB adicionales por rango y 0,24 ms/step de latencia.

## Benchmarks y rendimiento

El autor publica dos experimentos: evaluacion offline sobre `eval_v3` (107.894 tokens de asistente, 11 dominios, NVFP4 QAT y FR-Spec 32K) y benchmark en vivo con doble DGX Spark TP=2.

Evaluacion offline:

| Variante | Sobrecoste trunk | `d0` accept (`lev15`) | `kl_d0` | `E_lev_sharp15_d3` | `E_tok_d3` (greedy) |
|---|---:|---:|---:|---:|---:|
| Stock MTP + FR-Spec 32K | 0,00 ms/step | 0,6762 | 1,0252 | 2,2401 | 2,280 |
| `eagle3_mtp_overlay` | +0,24 ms/step | 0,6863 | 0,8822 | 2,3120 | 2,357 |
| `mtp_overlay` (recomendado) | 0,00 ms/step | 0,6876 | 0,8704 | 2,3054 | 2,351 |

Benchmark en vivo, TP=2, 3 repeticiones, `--spec auto`, contexto 1M, GDP Q5 con cabeza Q6:

| Metrica | Stock + FR-Spec | `eagle3_mtp_overlay` | `mtp_overlay` |
|---|---:|---:|---:|
| `B=1` decode agregado (7 tareas x 3 rep) | 135,00 tok/s | 133,48 tok/s | 137,06 tok/s |
| `B=1` media de tokens/step | 2,161 | 2,229 | 2,258 |
| `B=1` latencia media por step | 14,77 ms | 15,33 ms | 14,87 ms |
| `B=1` aceptacion MTP en vivo | 0,4419 | 0,4272 | 0,4432 |
| `B=1` mediana `codegen` | 140,1 tok/s | 140,4 tok/s | 147,9 tok/s |
| `B=1` mediana `math` | 147,5 tok/s | 147,8 tok/s | 158,6 tok/s |
| `B=1` mediana `tool` | 214,2 tok/s | 209,5 tok/s | 225,6 tok/s |
| `B=2` throughput total (mediana / media) | 173,3 / 175,1 tok/s | 167,7 / 168,3 tok/s | 180,2 / 179,3 tok/s |
| `B=4` throughput total (mediana / media) | 243,9 / 241,4 tok/s | 237,1 / 234,3 tok/s | 235,4 / 239,0 tok/s |
| `B=8` throughput total (mediana / media) | 334,3 / 334,4 tok/s | 322,4 / 324,3 tok/s | 333,5 / 333,6 tok/s |

Por dominio, `mtp_overlay` mejora `E_lev_sharp15_d3` en 10 de 11 dominios: `infra` (+0,2465), `he` (+0,1782), `tool` (+0,1448), `edit` (+0,1267), `german` (+0,0766), `review` (+0,0475), `prose` (+0,0409), `french` (+0,0334), `codegen` (+0,0219), `lcb` (+0,0216), y `math` queda practicamente plano (-0,0020).

## Requisitos de hardware

- El overlay anade 148 MB (`mtp_overlay.safetensors`) o 201 MB (`eagle3_mtp_overlay.safetensors`); la VRAM de inferencia la determina el modelo base de 95B, no disponible en detalle en la informacion proporcionada.
- EAGLE-3 anade 45 MB de memoria densa por rango y 0,24 ms/step de latencia; Pure-MTP anade 0 MB y 0,00 ms/step.
- Hardware de referencia del autor: doble DGX Spark (GB10, memoria unificada de 273 GB/s) con TP=2, y mencionados RTX PRO 6000 y hosts de un solo GPU de mayor ancho de banda para la variante EAGLE-3.
- Engine de despliegue: `chonkengine-serve` con `--mtp-overlay` o `CHONKENGINE_MTP_OVERLAY`; tambien `CHONKENGINE_MTP_ID_MAP` para usar solo FR-Spec con pesos MTP originales.
- Rendimiento en doble DGX Spark TP=2: 137,06 tok/s a B=1, 180,2 tok/s a B=2, 235,4 tok/s a B=4 y 333,5 tok/s a B=8 (medianas de 3 repeticiones).
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.

## Comparativa con modelos similares

| Variante | Sobrecoste trunk | `d0` accept (`lev15`) | `kl_d0` | `E_lev_sharp15_d3` | `B=1` en vivo | Licencia |
|---|---:|---:|---:|---:|---:|---|
| `mtp_overlay` | 0,00 ms/step | 0,6876 | 0,8704 | 2,3054 | 137,06 tok/s | mistral-5-ecosystem-open-weight-license |
| `eagle3_mtp_overlay` | +0,24 ms/step | 0,6863 | 0,8822 | 2,3120 | 133,48 tok/s | mistral-5-ecosystem-open-weight-license |
| Stock MTP + FR-Spec | 0,00 ms/step | 0,6762 | 1,0252 | 2,2401 | 135,00 tok/s | mistral-5-ecosystem-open-weight-license |

Alternativas externas de decodificacion especulativa como EAGLE-3 generico o Medusa para Mistral 5 Nano no estan documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview y el engine chonkengine-dual-sparks; descargarlo por separado no produce un modelo ejecutable.
- La ventaja de Pure-MTP es especifica de Dual DGX Spark; en hosts de un solo GPU de mayor ancho de banda el autor sugiere EAGLE-3 como alternativa para comparativas de profundidad 3 a B=1.
- El modelo no mejora la calidad de la salida del base (0 KL), por lo que las alucinaciones y sesgos heredados del modelo base no cambian.
- La licencia mistral-5-ecosystem-open-weight-license (`license: other`) impone condiciones del ecosistema Mistral 5; conviene revisar `LICENSE.md` antes de uso comercial, aunque el fichero se distribuye con el repo.
- El mapa FR-Spec de 32K limita el vocabulario de borrador y podria degradar la aceptacion en dominios altamente especializados fuera de los 11 dominios de entrenamiento (matematicas queda plano en la evaluacion).
- El benchmark de produccion del autor usa contexto de 1M con GDP Q5 y cabeza Q6, condiciones concretas que pueden no reproducirse en otros entornos.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-26: se trata de un asset recien publicado sin adopcion verificable.
- No se han publicado datos de idiomas soportados por parte del modelo base en esta ficha.
- Los pesos de overlay estan disenados para verificarse por hash entre rangos TP; desplegar con rutas o versiones distintas aborta el arranque.

## Enlaces

- https://huggingface.co/SVPG-Labs/mistral5-nano-mtp-overlay
- https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- https://github.com/totally-tim/chonkengine-dual-sparks
- https://github.com/totally-tim/chonkengine-dual-sparks/blob/main/scripts/train_eagle3_mtp.py
