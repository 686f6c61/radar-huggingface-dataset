# timmyGPT/Ornith-1.5-122B-Basalt

## Resumen

Ornith-1.5-122B-Basalt es un fichero de modelo consolidado para Basalt, un motor de inferencia local orientado a GPU NVIDIA Blackwell (sm_120) que expone API compatible con OpenAI y Anthropic. Lo publica el usuario timmyGPT a partir del checkpoint NVFP4 oficial de ornith-ai/Ornith-1.5-122B-NVFP4 (revision f049036f), cuyo modelo base es ornith-ai/Ornith-1.5-122B. No es un lanzamiento oficial ni de Ornith ni de Basalt: se trata de una conversion comunitaria en un unico fichero de 74,1 GB (69,0 GiB) que empaqueta pesos, tokenizador, plantilla de chat, torre de vision y un drafter MTP propio del modelo.

El modelo emplea una arquitectura MoE denominada qwen35moe, con 48 capas (36 de gated delta-net y 12 de gated attention), tamano oculto 3072 y 256 expertos enrutados por capa con top-8 mas un experto compartido. Su interes practico reside en que permite ejecutar un modelo de 122B en una sola tarjeta Blackwell de 24 GB, dejando los expertos que no caben en memoria fijada (page-locked) y calculandolos en un pool de CPU. Hasta que se fusione el soporte experimental del nivel de expertos qwen35moe en Basalt, las compilaciones por defecto no cargan esta arquitectura.

El contexto maximo es de 262.144 tokens (por defecto 8.192), con opciones de cache KV en int8 o NVFP4, y la decodificacion especulativa mediante el drafter MTP viene activada por defecto. El peso de estos detalles hace que la ficha sea relevante para quienes evaluen despliegues locales de modelos MoE de gran tamano con recursos heterogeneos GPU-CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35moe (MoE hibrida: 48 capas, 36 gated delta-net + 12 gated attention, hidden size 3072) |
| Parametros totales | 122B (segun nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible (256 expertos enrutados por capa, top-8, mas un experto compartido) |
| Longitud de contexto | hasta 262.144 tokens; valor por defecto de `--max-context`: 8.192 |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, experto compartido, output head y drafter redondeado a NVFP4); FP8 (proyecciones de capa); BF16 en el drafter de origen; cache KV opcional en int8 o NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT (weights de Ornith y motor Basalt) |
| Formato de pesos | fichero unico `.basalt` (`Ornith-1.5-122B-NVFP4.basalt`, 74,1 GB / 69,0 GiB) |

## Arquitectura y entrenamiento

Se trata de una arquitectura MoE denominada qwen35moe, con 48 capas repartidas entre 36 capas de gated delta-net y 12 capas de gated attention, un tamano oculto de 3072 y 256 expertos enrutados por capa con top-8, acompanados de un experto compartido. El proceso de conversion toma el checkpoint NVFP4 de Ornith y lo repaqueta en el formato de Basalt: los expertos enrutados y el experto compartido se almacenan en NVFP4 con codigos y escalas, incluida una escala por tensor en la cola de cada blob; las proyecciones de capa se mantienen en FP8 tal como estaban; la torre de vision se conserva segun el checkpoint original; y el drafter MTP, que en BF16 se redondea a NVFP4 en la GPU, se integra en el mismo fichero. En el caso de ejecucion con reparto CPU-GPU, los expertos que no caben en la tarjeta se alojan en memoria page-locked y se computan en el pool de CPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO, ya que el modelo card solo describe la conversion y no el entrenamiento. La innovacion tecnica mas destacable en este artefacto es el mecanismo de expert tier con offload de expertos a RAM fijada, los tokens del drafter MTP (verificados antes de emitirse) y la cuantizacion NVFP4 de extremo a extremo, que reduce la huella de memoria hasta hacer viable un modelo de 122B en 24 GB de VRAM con ayuda de RAM y CPU.

## Capacidades

- Generacion de texto con contexto largo de hasta 262.144 tokens.
- Decodificacion especulativa con el drafter MTP propio del modelo, activada por defecto; `--spec 0` la desactiva.
- Capacidades multimodales basicas: el fichero incluye la torre de vision del modelo original.
- Ejecucion de expertos enrutados en CPU: hasta 256 expertos por capa, con 212 de 256 en RAM (en la prueba referida) evaluados sin degradaciones medibles.
- API servida a traves de Basalt, compatible con OpenAI y Anthropic.
- Control de cache KV mediante `--kv int8` o `--kv nvfp4`.
- No se informa de soporte explicito de tool calling, agentes, multi-step reasoning ni capacidades multilingues concretas en la model card; dichas capacidades dependen del modelo base ornith-ai/Ornith-1.5-122B, sobre el que esta ficha no aporta datos.

## Casos de uso

- Servicio de inferencia de modelos de 122B en un nodo con una unica GPU Blackwell de 24 GB y RAM suficiente: Basalt reparte los expertos entre VRAM y RAM page-locked, de modo que el usuario obtiene la calidad de un MoE grande sin centro de datos.
- Procesamiento de documentos extensos: el contexto de hasta 262.144 tokens permite cargar codigos base, expedientes o contratos completos sin troceado agresivo.
- Asistentes con salida estructurada: en las pruebas del autor el modo structured output alcanza 63,2 tok/s con una aceptacion de decodificacion especulativa del 74,0%; es adecuado para pipelines que generen JSON o formularios.
- Generacion de prosa y conversacion multi-turno: 61,3 tok/s en conversacion y 59,3 tok/s en prosa con el modelo completo, suficiente para aplicaciones interactivas locales.
- Analisis de imagenes y documentos escaneados: la torre de vision integrada permite atacar casos de captura de pantalla, diagramas o paginas escaneadas junto con el texto del prompt.
- Evaluacion y respaldo en servidores con API compatible con OpenAI y Anthropic: el cliente existente puede apuntar al servidor de Basalt sin retejido del codigo.
- Despliegue aislado sin red: todo el modelo, tokenizador y plantilla residen en un solo fichero, lo que simplifica entornos con restricciones de conectividad y permite verificar integridad mediante el SHA-256 publicado.

