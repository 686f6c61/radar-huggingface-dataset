# TienTxGroup/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino del modelo IBM Granite 4.0 H Micro, desarrollado por TienTxGroup para el arena `ctx_compress-3b-120k` de la plataforma Microtensor. Su tarea es concreta: recibe la sesion completa de un agente de programacion y genera un resumen estructurado en nueve encabezados que condensa el estado de la sesion. No es un modelo de proposito general, sino un componente especializado de compresion de contexto para flujos de trabajo con agentes.

El modelo parte de la arquitectura GraniteMoeHybrid de IBM, un diseno hibrido con capas de atencion y mecanismos de estado recurrente, y conserva los 3.191.396.096 parametros del modelo base. El ajuste se realizo mediante LoRA con rango 32 fusionado en bf16, segun la receta incluida en el repositorio. El identificador del modelo indica un contexto de 120.000 tokens, coherente con la funcion de compresion de sesiones largas de agentes.

Su relevancia actual radica en el problema practico que aborda: los agentes de programacion acumulan sesiones extensas que agotan la ventana de contexto de los modelos que las procesan. Un modelo dedicado a resumir esas sesiones en un formato fijo de nueve secciones permite mantener la continuidad del agente sin reenviar el historial completo. El modelo tiene un uso muy limitado fuera de ese escenario y su licencia es especifica de la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybrid (hibrida, derivada de ibm-granite/granite-4.0-h-micro) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens (segun identificador del modelo y arena) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other), con enlace a los terminos de Microtensor |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GraniteMoeHybrid del modelo base de IBM, que combina capas de atencion con capas de estado recurrente en un diseno hibrido. El ajuste fino se aplico con LoRA de rango 32, posteriormente fusionado en pesos bf16, tal como se documenta en `training/recipe.json` del repositorio. El resultado se carga directamente con `AutoModelForCausalLM`.

Los datos de entrenamiento provienen del split de entrenamiento del conjunto `microtensor-io/ctx-compress-3b-120k`. Segun la model card, los resumenes objetivo se construyeron mediante codigo a partir de las etiquetas, sin intervencion de ningun modelo de lenguaje en su generacion. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion propia del autor esta en `training/runs/m14/final_eval.json`, pero no se ofrecen cifras en la informacion disponible.

## Capacidades

- Compresion de contexto de sesiones de agentes de programacion en un resumen con nueve encabezados fijos.
- Generacion de texto y resumenes estructurados a partir de entradas largas.
- Procesamiento de sesiones de hasta 120.000 tokens de contexto.
- Carga directa como modelo causal estandar mediante `AutoModelForCausalLM`.
- Soporte de tool calling, agentes multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Compresion de sesiones de agentes de programacion: el modelo recibe el historial completo de una sesion de un agente de codigo y produce un resumen en nueve secciones que sustituye al historial original, liberando la ventana de contexto del modelo principal del agente.
- Memoria persistente entre turnos: al generar resumenes estructurados y estables, permite almacenar el estado de una sesion de desarrollo y reinyectarlo en turnos posteriores sin superar el limite de contexto.
- Pipelines de agentes de larga duracion: integrado como paso de compresion periodica dentro de un bucle de agente, mantiene el contexto acotado mientras el agente trabaja sobre un repositorio durante horas.
- Traspaso de contexto entre modelos: el resumen generado puede alimentar a un modelo de mayor capacidad o a un revisor humano, sirviendo como formato de traspaso entre etapas de un flujo multi-modelo.
- Registro y auditoria de sesiones: los resumenes de nueve encabezados ofrecen una traza uniforme del estado de cada sesion, util para revision posterior o para depurar el comportamiento de un agente.
- Evaluacion en el arena ctx_compress-3b-120k: el modelo esta disenado para participar en esa competicion de Microtensor, por lo que su caso de uso principal es servir de referencia o participante en dicha evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones no son oficiales y remite a una medicion de desarrollo propia en `training/runs/m14/final_eval.json`, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, mas memoria para el contexto; con 120.000 tokens de contexto la memoria de activaciones y cache KV crece de forma significativa y no se dispone de una cifra oficial.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, una GPU con 16-24 GB de VRAM puede alojar los pesos en bf16, pero el contexto largo puede exigir mas memoria o tecnicas de atencion eficiente.
- Cabe en GPU de consumo: previsiblemente si para contextos cortos en GPUs de 16 GB o mas; para el contexto completo de 120.000 tokens no se dispone de datos.
- Opciones de despliegue: carga mediante `AutoModelForCausalLM` de transformers; no se confirman soportes de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3.191.396.096 | 120.000 | microtensor-submission | Ajuste especializado en compresion de contexto para agentes |
| ibm-granite/granite-4.0-h-micro (base) | no disponible en la informacion | no disponible | Apache 2.0 | Modelo base sin el ajuste de compresion; uso general |
| Otros modelos de compresion de contexto | no disponible | no disponible | no disponible | No se dispone de alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo altamente especializado: su entrenamiento se limita a la tarea de compresion de sesiones de agentes en el formato de nueve encabezados; su rendimiento fuera de esa tarea no esta documentado y probablemente sea deficiente.
- Licencia restrictiva: la licencia `microtensor-submission` remite a los terminos de Microtensor, que pueden limitar el uso comercial o el despliegue fuera de la plataforma. Es necesario revisar dichos terminos antes de cualquier uso en produccion.
- Riesgo de alucinacion: al ser un modelo generativo, puede inventar contenido en los resumenes si la sesion de entrada es ambigua o incompleta; no se documentan mecanismos de mitigacion.
- Idiomas: no se especifican los idiomas soportados, por lo que no se puede garantizar un comportamiento correcto en castellano u otros idiomas distintos del usado en el entrenamiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad mas alla de la medicion interna del autor, no incluida en la informacion disponible.
- Adopcion muy baja: 8 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion externa del modelo.
- Contexto largo: aunque el identificador indica 120.000 tokens, no se documenta el comportamiento real en esa longitud ni los requisitos de memoria asociados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TienTxGroup/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia de Microtensor: https://www.microtensor.cloud/terms
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
