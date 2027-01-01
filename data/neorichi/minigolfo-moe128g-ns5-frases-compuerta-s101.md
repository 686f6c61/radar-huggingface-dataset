# neorichi/minigolfo-moe128g-ns5-frases-compuerta-s101

## Resumen

minigolfo-moe128g-ns5-frases-compuerta-s101 es un checkpoint de la red MoE `moe128g-ns5-memoria-conjunta-interp` publicada por el usuario neorichi dentro del proyecto Parámetro Minigolfo (organización cervanteslabs, repositorio `parametro-golfo`). Implementa la receta `frases-compuerta-s101`, que combina una recuperación de frases sobre las filas de entrenamiento (clave de 4 tokens, hasta 96 posiciones y coincidencias de hasta 32 tokens), una penalización de 7 en logaritmos sobre pares incompatibles con las fusiones BPE y una compuerta de 483 valores (16 rasgos → 24 SiLU → 3) reajustada sobre esta red con `fit_gate.py`.

El modelo está orientado a modelado de lenguaje en las lenguas cubiertas por SpanisLM (español, catalán, gallego y euskera) y se distribuye en cinco cortes (`ck_010` a `ck_100`), con el corte final `ck_100` obtenido por interpolación 0,8·W(ck_100) + 0,2·W(ck_075). El interés técnico radica en el uso de recuperación de frases con índice reconstruido en CPU y verificado por SHA-256, y en la publicación de una evaluación BPB ponderada reproducible con `lm-eval` sobre el examen v1.2.

