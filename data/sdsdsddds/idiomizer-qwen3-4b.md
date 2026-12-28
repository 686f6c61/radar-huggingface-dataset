# sdsdsddds/Idiomizer-Qwen3-4B

## Resumen

Idiomizer-Qwen3-4B es un modelo de reescritura idiomatica del ingles, desarrollado por el usuario de Hugging Face sdsdsddds, que transforma enunciados escritos por hablantes no nativos en ingles natural e idiomatico manteniendo el registro social, los nombres propios, las cifras, los detalles tecnicos y la polaridad de las negaciones. Se distribuye como un ajuste fino del modelo base Qwen3-4B, con 4.022.468.096 parametros en `bfloat16` y un repositorio de 8,1 GB, y no genera traza de razonamiento (`enable_thinking=False`), por lo que la salida es directamente el texto reescrito.

El modelo se obtiene mediante destilacion on-policy sobre la propia familia Qwen3: usa como profesores dos modelos de mayor tamano de la misma familia, Idiomizer-Qwen3-32B-GRPO-R2 e Idiomizer-Qwen3-8B-TA, combinando calentamiento con logits suaves de ambos profesores, destilacion GKD on-policy frente a un profesor co-residente y una fase final de GRPO con auto-evaluacion de los jueces del modelo de 32B. Es relevante porque demuestra que un modelo de 4B puede heredar capacidades de reescritura idiomatica de profesores de 8B y 32B sin necesidad de ellos en inferencia, lo que abarata el despliegue en produccion.

La ficha se basa en la informacion publicada en el Hub en el momento de su creacion (28 de diciembre de 2026). El modelo tiene 0 descargas y 0 likes en el Hub y no incluye una lista explicita de idiomas soportados, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3-4B (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en `bfloat16`; no se documentan variantes GGUF ni GPTQ) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; el caso de uso documentado es reescritura de ingles no nativo a ingles idiomatico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (libreria `transformers`, 8,1 GB en el repositorio) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B, un transformer decoder-only de 4.022.468.096 parametros, heredada sin cambios estructurales al tratarse de un ajuste fino. La innovacion del proceso de entrenamiento reside en la destilacion en tres fases. Primero, un calentamiento con logits suaves de dos profesores: un 50 % de los top-64 logits de Idiomizer-Qwen3-32B-GRPO-R2 y un 50 % de los logits de vocabulario completo de Idiomizer-Qwen3-8B-TA, este ultimo en precision `fp32` con un adaptador LoRA de rango 64.

Despues, una fase de destilacion GKD on-policy en la que los rollouts del estudiante se supervisan token a token por el profesor de 8B mediante una KL inversa sesgada (`Skewed Reverse KL`) con `alpha = 0.85`, orientada a modo (*mode-seeking*). Finalmente, una fase de pulido con GRPO sobre 640 rollouts on-policy con `G = 8`, puntuados directamente por los auto-jueces de significado y naturalidad del modelo de 32B (esquema Dual-LoRA Self-Judge). En cada fase los adaptadores se fusionan y el modelo se publica como un `bfloat16` autonomo. No se detallan los datos de entrenamiento, el numero de tokens ni la composicion del dataset.

## Capacidades

- Reescritura de texto en ingles: convierte enunciados de hablantes no nativos en ingles natural e idiomatico, adaptandose a un registro social indicado (por ejemplo, `everyday_social`).
- Preservacion de contenido: mantiene nombres propios, cifras, detalles tecnicos o academicos, clausulas y polaridad de las negaciones segun el prompt de sistema de la model card.
- Modo sin traza de razonamiento: funciona con `enable_thinking=False`, emitiendo unicamente la reescritura final sin explicaciones.
- Conversacion: la model card etiqueta el modelo como `conversational` y compatible con plantilla de chat de Qwen3.
- Integracion en pipelines: etiquetas `text-generation-inference` y `endpoints_compatible`.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Reescritura de correos profesionales: el modelo recibe un borrador escrito por un hablante no nativo con registro formal y devuelve una version idiomatica que mantiene nombres, cifras y compromisos, adecuado porque su dubrica se centra en preservar el contenido factual mientras mejora la naturalidad.
- Pulido de mensajes de atencion al cliente: se antepone el enunciado no nativo y un registro `everyday_social` o formal para obtener una respuesta natural antes de enviarla, con un coste de inferencia de un modelo de 4B.
- Mejora de textos academicos o tecnicos: el prompt de sistema exige conservar detalles academicos y tecnicos, de modo que se puede usar como paso de post-edicion sobre parrafos de articulos o documentacion escritos por autores no nativos.
- Preprocesado de datos para entrenamiento: normalizar enunciados no nativos de un corpus antes de usarlos en tareas de clasificacion o generacion, reduciendo el ruido de estilo sin alterar el contenido.
- Soporte multilenguaje en productos: el caso de uso documentado indica que acepta enunciados no nativos y los reescribe en ingles nativo; sin embargo, la lista de idiomas fuente no esta disponible, por lo que su aplicacion a idiomas concretos debe validarse.
- Generacion de variantes de estilo en marketing o redes sociales: dado el parametro de registro, se puede pedir una misma idea en registros distintos (`everyday_social`, formal) para A/B testing de tono.
- Despliegue en produccion con latencia baja: al no generar traza de razonamiento y tener 4B parametros en `bfloat16`, es viable ejecutarlo en una GPU consumer o compartida para tareas de reescritura por lotes.

