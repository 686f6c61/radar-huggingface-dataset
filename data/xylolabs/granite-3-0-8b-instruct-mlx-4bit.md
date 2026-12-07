# Xylolabs/granite-3.0-8b-instruct-MLX-4bit

## Resumen

Xylolabs/granite-3.0-8b-instruct-MLX-4bit es una cuantizacion de 4 bits del modelo IBM granite-3.0-8b-instruct, empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base es un transformer denso de 8.170.848.256 parametros desarrollado por IBM Research, orientado a generacion de texto, conversacion e instrucciones, y publicado bajo licencia Apache 2.0. Esta version concreta la mantiene el usuario Xylolabs y su valor diferencial es el algoritmo de cuantizacion: usa calibracion Hessian OBS con precisiones mixtas (4, 6 y 8 bits) en grupos de 64, manteniendo normas, escalas y sesgos en BF16.

El interes practico de esta ficha radica en que permite ejecutar un modelo de 8B en equipos Apple con 16 GB de memoria unificada, a costa de una perdida de fidelidad medible pero acotada: la divergencia KL media frente a la referencia BF16 en WikiText-2 es de 0,032784 y la coincidencia top-1 es del 92,45 %. Frente a la variante de 8 bits del mismo autor, la 4 bits ocupa 5,99 GB en lugar de 8,68 GB, lo que habilita portatiles y mini-PC de gama media que de otro modo no podrian cargar el modelo.

La model card declara una ventana de contexto utilizable de 32K tokens en todas las configuraciones de hardware listadas, aunque no detalla el contexto nativo del modelo base ni los idiomas soportados. La informacion disponible es fundamentalmente la de la model card de la cuantizacion; el autor no reproduce los benchmarks de IBM para el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base IBM granite-3.0-8b-instruct) |
| Parametros totales | 8.170.848.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens segun la model card de la cuantizacion |
| Tipos de cuantizacion | 4 bits con precision mixta 4/6/8 bits, affine con grupo de 64, calibracion Hessian OBS, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX, libreria mlx |

## Arquitectura y entrenamiento

El modelo subyacente es granite-3.0-8b-instruct de IBM, un transformer denso de aproximadamente 8,17 mil millones de parametros ajustado para seguir instrucciones y mantener conversaciones multi-turno. La model card de esta cuantizacion no aporta detalles sobre la composicion del dataset de entrenamiento, el numero de tokens utilizados ni las tecnicas de alineacion (RLHF, DPO u otras) aplicadas por IBM; esa informacion corresponde a la model card del modelo base y no se reproduce aqui.

La innovacion tecnica de esta version es el proceso de cuantizacion. Xylolabs aplica cuantizacion affine con precision mixta (4, 6 y 8 bits) sobre grupos de 64 pesos, calibrada con el metodo Hessian OBS, y conserva en BF16 las normas, escalas y sesgos. El resultado es un checkpoint de 5,99 GB que mantiene una fidelidad alta respecto a la referencia BF16, con una divergencia KL media de 0,032784 en WikiText-2 y de 0,026210 en prosa reservada, y una coincidencia top-1 del 92,45 % y 91,43 % respectivamente. La variante de 8 bits del mismo autor reduce la divergencia KL a 0,001185 en WikiText-2 y eleva la coincidencia top-1 al 98,24 %, a cambio de 8,68 GB de almacenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruct, heredadas del modelo base granite-3.0-8b-instruct.
- Razonamiento y respuesta a instrucciones complejas dentro del contexto declarado de 32K tokens.
- Generacion de codigo y tareas de matematicas, segun las capacidades del modelo base de IBM (no verificadas de forma independiente en esta cuantizacion).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion nativa en Apple Silicon mediante la libreria MLX.

## Casos de uso

