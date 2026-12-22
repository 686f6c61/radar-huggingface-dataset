# py-model/NemoChonk-Nano-95B-A7B-DFlash2-MLX-Q8

## Resumen

NemoChonk-Nano-95B-A7B-DFlash2-MLX-Q8 es un drafter de decodificación especulativa (modelo auxiliar que propone tokens candidatos) para el modelo objetivo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, empaquetado en formato MLX con cuantización afín de 8 bits. Lo publica el usuario `py-model` en Hugging Face y no es un modelo generativo autónomo: se usa junto al trunk objetivo para acelerar la inferencia en Apple Silicon mediante verificación exacta de cada bloque propuesto.

El modelo tiene 5 capas, `hidden_size` de 3072, `intermediate_size` de 12288 y `vocab_size` de 262144, con un total de 921,7 M de parámetros en el drafter. El repositorio ocupa 1,0 GB y almacena 179 tensores (49 pesos cuantizados en 8 bits y 130 tensores BF16 de escalas, sesgos y normas). La cuantización reduce el `model.safetensors` de 1843,45 MB en BF16 a 979,61 MB, con un RMSE relativo máximo del 0,878 % frente al drafter BF16 denso.

Su relevancia es práctica: permite ejecutar decodificación especulativa con `mlx-serve` en equipos Apple M1-M4 (donde el valor por defecto es drafter de 8 bits) o M5, manteniendo verificación 100 % sin pérdida por parte del modelo objetivo. La licencia es la Mistral 5 Ecosystem Open-Weight License, no una licencia permisiva estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (transformer drafter con atención deslizante y convoluciones dinámicas) |
| Parametros totales | 921,7 M (drafter); el modelo objetivo no se detalla en la información disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Ventana deslizante de 4096 en 4 de las 5 capas; 1 capa con atención completa (contexto máximo no especificado) |
| Tipos de cuantizacion | MLX affine 8-bit, `group_size=64` (preset `q8`); existe un hermano mixto Q4/Q8 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX), 179 tensores almacenados para 81 tensores lógicos |

## Arquitectura y entrenamiento

El drafter `DFlash2DraftModel` consta de 5 capas con `hidden_size=3072`, `intermediate_size=12288` y MLP con activación SiLU con compuerta. Usa 24 cabezas de atención, 8 cabezas KV y `head_dim=128`; cuatro capas emplean ventana deslizante de 4096 y una capa usa atención completa (`no_rope_layers: [4]`). El bloque de borrador tiene `block_size=16` y `mask_token_id=999`. Incluye un `CandidateSelector` de rango bajo (`selector_rank=256`, `selector_top_k=32`) con libros de códigos de predecesor y sucesor, y convoluciones dinámicas (`conv_kernel_size=4`, `conv_group_size=16`). El vocabulario es de 262144 entradas y reutiliza los pesos `lm_head` del modelo objetivo sin atar. Lee representaciones intermedias del objetivo en las capas `[0, 10, 19, 29, 39]` con `tap_mode="block_readout"`.

La información disponible no detalla el proceso de entrenamiento del drafter (número de tokens, composición del dataset, RLHF/DPO). Sí documenta el proceso de cuantización: las 35 proyecciones de atención y MLP y los 12 tensores de encoder de contexto, convoluciones y proyección del selector se cuantizan a 8 bits afín con `gs=64`; los 32 tensores de normas RMSNorm y `base_kernel` se mantienen en BF16 bit-exacto. La verificación frente al objetivo es exacta: `argmax` voraz o muestreo por rechazo de Leviathan `min(1, p/q)`.

## Capacidades

- Decodificación especulativa: propone bloques de hasta 16 tokens que el modelo objetivo verifica de forma exacta.
- Integración con `mlx-serve` como drafter (`--drafter`) junto a `mistralai/NemoChonk-Nano-95B-A7B-Preview`.
- Reutilización del vocabulario y `lm_head` del objetivo (262144 entradas), sin cabeza de salida propia.
- Lectura de representaciones intermedias del objetivo en 5 capas concretas (`block_readout`).
- Selección de candidatos mediante puntuador bilineal de rango bajo con libros de códigos cuantizados.
- No es un modelo de chat ni de generación autónoma: no ofrece tool calling, agentes, visión, audio ni modo de razonamiento por sí mismo.
- Capacidades multilingües: no disponibles (heredadas del modelo objetivo, no documentadas aquí).

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: usar el drafter con `mlx-serve` y el modelo objetivo para reducir la latencia de generación en Mac con M1-M4 o M5, aprovechando la verificación exacta de bloques.
- Servicio de texto en producción sobre macOS: desplegar el par objetivo+drafter con `mlx-serve --serve` en `127.0.0.1:8010` para endpoints de generación de texto con menor coste por token.
- Evaluación de decodificación especulativa: comparar tasas de aceptación y throughput entre este Q8 y el hermano Q4/Q8 (`633,58 MB`) en el mismo hardware.
- Investigación sobre cuantización de drafters: reproducir el pipeline `scripts/quantize_dflash2.py` y auditar el RMSE relativo (0,614 %-0,878 %) frente al BF16 denso.
- Integración en pipelines de CI de modelos MLX: validar contratos de tensores (179 almacenados / 81 lógicos) y compatibilidad de versión de `mlx-serve` antes de publicar.
- Prototipado de asistentes de código o chat en local: el par objetivo+drafter sirve para generar texto y código en equipos de sobremesa Apple sin GPU dedicada, siempre que el modelo objetivo soporte esas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo aporta métricas de fidelidad de cuantización frente al drafter BF16 denso:

