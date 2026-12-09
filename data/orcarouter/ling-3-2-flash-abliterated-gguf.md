# orcarouter/Ling-3.2-flash-abliterated-GGUF

## Resumen

Ling-3.2-flash-abliterated-GGUF es una cuantizacion en formato GGUF del modelo Ling-3.2-flash desarrollado por inclusionAI, publicada por el usuario orcarouter en Hugging Face. Se trata de una variante "abliterated", es decir, con el comportamiento de rechazo ajustado para reducir las negativas del modelo ante determinadas peticiones, orientada a ejecucion local mediante llama.cpp. El modelo base es un Mixture of Experts (MoE) de gran escala con capacidades declaradas de razonamiento y generacion de codigo.

Con aproximadamente 564 mil millones de parametros totales y un repositorio de 189,4 GB, la ficha corresponde a una publicacion de cuantizacion mixta (mixed-precision) generada con imatrix, lo que sugiere una asignacion heterogenea de bits por capa para preservar calidad en las capas mas sensibles. El modelo esta etiquetado para ingles y chino, con licencia MIT, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

La relevancia de esta ficha es doble: por un lado documenta una de las pocas rutas practicas para ejecutar un MoE de escala muy grande en local mediante llama.cpp; por otro, advierte de que se trata de una modificacion no oficial del modelo base, con implicaciones en seguridad, alineamiento y trazabilidad que conviene evaluar antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) segun etiquetas del repo; detalles de capas no disponibles |
| Parametros totales | 563.946.483.520 (aprox. 564 B, dato de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion mixta (mixed-precision) generada con imatrix; niveles concretos no disponibles |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Tamano del repositorio | 189,4 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Pipeline | text-generation |
| Modelo base | inclusionAI/Ling-3.2-flash |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo base es un Mixture of Experts de gran escala (aprox. 564 B de parametros totales) con capacidades declaradas de razonamiento y codigo. No se dispone de datos sobre el numero de expertos, el numero de parametros activos por token, la dimension oculta, el numero de capas ni el mecanismo de atencion empleado. Tampoco se detalla la composicion del dataset de entrenamiento, el volumen de tokens, ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineamiento.

La publicacion aqui descrita no es el modelo original, sino una cuantizacion GGUF realizada por un tercero (orcarouter) sobre el modelo base. El uso de cuantizacion mixta con imatrix implica que distintas capas reciben precisiones diferentes, calibradas con una matriz de importancia, con el objetivo de minimizar la degradacion de calidad respecto al modelo en punto flotante. La variante "abliterated" indica que se ha modificado el comportamiento de rechazo del modelo, presumiblemente mediante intervenciones sobre direcciones de activacion, aunque no se documenta la metodologia concreta ni el alcance de la modificacion.

## Capacidades

- Generacion de texto conversacional y de un solo turno.
- Razonamiento multi-paso segun las etiquetas del repositorio (reasoning).
- Generacion de codigo (coding) como capacidad declarada.
- Soporte multilingue limitado a ingles y chino.
- Ejecucion local mediante llama.cpp, lo que permite despliegue en entornos sin GPU de datacenter.
- Comportamiento "uncensored" derivado de la modificacion abliterated: menor tendencia a rechazar peticiones.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Experimentacion local con modelos de gran escala: la cuantizacion GGUF permite ejecutar un MoE de ~564 B en hardware de gama alta mediante llama.cpp, util para investigacion sobre comportamiento de modelos grandes sin infraestructura de datacenter.
- Investigacion sobre alineamiento y rechazo: la variante abliterated sirve para estudiar como cambia la distribucion de respuestas al eliminar el comportamiento de negativa, comparandola con el modelo base.
- Generacion de codigo en entornos aislados: para tareas de autocompletado o generacion de fragmentos en pipelines internos donde no se requiere conexion a servicios externos.
- Procesamiento de texto en ingles y chino: traduccion asistida, resumen o reescritura en esos dos idiomas, aprovechando el soporte bilingue declarado.
- Evaluacion de cuantizacion mixta: comparar la calidad de esta cuantizacion con el modelo base en safetensors para medir la perdida introducida por la compresion.
- Prototipado de asistentes conversacionales sin restricciones de contenido: escenarios de investigacion donde se necesita estudiar respuestas del modelo ante entradas sensibles, siempre en entornos controlados.
- Base para fine-tuning posterior: al estar en formato GGUF no es directamente entrenable, pero el modelo base en safetensors puede servir de punto de partida; esta cuantizacion sirve como referencia de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 189,4 GB, por lo que la inferencia completa requiere al menos esa cantidad de memoria (VRAM o RAM combinada).
- No cabe en GPUs de consumo individuales (RTX 4090 con 24 GB, RTX 3090 con 24 GB); requiere configuraciones multi-GPU o ejecucion con offload a RAM del sistema.
- GPU recomendadas: no disponibles de forma especifica; por volumen de pesos, se necesitarian varias A100/H100 o un servidor con gran cantidad de RAM para offload.
- Opciones de despliegue: llama.cpp (formato nativo); compatibilidad con otros runners GGUF no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Acceso |
|---|---|---|---|---|---|
| Ling-3.2-flash-abliterated-GGUF (esta ficha) | ~564 B | no disponible | MIT | GGUF | Gated |
| inclusionAI/Ling-3.2-flash (base) | ~564 B | no disponible | no disponible | safetensors | no disponible |
| Otras cuantizaciones GGUF de Ling-3.2-flash | ~564 B | no disponible | segun autor | GGUF | no disponible |

No se dispone de datos de rendimiento comparado ni de especificaciones de contexto para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo modificado no oficial: la variante abliterated altera el comportamiento de rechazo del modelo base; no representa el comportamiento original de inclusionAI.
- Riesgo elevado de contenido inapropiado: al reducir las negativas, el modelo puede generar contenido sensible, ofensivo o inseguro sin filtros; requiere supervision humana y filtros externos en cualquier despliegue.
- Alucinacion: no hay datos publicados sobre tasas de alucinacion; en modelos de razonamiento de gran escala el riesgo persiste y debe mitigarse con verificacion.
- Idiomas limitados: solo ingles y chino declarados; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto desconocido: no se especifica la longitud de contexto soportada, lo que impide planificar cargas de trabajo con ventanas largas.
- Licencia MIT: permite uso comercial segun los terminos de la licencia, pero al tratarse de una modificacion de un modelo de terceros conviene revisar las condiciones del modelo base y del acceso gated.
- Acceso restringido: el repositorio exige aceptar condiciones en Hugging Face antes de la descarga.
- Requisitos de hardware muy elevados: 189,4 GB de pesos implican infraestructura de gama alta o configuraciones con offload, con latencias potencialmente altas.
- Falta de documentacion tecnica: no se detallan parametros activos, numero de expertos, dataset ni metodologia de abliteration, lo que dificulta la reproducibilidad.
- Sin benchmarks: no hay evidencia publicada de calidad en tareas estandar (MMLU, HumanEval, GSM8K), por lo que la evaluacion debe hacerse de forma empirica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orcarouter/Ling-3.2-flash-abliterated-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- llama.cpp: https://github.com/ggerganov/llama.cpp
