# reaperdoesntknow/TameLM

## Resumen

TameLM es un checkpoint de lenguaje de tipo TAMELM publicado por el usuario reaperdoesntknow en Hugging Face. Se presenta explicitamente como un modelo de concepto e investigacion que explora una configuracion arquitectonica concreta: atencion enrutada (routed attention), atencion de profundidad (depth attention) y mezcla de expertos sin descarte (dropless MoE). No es una arquitectura nativa de Transformers, sino codigo personalizado distribuido junto con los pesos, la configuracion y los activos del tokenizador. El modelo registra 1.431.506.840 parametros totales segun los safetensors del repositorio.

La relevancia de este artefacto es fundamentalmente arquitectonica: combina varias tecnicas poco habituales en un mismo diseno (cabeceras de atencion compartidas con solo 2 cabeceras key/value frente a 32 query heads, 16 expertos con top-2, un modo de profundidad basado en atencion y un modulo FoldUnfoldReasoning con pasos de razonamiento configurables). El propio autor advierte que los nombres y campos de configuracion describen la implementacion, no una capacidad de razonamiento demostrada ni resultados de benchmarks.

La model card es notablemente cauta: no documenta receta de entrenamiento, datasets, numero de tokens, criterios de seleccion de checkpoint ni evaluacion reproducible. Tampoco declara licencia a nivel de repositorio. Cualquier evaluacion practica debe partir de esa ausencia de informacion y de la necesidad de revisar el codigo personalizado antes de habilitar la ejecucion remota.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con routed attention, depth attention y MoE dropless |
| Parametros totales | 1.431.506.840 |
| Parametros activos | no disponible (16 expertos, top-k 2; el numero de parametros activos no se publica) |
| Longitud de contexto | 8192 tokens (maximo configurado, no calidad de contexto largo verificada) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no se declara licencia a nivel de repositorio) |
| Formato de pesos | safetensors |
| Capas | 12 |
| Dimension de embedding | 768 |
| Query heads / key-value heads | 32 / 2 |
| Expertos / top-k | 16 / 2 |
| Dimension oculta de experto | 1536 |
| Modo de profundidad | attention (dimension 256, 8 cabeceras, 4 slots) |
| Backend de atencion | flex |
| Backend de expertos | grouped |
| Vocabulario | 49152 |
| dtype configurado | float32 |
| Version de Transformers registrada | 5.5.0 |
| Uso de cache | false |
| Tamano del repositorio | 11.5 GB |

## Arquitectura y entrenamiento

El modelo implementa una arquitectura personalizada de 12 capas con dimension de embedding 768, 32 cabeceras de consulta y solo 2 cabeceras key/value, lo que sugiere un esquema de atencion con comparticion agresiva de claves y valores para reducir coste de memoria. Incorpora atencion enrutada y un mecanismo de "depth attention" con dimension 256, 8 cabeceras y 4 slots, que anade procesamiento en el eje de profundidad de la red. La capa MoE es dropless, con 16 expertos, top-k 2 y dimension oculta de 1536, y utiliza un backend "grouped" (agrupacion de GEMMs). El backend de atencion configurado es FlexAttention.

El repositorio incluye ademas la implementacion `FoldUnfoldReasoning`, configurada con `reasoning_mode="fold_unfold"`, 3 pasos de razonamiento, 2 slots, 4 cabeceras, lectura directa, un fold inicial, revisita completa y sesgo de posicion relativa. Tambien habilita embeddings sinusoidales y 2 bancos de expertos con bank top-k 2. La implementacion incorpora alternativas densas/de referencia y aceleracion opcional mediante CUDA FlexAttention y Triton grouped-GEMM, aunque la compatibilidad depende del runtime y del hardware.

No se documenta receta de entrenamiento: se desconocen datasets y sus licencias, preprocesado, duracion o numero de tokens, ajustes de optimizador, hardware y criterios de seleccion de checkpoint. Tampoco se indica si hubo RLHF, DPO u otra fase de alineamiento. El autor senala explicitamente que no se afirman puntuaciones de benchmarks, mejoras comparativas ni madurez para produccion.

## Capacidades

- Generacion de texto autoregresiva mediante `AutoModelForCausalLM` con pipeline `text-generation`.
- Arquitectura experimental con atencion enrutada, atencion de profundidad y MoE dropless, orientada a investigacion de disenos alternativos.
- Modulo FoldUnfoldReasoning con pasos de razonamiento configurables (3 pasos en la configuracion publicada); se trata de un ajuste arquitectonico, no de una capacidad de razonamiento medida.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad demostrada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- El modelo no utiliza cache (`use_cache=false`), lo que condiciona la generacion incremental.

## Casos de uso