| Metrica | Valor |
|---|---|
| Tamano `model.safetensors` BF16 | 1843,45 MB |
| Tamano `model.safetensors` Q8 | 979,61 MB (1,88x menor) |
| RMSE relativo minimo (49 tensores cuantizados) | 0,614 % |
| RMSE relativo mediano | 0,717 % |
| RMSE relativo maximo (`candidate_selector.successor_codebook`) | 0,878 % |
| Tensores BF16 sin cuantizar | 32/32 bit-exactos |
| Valores no finitos | 0 |

## Requisitos de hardware

- VRAM/RAM estimada para el drafter: unos 980 MB en Q8 (tamano de `model.safetensors`); el modelo objetivo de 95B no tiene requisitos documentados en la información disponible.
- Hardware objetivo: Apple Silicon (M1-M4 y M5), según los tags y la model card; no se indica soporte CUDA.
- GPU recomendadas: no disponibles; el formato MLX está orientado a memoria unificada de Apple.
- Cabe en equipos consumer Apple: sí para el drafter; el modelo objetivo requiere memoria suficiente para un modelo de 95B, no cuantificada aquí.
- Despliegue: `mlx-serve` con `--model` (objetivo) y `--drafter` (este paquete). Requiere una build con soporte de libros de códigos afines cuantizados (`ddalcu/mlx-serve#1981` o posterior).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-DFlash2-MLX-Q8 (este) | 921,7 M (drafter) | Ventana 4096 + 1 capa completa | MLX safetensors Q8 (979,61 MB) | Mistral 5 Ecosystem Open-Weight | Hugging Face, 88 descargas |
| NemoChonk-Nano-95B-A7B-DFlash2-MLX-Q4 | No disponible | No disponible | MLX mixto Q4/Q8 (633,58 MB) | Mistral 5 Ecosystem Open-Weight | Hugging Face (hermano del autor) |
| NemoChonk-Nano-95B-A7B-DFlash2 (BF16 denso) | 921,7 M | No disponible | safetensors BF16 (1843,45 MB) | Mistral 5 Ecosystem Open-Weight | Referenciado en la model card |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (objetivo) | No disponible | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face (modelo base) |

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo objetivo y `mlx-serve` no genera texto; su salida siempre se verifica contra el trunk.
- Compatibilidad de runtime estricta: builds antiguas de `mlx-serve` devuelven `InvalidDflashCodebook` al esperar libros de códigos BF16 sin cuantizar.
- Licencia no permisiva: Mistral 5 Ecosystem Open-Weight License impone condiciones; revisar `LICENSE.md` antes de uso comercial.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del modelo objetivo.
- Riesgo de alucinación: no aplica directamente al drafter, pero la salida final hereda el riesgo del modelo objetivo.
- Sesgos: no documentados en la información disponible.
- La cuantización introduce hasta un 0,878 % de RMSE relativo en los tensores cuantizados, lo que puede reducir la tasa de aceptación de borradores frente al BF16 denso.
- El recuento de parámetros de Hugging Face está marcado como no verificado; el dato de 921,7 M proviene de la model card.
- Repositorio con 88 descargas y 0 likes: ecosistema pequeño y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/py-model/NemoChonk-Nano-95B-A7B-DFlash2-MLX-Q8
- Modelo objetivo: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hermano Q4/Q8: https://huggingface.co/py-model/NemoChonk-Nano-95B-A7B-DFlash2-MLX-Q4
- Licencia: https://huggingface.co/py-model/NemoChonk-Nano-95B-A7B-DFlash2-MLX-Q8/blob/main/LICENSE.md
- PR de `mlx-serve` con soporte de libros de códigos cuantizados: https://github.com/ddalcu/mlx-serve/pull/1981
