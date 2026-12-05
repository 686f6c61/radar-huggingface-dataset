# p-hoep/jevma-4-E2B-it-L25-v2-hard-8bit

## Resumen

jevma-4-E2B-it-L25-v2-hard-8bit es una build cuantizada a 8 bits (INT8 mediante bitsandbytes) del modelo p-hoep/jevma-4-E2B-it-L25-v2-hard, publicado por el usuario p-hoep. Se trata de un modelo especializado en toma de decisiones entre opciones discretas: dado un contexto y una lista de alternativas, devuelve una distribucion de probabilidad calibrada sobre cada opcion en una sola pasada. No es un generador de texto conversacional al uso, sino un cabezal de decision construido sobre un backbone de texto Gemma 4 E2B de 25 capas.

El modelo combina tres piezas: el backbone de texto Gemma 4 E2B cuantizado a INT8, un cabezal de opciones permutacionalmente equivariante (`EquivariantOptionHead`) mantenido en float32 sin cuantizar, y 6 tokens de pausa latentes junto con una temperatura aprendida por prompt. El resultado son 3.304.504.601 parametros totales con un peso en disco de aproximadamente 5,06 GB.

Su relevancia radica en el enfoque: en lugar de generar una respuesta autoregresiva, ofrece probabilidades calibradas en una unica pasada sobre un numero ilimitado de opciones, lo que lo hace adecuado para sistemas de enrutamiento, clasificacion con muchas clases o seleccion de acciones en agentes. La licencia es Apache 2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de texto Gemma 4 E2B de 25 capas + cabezal `EquivariantOptionHead` permutacionalmente equivariante en float32 + 6 tokens de pausa latentes + temperatura aprendida por prompt |
| Parametros totales | 3.304.504.601 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048+ tokens (truncado por el medio, middle-truncated) |
| Tipos de cuantizacion | INT8 (bitsandbytes) en el backbone; cabezal en float32 sin cuantizar |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura parte de un backbone transformer de texto Gemma 4 E2B con 25 capas, cuantizado a INT8 con bitsandbytes. Sobre el se monta un cabezal de decision denominado `EquivariantOptionHead`, que se mantiene en float32 y es permutacionalmente equivariante: la salida para un conjunto de opciones no depende del orden en que se presenten. El modelo incorpora ademas 6 tokens de pausa latentes y una temperatura aprendida por prompt, lo que permite obtener probabilidades calibradas en una sola pasada. El contexto largo se gestiona mediante truncado por el medio (se conservan inicio y final del contexto).

El entrenamiento se asocia al dataset SargeDev/jev-distill-corpus-v3, segun las etiquetas de la model card, e incluye tecnicas de calibracion y un enfoque de sistema 1 (respuesta rapida, no deliberativa). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Decision entre opciones discretas con probabilidades calibradas en una unica pasada.
- Numero de opciones ilimitado, sin restriccion de cardinalidad en la lista de alternativas.
- Invariancia al orden de las opciones gracias al cabezal equivariante.
- Manejo de contextos largos mediante truncado por el medio (2048+ tokens).
- Salida de probabilidades calibradas por prompt mediante temperatura aprendida.
- Enfoque de sistema 1: inferencia rapida sin razonamiento multi-paso explicito.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: tokens de pausa latentes (6) y calibracion por prompt.

## Casos de uso

- Enrutamiento de incidencias en operaciones: dado un contexto de alerta (por ejemplo, CPU al 100% en una replica), el modelo elige entre acciones predefinidas como failover, reinicio o silenciar alertas, devolviendo probabilidades que permiten fijar umbrales de automatizacion.
- Clasificacion con muchas clases: al aceptar un numero ilimitado de opciones, sirve para asignar tickets, correos o documentos a taxonomias amplias sin reentrenar un clasificador dedicado.
- Seleccion de acciones en agentes: integrado en un bucle de agente, el modelo puntua las acciones candidatas disponibles en cada paso y el sistema escoge la de mayor probabilidad calibrada.
- Moderacion y triaje de contenido: clasificar un texto entre categorias de politica (permitir, revisar, bloquear) con probabilidades que permiten derivar a revision humana en casos de baja confianza.
- Sistemas de recomendacion de siguiente paso: en asistentes de soporte, sugerir la accion mas probable entre un conjunto de respuestas o derivaciones, usando la calibracion para ordenar sugerencias.
- Automatizacion de decisiones con umbral: en pipelines de CI/CD o gestion de infraestructura, decidir entre continuar, revertir o escalar segun el contexto del fallo, aprovechando la inferencia en una sola pasada para baja latencia.
- Extraccion de intencion en dialogos: mapear la ultima intervencion del usuario a una de las intenciones soportadas por el sistema, con contexto truncado por el medio para conservar el inicio y el final de la conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso en disco es de aproximadamente 5,06 GB; en INT8 se requiere del orden de 5-6 GB de VRAM solo para los pesos, mas overhead de activaciones y del cabezal en float32.
- GPU recomendadas: tarjetas con al menos 8 GB de VRAM para inferencia comoda; A100, H100 o RTX 4090 ofrecen margen amplio para lotes mayores.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante), siempre que se gestionen bien las activaciones.
- Opciones de despliegue: al usar bitsandbytes y safetensors, el camino natural es transformers con bitsandbytes y accelerate; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2-hard-8bit | 3.304.504.601 | 2048+ (truncado por el medio) | Decision entre opciones calibrada, equivariante | apache-2.0 | Hugging Face |
| p-hoep/jevma-4-E2B-it-L25-v2-hard (base sin cuantizar) | no disponible | 2048+ | Mismo enfoque, pesos sin cuantizar | apache-2.0 | Hugging Face |
| Gemma 4 E2B (backbone subyacente) | no disponible | no disponible | Generacion de texto general | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no esta pensado como generador de texto conversacional, sino como cabezal de decision entre opciones.
- Solo soporta ingles; el uso en castellano u otros idiomas no esta garantizado.
- Contexto limitado a 2048+ tokens con truncado por el medio, lo que puede perder informacion central en contextos muy largos.
- Riesgo de alucinacion y de calibracion deficiente fuera de la distribucion de entrenamiento; las probabilidades deben validarse en el dominio de uso.
- Sin datos publicados sobre sesgos; al derivar de Gemma 4 conviene auditar sesgos en el dominio concreto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema minimo, documentacion escasa y sin benchmarks publicados.
- La cuantizacion INT8 del backbone puede degradar ligeramente la calidad respecto al modelo base sin cuantizar.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del backbone Gemma 4.
- El codigo de ejemplo de la model card importa un paquete `jevmma` que no se detalla en la informacion disponible; verificar su disponibilidad antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard-8bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard
- Repositorio de codigo y benchmarks: https://github.com/P-Hoep/Jevma-2b
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
