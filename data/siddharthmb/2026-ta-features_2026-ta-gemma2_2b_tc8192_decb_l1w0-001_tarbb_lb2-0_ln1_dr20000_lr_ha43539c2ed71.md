# siddharthmb/2026.TA.features_2026.TA.gemma2_2b_tc8192_decb_l1w0.001_tarbb_lb2.0_ln1_dr20000_lr_ha43539c2ed71

## Resumen

Este repositorio no contiene un modelo de lenguaje generativo, sino una caché empaquetada de características (*feature cache*) de `circuit-tracer`, producida por el pipeline `analysis.features.collect`. Se asocia al modelo base `siddharthmb/2026.TA.gemma2_2b_tc8192_decb_l1w0.001_tarbb_lb2.0_ln1_dr20000_lr8e-04_bs4_sl14793860`, un adaptador de transcodificación entrenado sobre Gemma 2 2B, y almacena las activaciones de características necesarias para construir grafos de atribución y analizar circuitos internos.

El artefacto es relevante para investigadores de interpretabilidad mecanística: permite inspeccionar características individuales por su identificador de Cantor, servir ejemplos desde un visor interactivo y alimentar el constructor de grafos de atribución sin recalcular las activaciones. El repositorio ocupa 4,3 GB e incluye además un archivo `per_feature_json.tar.zst` con 181.192 JSON por característica en el formato antiguo del panel.