- Investigacion de arquitecturas MoE: el modelo permite estudiar el comportamiento de una MoE dropless con 16 expertos y top-k 2 en un checkpoint de 1,43 mil millones de parametros, comparando el enrutamiento real frente a alternativas densas incluidas en la implementacion.
- Estudio de atencion con comparticion de key/value: las 2 cabeceras KV frente a 32 query heads permiten analizar el impacto en memoria y calidad de un esquema de comparticion extrema en tareas de generacion de texto.
- Experimentacion con depth attention: los 4 slots y 8 cabeceras del eje de profundidad sirven para evaluar si el procesamiento adicional en profundidad mejora tareas de razonamiento en un modelo de 12 capas.
- Analisis de FoldUnfoldReasoning: el modo `fold_unfold` con 3 pasos y revisita completa permite estudiar mecanismos de razonamiento iterativo a nivel arquitectonico, siempre con evaluacion propia.
- Reproduccion y auditoria de codigo personalizado: util para equipos que quieran revisar `modeling_tamelm.py`, validar la carga con `trust_remote_code` y fijar una revision concreta para experimentos reproducibles.
- Prototipado interno de pipelines de generacion: con 8192 tokens de contexto configurado, puede emplearse en entornos controlados para probar integraciones con Transformers antes de decidir si la arquitectura merece una evaluacion mayor.
- Comparacion de backends: la implementacion incluye rutas densas de referencia y rutas aceleradas con FlexAttention y Triton grouped-GEMM, lo que permite medir diferencias de rendimiento entre backends en el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que no se afirman puntuaciones de benchmarks, mejoras comparativas ni madurez para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 5,7 GB solo para pesos (1,43 mil millones de parametros a 4 bytes), mas estados de activacion, cache y overhead del runtime; el repositorio ocupa 11,5 GB, lo que sugiere artefactos adicionales.
- Cuantizacion: no se publican pesos GGUF ni otros formatos cuantizados; no hay estimaciones oficiales para int8 o int4.
- GPU recomendadas: no disponible. Por tamano, el modelo podria caber en GPUs de consumo con suficiente VRAM en float32, pero no hay validacion publicada.
- Compatibilidad con GPU de consumo: plausible por numero de parametros, pero no confirmada; la aceleracion FlexAttention y Triton depende de la GPU y de las versiones instaladas.
- Opciones de despliegue: Transformers con codigo personalizado (`trust_remote_code=True`) y `auto_map` para `AutoConfig` y `AutoModelForCausalLM`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La configuracion `use_cache=false` implica recalculo completo en cada paso de generacion, lo que penaliza la latencia en secuencias largas.
- Nota: el autor advierte que no se ha validado una receta end-to-end de carga y generacion para esta model card.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa. Por tamano (1,43 mil millones de parametros) se situaria en la categoria de modelos pequenos de generacion de texto, pero sin benchmarks publicados no es posible establecer una comparativa fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de datos de entrenamiento: no se documentan datasets, tokens, optimizador, hardware ni criterios de seleccion de checkpoint, lo que impide evaluar sesgos de datos.
- Sin benchmarks ni evaluacion reproducible: no hay evidencia publicada de calidad, razonamiento o rendimiento.
- Riesgo de alucinacion: el autor advierte que la salida de un modelo de lenguaje puede ser incorrecta, sesgada o insegura y no debe usarse sin verificacion independiente en decisiones relevantes.
- Sesgos conocidos: no disponibles; al no declararse datos ni idiomas, no es posible caracterizarlos.
- Limitaciones de contexto e idioma: el maximo configurado es 8192 tokens, pero el propio autor senala que un limite configurado no es evidencia de calidad en contexto largo. Los idiomas soportados no se declaran.
- Licencia: no se declara licencia a nivel de repositorio; es obligatorio confirmar los terminos con el propietario antes de redistribuir o desplegar. `THIRD_PARTY_NOTICES.txt` no constituye una licencia global del checkpoint.
- Codigo personalizado: requiere ejecucion remota (`trust_remote_code`); debe revisarse `modeling_tamelm.py` y fijarse una revision concreta para reproducibilidad.
- Dependencias: la version de Transformers registrada (5.5.0) es metadato de exportacion, no un lockfile probado; la compatibilidad de backends depende del runtime y del hardware.
- Sin cache (`use_cache=false`): la generacion incremental no esta soportada por configuracion, con impacto en latencia.
- Estado del artefacto: modelo de concepto e investigacion; el autor no reclama madurez para produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/TameLM
- Ficheros del repositorio: https://huggingface.co/reaperdoesntknow/TameLM/tree/main
- Configuracion publicada: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/config.json
- Implementacion del modelo: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/modeling_tamelm.py
