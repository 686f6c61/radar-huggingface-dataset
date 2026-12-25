# tungnguyenlam/cvaicity-m3

## Resumen
`tungnguyenlam/cvaicity-m3` no es un modelo de pesos, sino un repositorio de datos publicado en el Hub que contiene cachés de puntuaciones de reranking (archivos JSONL) generadas por el modelo Qwen3-VL-Reranker-2B sobre los top-10 candidatos por consulta. Lo desarrolla el usuario `tungnguyenlam` en el contexto del AI City Challenge, con el objetivo de que otros miembros del equipo reutilicen esas puntuaciones sin tener que volver a ejecutar la etapa de reranking.

Se trata de material auxiliar para un pipeline de recuperación y reranking multimodal: el repositorio ocupa 0,0 GB porque no contiene ningún archivo de pesos, únicamente cinco ficheros de puntuaciones correspondientes a distintos splits (val_syn_18x, UCC y PAB2026) y resoluciones (384 y 768 px). Por tanto, no tiene arquitectura, parámetros, ventana de contexto ni idiomas propios como modelo; esas características pertenecen al reranker subyacente.

Su relevancia actual es acotada y logística: permite reproducir evaluaciones de reranking (`scripts/eval_rerank.py`) y ahorrar cómputo, pero con restricciones de uso estrictas (solo investigación dentro del proyecto, sin uso comercial y sin redistribución). No hay descargas ni likes registrados y el repositorio se creó el 13 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de datos (cachés JSONL), no un modelo. El reranker empleado es Qwen3-VL-Reranker-2B |
| Parametros totales | No disponible (0,0 GB de contenido en el repositorio; sin pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en (etiqueta de idioma del repositorio) |
| Licencia | other (ACP: solo investigación, sin uso comercial, sin redistribución) |
| Formato de pesos | No disponible (no hay pesos; los datos son JSONL) |

Contenido del repositorio:

| Archivo | Split / configuracion |
|---|---|
| `rerank/val_syn_18x_ms768.jsonl` | val_syn_18x, 768 px |
| `rerank/ucc_ms384.jsonl` | UCC, 384 px |
| `rerank/ucc_ms768.jsonl` | UCC, 768 px |
| `rerank/pab2026_ms384.jsonl` | PAB2026 (test real), 384 px |
| `rerank/pab2026_ms768.jsonl` | PAB2026 (test real), 768 px |

## Arquitectura y entrenamiento
No existe arquitectura de modelo en este repositorio. Los datos se generaron con el script `scripts/rerank_stage2.py` de un proyecto mayor, que selecciona los top-10 candidatos por consulta y los puntúa usando el modelo Qwen3-VL-Reranker-2B listo para usar. No hay información sobre datos de entrenamiento, tokens procesados ni técnicas de ajuste, porque el repositorio no entrena ni distribuye un modelo.

Lo único relevante técnicamente es el esquema de los ficheros: cada línea de los JSONL es un objeto JSON que contiene el identificador de consulta y las puntuaciones de los top-10 candidatos reordenados, en el formato consumido directamente por `scripts/eval_rerank.py`. Se cubren dos resoluciones (384 px y 768 px) y tres configuraciones de datos, lo que permite comparar el efecto de la resolución en el reranking.

## Capacidades
- Almacenamiento y reutilización de puntuaciones de reranking para consultas multimodales de los splits val_syn_18x, UCC y PAB2026.
- Comparación entre resoluciones de 384 px y 768 px sobre los mismos conjuntos.
- Reproducción de evaluaciones de reranking sin volver a ejecutar el modelo.
- Descarga programática mediante `huggingface_hub.hf_hub_url` con `repo_type="model"`.
- No ofrece generación de texto, visión, tool calling, razonamiento agéntico ni capacidades multilingües propias; su idioma etiquetado es únicamente inglés.

## Casos de uso
- Reproducción de resultados de evaluación: cargar los JSONL con `scripts/eval_rerank.py` para obtener las métricas de reranking ya calculadas del equipo sin repetir la inferencia de Qwen3-VL-Reranker-2B.
- Comparativa de resoluciones: analizar `ucc_ms384.jsonl` frente a `ucc_ms768.jsonl` para cuantificar si 768 px mejora el ranking de candidatos respecto a 384 px.
- Depuración de pipelines de recuperación: inspeccionar las puntuaciones top-10 por consulta para localizar consultas donde el reranker no reordena correctamente.
- Ajuste de umbrales de selección: usar las puntuaciones almacenadas para calibrar un corte que reduzca falsos positivos antes de la etapa de respuesta.
- Análisis de generalización: contrastar el comportamiento sobre `val_syn_18x` (validación sintética) con el de `pab2026` (test real) sin coste de cómputo adicional.
- Onboarding de nuevos miembros del equipo: descargar un único JSONL desde el Hub con `hf_hub_url` y disponer de los datos de trabajo en minutos, sin acceso a GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM para inferencia: no aplica mientras solo se consuman los archivos JSONL; no se carga ningún peso.
- GPU recomendadas: ninguna para usar este repositorio. Si se quiere regenerar las puntuaciones con Qwen3-VL-Reranker-2B (modelo de 2B parámetros), haría falta una GPU con memoria suficiente para inferencia en precisión reducida; no se dispone de cifras exactas en la información proporcionada.
- GPU de consumo: el consumo de los ficheros JSONL es posible en cualquier máquina, incluida CPU, porque es E/S de texto.
- Despliegue: no aplica a este repositorio; se descarga vía `huggingface_hub` y se procesa con Python y `scripts/eval_rerank.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Contenido | Parametros | Contexto | Licencia | Uso comercial |
|---|---|---|---|---|---|
| `tungnguyenlam/cvaicity-m3` | Cachés JSONL de reranking (5 ficheros) | No aplica | No disponible | other (ACP) | No |
| Qwen3-VL-Reranker-2B | Pesos del modelo de reranking | 2B (según la model card) | No disponible | No disponible | No disponible en la información proporcionada |
| Repositorios de datos similares | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros repositorios comparables en la documentación consultada.

## Limitaciones y advertencias
- No es un modelo: no se puede usar para generar texto, hacer reranking de nuevas consultas ni atender peticiones en producción.
- Restricción de licencia: uso exclusivamente para investigación dentro de este proyecto; prohibido el uso comercial.
- Prohibida la redistribución de los archivos de puntuación o de predicciones derivadas del test, en todo o en parte.
- Adicionalmente aplican los términos de datos del AI City Challenge sobre las consultas subyacentes.
- Idioma etiquetado únicamente en inglés; no hay indicios de cobertura multilingüe.
- El repositorio no incluye los scripts (`rerank_stage2.py`, `eval_rerank.py`) referenciados en la model card, por lo que su uso depende de que el usuario los tenga por separado.
- Riesgo de alucinación: no aplica, al no haber generación de texto.
- El esquema exacto de cada línea JSONL no está documentado en el repositorio; solo se describe en la model card como "query id y top-10 puntuaciones".

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/tungnguyenlam/cvaicity-m3
- Descarga directa de ejemplo: https://huggingface.co/tungnguyenlam/cvaicity-m3/resolve/main/rerank/pab2026_ms768.jsonl
- Documentación de `hf_hub_url`: https://huggingface.co/docs/huggingface_hub/package_reference/file_download
- AI City Challenge: no se ha incluido en la información proporcionada un enlace oficial.