No es un modelo desplegable para inferencia de texto: la librería declarada es `circuit-tracer` y el pipeline y la licencia no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: artefacto de caché de características de `circuit-tracer` sobre un adaptador de transcodificación de Gemma 2 2B |
| Parametros totales | No disponible (el artefacto no es un modelo de pesos; el modelo base asociado es Gemma 2 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Caché empaquetada de `circuit-tracer` (`features/index.json.gz` y `features/layer_N.bin`) más archivo `per_feature_json.tar.zst` con 181.192 JSON por característica |

## Arquitectura y entrenamiento

El repositorio almacena la salida de `analysis.features.collect` sobre el adaptador `2026.TA.gemma2_2b_tc8192_decb_l1w0.001_tarbb_lb2.0_ln1_dr20000_lr8e-04_bs4_sl14793860`, que a su vez se apoya en Gemma 2 2B. El nombre del modelo base sugiere un transcodificador con `tc8192` características, `decb` (decoder bias) activado, `l1w0.001`, `tarbb_lb2.0`, `ln1`, `dr20000`, tasa de aprendizaje `8e-04`, tamaño de lote 4 y `sl14793860` pasos o muestras; estos parámetros no están documentados en la información disponible y deben tratarse como inferencia a partir del identificador.

La recolección cubrió 109.689.219 tokens en total, repartidos en dos dominios: 62.706.474 tokens de `fineweb` (a partir de `science-of-finetuning/fineweb-1m-sample`) y 46.982.745 tokens de `chat` (a partir de `siddharthmb/2026.transcoder-adapters.lmsys-chat-1m-splits`). El estado de la recolección figura como completo. No se documentan detalles de entrenamiento del adaptador subyacente (composición del dataset, RLHF/DPO, innovaciones de atención) en la información proporcionada.

## Capacidades

- Almacenamiento y servido de características de `circuit-tracer` para el adaptador de transcodificación asociado a Gemma 2 2B.
- Lectura de una característica individual por su identificador de Cantor mediante `load_circuit_tracer_feature_from_hub` y `cantor_pair(layer, idx)`.
- Suministro de ejemplos por nodo al visor iniciado con `python -m analysis.attribution.serve`, que transmite desde `features/index.json.gz` y `features/layer_N.bin`.
- Integración con el constructor de grafos de atribución (`python -m analysis.attribution.graphs.build_graphs`) mediante `--feature_data_path` (características del adaptador) o `--base_feature_data_path` (características base de GemmaScope).
- Panel de exploración de la colección completa (`python -m analysis.features.dashboard`) que lee `feature_metadata.json`, el almacén empaquetado `circuit_tracer_features/` y los archivos auxiliares de histogramas y anotaciones.
- No es un modelo de generación de texto: no ofrece generación, razonamiento, código, matemáticas, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Análisis de circuitos en Gemma 2 2B: usar el repositorio como `--feature_data_path` en `build_graphs` para construir grafos de atribución sobre prompts concretos sin recalcular activaciones, lo que acelera la experimentación con el adaptador de transcodificación.
- Comparación adaptador frente a base: pasar el mismo repositorio como `--base_feature_data_path` para contrastar las características de GemmaScope con las del adaptador y detectar qué características se reasignan tras el entrenamiento del transcodificador.
- Inspección interactiva de características: arrancar `analysis.attribution.serve` y explorar nodos del grafo, transmitiendo los ejemplos de cada característica desde `features/index.json.gz` y `features/layer_N.bin` para interpretar su significado.
- Estudio de dominios chat frente a fineweb: aprovechar los 46,9 M de tokens de chat y los 62,7 M de fineweb para comparar qué características se activan en diálogo conversacional frente a texto web y documentar diferencias de activación.
- Recuperación programática de características: integrar `load_circuit_tracer_feature_from_hub` en cuadernos de análisis para recuperar una característica por `cantor_pair(layer, idx)` y calcular estadísticas de activación o ejemplos representativos.
- Migración de formato heredado: extraer `per_feature_json.tar.zst` con `tar -I zstd -xf` para recuperar los 181.192 JSON por característica del panel antiguo y compararlos con el almacén empaquetado actual.
- Auditoría de interpretabilidad reproducible: fijar el repositorio como referencia versionada de una recolección completa (109,7 M de tokens) para reproducir grafos de atribución en publicaciones o revisiones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 4,3 GB en disco; se necesita espacio adicional para extraer `per_feature_json.tar.zst` (181.192 archivos JSON) y para el almacén empaquetado `circuit_tracer_features/`.
- La lectura de características individuales mediante `load_circuit_tracer_feature_from_hub` es ligera en memoria; el consumo dominante es el almacenamiento y la E/S de los archivos `features/layer_N.bin`.
- El visor (`analysis.attribution.serve`) y el panel (`analysis.features.dashboard`) se ejecutan en CPU; no se especifican requisitos de GPU en la información disponible.
- Para construir grafos de atribución puede ser necesario ejecutar el modelo base Gemma 2 2B y el adaptador asociado; no se documentan VRAM ni GPU recomendadas.
- No se documentan opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI, ni latencia o throughput estimados: el artefacto no es un modelo servible por esas vías.
- Entorno de ejecución observado en la model card: `uv run python -m ...` para el panel y `python -m analysis.attribution...` para el visor y la construcción de grafos.

## Comparativa con modelos similares

| Artefacto | Tipo | Tamano | Contenido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (`2026.TA.features_..._ha43539c2ed71`) | Caché de características de `circuit-tracer` | 4,3 GB | 109.689.219 tokens (fineweb + chat), 181.192 JSON heredados | No disponible | Hugging Face, 0 descargas, 0 likes |
| `siddharthmb/2026.TA.gemma2_2b_tc8192_decb_l1w0.001_tarbb_lb2.0_ln1_dr20000_lr8e-04_bs4_sl14793860` | Adaptador de transcodificación sobre Gemma 2 2B | No disponible | Pesos del adaptador | No disponible | Hugging Face |
| Características base de GemmaScope | Características de referencia del modelo base | No disponible | Características del modelo Gemma 2 2B | No disponible | Referenciadas en la model card como `--base_feature_data_path` |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría; los dos artefactos citados son entradas o referencias del propio pipeline, no modelos comparables en sentido estricto.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe usarse para generación de texto, razonamiento, código ni ninguna tarea de inferencia estándar.
- La licencia no está disponible; no puede asumirse uso comercial permitido. Además, el artefacto deriva de Gemma 2 2B, cuyos términos deben verificarse por separado.
- Los idiomas soportados no están declarados; los datos de recolección provienen de `fineweb-1m-sample` y `lmsys-chat-1m-splits`, con composición lingüística no documentada.
- El identificador del modelo base sugiere hiperparámetros concretos (`tc8192`, `l1w0.001`, `tarbb_lb2.0`, `ln1`, `dr20000`, `lr8e-04`, `bs4`, `sl14793860`) que no están confirmados en la documentación; no deben citarse como hechos verificados.
- El visor y el panel requieren un directorio de colección en el clúster (`feature_metadata.json`, `circuit_tracer_features/`, archivos auxiliares de histogramas y anotaciones); la model card indica que el panel lee ese directorio local, por lo que el flujo completo no es autocontenido en el repositorio.
- El repositorio tiene 0 descargas y 0 likes, y no se ha publicado documentación de validación ni benchmarks; su fiabilidad para reproducción externa no está contrastada.
- Los 181.192 JSON de `per_feature_json.tar.zst` corresponden al formato heredado del panel y están separados del almacén empaquetado actual; mezclar ambos formatos puede provocar inconsistencias si no se respeta la ruta esperada por cada herramienta.
- No se documentan sesgos, tasas de alucinación ni límites de contexto porque el artefacto no genera texto; cualquier afirmación al respecto sobre el modelo base subyacente queda fuera de la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/siddharthmb/2026.TA.features_2026.TA.gemma2_2b_tc8192_decb_l1w0.001_tarbb_lb2.0_ln1_dr20000_lr_ha43539c2ed71
- Modelo base (adaptador de transcodificación): https://huggingface.co/siddharthmb/2026.TA.gemma2_2b_tc8192_decb_l1w0.001_tarbb_lb2.0_ln1_dr20000_lr8e-04_bs4_sl14793860
- Dataset de chat: https://huggingface.co/datasets/siddharthmb/2026.transcoder-adapters.lmsys-chat-1m-splits
- Dataset de texto web: https://huggingface.co/datasets/science-of-finetuning/fineweb-1m-sample
- Configuración de recolección: `feature_collection_config.json` (incluido en el repositorio)
- Resultado de búsqueda web no relacionado con el modelo: https://learn.microsoft.com/en-us/azure/private-link/create-private-link-service-portal (descartado por no guardar relación con el artefacto)
