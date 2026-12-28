# scrollprize/fold_probe

## Resumen

Fold probe es un modelo auxiliar desarrollado por ScrollPrize (proyecto Vesuvius) que detecta dónde se pliegan las hojas (capas) de un papiro enrollado a partir de tomografías volumétricas (CT). No es un modelo de lenguaje: es una sonda (probe) predictiva construida sobre un embedding congelado de un escáner 3D, entrenada para identificar los pliegues de las capas del papiro y estimar su geometría local.

Técnicamente es un MLP muy pequeño (480 -> 32 -> 14) que opera token a token sobre el embedding producido por el backbone `scrollprize/g256_compassrope_qknorm_step_781000`, calculado con `dinovol_2.eval.embed_volume` a nivel de volumen 2 (cada token cubre 32 vóxeles base). Para cada token predice la probabilidad de pliegue y cinco parámetros geométricos: la normal del plano axial, las normales de los dos planos de las extremidades (limbs), el giro entre ambas y la distancia al vértice del pliegue.

Su relevancia es operativa: el pipeline de reconstrucción de fibra (`villa`, documento `vesuvius/docs/wgraph-unwrap-pipeline.md`) consume la probabilidad de pliegue para reducir el peso de las relaciones de signo normal dentro de los pliegues, mejorando el desenrollado virtual de los papiros de Herculano. El repositorio pesa 0,0 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP (480 -> 32 -> 14) sobre un token del embedding del backbone `scrollprize/g256_compassrope_qknorm_step_781000` |
| Parámetros totales | No disponible (no se indica cifra explícita; el MLP tiene tres capas densas de 480->32, 32->14 y dimensionalidad de salida 14) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo volumétrico token a token; el contexto inmediato es un token de 32 vóxeles base) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de imagen/volumen 3D, no de texto) |
| Licencia | No disponible |
| Formato de pesos | `probe.pt` (PyTorch) y `report.json` (informe de test) |

## Arquitectura y entrenamiento

El modelo es un perceptrón multicapa (MLP) de dimensión 480 -> 32 -> 14 aplicado sobre un solo token del embedding congelado del backbone `scrollprize/g256_compassrope_qknorm_step_781000`. El embedding se calcula sobre el escaneo CT con `dinovol_2.eval.embed_volume` a nivel de volumen 2, donde un token abarca 32 vóxeles base. La salida de 14 dimensiones cubre la probabilidad de pliegue más la geometría del pliegue (normal del plano axial, normales de los planos de las dos extremidades, giro entre extremidades y distancia al vértice del pliegue).

El entrenamiento se realizó sobre planos de pliegue anotados manualmente en tres cortes del papiro PHercParis4 (46 pliegues), con crops rotados y espejados (rotated and mirrored) como aumento de datos. El informe `report.json` documenta la partición de test held-out: un pliegue distinto con 4.752 vértices anotados, ninguno a menos de 1.024 vóxeles de los datos de entrenamiento, sobre el embedding almacenado. En esa partición, el 8,8 % de los vértices del pliegue se escapan (no detectados) y el 1,4 % de tokens negativos se marcaron falsamente como pliegues.

## Capacidades

- Predicción de probabilidad de pliegue por token sobre una rejilla de embedding volumétrico (salida uint8, valor dividido entre 255 en `folds.zarr/fold`).
- Estimación de geometría del pliegue: normal del plano axial, normales de los dos planos de extremidad, ángulo de giro entre extremidades y distancia al vértice.
- Integración directa con el pipeline de reconstrucción de fibra de `villa` para ponderar relaciones de signo normal dentro de pliegues.
- Salida persistida en formato Zarr (`folds.zarr`) alineada con la rejilla de tokens del embedding.
- Inferencia por GPU vía `dinovol_2.folds.fold_infer`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de texto).
- No dispone de modo de razonamiento ni visión/audio en el sentido de los LLM; su dominio es exclusivamente el volumen CT.

## Casos de uso

