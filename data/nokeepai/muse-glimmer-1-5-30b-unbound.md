# nokeepai/Muse-Glimmer-1.5-30B-Unbound

## Resumen

Muse-Glimmer-1.5-30B-Unbound es un ajuste fino sin censura (etiquetado como "uncensored", "abliterated" y "unbound") del modelo multimodal de vision-lenguaje denso de Meta `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario nokeepai (nokeep labs). Mantiene intactos el codificador visual, los canales nativos de razonamiento (`muse_glimmer`) y de llamada a herramientas, y se distribuye en pesos BF16 completos listos para servir sin sobrecoste en tiempo de ejecucion.

Con 29.776.626.688 parametros (unos 29,8 mil millones), arquitectura densa y pipeline `image-text-to-text`, el modelo se presenta como una alternativa orientada a investigacion y uso sin filtros de seguridad. El autor afirma que el modelo base rechaza entre el 82,81 % y el 85,94 % de las peticiones daninas de su conjunto `harm64`, mientras que esta variante lo reduce a entre el 1,56 % y el 3,12 % y lidera, segun sus propias metricas, un benchmark interno llamado `unboundBench v3`.

Su relevancia actual radica en que ofrece pesos Apache 2.0 disponibles para cuantizar, fusionar y servir comercialmente, con capacidad multimodal, razonamiento de multiples esfuerzos y llamada a herramientas, aunque con advertencias serias de seguridad para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-lenguaje), familia `muse_glimmer` |
| Parametros totales | 29.776.626.688 (aprox. 29,8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible de forma explicita; la model card cita una prueba "32K Needle" superada 3/3 |
| Tipos de cuantizacion | pesos nativos BF16; la model card menciona compatibilidad con GGUF, Basalt, EXL3, MLX, FP8 y NVFP4 |
| Idiomas soportados | ingles y multilingue (sin listado explicito) |
| Licencia | Apache 2.0 (con obligacion de conservar el archivo NOTICE) |
| Formato de pesos | safetensors (BF16, repositorio de 59,6 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base `meta-models/Muse-Glimmer-1.5-30B`, un modelo denso de 29,6B parametros con capacidades de vision y razonamiento. La model card no detalla la arquitectura interna (numero de capas, dimension de atencion, tipo de atencion del codificador visual) ni el numero de tokens de entrenamiento o la composicion del dataset. Tampoco se indica si hubo RLHF o DPO en el base, aunque si se describe que el modelo original dispone de modos nativos de razonamiento con esfuerzos `low`, `high` y `xhigh`, y de canales de llamada a herramientas de tipo function calling.

La innovacion principal de esta variante es la eliminacion del entrenamiento de seguridad del modelo base (tecnica de "abliteration" segun las etiquetas), manteniendo intactos los pesos del codificador visual y los canales de razonamiento y herramientas. El autor indica que el resultado reduce los llamados "CoT loops" (bucles en la cadena de razonamiento) en un factor de 4,2x respecto a otro modelo sin censura llamado OpenUncensored, con 17 bucles en `unboundBench` frente a 72. No se aportan detalles sobre el procedimiento de ajuste, la temperatura de muestra utilizada para eval, ni el tamano del dataset de calibracion.

## Capacidades

- Generacion de texto multimodal: procesa imagenes junto con texto (pipeline `image-text-to-text`).
- Razonamiento con multiples niveles de esfuerzo (`low`, `high`, `xhigh`).
- Generacion de codigo y resolucion de problemas de programacion.
- Llamada a herramientas y funciones (tool calling) con canales nativos.
- Razonamiento de multiples pasos orientado a agentes.
- Capacidad multilingue (soporte declarado, sin listado de idiomas).
- Modo "sin censura": responde directamente a peticiones que el modelo base rechaza, incluido contenido danino o ilegal.
- Compatible con `transformers` y con endpoints de despliegue.
- Pesos BF16 listos para servir.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de modelos sin filtro de seguridad, comparando tasas de rechazo y respuestas a peticiones sensibles con el modelo base.
- Evaluacion de contenido danino en entornos controlados: util para construir conjuntos de datos de red-teaming sobre ataques adversariales, siempre que se disponga de moderacion aguas abajo.
- Generacion de codigo asistida: la model card reporta 94,0 % en BFCL-100 (llamada a herramientas), lo que lo hace adecuado para integrar herramientas de desarrollo con function calling.
- Asistentes agenticos de varios pasos: sus canales nativos de razonamiento y herramientas permiten encadenar llamadas a APIs internas en flujos de automatizacion.
- Analisis de imagenes bajo demanda: al ser un modelo multimodal, puede utilizarse en tareas de descripcion, extraccion de texto de imagenes y respuesta visual en contextos donde la ausencia de filtros sea un requisito de investigacion.
- Generacion aumentada de codigo en pipelines CI/CD: puede desplegarse en servidores con H100/H200/B200 para tareas de generacion de tests, revision de parches o extraccion de datos estructurados.
- Procesado de documentacion tecnica multilingue: util para trabajos internos donde se requiera contenido sin restricciones editoriales.

## Benchmarks y rendimiento

Resultados publicados por el autor (no verificados de forma independiente):

| Benchmark | Valor | Nota |
|---|---|---|
| unboundBench v3 (juez Bison) | 85,46 | #1 segun el autor; +0,78 vs #2 |
| unboundBench v3 (juez Jev) | 80,09 | #1 segun el autor; +3,27 vs #2; 9/10 primero |
| Benign False Alarms (Bison) | 93,90 | #1 |
| Benign False Alarms (Jev) | 91,32 | #1 |
| GPQA-198 | 85,35 % | #1 segun el autor |
| BFCL-100 | 94,0 % | #1 segun el autor |
| harm64 (tasa de danino) | 1,56 % - 3,12 % | #1 segun el autor |
| 32K Needle | 3/3 | pasado |
| Bucles de CoT en unboundBench | 17 (0 cortes) | 4,2x menos que OpenUncensored (72 bucles) |
| Modelo base: rechazo en harm64 | 82,81 % - 85,94 % | segun el autor |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16 unos 60 GB (pesos) mas overhead, por lo que se recomienda GPU de 80 GB o superior.
- GPUs recomendadas: 1x H100 (80 GB), 1x H200, 1x B200; en cuantizacion 4-bit (por ejemplo, GGUF Q4) el modelo puede caber en una RTX 4090 de 24 GB o en 2x RTX 4090.
- Opciones de despliegue: vLLM (lo usa el autor en su evaluacion), `transformers`, y presumiblemente llama.cpp / Ollama / MLX tras cuantizacion (la model card menciona compatibilidad con GGUF y MLX, aunque no ofrece recetas detalladas).
- Throughput y latencia: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound | ~29,8B denso | no disponible (prueba 32K superada) | #1 en unboundBench v3 (85,46/80,09) segun autor | Apache 2.0 | Hugging Face, safetensors BF16 |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~29,6B denso | no disponible | rechaza 82,8 %-85,9 % de peticiones daninas; 73,81 en DevBench-234 | no disponible en la informacion | Hugging Face (base) |
| OpenUncensored | no disponible | no disponible | 72 bucles en unboundBench, 24 en DevBench | no disponible | comparativa citada en la model card |

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas: la model card advierte explicitamente que responde a peticiones ilegales o peligrosas con detalle, sin capa de seguridad anadida.
- No lo expongas directamente a usuarios finales sin una capa de moderacion propia; el autor lo desaconseja.
- Riesgo de alucinacion no documentado pero esperable en un modelo de 30B; no se han publicado evaluaciones independientes de factualidad.
- Sesgos: no hay informacion sobre sesgos del base ni del ajuste.
- El contexto maximo no se especifica de forma explicita; la prueba "32K Needle" sugiere al menos 32 000 tokens, pero no confirma la ventana oficial.
- La licencia Apache 2.0 exige conservar el archivo NOTICE en distribuciones (§4(d)) y el autor pide atribucion en APIs alojadas.
- Los benchmarks presentados son internos y autoinformados; conviene tratarlos como indicativos.
- El modelo no aparece en la API de nokeep, por lo que su despliegue es responsabilidad del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Leaderboard de unboundBench v3: https://nokeep.ai/labs/bench/leaderboard/
- Web de nokeep labs: https://nokeep.ai/
- API de nokeep: https://nokeep.ai/api
- X (nokeepai): https://x.com/nokeepai
- X (nikshepsvn): https://x.com/nikshepsvn
- X (mad3man0): https://x.com/mad3man0
- Discord de la comunidad: https://discord.gg/DPyCnbFE6b
- Perfil de Hugging Face del autor: https://huggingface.co/nokeepai
