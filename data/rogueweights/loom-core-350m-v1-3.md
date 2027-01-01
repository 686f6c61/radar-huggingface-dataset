# RogueWeights/Loom-Core-350M-v1.3

## Resumen

Loom-Core-350M-v1.3 es un checkpoint de investigación de 338,5 millones de parámetros desarrollado por RogueWeights. Implementa una arquitectura de transformer con bucle (*looped transformer*) denominada `LoomVResLoopV13Induct`, que combina un preludio de 2 capas, un núcleo iterativo de 4 capas que se repite *k* veces y una salida de 2 capas, alcanzando una profundidad efectiva de entre 12 y 68 capas. Está orientado a razonamiento algorítmico y multi-salto, fidelidad de copia y carga de "cartuchos de conocimiento" (*knowledge cartridges*) conmutables en caliente y sin deriva sobre el modelo base.

El modelo se sirve exclusivamente mediante MLX en Apple Silicon y emplea un mecanismo de parada adaptativa covariante (*covariant adaptive halting*) que le permite ajustar dinámicamente el número de iteraciones del bucle. La versión 1.3 es un *research archive checkpoint*: el propio autor la marca como superada por Loom-Core-350M-v1.5 y la mantiene pública para análisis cruzado de versiones con la herramienta `scry`. Su relevancia actual es, por tanto, fundamentalmente de investigación reproducible en torno a transformers con bucle, inducción esférica y cuantización geométrica, más que de despliegue en producción.

La distribución incluye pesos completos en FP32 (1,35 GB), una versión cuantizada a 4 bits `GeoQ4` (491,5 MB) y cuatro cartuchos FP32 plegados (14 MB cada uno), todo bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer (`LoomVResLoopV13Induct`): 2L preludio + 4L núcleo en bucle × k + 2L salida (12L–68L efectivas) |
| Parámetros totales | 338,5 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP32 (1,35 GB) y GeoQ4 4 bits (491,5 MB), con protección de salida y conciencia geométrica |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`weights_fp32.safetensors`), más `geoq4/*`, `cartridges/*`, `tokenizer.json` y `config.json` |

Datos adicionales de arquitectura: dimensión de modelo `d=1536`, 24 cabezas de consulta y 6 de clave/valor (GQA), tokenizador BPE de 32K, puerta Householder ortogonal por bloques que preserva `V0` con `n_blocks=2`, inducción esférica NoPE con ventana `w=3` y monotonía de bucle `w_mono=0.05`.

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucle de profundidad variable. Las dos capas de preludio procesan la entrada y el núcleo de cuatro capas se aplica repetidamente *k* veces, de modo que el número de capas efectivas oscila entre 12 y 68 según el valor de *k* (el model card muestra resultados entre `k=2` y `k=16`, con instrucción perfecta a partir de `k=3`). La puerta Householder ortogonal por bloques de tipo `V0`-preserving mantiene una rotación nula en el estado `V0` en la primera iteración (`0.00000` de deriva), y la inducción esférica con `w=3` opera sin codificación posicional (NoPE). La parada adaptativa covariante decide cuándo detener el bucle, lo que en la versión 1.3 reporta una velocidad un 72 % mayor que un bucle fijo en la configuración medida.

El entrenamiento se realizó desde cero con un presupuesto emparejado de 3,67B tokens frente a la versión 1.2 (mismo número de tokens para comparación directa). El model card no detalla la composición del dataset ni si hubo RLHF o DPO. La innovación destacable es el sistema de *knowledge cartridges*: módulos plegados en FP32 (14 MB cada uno) que se conmutan sin coste de FLOP en inferencia y con deriva cero sobre el modelo base; los cuatro incluidos son `tensor_math`, `mlx_pytorch`, `exp_design` y `bash_git_sql`.

## Capacidades

- Razonamiento multi-salto: 1, 2 y 3 saltos con 100 % de acierto en datos no vistos, y generalización fuera de distribución en saltos de 4 a 6.
- Fidelidad de copia: copia corta y copia 3× larga con 100 % de acierto estable hasta `k=16` (68 capas efectivas).
- Ejecución de trazas de código Python: trazas de 4 pasos y trazas fuera de distribución de 8 pasos.
- Razonamiento algorítmico en grupos de permutaciones: trazas disjuntas de `S_5` (P1 y P2).
- Carga en caliente de cartuchos de conocimiento sin reentrenamiento ni alteración de los pesos base.
- Auditoría estática `scry` por CPU sin GPU (recuento de cabezas muertas, salud del modelo).
- Parada adaptativa covariante con número variable de iteraciones del bucle.
- No se documentan capacidades de *tool calling*, agentes, visión, audio ni soporte multilingüe.

## Casos de uso