El tamaño del repositorio (25,1 GB) y la necesidad de cargar la partición de datos de entrenamiento (828 MB, `train-00000-of-00004.parquet`) hacen que el modelo esté pensado para entornos de investigación con al menos 32 GB de RAM y 24 GB de VRAM. La licencia es Apache-2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con recuperación de frases basada en índice y compuerta de 483 valores (código custom `modeling_w7ngj.py`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la recuperación de frases cubre hasta 96 posiciones y coincidencias de hasta 32 tokens) |
| Tipos de cuantizacion | no disponible en la model card; la evaluación oficial usa FP32 |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` en cada corte), con `tokenizer.json` en la carpeta local del corte |

## Arquitectura y entrenamiento

La red base es una arquitectura MoE denominada `moe128g-ns5-memoria-conjunta-interp`, entrenada desde cero con semilla 101. Los expertos se optimizan con Newton-Schulz de 5 iteraciones (receta de la PR #251) y el checkpoint `ck_100` incorpora una interpolación 0,8·W(ck_100) + 0,2·W(ck_075) (idea de la PR #253/#254, receta de la PR #273/#274). Sobre esa base, la receta `frases-compuerta-s101` añade tres elementos: recuperación de frases de las filas de entrenamiento ya recorridas en cada corte, penalización de 7 en logaritmos a pares incompatibles con las fusiones BPE que no aparecen en el prefijo de entrenamiento, y una compuerta de 483 valores (16 rasgos → 24 SiLU → 3) activa desde `ck_050`, mientras que `ck_010` y `ck_025` usan una regla fija.

El cómputo total declarado es de 2,99739e17 FLOPs, suma del entrenamiento principal (6·N_act·D = 2,99122e17) y del ajuste de la compuerta (estimación de 6,17e14). Los datos usados son 767.040.000 tokens y 500.000 filas distintas en orden, con 267.040 filas repetidas (entre ellas las 2.048 de calibración). El corpus no se redistribuye: `modeling_w7ngj.py` reconstruye en CPU el índice de cada corte desde la partición oficial `rubenfb23/parametro-golfo-train` (revisión `afaac33`) y verifica su SHA-256. No se menciona uso de RLHF ni DPO.

## Capacidades

- Modelado de lenguaje autoregresivo en español, catalán, gallego y euskera, evaluado con la métrica BPB del examen v1.2 (lm-eval 0.4.13, FP32, `prefix_token_id=1`, lote 2).
- Recuperación de frases de entrenamiento: clave de 4 tokens, hasta 96 posiciones y coincidencias de hasta 32 tokens.
- Compuerta de 483 valores (16 rasgos → 24 SiLU → 3) con regla fija en los cortes `ck_010` y `ck_025` y compuerta activa desde `ck_050`.
- Soporte de código personalizado en `transformers` (`trust_remote_code=True`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Evaluación de investigación en modelado de lenguaje: reproducir la métrica BPB ponderada sobre el examen v1.2 ejecutando `lm_eval` con `spanislm_bpb_heldout` y `bpb_ponderado.py`, lo que permite comparar directamente este checkpoint con `ck_010`, `ck_025`, `ck_050` y `ck_075`.
- Estudio de recuperación de frases y memorización: analizar hasta qué punto el modelo reproduce fragmentos del texto de entrenamiento mediante la clave de 4 tokens y las coincidencias de hasta 32 tokens.
- Análisis de compuertas de mezcla de expertos: usar la compuerta de 16 rasgos → 24 SiLU → 3 como objeto de estudio para medir la transferencia entre redes de la misma arquitectura (el autor compara con la PR #295 de VictorUceda).
- Evaluación multilingüe peninsular: comparar el rendimiento relativo entre es, ca, gl y eu a partir de las cifras BPB por idioma, útil para investigar el sesgo lingüístico de modelos entrenados con datos propios.
- Reproducción de entrenamiento y ablaciones: las recetas documentadas en las PR #251, #267, #273/#274, #283/#284 y #287 permiten reproducir el pipeline (Newton-Schulz de 5 iteraciones, interpolación 0,8/0,2, penalización BPE de 7 en logaritmos).
- Verificación de integridad de checkpoints: el uso de `interpolacion.json` con SHA-256 de los cortes de partida y del resultado, junto con la comprobación del SHA-256 de la partición parquet, sirve como ejemplo práctico de trazabilidad en publicaciones de modelos.

## Benchmarks y rendimiento

BPB del examen v1.2 (lm-eval 0.4.13, FP32, `prefix_token_id=1`, lote 2):

| Corte | ES | CA | GL | EU | Ponderado | PR #287 | Δ (mBPB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| ck_010 | 1,054657 | 1,177768 | 1,230916 | 1,341613 | 1,171922 | 1,175840 | −3,92 |
| ck_025 | 0,944539 | 1,043798 | 1,099757 | 1,193660 | 1,045259 | 1,047519 | −2,26 |
| ck_050 | 0,895582 | 0,982189 | 1,037721 | 1,120680 | 0,986351 | 0,989096 | −2,75 |
| ck_075 | 0,871529 | 0,949977 | 1,004246 | 1,082307 | 0,955918 | 0,958129 | −2,21 |
| ck_100 | 0,857549 | 0,930174 | 0,985597 | 1,060155 | 0,938205 | 0,940296 | −2,09 |

El criterio de envío (ck_100 < 0,940296) se fijó antes de ver el examen. El modelo de la PR #295 (VictorUceda), con la compuerta de la PR #284 sin reajustar, obtuvo 0,938196, cifra que coincide a 0,01 mBPB. Las comprobaciones posteriores en `ck_100` (causalidad, suma de la distribución igual a 1 y consistencia de lote según la PR #149) salen correctas. La diferencia máxima entre los logits del cargador del repositorio y los de la exportación evaluada es de 1,9e-6 en `ck_010` y 3,8e-6 en `ck_100`.

## Requisitos de hardware

- RAM recomendada: 32 GB o más, por la reconstrucción en CPU del índice de frases y la descarga de la partición de entrenamiento (828 MB).
- VRAM recomendada: 24 GB, según indica la model card.
- Cabe en GPU de consumo: no disponible; la documentación solo indica 24 GB de VRAM como referencia, sin especificar modelos concretos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y el cargador `modeling_w7ngj.py`; la evaluación oficial usa `lm_eval 0.4.13` con `dtype=float32` y lote 2.
- Latencia y throughput: no disponible.
- Descarga: `hf download neorichi/minigolfo-moe128g-ns5-frases-compuerta-s101 --revision REVISION --include 'ck_100/*' --local-dir RUTA`.

## Comparativa con modelos similares

| Modelo | Categoria | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neorichi/minigolfo-moe128g-ns5-frases-compuerta-s101 | MoE con recuperación de frases y compuerta | no disponible | BPB ponderado 0,938205 en `ck_100` | Apache-2.0 | Hugging Face |
| neorichi/minigolfo-moe128g-ns5-memoria-conjunta-interp-s101 | MoE base (PR #287) | no disponible | BPB ponderado 0,940296 en `ck_100` | no disponible | Hugging Face |
| Envío de la PR #295 (VictorUceda) | MoE con la misma receta y compuerta sin reajustar | no disponible | BPB ponderado 0,938196 | no disponible | Repositorio `parametro-golfo` |

No se dispone de datos sobre otros modelos comparables fuera del ecosistema Parámetro Minigolfo.

## Limitaciones y advertencias

- Riesgo de reproducción de texto de entrenamiento: es un modelo con recuperación de frases, por lo que puede reproducir fragmentos del corpus de entrenamiento.
- El modelo descarga datos de entrenamiento desde `rubenfb23/parametro-golfo-train` (revisión `afaac33`) en la primera carga si la partición no está en caché, lo que exige red y memoria.
- Ejecutar `trust_remote_code=True` implica ejecutar `modeling_w7ngj.py`, por lo que se recomienda revisarlo antes.
- El autor señala que el ajuste de la compuerta usa las mismas filas que la PR #284, cuyo autor pide a la organización que confirme si cumplen la regla de orden; este envío hereda esa duda.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación detallado: no disponible.
- No se documentan capacidades de agentes, tool calling ni contexto largo explícito.
- Uso comercial: permitido por la licencia Apache-2.0, pero sujeta a la condición de no redistribuir el corpus y a las dependencias de descarga en tiempo de carga.

## Enlaces

- Hugging Face: https://huggingface.co/neorichi/minigolfo-moe128g-ns5-frases-compuerta-s101
- Modelo base: https://huggingface.co/neorichi/minigolfo-moe128g-ns5-memoria-conjunta-interp-s101
- Repositorio Parámetro Golfo: https://github.com/cervanteslabs/parametro-golfo
- PR #283: https://github.com/cervanteslabs/parametro-golfo/pull/283
- PR #284: https://github.com/cervanteslabs/parametro-golfo/pull/284
- PR #287: https://github.com/cervanteslabs/parametro-golfo/pull/287
- PR #296: https://github.com/cervanteslabs/parametro-golfo/pull/296
- Dataset: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