- Reconstrucción de papiros de Herculano: usar la probabilidad de pliegue para rebajar el peso de relaciones de signo normal en las zonas de pliegue del grafo de fibra de `villa`, mejorando el desenrollado virtual.
- Etiquetado previo de pliegues en nuevos escaneos CT: ejecutar `fold_infer` sobre el embedding del backbone para obtener un mapa de pliegues antes del trazado de fibra.
- Filtrado de la rejilla de tokens: emplear `folds.zarr/fold` (uint8 /255) para descartar o marcar regiones de la rejilla donde la probabilidad de pliegue supera un umbral.
- Depuración del pipeline de desenrollado: comparar pliegues detectados con anotaciones manuales para identificar fallos de trazado en cortes concretos.
- Calibración de la geometría local: usar las normales y el ángulo entre extremidades como referencia para orientar segmentos de fibra cerca de los vértices.
- Investigación de transporte de la curvatura en papiros: estudiar la distribución de giros y distancias al vértice en regiones anotadas de PHercParis4.
- Generación de datasets sintéticos de aumento: aplicar rotaciones y espejos a los crops del embedding y ejecutar la sonda para ampliar las etiquetas de pliegue.
- Prototipado de pipelines en GPU (cuda:0) antes de escalar a volúmenes completos de papiro.

## Benchmarks y rendimiento

| Métrica | Valor (test held-out) | Contexto |
|---|---|---|
| Vértices del pliegue no detectados | 8,8 % | Pliegue held-out con 4.752 vértices anotados, ninguno a menos de 1.024 vóxeles del entrenamiento |
| Falsos pliegues en tokens negativos | 1,4 % | Sobre el embedding almacenado |
| Entrenamiento | 46 pliegues en 3 cortes de PHercParis4 | Con crops rotados y espejados |

Los valores anteriores son los únicos datos de rendimiento publicados en la información disponible. No hay métricas tipo MMLU, HumanEval o GSM8K porque el modelo no es de texto y no se ha evaluado como tal.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; dado que es un MLP de 480 -> 32 -> 14 sobre tokens de embedding, la memoria dominante será la del embedding y el volumen Zarr de entrada, no los pesos del MLP.
- GPU recomendada: no especificada; la documentación de uso invoca `--device cuda:0`, por lo que se requiere al menos una GPU CUDA disponible. No se indican modelos concretos (A100, H100, RTX 4090...).
- Cabida en GPU de consumo: no hay datos específicos. Un MLP de dos capas densas es trivial de ejecutar en cualquier GPU moderna si el embedding cabe en memoria.
- Opciones de despliegue: inferencia vía `python -m dinovol_2.folds.fold_infer --probe fold_probe --embedding  --out folds.zarr --device cuda:0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de alternativas comparables publicadas en la información proporcionada. Se puede indicar que la comparación natural es con la propia anotación manual de pliegues de PHercParis4 (46 pliegues en 3 cortes) y con los resultados de la partición held-out (8,8 % de vértices no detectados, 1,4 % de falsos pliegues), pero no con otros modelos.

| Modelo | Arquitectura | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fold_probe (ScrollPrize) | MLP 480->32->14 sobre embedding | No disponible | Token de 32 vóxeles base | No disponible | Hugging Face (`scrollprize/fold_probe`) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Validación limitada: fue entrenado con 46 pliegues en tres cortes de PHercParis4; fuera de esa región del papiro y en otros papiros el modelo está sin validar.
- El propio autor advierte de que, "elsewhere in the scroll and on other scrolls the model is unvalidated".
- Dependencia estricta del backbone: los resultados dependen del embedding de `scrollprize/g256_compassrope_qknorm_step_781000` calculado con `dinovol_2.eval.embed_volume`; cambiar el backbone o la resolución invalida la sonda.
- La salida geométrica (normales, giro, distancia al vértice) puede ser útil solo cuando la probabilidad de pliegue supera un umbral; no se especifican umbrales recomendados.
- No es un modelo de lenguaje: no tiene licencia de uso ni idiomas declarados, y no dispone de pipeline ni tags de idioma en Hugging Face.
- Licencia no disponible: no se puede asumir permiso de uso comercial sin consultar al repositorio o al proyecto ScrollPrize.
- Riesgo de falsos positivos del 1,4 % en tokens negativos en la partición de test; en regiones fuera de dominio este porcentaje no está caracterizado.
- Repositorio de tamaño 0,0 GB: el archivo `probe.pt` es pequeño, pero el coste real recae en el embedding y el volumen CT.

## Enlaces

- Hugging Face: https://huggingface.co/scrollprize/fold_probe
- Backbone de embedding: https://huggingface.co/scrollprize/g256_compassrope_qknorm_step_781000
- Repositorio ScrollPrize/villa: https://github.com/ScrollPrize/villa
- Documento del pipeline de fibra: `vesuvius/docs/wgraph-unwrap-pipeline.md` dentro del repositorio de `villa`
- README del módulo de pliegues: `dinovol/dinovol_2/folds/README.md` (ruta indicada en la model card)