## Benchmarks y rendimiento

El modelo card ofrece resultados de velocidad (no de calidad) con `basalt-bench --seed 7` sobre una RTX PRO 4000 Blackwell de 24 GB a 145 W, con 44 de cada 256 expertos en tarjeta y el resto en un Threadripper 7970X de 32 nucleos y 128 GB DDR5, drafter MTP por defecto y media de dos ejecuciones:

| Prueba | tok/s | Aceptacion del drafter |
|---|---:|---:|
| Lectura de prompt, 16K tokens | 2.363 | — |
| Decodificacion, conversacion | 61,3 | 74,7% |
| Decodificacion, salida estructurada | 63,2 | 74,0% |
| Decodificacion, prosa | 59,3 | 62,8% |

En calidad, no se ha construido una referencia BF16 para este modelo. La verificacion del autor sobre las 8 primeras capas indica que mantener todos los expertos en tarjeta frente a dejar 212 de 256 en RAM produce una KL media de 0,0001 y el mismo token top-1 en todas las filas. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA Blackwell (sm_120); el autor demuestra el fichero en una RTX PRO 4000 Blackwell de 24 GB.
- RAM libre: unos 56 GiB para el pool page-locked de expertos; minimo 64 GB de RAM total, 96 GB recomendado para ir comodo.
- VRAM: 24 GB de GPU resultan suficientes para alojar una fraccion de los expertos (44 de 256 por capa en la prueba del autor) mas proyecciones, torre de vision y cache KV; el resto se computa en CPU.
- CPU: el pool de expertos necesita nucleos suficientes; la referencia usa un Threadripper 7970X de 32 nucleos.
- No se informa de compatibilidad con GPUs consumer distintas de Blackwell ni con CUDA de otras generaciones.
- Opciones de despliegue: solo Basalt, compilando la rama del PR #3927 con `-DBASALT_MODELS=qwen35moe`; las compilaciones por defecto no incluyen la arquitectura y el soporte en el motor esta en revision.
- Latencia y throughput medidos: 2.363 tok/s en lectura de prompt de 16K y 59-63 tok/s en decodificacion con aceptacion del 62,8%-74,7%.
- Cache KV configurable en int8 o NVFP4 para reducir huella en contexto largo.

## Comparativa con modelos similares

No se han encontrado alternativas comparables en la informacion proporcionada. El propio model card solo referencia los dos artefactos base de los que deriva este fichero:

| Modelo | Formato | Licencia | Relacion con este fichero |
|---|---|---|---|
| ornith-ai/Ornith-1.5-122B | original de Ornith | MIT | Modelo base completo |
| ornith-ai/Ornith-1.5-122B-NVFP4 (rev f049036f) | checkpoint NVFP4 de Ornith | MIT | Fuente directa usada por el conversor de Basalt |
| timmyGPT/Ornith-1.5-122B-Basalt | fichero unico `.basalt` (74,1 GB) | MIT | Conversion comunitaria para Basalt, objeto de esta ficha |

No hay datos de parametros, contexto ni rendimiento de modelos competidores en la informacion disponible.

## Limitaciones y advertencias

- No es un lanzamiento oficial ni de Ornith ni de Basalt; el usuario asume la responsabilidad de la conversion.
- No hay una version de Basalt que ejecute este fichero por defecto: requiere compilar la rama del PR #3927 con `-DBASALT_MODELS=qwen35moe`; el soporte esta en revision.
- La rama usada necesita la correccion de expertos compartidos del PR #3962; sin ella, el modelo interpreta mal los prompts, segun el propio autor.
- No se ha construido una referencia BF16 para validar la calidad global; solo se ha medido la discrepancia en las 8 primeras capas con expertos en RAM (KL media 0,0001).
- El rendimiento depende criticamente del reparto entre GPU y CPU: el conjunto de 44/256 expertos en tarjeta se ha medido con 128 GB DDR5 y 32 nucleos; un equipo con menos ancho de banda de memoria o menos nucleos sufrira caidas de tok/s.
- No hay informacion sobre sesgos, riesgo de alucinacion o calidad multilingue del modelo base.
- La licencia MIT del checkpoint se mantiene en la conversion, pero al tratarse de una repackaginacion no verificada oficialmente conviene contrastar el SHA-256 publicado antes de usar los pesos.
- La tarjeta solo cubre una prueba con `--seed 7` y media de dos ejecuciones; no se han publicado benchmarks de calidad ni comparativas frente a otros modelos.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/timmyGPT/Ornith-1.5-122B-Basalt
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Checkpoint NVFP4 de origen: https://huggingface.co/ornith-ai/Ornith-1.5-122B-NVFP4
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B/blob/main/LICENSE
- Motor Basalt: https://github.com/jesdga95/basalt
- Guia de compilacion de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/building.md
- PR de soporte del nivel de expertos qwen35moe: https://github.com/jesdga95/basalt/pull/3927
- PR relacionado: https://github.com/jesdga95/basalt/pull/3926
- PR de la correccion de expertos compartidos: https://github.com/jesdga95/basalt/pull/3962
- Descarga del fichero: https://huggingface.co/timmyGPT/Ornith-1.5-122B-Basalt/blob/main/Ornith-1.5-122B-NVFP4.basalt
- Hash SHA-256: 12d5d6d81903283ed8a5f3a4dd44ce0df334c779e6367e7dc92389495359b4e4
