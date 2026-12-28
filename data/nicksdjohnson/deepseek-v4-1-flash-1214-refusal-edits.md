# nicksdjohnson/DeepSeek-V4.1-Flash-1214-refusal-edits

## Resumen

Repositorio de ediciones de rechazo (DSEDIT) para el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario nicksdjohnson. No contiene pesos del modelo: incluye dos ficheros de correcciones de bajo rango que una receta de despliegue (4× DGX Spark) aplica en tiempo de ejecución, por petición, sobre los pesos originales del checkpoint fijado en la revisión `8108c1f4`.

El propósito es ofrecer variantes de comportamiento del mismo modelo sin duplicar el checkpoint completo: una variante "abliterada" (denominada `ablit`) derivada de `mrfakename/DeepSeek-V4.1-Flash-1214-abliterated` y otra "derisked" derivada de `Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8`. La selección de variante se realiza mediante el nombre de modelo solicitado (`…-stock`, `…-ablit`, `…-derisked`).

Es relevante para desarrolladores que evalúan modelos ajustados en comportamiento de rechazo sin querer gestionar múltiples checkpoints de gran tamaño: el coste de almacenamiento es de 42 KB y 2,1 MB frente a decenas o cientos de GB de pesos, y las ediciones son verificables mediante hashes SHA-256 y FNV-1a registrados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo completo; ediciones de bajo rango sobre proyecciones del transformer base (atención y FFN con expertos compartidos) |
| Parametros totales | No aplica a las ediciones (ficheros de 42.104 y 2.144.288 bytes). No disponible para el modelo base |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (las ediciones se aplican en el motor de inferencia sobre los pesos existentes) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Ediciones en formato DSEDIT v1 (ficheros `.dsedit`); sin pesos del modelo en el repositorio |

## Arquitectura y entrenamiento

Las ediciones son correcciones de bajo rango aplicadas a la salida de determinadas proyecciones de las capas del modelo base. La edición `ablit-mrfakename-3c7192a4.dsedit` aplica la transformación `y -= s·Q(Qᵀy)` sobre `layers.N.attn.wo_b` y `layers.N.ffn.shared_experts.w2` para N = 0..39, con Q de dimensiones 5120×2 y escala s = 1,6; se obtiene convirtiendo el fichero `abliteration-edit.npz` publicado por `mrfakename/DeepSeek-V4.1-Flash-1214-abliterated` en la revisión `3c7192a4`.

La edición `derisked-blackfrost-492de513.dsedit` aplica `y += σ·u(vᵀx)` sobre `layers.N.attn.wo_b` para N = 14..37, con un término de rango 1 por capa que aproxima el cambio introducido por `Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8` respecto al checkpoint original en la revisión `492de513`. Los metadatos JSON de cada fichero registran fuente, revisión, herramienta e hashes de entrada. La receta que los consume fija la revisión del repositorio y verifica cada fichero contra `tools/edits/data/SHA256SUMS`. No se indica entrenamiento adicional por SFT, RLHF ni DPO; son transformaciones derivadas de terceros y del propio autor.

## Capacidades

- Procedimiento de ablación de rechazo sobre proyecciones de atención y FFN mediante ediciones de bajo rango en tiempo de ejecución.
- Aplicación de ediciones por petición, seleccionando variante por nombre de modelo (`…-stock`, `…-ablit`, `…-derisked`).
- Verificación de integridad criptográfica (SHA-256 y digest FNV-1a) de cada fichero de edición.
- Reproducibilidad documentada: `convert_ablit.py` reproduce el fichero ablit byte a byte; `derive_derisked.py` usa una semilla fija (los vectores pueden diferir en los últimos bits f32 según la implementación BLAS).
- No se documentan capacidades de generación, razonamiento, código, multimodalidad, tool calling ni agentes propias en la información disponible; dependen íntegramente del modelo base, del que no se aportan especificaciones.

## Casos de uso

