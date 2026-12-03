# tachara-ai/Decisio-mini-4b-v1-calibrated

## Resumen

Decisio-mini-4b-v1-calibrated es un ajuste fino completo del modelo Qwen3.5-4B desarrollado por tachara-ai, disenado especificamente para responder preguntas cerradas sobre un texto y devolver una distribucion de probabilidad sobre cada opcion en lugar de generar texto libre. El modelo no genera tokens: realiza un unico forward pass y produce probabilidades calibradas para preguntas de tipo si/no, eleccion multiple (hasta 255 opciones) y puntuacion en una escala definida por el usuario. Se integra con decisio, un servidor open source que expone esta funcionalidad como API.

La propuesta de valor es la precision de la lectura probabilistica: segun el autor, supera a su modelo base en 26,9 puntos porcentuales en un conjunto de 800 preguntas retenidas (80,9 % frente a 54,0 %) y en 14,3 puntos en 11 870 preguntas de cinco conjuntos (71,7 % frente a 57,4 %). Ademas, conserva la torre de vision del modelo base, lo que permite plantear preguntas cerradas sobre imagenes.

Con 4 659 865 088 parametros y pesos en bf16 de 9,3 GB, esta pensado para desplegarse en una sola GPU NVIDIA con vLLM. La version "calibrated" se distingue de la variante "commit" (mismos pesos) por no aplicar reglas de compromiso si/no, de modo que las probabilidades reflejan la probabilidad real de acierto de cada opcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), ajuste fino completo del modelo base Qwen/Qwen3.5-4B |
| Parametros totales | 4 659 865 088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se somete a un ajuste fino completo. La innovacion principal no esta en la arquitectura, que hereda del modelo base, sino en la cabeza de decision: en lugar de generar texto que luego haya que parsear, el modelo lee las probabilidades asociadas a las letras de opcion en un unico forward pass, con una disposicion de prompt, temperaturas y lectura de opciones definidas por decisio. El repositorio incluye un `decision_config.json` que entrega al servidor esa configuracion (layout de prompt, temperaturas, calculadora y ausencia de regla de compromiso si/no).

El ajuste se realizo sobre preguntas cerradas con respuesta conocida, y el autor reporta mejoras tanto dentro como fuera de la distribucion de entrenamiento (81,1 % en una comprobacion de 1178 preguntas fuera de distribucion, frente a 71,6 % del base). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo incorpora ademas una calculadora externa que resuelve valores exactos de lineas de factura, nominas y fechas, colocada delante del modelo.

## Capacidades

- Respuesta a preguntas cerradas sobre un texto: si/no (tipo `noul`), eleccion entre hasta 255 opciones (tipo `choice`) y puntuacion en una escala definida por el usuario (tipo `score`).
- Salida de una distribucion de probabilidad completa por cada opcion, no solo la respuesta elegida.
- Multiples preguntas por peticion en una sola llamada.
- Calculadora integrada para importes de facturas, nominas, fechas y horas.
- Lectura de imagenes con `--images on` (decisio 0.60.0 o posterior), incluidas preguntas de caja ("donde esta la taza azul").
- Control del presupuesto de tokens por imagen mediante `--image-budget` (70, 140, 280, 560 o 1120).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo esta orientado a una unica pasada de decision.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Triaje de tickets de soporte: enviar el texto del ticket y preguntas de tipo si/no ("requiere respuesta en una hora"), eleccion ("que equipo lo gestiona") y escala ("gravedad"), obteniendo probabilidades accionables para enrutar y priorizar sin parsear texto generado.
- Moderacion de contenido: plantear preguntas cerradas sobre si un texto cumple una politica concreta y usar la probabilidad como umbral configurable, lo que permite ajustar el punto de corte segun el coste de falsos positivos y negativos.
- Clasificacion documental: asignar documentos a categorias definidas por el usuario mediante preguntas de eleccion multiple, con la distribucion completa para detectar casos ambiguos.
- Extraccion de campos con validacion: combinar preguntas cerradas sobre presencia de campos con la calculadora para verificar importes de facturas y nominas de forma exacta.
- Encuestas y anotacion asistida: convertir afirmaciones en puntuaciones de escala con distribucion de probabilidad, util para agregar opiniones o preetiquetar datos de entrenamiento.
- Analisis de imagenes en flujos de inspeccion: con `--images on`, responder preguntas de si/no, eleccion o escala sobre fotografias, graficos, capturas y documentos, o localizar objetos mediante preguntas de caja.
- Enrutamiento de bajo coste en pipelines: al requerir un unico forward pass y no generar texto, encaja como primer filtro barato antes de modelos mayores en arquitecturas de cascada.

## Benchmarks y rendimiento