- Investigación en transformers con bucle: reproducir y auditar los experimentos de bucle, inducción esférica y ortogonalidad de la puerta Householder; la versión 1.2 como referencia emparejada está documentada con el mismo presupuesto de tokens.
- Análisis cruzado de versiones con `scry`: comparar salud estática (cabezas muertas, regulator `0.97034`, Split-RAM `31.0×`) entre v1.2, v1.3 y v1.5, ya que el checkpoint se conserva precisamente con ese fin.
- Validación de razonamiento multi-salto en entornos de laboratorio: usar las tasas reportadas (100 % en 1–3 saltos; 53,1 / 42,2 / 35,9 % en 4 / 5 / 6 saltos OOD) como línea base para nuevas variantes del núcleo en bucle.
- Prototipado de fidelidad de copia en Apple Silicon: servir con MLX el modelo `GeoQ4` y medir el mantenimiento de copia hasta 68 capas efectivas en un portátil con chip Apple.
- Evaluación del mecanismo de *knowledge cartridges*: probar los cuatro cartuchos plegados (`tensor_math`, `mlx_pytorch`, `exp_design`, `bash_git_sql`) para medir su utilidad como especializaciones conmutables sin coste de FLOP.
- Estudio de parada adaptativa: comparar el coste por token con `k` fijo frente a parada covariante, con el dato de referencia de 157,1 tok/s frente a 113,5 tok/s en la configuración del autor.
- Docencia y auditoría estática de modelos pequeños: ejecutar la verificación de `scry-watch --once` en CPU en cualquier sistema operativo, sin GPU.

## Benchmarks y rendimiento

Resultados publicados en el model card, emparejados a 3,67B tokens frente a Loom-Core-350M-v1.2:

| Métrica | v1.2 (mejor) | v1.3 | Ganancia |
|---|---:|---:|---|
| Razonamiento 1 / 2 / 3 saltos (no visto) | 100 / 100 / 100 % (`k=4`) | 100 / 100 / 100 % (`k=3..16`) | Bucle perfecto una iteración antes |
| 4 / 5 / 6 saltos OOD zero-shot | 51,6 / 37,5 / ~30 % | 53,1 / 42,2 / 35,9 % | +6,2 / +4,7 pp a `k=16` |
| Copia corta / 3× larga (`k=2..16`) | 100 / 100 % | 100 / 100 % | Plano hasta 68 capas efectivas |
| Trazas Python de 4 pasos / 8 pasos OOD | 53,1 / 29,7 % | 60,9 / 32,8 % | +7,8 / +4,7 pp |
| Trazas de permutaciones disjuntas `S_5` (P1 / P2) | 15,6 / 9,4 % | 21,9 / 12,5 % | +40 % / +33 % |
| Deriva rotacional de `V0` en bucle 1 | 0,36–0,40 | 0,00000 | Exacta |
| Salud estática `scry` | 0 / 192 cabezas muertas | 0 / 192 cabezas muertas | `31,0×` Split-RAM · regulator `0.97034` |
| Throughput en Apple Silicon (`GeoQ4`) | — | 157,1 tok/s (`k=4`) | 113,5 tok/s con parada covariante (1,72×) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en FP32: 1,35 GB de pesos; en `GeoQ4` (4 bits): 491,5 MB, más 14 MB por cartucho cargado.
- Inferencia en vivo exclusivamente en Apple Silicon con MLX; no se documenta soporte de GPU CUDA.
- Verificación estática `scry` y auditoría en CPU en cualquier sistema operativo (`scry-watch --once`), sin GPU.
- Tamaño compatible con memora unificada de Apple Silicon de gama básica; no se especifican modelos concretos de chip.
- Despliegue mediante `rogueweights/scry` (v0.6.0+) y `rogueweights/loom` (v0.7.0+); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Throughput reportado: 157,1 tok/s con `GeoQ4` en `k=4`, frente a 113,5 tok/s con parada covariante. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Notas |
|---|---:|---|---|---|---|
| Loom-Core-350M-v1.3 | 338,5 M | No disponible | Apache 2.0 | Apple Silicon (MLX) | Checkpoint de archivo, superado por v1.5 |
| Loom-Core-350M-v1.5 | No disponible | No disponible | No disponible | No disponible | Versión recomendada por el autor para uso real |
| Loom-Core-350M-v1.2 | 350 M (nominal) | No disponible | No disponible | Apple Silicon (MLX) | Base de comparación emparejada a 3,67B tokens |

No se dispone de datos para comparar con modelos de la misma familia fuera del linaje Loom.

## Limitaciones y advertencias

- El checkpoint es de archivo de investigación y está superado por Loom-Core-350M-v1.5; el autor desaconseja su uso para chat, servicio, cartuchos o visión.
- Escala base de 338,5 M: diseñado para razonamiento algorítmico, multi-salto y fidelidad de copia, no para recuerdo enciclopédico amplio.
- La generalización fuera de distribución cae con los saltos: 53,1 % en 4 saltos, 42,2 % en 5 y 35,9 % en 6; el rendimiento en trazas de permutaciones `S_5` es bajo (21,9 % y 12,5 %).
- Inferencia en vivo restringida a Apple Silicon con MLX; no hay soporte documentado para GPU NVIDIA ni para runtimes estándar.
- No se documentan idiomas soportados, longitud de contexto, sesgos ni riesgos de alucinación.
- El model card no detalla la composición del dataset ni si hubo alineación con RLHF o DPO.
- Licencia Apache 2.0: uso comercial permitido, pero el estado de archivo y el escaso uso real (41 descargas, 1 like) limitan la validación en producción.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/RogueWeights/Loom-Core-350M-v1.3
- Versión recomendada: https://huggingface.co/RogueWeights/Loom-Core-350M-v1.5
- Scanner y runtime `scry`: https://github.com/rogueweights/scry
- Runtime `loom`: https://github.com/rogueweights/loom
- Sitio del autor: https://rogueweights.com