- Asistente de desarrollo en portatil Apple: con 5,99 GB de pesos, el modelo cabe en un MacBook Air o Mac mini de 16 GB de memoria unificada y permite autocompletado, explicacion de codigo y generacion de tests sin conexion a servicios externos.
- Chatbot de atencion al cliente en local: el contexto de 32K tokens permite gestionar conversaciones multi-turno con historial extenso y documentacion de producto inyectada en el prompt, ejecutandose integramente en el dispositivo.
- Procesamiento de documentos en entorno privado: resumen y extraccion de informacion de contratos o informes de hasta decenas de miles de tokens sin enviar datos a la nube, aprovechando la ventana de 32K.
- Prototipado rapido de aplicaciones MLX: sirve como checkpoint de referencia para validar pipelines de inferencia en Apple Silicon antes de escalar a la variante de 8 bits o al modelo BF16.
- Generacion asistida de codigo en editores locales: integrable mediante `mlx_lm.generate` o la API de MLX-LM en flujos de trabajo de escritorio sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto real de la cuantizacion 4 bits frente a 8 bits y BF16 en tareas propias, usando las metricas KL y top-1 publicadas como linea base.
- Educacion e investigacion: permite experimentar con un modelo instruct de 8B en hardware de consumo, con coste cero de infraestructura y licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros).

| Metrica | MLX 4-bit OBS | MLX 8-bit | Referencia BF16 |
|---|---:|---:|---:|
| Tamano | 5,99 GB | 8,68 GB | no disponible |
| KL media WikiText-2 | 0,032784 | 0,001185 | 0 (referencia) |
| Top-1 WikiText-2 | 92,45 % | 98,24 % | 100 % |
| KL media prosa reservada | 0,026210 | 0,001221 | 0 (referencia) |
| Top-1 prosa reservada | 91,43 % | 97,99 % | 100 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 5,99 GB; con overhead de contexto y runtime, se recomienda un minimo de 16 GB de memoria unificada para contexto de 32K.
- Equipos validados por el autor: MacBook Air, Mac mini, MacBook Pro y Mac Studio con 16, 24, 36, 48, 64, 128 o 256 GB de memoria unificada, todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX esta pensado para Apple Silicon; para CUDA seria necesario el modelo base o una cuantizacion GGUF/AWQ equivalente.
- Cabe en GPU de consumo Apple: si, en cualquier Mac con 16 GB o mas de memoria unificada.
- Despliegue: MLX-LM mediante `mlx_lm.generate --model Xylolabs/granite-3.0-8b-instruct-MLX-4bit --prompt "..."`; tambien es compatible con herramientas basadas en MLX como mlx-lm.server para exponer una API compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---:|---:|---|---|
| Xylolabs granite-3.0-8b-instruct-MLX-4bit | 8,17B | 32K | 5,99 GB | Apache 2.0 | Cuantizacion 4-bit OBS para MLX |
| Xylolabs granite-3.0-8b-instruct-MLX-8bit | 8,17B | 32K | 8,68 GB | Apache 2.0 | Mayor fidelidad (KL 0,001185), requiere mas memoria |
| ibm-granite/granite-3.0-8b-instruct (BF16) | 8,17B | no disponible en esta ficha | no disponible | Apache 2.0 | Referencia de maxima calidad; requiere hardware con mas memoria o GPU |

## Limitaciones y advertencias

- La cuantizacion 4 bits introduce degradacion medible: un 7,55 % de tokens con top-1 distinto del BF16 en WikiText-2 y un 8,57 % en prosa reservada. En tareas sensibles a la precision (codigo, matematicas, extraccion de datos) conviene validar los resultados o usar la variante de 8 bits.
- La model card no documenta sesgos del modelo base ni del proceso de cuantizacion; los sesgos de granite-3.0-8b-instruct deben consultarse en su model card original.
- Riesgo de alucinacion inherente a los modelos de 8B en tareas de conocimiento factual; no hay evaluaciones publicadas en esta ficha que lo cuantifiquen.
- Idiomas soportados no declarados en la informacion disponible; no se puede garantizar un rendimiento multilingue homogeneo.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en servidores con GPU NVIDIA o AMD.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor de la cuantizacion no ofrece garantias sobre el comportamiento del checkpoint cuantizado en produccion.
- El contexto de 32K declarado en la model card no se acompana de evaluaciones de rendimiento en contextos largos; es posible que la calidad decaiga cerca del limite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-4bit
- Variante de 8 bits: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