| Conjunto | Preguntas | Decisio-mini-4b-v1-calibrated | Qwen3.5-4B base | Diferencia |
|---|---|---|---|---|
| Preguntas retenidas | 800 | 80,9 % | 54,0 % | +26,9 pts |
| Cinco conjuntos retenidos | 11 870 | 71,7 % | 57,4 % | +14,3 pts |
| Comprobacion fuera de distribucion | 1178 | 81,1 % | 71,6 % | +9,5 pts |
| Preguntas sobre imagenes | 257 | 89,5 % | 88,7 % | +0,8 pts |

Indice de vision segun `--image-budget` sobre 200 filas del conjunto publico DecisionIndex (fotografias, graficos, capturas, documentos): 45,0 con 70 tokens, 57,5 con 140, 62,3 con 280, 64,7 con 560 y 67,7 con 1120. Una pregunta tardo entre 63 y 80 ms en una RTX PRO 6000. En preguntas de caja sobre fotografias reales, encuentra el objeto con IoU de 0,5 o mas en el 87 % de 151 fotos (igual que Gemma 4 12B); en escenas generadas con distractores baja al 67 % frente al 99 % de Gemma 4 12B.

## Requisitos de hardware

- Pesos en bf16 de 9,3 GB; se requiere una GPU NVIDIA en Linux con vLLM.
- VRAM estimada: aproximadamente 10-12 GB para los pesos mas el coste del contexto y del servidor; no se especifica el consumo exacto en la informacion disponible.
- GPU recomendadas: una unica tarjeta NVIDIA; los benchmarks de vision se midieron en una RTX PRO 6000. No se detallan otras GPU validadas.
- Cabe en GPU de consumo con al menos 12-16 GB de VRAM (por ejemplo, RTX 4090), aunque este dato no se confirma en la informacion proporcionada.
- Despliegue: `python -m decisio.serve.vllm_engine --base tachara-ai/Decisio-mini-4b-v1-calibrated`, con decisio 0.58.1 o posterior (0.60.0 o posterior para imagenes). Requiere Python 3.12.
- vLLM por si solo carga los pesos como un checkpoint Qwen3.5 ordinario, pero no aplica el layout de prompt, la lectura de letras de opcion, las temperaturas ni la calculadora de decisio.
- Latencia de vision: 63-80 ms por pregunta en una RTX PRO 6000. Latencia y throughput de texto: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decisio-mini-4b-v1-calibrated | 4,66 B | no disponible | Decision probabilistica sobre texto e imagenes | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Generacion de texto e imagenes | no disponible | Hugging Face |
| Gemma 4 12B | 12 B | no disponible | Generacion multimodal | no disponible | no disponible |

La comparacion con el modelo base es la mas directa: mismos pesos de partida, pero el ajuste mejora la precision en preguntas cerradas entre 9,5 y 26,9 puntos segun el conjunto. Frente a Gemma 4 12B, el modelo iguala el rendimiento en localizacion de objetos sobre fotos reales (87 % con IoU >= 0,5 en 151 fotos) pero queda por detras en escenas generadas con distractores (67 % frente a 99 %). No se dispone de datos de benchmarks comparables con otros modelos de decision en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en preguntas cerradas; no es un generador de texto general y no debe usarse para tareas de generacion abierta.
- Las probabilidades de la variante calibrated no aplican regla de compromiso si/no; el usuario debe fijar sus propios umbrales.
- La confianza en preguntas de caja no esta calibrada hasta que se carga un mapa de calibracion.
- El rendimiento en escenas generadas con distractores es notablemente inferior al de modelos mayores (67 % frente a 99 %).
- El ajuste se realizo sobre texto; la mejora en vision es marginal (89,5 % frente a 88,7 %) y depende de la torre de vision del modelo base.
- No se detallan sesgos conocidos, idiomas soportados ni composicion del dataset de entrenamiento, lo que limita la evaluacion de riesgos.
- Riesgo de alucinacion: no aplica en el sentido habitual al no generar texto, pero las probabilidades pueden estar mal calibradas fuera de la distribucion de entrenamiento.
- Requiere decisio 0.58.1 o posterior y un entorno Linux con GPU NVIDIA; no se documenta soporte para CPU en produccion (solo un stand-in de CPU usado en la model card para reproducir el ejemplo).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tachara-ai/Decisio-mini-4b-v1-calibrated
- Variante commit: https://huggingface.co/tachara-ai/Decisio-mini-4b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de decisio: https://github.com/aminry/decisio
- Documentacion de decisio: https://github.com/aminry/decisio (referenciada en la model card)
- Tarjeta de evaluacion (EVAL_CARD.md, seccion 10.12): no disponible como enlace directo en la informacion proporcionada
