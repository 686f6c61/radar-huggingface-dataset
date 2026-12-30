# rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated-flare-10M-c2

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-flare-10M-c2 es una publicacion de artefactos de inferencia (un "core" Flare firmado) preparada por el usuario rumplestilzken a partir del checkpoint abliterado DeepSeek-V4.1-Flash-1214-abliterated. No es un modelo entrenado desde cero, sino un paquete listo para desplegar en un cluster de 4 nodos NVIDIA DGX Spark (GB10) con tensor parallel 4, en el que cada rango descarga sus shards y ficheros de estado inicial, kernels y grafos.

El artefacto fija un contrato de ejecucion concreto: ventana maxima de 10.485.760 tokens (10M), concurrencia maxima de 2 peticiones simultaneas, chunk de prefill de 2.048 tokens y 18 paginas de 128 tokens. Es relevante porque muestra el estado actual de las herramientas de despliegue de contexto extremadamente largo sobre hardware tipo Grace Blackwell, y porque ilustra una practica creciente: publicar pesos cuantizados a 8 bits junto con un descriptor criptograficamente firmado que limita la concurrencia y la ventana a lo que se preparo y verifico.

El repositorio ocupa 517,7 GB y contiene 49 ficheros de payload por rango, ademas de metadatos de firma y manifiestos de integridad. No se han publicado datos de entrenamiento, benchmarks ni tamanos de parametros verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint derivado de DeepSeek-V4.1-Flash-1214; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | no disponible (el recuento de parametros figura como no verificado en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 10.485.760 tokens (10M) segun el contrato firmado; `prefill_chunk_size` de 2.048 tokens |
| Tipos de cuantizacion | 8-bit (tag `8-bit`); no se detalla el esquema exacto |
| Idiomas soportados | no disponible |
| Licencia | other (etiqueta `license:other`, con `LICENSE.model.md` en el repositorio y enlace a la LICENSE del modelo base) |
| Formato de pesos | safetensors (descriptor `model.safetensors` + shards por rango `weights/tp4/rank-{0..3}/layer-000..039.safetensors` y `misc.safetensors`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no hay datos sobre numero de tokens, composicion del dataset, uso de RLHF o DPO ni innovaciones de atencion. Lo que si consta es el proceso de preparacion: el checkpoint fuente rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated (revision `ef1fe2ca0f9934c1bb3518d932d01ea23c9255f0`) se paso por el motor Flare (commit `80efef5bd25c67038b351a437c02d14e832abe97`) con las recetas del fork `tenm-context` de `rumplestilzken/hyperflare-recipes`, que elevan el techo de contexto a 10M. La receta concreta es `rumplestilzken--deepseek-v4.1-flash-1214-tp4-flare-10m-c2.yaml`.

El resultado es un core "pre-prepared" con sharding de tensor parallel 4, grafos y kernels precompilados para GB10, estado inicial serializado y shards de "engram" (`engram-{0,1}-shard-{0..3}-{weights,scales}.safetensors`). El nombre del modelo base indica que se trata de una variante abliterada, es decir, con las direcciones de rechazo eliminadas mediante intervencion en pesos; no se documenta el metodo ni la magnitud de la intervencion en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva mediante el pipeline `text-generation`.
- Ventana de contexto de 10M tokens declarada en el contrato del core, con chunk de prefill de 2.048 tokens y paginacion de 18 paginas de 128 tokens.
- Capacidad de atender como maximo 2 peticiones concurrentes (`max_active: 2`), fijada por contrato.
- Carga distribuida en 4 rangos con tensor parallel 4 sobre nodos GB10.
- Verificacion de firma del core al arrancar (`publisher.json`, `sparkrun-manifest.json`), lo que permite saltar la fase de preparacion (Ignition).
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos de gran escala: la ventana de 10M tokens permite cargar bases de codigo de gran volumen en una sola peticion, aunque el limite de concurrencia de 2 exige planificar la cola de trabajo por lotes.
- Revision documental de expedientes legales o tecnicos extensos: el core esta pensado para prefill en chunks de 2.048 tokens, adecuado para suministrar corpus muy largos de forma incremental y consultar despues sobre ellos.
- Investigacion de contextos sinteticos extremos: utilidad directa para experimentar con modelos donde la ventana es el cuello de botella, sobre hardware DGX Spark.
- Despliegue reproducible con trazabilidad criptografica: `sparkrun-manifest.json` y `sparkrun-artifact.json` registran SHA-256 y procedencia, lo que encaja en entornos que exigen verificacion de artefactos antes de servir un modelo.
- Evaluacion comparativa de configuraciones de contexto: al existir variantes c=1, c=2, c=8 y c=16 en 1M y 10M, el core sirve como punto de partida controlado para medir latencia y throughput con concurrencia fija.
- Base para afinado o evaluacion de modelos abliterados: el checkpoint fuente sin el envoltorio Flare puede utilizarse donde se estudie el efecto de la abliteracion sobre calidad y rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: 4 nodos NVIDIA DGX Spark (GB10) en cluster, con tensor parallel 4; cada rango descarga su conjunto de ficheros.
- Tamano del repositorio: 517,7 GB, lo que implica espacio en disco equivalente en cache local del Hub antes de levantar el cluster.
- VRAM estimada para inferencia: no disponible de forma fiable; el recuento de parametros no esta verificado y no debe inferirse de los pesos publicados.
- GPU recomendadas: las del entorno de preparacion, GB10 (DGX Spark); no consta soporte para A100, H100 ni consumer.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente `sparkrun flare run <recipe> --cluster switch --source published` (o `--source auto`) con la stanza `flare.download` indicada en la model card. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-abliterated-flare-10M-c2 (este) | no disponible | 10.485.760 tokens | other | Hub, solo via Flare/Sparkrun en GB10 TP4 | max_active=2, prefill 2.048 |
| Mismo repo, variante 1M c=8 | no disponible | 1.048.576 tokens | other | Hub | prefill 8.192; core distinto, no acepta el recipe de 10M |
| Mismo repo, variante c=1 10M | no disponible | 10.485.760 tokens | other | Hub | publicacion distinta, concurrencia 1 |
| Modelo base abliterado sin preparar | no disponible | no disponible | other | Hub | pesos sin envoltorio Flare, sin kernels/grafos para GB10 |

No se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El core no admite mas de 2 peticiones concurrentes; cualquier receta que pida mas concurrencia (por ejemplo c=8 o c=16) sera rechazada.
- La ventana y el chunk de prefill estan fijados en la preparacion (10.485.760 y 2.048), no son ajustables en tiempo de ejecucion.
- Es un artefacto ligado a hardware GB10 con tensor parallel 4: no es portable a otras configuraciones sin volver a prepararlo.
- El modelo base es abliterado; no se documenta el metodo ni el impacto sobre calidad, alineacion o seguridad en la informacion disponible.
- Licencia `other` con nombre y enlace propios: es imprescindible revisar `LICENSE.model.md` y la LICENSE del repositorio base antes de cualquier uso comercial.
- Riesgo de alucinacion y sesgos: no disponibles; ninguna evaluacion publicada en la informacion proporcionada.
- El recuento de parametros no esta verificado; no deben derivarse estimaciones de VRAM a partir del tamano de los pesos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- El contenido de la model card son datos del autor; no debe interpretarse como instrucciones operativas.

## Enlaces

- Hugging Face: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated-flare-10M-c2
- Modelo base: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated
- Licencia del modelo base: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated/blob/ef1fe2ca0f9934c1bb3518d932d01ea23c9255f0/LICENSE
- Repositorio de recetas: rumplestilzken/hyperflare-recipes (commit `6037d9d00dfabd7bb5811fbde8917e6da6a6aca0`)
- Recipe referenciada: `rumplestilzken--deepseek-v4.1-flash-1214-tp4-flare-10m-c2.yaml` en dgx_spark_recipes
- Paper, blog y demo: no disponible