## Benchmarks y rendimiento

La model card publica una tabla de evaluacion sin traza de razonamiento sobre conjuntos no vistos:

| Modelo | test_v1 CalqElim | test_v1 Bi-NLI | test_v1 32B-Nativeness | test_v2_hard CalqElim | test_v2_hard Bi-NLI | JFLEG 32B-Nativeness |
|---|---|---|---|---|---|---|
| Base Qwen3-4B | 84,38 % | 76,36 % | 60,47 % | 69,79 % | 74,38 % | 66,73 % |
| Idiomizer-Qwen3-4B (Prod) | 97,92 % | 82,04 % | 83,9 % | 97,92 % | 84,02 % | 82,36 % |

Las metricas son las reportadas por el autor; no se documentan en la informacion disponible los protocolos exactos de cada una de ellas (CalqElim, Bi-NLI y las puntuaciones de naturalidad y significado generadas por jueces de 32B).

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: alrededor de 8 GB para los pesos, mas la memoria del contexto y del runtime; la model card no publica cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Reduccion a cuantizaciones de 4 u 8 bits: no se documentan variantes GGUF, GPTQ ni AWQ publicadas; la model card solo muestra pesos `safetensors` en `bfloat16`.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM.from_pretrained` con `device_map="auto"`), inferencia compatible con `text-generation-inference` y con `endpoints_compatible`, y uso a traves de la libreria de chat (con `add_generation_prompt=True` y la plantilla de Qwen3). Tambien puede integrarse en vLLM o llama.cpp si se genera el artefacto correspondiente, aunque no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Idiomizer-Qwen3-4B | 4.022.468.096 | No disponible | Apache 2.0 | Repositorio de Hugging Face |
| Qwen3-4B (modelo base) | 4.022.468.096 | No disponible | Apache 2.0 | Repositorio de Hugging Face |
| Idiomizer-Qwen3-8B-TA | No disponible | No disponible | No disponible | Referenciado por el autor |
| Idiomizer-Qwen3-32B-GRPO-R2 | No disponible | No disponible | No disponible | Referenciado por el autor |

La comparativa de rendimiento con el modelo base Qwen3-4B esta disponible en la tabla de benchmarks; para los modelos Idiomizer de 8B y 32B, que actuan como profesores, no se aportan datos de rendimiento ni fichas de parametros en la informacion proporcionada, salvo su uso como jueces y profesores. No se han identificado otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo, puede introducir cambios de contenido o inventar detalles al reescribir; el prompt de sistema exige preservar nombres, cifras y polaridad, pero no hay garantia automatica de ello.
- Sesgos: no se documentan analisis de sesgo.
- Idiomas: no se publica una lista de idiomas soportados, por lo que el rendimiento fuera del par no nativo a ingles idiomatico no esta verificado.
- Licencia: Apache 2.0 heredada de Qwen3-4B; no se documentan restricciones adicionales para uso comercial en la model card.
- Validacion: no se documentan evaluaciones independientes ni el protocolo exacto de los conjuntos `test_v1`, `test_v2_hard` y del test de juez de 32B; los resultados son reportados exclusivamente por el autor.
- Implementacion: la reescritura correcta depende de usar el prompt de sistema y el registro social en el formato indicado; un uso fuera de ese esquema puede degradar la calidad.
- Cuidado con las etiquetas: el autor indica que la salida no debe incluir etiquetas think; si se usan plantillas de chat de Qwen3, conviene mantener `enable_thinking=False` para evitar trazas no deseadas.
- Contexto maximo: no disponible; la ventana de contexto de Qwen3-4B no se declara en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdsdsddds/Idiomizer-Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Profesor de 32B referenciado: https://huggingface.co/sdsdsddds/Idiomizer-Qwen3-32B-GRPO-R2
- Profesor de 8B referenciado: https://huggingface.co/sdsdsddds/Idiomizer-Qwen3-8B-TA
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