- Despliegue de variantes de comportamiento del mismo modelo sin duplicar pesos: sirve para comparar en producción cómo cambia la tasa de rechazo de un modelo contemporáneo sin almacenar y servir checkpoints completos adicionales.
- Recetas de evaluación en clústeres de 4× DGX Spark: la receta referenciada incorpora las ediciones en el propio flujo de arranque, de modo que las variantes están disponibles en el mismo despliegue multipropósito.
- Auditoría de cambios de comportamiento entre checkpoints: los metadatos de cada `.dsedit` permiten rastrear qué modelo de origen, revisión y herramienta generaron cada edición, útil en la cadena de custodia de modelos derivados.
- Integraciones de transporte y verificación: los hashes SHA-256 y FNV-1a permiten validar las ediciones antes de aplicarlas en un pipeline de inferencia, reduciendo el riesgo de aplicar pesos corruptos.
- Investigación sobre edición de comportamiento de LLM: los ficheros son ejemplos pequeñas de ediciones de bajo rango y sirven como punto de partida para estudiar el efecto de ablaciones en proyecciones concretas.
- Despliegues con restricciones de almacenamiento: frente a checkpoints completos de decenas de GB, estos ficheros de 42 KB y 2,1 MB permiten llevar variantes de comportamiento a entornos limitados, siempre que el motor soporte el formato DSEDIT v1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; las ediciones no son un modelo y no tienen un consumo propio que se pueda estimar. El consumo real lo determina el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, cuyos requisitos no se especifican aquí.
- GPU recomendadas: la documentación apunta a un despliegue sobre 4× DGX Spark; no se detallan requerimientos adicionales.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: motor de inferencia compatible con el formato DSEDIT v1 y la receta `DeepSeek-V4.1-Flash-1214-4x-DGX-Sparks`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 refusal edits | No aplica (ediciones de 42 KB y 2,1 MB) | No disponible | No disponible | MIT | 0 descargas, 0 likes |
| mrfakename/DeepSeek-V4.1-Flash-1214-abliterated | No disponible | No disponible | No disponible | No disponible | Modelo fuente del fichero ablit |
| Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | No disponible | No disponible | No disponible | No disponible | Modelo fuente del fichero derisked |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible | No disponible | Modelo base, revisión `8108c1f4` |

No se dispone de más datos cuantitativos para una comparación detallada.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo; solo es útil junto al checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214` en la revisión `8108c1f4` y a un motor de inferencia que implemente DSEDIT v1.
- La variante `derisked` es una aproximación de rango 1 por capa del cambio del modelo DERISKED-FP8, no una réplica exacta; su efecto puede diferir del original.
- `derive_derisked.py` puede producir diferencias en los últimos bits f32 según la biblioteca BLAS utilizada.
- Las ediciones modifican el comportamiento del modelo, incluida la probabilidad de emitir contenido que el modelo base rechaza; el usuario asume la responsabilidad de su uso en producción y debe evaluar antes de desplegar.
- La ficha registra 0 descargas y 0 likes, sin información de validación externa; no consta que las variantes hayan sido evaluadas por terceros.
- Los datos del modelo base (parámetros, contexto, idiomas, benchmarks) no se proporcionan en la información disponible y no deben asumirse a partir de esta ficha.
- La licencia de las ediciones es MIT, en línea con los modelos de origen declarados como MIT; el uso comercial debería acompañarse de una verificación independiente de la licencia del modelo base y de las condiciones de los modelos derivados.

## Enlaces

- Repositorio de las ediciones: https://huggingface.co/nicksdjohnson/DeepSeek-V4.1-Flash-1214-refusal-edits
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio fuente de la variante ablit: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1214-abliterated
- Repositorio fuente de la variante derisked: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Receta de despliegue 4× DGX Spark: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-4x-DGX-Sparks
- Herramientas y documentación de las ediciones: ruta `ds41f-4xgx10-switchless/tools/edits/` y `docs/refusal-edits.md` dentro del repositorio de la receta
