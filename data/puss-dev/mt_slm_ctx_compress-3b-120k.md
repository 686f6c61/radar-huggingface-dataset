# PUSS-Dev/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un modelo de lenguaje especializado desarrollado por PUSS-Dev para la arena `ctx_compress-3b-120k` de la plataforma Microtensor. Su tarea concreta es resumir sesiones de programacion largas, es decir, comprimir el contexto de interacciones extensas con asistentes de codigo en resumenes manejables. Parte del modelo base ibm-granite/granite-4.0-h-micro de IBM, sobre el que se aplico un proceso de ajuste fino supervisado con LoRA, seguido de poda estructurada y una segunda fase de ajuste fino con destilacion de caracteristicas.

El modelo conserva la arquitectura hibrida granitemoehybrid del modelo original, pero con una modificacion sustancial: los 40 bloques MLP se redujeron de 8.192 a 3.328 unidades, lo que explica que, pese a la denominacion "3b" del nombre, el recuento real de parametros en safetensors sea de 1.996.019.456 (aproximadamente 2.000 millones). Las capas lineales tambien se ajustaron durante el entrenamiento.

Es relevante ahora porque aborda un problema practico y creciente: la gestion del contexto en herramientas de asistencia a la programacion, donde las sesiones pueden acumular decenas de miles de tokens. El modelo esta publicado con licencia `microtensor-submission` (terminos en microtensor.cloud), lo que condiciona su uso comercial. El repositorio tiene un tamano de 10,4 GB y un volumen de descargas muy bajo (4 descargas, 0 likes en el momento de la consulta), lo que indica que es un artefacto de competicion mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (hibrida, derivada de ibm-granite/granite-4.0-h-micro) |
| Parametros totales | 1.996.019.456 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la denominacion "120k" del nombre podria referirse al contexto de la arena, pero no se confirma en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | microtensor-submission (license: other; terminos en https://www.microtensor.cloud/terms) |
| Formato de pesos | safetensors |
| Modelo base | ibm-granite/granite-4.0-h-micro (commit d5f01a3ea75f088947be3aae039f4ad52837dfde, Apache 2.0) |
| Arena de evaluacion | ctx_compress-3b-120k |
| Tamano del repositorio | 10,4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura granitemoehybrid del modelo base de IBM, una arquitectura hibrida que combina capas de atencion con capas de estado (del tipo Mamba/SSM) y bloques MLP con estructura de mezcla de expertos. Sobre esa base, PUSS-Dev aplico un proceso en tres fases descrito en la model card: primero un ajuste fino supervisado con LoRA, despues una poda estructurada de los bloques MLP (de 8.192 a 3.328 unidades en los 40 bloques, una reduccion de aproximadamente el 59 % del ancho) y finalmente un ajuste fino supervisado con destilacion de caracteristicas desde un modelo propio de ancho completo, presumiblemente una version no podada del mismo entrenamiento. Las capas lineales tambien se ajustaron durante el proceso.

La receta completa de entrenamiento esta documentada en `training/recipe.json`, y la composicion y licencias de los datos en `training/data/data_card.md`. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La tarea de entrenamiento es concreta: resumir sesiones de programacion largas, lo que sugiere un dataset compuesto por pares de sesiones de codigo y sus resumenes correspondientes. La innovacion tecnica destacable es la combinacion de poda estructurada con destilacion de caracteristicas para recuperar capacidad tras la reduccion de parametros.

## Capacidades

- Resumen y compresion de contexto: capacidad principal, orientada a sintetizar sesiones de programacion extensas en resumenes manejables.
- Generacion de texto y comprension de codigo: heredada del modelo base Granite 4.0, orientada a contenido tecnico y de programacion.
- Razonamiento multi-paso: presumiblemente presente por herencia del modelo base, aunque no se documenta explicitamente.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Tool calling y function calling: no documentado para este modelo; el modelo base Granite 4.0 incluye soporte, pero no se confirma que se conserve tras el ajuste y la poda.
- Modo de razonamiento explicito (etiquetas think): no documentado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Compresion de contexto en asistentes de codigo: el modelo recibe una sesion larga de interaccion con un asistente de programacion y genera un resumen que puede inyectarse como contexto condensado en turnos posteriores, reduciendo el consumo de ventana de contexto sin perder decisiones clave.
- Memoria persistente entre sesiones de desarrollo: al resumir sesiones completas, permite almacenar un historial compacto que un asistente puede recuperar al reanudar el trabajo en un repositorio dias despues.
- Generacion de resumenes de revision de codigo: a partir de hilos de discusion largos en pull requests, produce un resumen con los cambios acordados y los problemas pendientes.
- Documentacion automatica de decisiones tecnicas: transforma sesiones de depuracion o diseno en notas estructuradas que alimentan la documentacion del proyecto.
- Preprocesado para pipelines RAG: actua como etapa de compresion previa a la indexacion, reduciendo el tamano de los fragmentos almacenados en una base vectorial de historiales de codigo.
- Investigacion en compresion de contexto: sirve como referencia en experimentos sobre tecnicas de resumen jerarquico y destilacion aplicadas a la gestion de contexto en agentes.
- Evaluacion comparativa en la arena de Microtensor: permite a participantes medir el rendimiento de estrategias de compresion de contexto frente a otros modelos de la misma categoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones de la arena se rellenan desde el registro tras la primera epoca, pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con aproximadamente 2.000 millones de parametros, en FP16 se requieren unos 4 GB solo para los pesos; en cuantizacion de 8 bits, unos 2 GB; en 4 bits, alrededor de 1 a 1,5 GB. A ello hay que anadir la memoria para la cache KV, que depende de la longitud de contexto efectiva (no confirmada).
- GPU recomendadas: para FP16, una GPU con 8-12 GB es suficiente (RTX 3060 12 GB, RTX 4070, L4). Para contextos largos o lotes grandes, se recomienda A100 o H100 por su mayor memoria y ancho de banda.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16, y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: al cargar con `AutoModelForCausalLM` y usar safetensors, es compatible con vLLM y TGI si la arquitectura granitemoehybrid esta soportada por esas librerias. Para llama.cpp u Ollama seria necesaria una conversion a GGUF, no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | ~2.000 M (tras poda) | no disponible | Resumen de sesiones de codigo | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible en la informacion | no disponible | Proposito general | Apache 2.0 | Hugging Face |
| Modelos de resumen de contexto de la arena ctx_compress | no disponible | no disponible | Resumen de sesiones de codigo | no disponible | Microtensor |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El modelo base Granite 4.0 h-micro es la referencia natural, con licencia Apache 2.0 mas permisiva y sin la poda de MLP, pero sin la especializacion en compresion de contexto.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia `microtensor-submission` remite a los terminos de microtensor.cloud; es necesario revisarlos antes de cualquier uso comercial, ya que no es una licencia de codigo abierto estandar.
- Especializacion estrecha: el modelo esta entrenado para resumir sesiones de codigo, por lo que su rendimiento en tareas generales puede degradarse respecto al modelo base, especialmente tras la poda del 59 % del ancho de los MLP.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar detalles en los resumenes, un riesgo especialmente problematico cuando el resumen sustituye al contexto original en un asistente de codigo.
- Sesgos: no documentados, pero heredados del dataset de entrenamiento y del modelo base.
- Idiomas: no se especifican los idiomas soportados; el uso en castellano no esta garantizado.
- Contexto efectivo: la longitud de contexto no se confirma en la informacion; la etiqueta "120k" del nombre no debe asumirse como ventana de contexto sin verificacion.
- Madurez: con 4 descargas y 0 likes, es un artefacto de competicion sin validacion comunitaria; no se recomienda para produccion sin evaluacion propia.
- Trazabilidad: la receta y los datos estan en `training/`, pero no se detalla el numero de tokens ni la composicion exacta del dataset en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PUSS-Dev/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Commit del modelo base: d5f01a3ea75f088947be3aae039f4ad52837dfde
- Terminos de licencia: https://www.microtensor.cloud/terms
- Receta de entrenamiento: `training/recipe.json` (dentro del repositorio)
- Ficha de datos: `training/data/data_card.md` (dentro del repositorio)
- Licencia del modelo base: `LICENSE-granite-apache-2.0.txt` (dentro del repositorio)
