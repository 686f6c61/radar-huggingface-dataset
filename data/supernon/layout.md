# supernon/layout

## Resumen

LayOut-VLA es un proyecto que publica checkpoints del modelo pi0.5 (de la familia openpi, implementado en JAX/orbax) entrenados para tareas de manipulacion robotica visuo-linguistica (VLA, vision-language-action). El repositorio, alojado bajo el identificador supernon/layout, contiene multiples variantes de un mismo pipeline de entrenamiento sobre el benchmark LIBERO y sobre escenas oficiales de doble caja, lo que permite comparar configuraciones de datos de profundidad, perdidas auxiliares y prompts de lenguaje.

El modelo subyacente es pi0.5, un modelo de accion visuo-linguistico que combina un backbone de vision-lenguaje con un cabezal de generacion de acciones, entrenado sobre datos de demostraciones roboticas. Los checkpoints publicados corresponden a distintos experimentos del proyecto LayOut-VLA, con rutas que replican el arbol local de checkpoints y que incluyen pesos de inferencia, estado completo de entrenamiento y estadisticas de normalizacion.

La relevancia de esta publicacion es fundamentalmente de investigacion: expone variantes comparables de un mismo modelo para estudiar el efecto de la profundidad (GT vs. DA3), de perdidas auxiliares sobre caracteristicas futuras y del tipo de prompt (lenguaje solo vs. layout) en el rendimiento sobre tareas de manipulacion. El repositorio es grande (316.2 GB) y no incluye model card con especificaciones tecnicas detalladas, licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi), modelo vision-language-action; implementacion en JAX/orbax |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | JAX/orbax (`params/`, `train_state/`, `assets/`) |

## Arquitectura y entrenamiento

El modelo base es pi0.5 de la familia openpi, un modelo de accion visuo-linguistico que procesa observaciones visuales e instrucciones de lenguaje para producir acciones de robot. La implementacion publicada esta en JAX/orbax, con checkpoints que separan pesos de inferencia (`params/`), estado completo de optimizador y EMA para reanudar entrenamiento (`train_state/`) y estadisticas de normalizacion (`assets/`).

Los checkpoints corresponden a varios experimentos del proyecto LayOut-VLA. Se incluyen un baseline sobre LIBERO (paso 29999), variantes con layout mixto usando profundidad GT y profundidad DA3 (paso 29999), una variante con perdida auxiliar sobre caracteristicas futuras (batch 8, paso 29999), una variante con ambas perdidas auxiliares y batch 32 (pausada a mitad de entrenamiento en el paso 16000), y dos variantes sobre 20 escenas oficiales de doble caja con prompt de lenguaje solo o con layout mas perdida auxiliar de layout (paso 42204, 2 epocas). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de acciones de robot a partir de observaciones visuales e instrucciones de lenguaje (modelo VLA).
- Procesamiento de profundidad como entrada o como senal auxiliar, segun la variante (GT o DA3).
- Soporte de prompts de lenguaje y de representaciones de layout, segun la variante.
- Entrenamiento con perdidas auxiliares sobre caracteristicas futuras y sobre layout.
- Reanudacion de entrenamiento gracias a los estados completos de optimizador y EMA.
- Evaluacion sobre el benchmark LIBERO y sobre escenas oficiales de doble caja.
- Capacidades multilingues: no disponible.
- Tool calling, agentes, thinking mode, vision general, audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en manipulacion robotica sobre LIBERO: las variantes baseline y layout permiten comparar el efecto de anadir informacion de layout en el mismo pipeline y paso de entrenamiento.
- Estudio del efecto de la profundidad: las variantes con profundidad GT y DA3 permiten aislar el impacto de la fuente de profundidad en el rendimiento del modelo.
- Ablacion de perdidas auxiliares: las variantes con perdida auxiliar sobre caracteristicas futuras y sobre layout facilitan medir la contribucion de cada termino de la funcion de perdida.
- Reanudacion de experimentos: el estado completo de entrenamiento permite continuar runs pausados, como la variante both_aux_bs32 detenida en el paso 16000.
- Evaluacion en escenas de doble caja: las dos variantes sobre 20 escenas oficiales permiten comparar prompt de lenguaje solo frente a layout mas perdida auxiliar de layout.
- Reproducibilidad de experimentos: la estructura de rutas que replica el arbol local de checkpoints facilita la trazabilidad entre runs y pasos de entrenamiento.
- Analisis de escalado de batch: la diferencia entre batch 8 y batch 32 en las variantes con perdidas auxiliares permite estudiar el efecto del tamano de batch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el numero de parametros del modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la implementacion es JAX/orbax, por lo que el despliegue requiere el stack de openpi en JAX; no se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repositorio ocupa 316.2 GB, por lo que se requiere espacio en disco significativo para descargar todos los checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LayOut-VLA (este repo) | no disponible | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| pi0.5 (openpi) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con otros modelos VLA.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide determinar si el uso comercial esta permitido.
- No se especifican idiomas soportados ni capacidades multilingues.
- No se publican resultados de benchmarks ni metricas de rendimiento en la informacion disponible.
- El repositorio contiene checkpoints de multiples experimentos, algunos pausados a mitad de entrenamiento (both_aux_bs32 en el paso 16000), por lo que no todas las variantes estan completamente entrenadas.
- El modelo esta orientado a investigacion en manipulacion robotica; su uso en produccion requeriria validacion adicional no documentada.
- El tamano del repositorio (316.2 GB) y el formato JAX/orbax limitan su uso a entornos con infraestructura adecuada.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- No se documentan limitaciones de contexto ni restricciones de uso mas alla de la ausencia de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/supernon/layout
- Repositorio openpi (referenciado en la model card): no disponible como enlace directo en la informacion proporcionada
- Paper, blog, repositorio o demo del proyecto LayOut-VLA: no disponible en la informacion proporcionada
