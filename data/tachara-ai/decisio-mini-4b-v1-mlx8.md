# tachara-ai/Decisio-mini-4b-v1-mlx8

## Resumen

Decisio-mini-4b-v1-mlx8 es la version cuantizada a 8 bits en formato MLX de Decisio-mini-4b-v1, un ajuste fino completo del modelo base Qwen3.5-4B desarrollado por tachara-ai. A diferencia de un modelo generativo convencional, este modelo no produce texto: dado un texto y un conjunto de preguntas tipadas (si/no, eleccion unica entre hasta 255 opciones, o una puntuacion en una escala definida por el usuario), devuelve una probabilidad para cada opcion en un unico forward pass. Esta disenado para integrarse con decisio, un servidor open source que convierte texto y preguntas en probabilidades accionables sin necesidad de parsear texto generado.

El modelo resuelve el problema de la clasificacion y decision estructurada sobre texto libre con una interfaz tipada y probabilistica, lo que lo hace adecuado para pipelines de enrutamiento, triaje y puntuacion donde se necesita una salida numerica calibrada en lugar de una respuesta en lenguaje natural. Incluye un calculador que inyecta valores exactos (lineas de factura, fechas y horas) delante del modelo, y soporta lectura de imagenes mediante una torre de vision en bf16 incluida en el repositorio.

Esta version MLX esta pensada para Apple silicon y ocupa 4.5 GB de pesos. Segun el autor, reproduce la misma respuesta principal que el modelo bf16 en el 98.8% de 2.389 preguntas retenidas, con una latencia mediana de 297 ms por pregunta en un M5 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), ajuste fino completo; torre de vision separada en bf16 |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (medido con peticiones de hasta 32k tokens de texto) |
| Tipos de cuantizacion | 8 bits, cuantizacion afina por grupos de 64 (MLX); torre de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), vision.safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de aproximadamente 4.200 millones de parametros, y se ha sometido a un ajuste fino completo (no LoRA) para la tarea de decision. La innovacion principal no esta en la arquitectura sino en la interfaz: el modelo lee un texto y un conjunto de preguntas tipadas y emite, en un unico forward pass, una distribucion de probabilidad sobre las opciones de cada pregunta, sin generar texto que haya que parsear. El repositorio incluye un fichero decision_config.json que define el diseno del prompt, las temperaturas, la regla de compromiso para si/no y la configuracion del calculador.

El calculador es un componente externo que coloca delante del modelo valores exactos para lineas de factura, nominas, fechas y horas, de modo que el modelo no tiene que calcularlos. La torre de vision se mantiene en bf16, identica a la del modelo base, y se descarga por separado solo cuando se activan las imagenes. La cuantizacion a 8 bits en grupos de 64 se realizo con mlx-lm 0.32.2 a partir de los pesos bf16 del repositorio original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Respuesta a preguntas cerradas sobre un texto: si/no (tipo `noul`), eleccion unica entre hasta 255 opciones (tipo `choice`) y puntuacion en una escala definida por el usuario (tipo `score`).
- Multiples preguntas por peticion, cada una con su propia distribucion de probabilidad.
- Salida probabilistica calibrada por opcion, sin generacion de texto ni parseo posterior.
- Calculador integrado para valores exactos de facturas, nominas, fechas y horas.
- Lectura de imagenes con `--images on`, con presupuesto de imagen configurable (70 a 1120) y preguntas de tipo Box (localizacion de objetos).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Triaje de tickets de soporte: enviar el texto del ticket y preguntas de tipo `noul` (urgencia), `choice` (equipo responsable) y `score` (severidad) en una sola peticion; el modelo devuelve probabilidades que permiten enrutar con umbrales configurables en lugar de reglas fragiles.
- Clasificacion de correo entrante: decidir entre categorias predefinidas con la probabilidad de cada una, util para bandejas compartidas y flujos de atencion al cliente donde se necesita una decision auditable.
- Moderacion y control de calidad: puntuar contenido en una escala ordinal (por ejemplo, ninguno, leve, grave, critico) y usar la distribucion esperada para priorizar revision humana.
- Extraccion de decisiones en facturas y nominas: con el calculador activo, responder preguntas sobre lineas de factura o importes exactos sin que el modelo tenga que hacer aritmetica, reduciendo errores de calculo.
- Analisis de imagenes en Mac: con `--images on`, responder preguntas sobre escenas sinteticas o fotos reales (incluidas preguntas Box para localizar objetos) en local sobre Apple silicon, con un presupuesto de imagen que acota el coste de fotografias grandes.
- Enrutamiento en pipelines de agentes: usar las probabilidades como senal de decision en un servidor local (decisio) que expone `/v1/systemone`, integrándolo en flujos automatizados que necesitan una salida numerica estable y de baja latencia (297 ms de mediana).
- Despliegue local en portatiles Apple: ejecutar el servidor completo con 4.5 GB de pesos y picos de 6,4 a 9,5 GB segun la longitud del texto, sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Misma respuesta principal que el modelo bf16 | 98,8% de 2.389 preguntas retenidas |
| Diferencia de exactitud frente a bf16 | +0,08 puntos, intervalo del 90% [-0,21, +0,38] |
| Cambio medio de probabilidad por pregunta | 0,006 |
| Memoria de pesos | 4,5 GB |
| Pico de memoria MLX (texto) | 6,4 GB (~8k tokens), 7,3 GB (~16k), 9,5 GB (~32k) |
| Pico del servidor completo | 14,1 GB sobre 2.389 preguntas |
| Latencia mediana por pregunta | 297 ms |
| Latencia percentil 95 | 883 ms |
| Precision en imagenes (257 preguntas) | 90%, igual que bf16 |
| Concordancia de respuestas de imagen | 96% a 99,6% segun presupuesto (70 a 1120) |
| Concordancia de cajas (Box, IoU >= 0,5) | 94% frente al servidor vLLM |
| Tiempo por pregunta Box | ~7 s |
| Coste de imagen nueva | 0,2 s (presupuesto 70), 0,7 s (presupuesto 1120) |

Medido en un Apple M5 Pro con 64 GB. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 4,5 GB de pesos; picos de 6,4 GB con ~8k tokens, 7,3 GB con ~16k y 9,5 GB con ~32k; el servidor completo alcanzo 14,1 GB en la prueba de 2.389 preguntas.
- GPU recomendadas: Apple silicon (M5 Pro medido); no se indica soporte para GPU NVIDIA en esta version MLX.
- Cabe en consumer GPU: si, en equipos Apple silicon con memoria unificada suficiente (64 GB en la prueba); no se especifica el minimo.
- Opciones de despliegue: servidor decisio con backend MLX (`python -m decisio.serve.vllm_engine --backend mlx --base tachara-ai/Decisio-mini-4b-v1-mlx8`), decisio 0.58.0 o superior (0.60.0 para imagenes con presupuesto y Box); mlx-lm puede cargar los pesos pero no aplica el diseno de prompt, la lectura de opciones, las temperaturas, la regla de compromiso ni el calculador.
- Latencia y throughput: 297 ms de mediana y 883 ms en el percentil 95 por pregunta, una peticion a la vez; imagenes de 0,2 a 0,7 s segun presupuesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decisio-mini-4b-v1-mlx8 | 4,2B | no disponible | Decision probabilistica tipada, MLX 8 bits | apache-2.0 | Hugging Face |
| Decisio-mini-4b-v1 (bf16) | 4,2B | no disponible | Decision probabilistica tipada, bf16 | apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | Generacion de texto general | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de decision en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo probabilidades sobre opciones predefinidas; no sirve para tareas de generacion, resumen o conversacion abierta.
- La salida depende del diseno de prompt y de la configuracion de decision_config.json; cargarlo con mlx-lm directamente omite la logica de decisio y produce resultados incorrectos.
- Requiere decisio 0.58.0 o superior; versiones anteriores rechazan este repositorio.
- El calculador y la torre de vision se descargan por separado en un commit fijado; sin ellos, las capacidades correspondientes no estan disponibles.
- La cuantizacion a 8 bits introduce pequenas variaciones en las probabilidades (0,006 de media) y en la respuesta principal (1,2% de discrepancias frente a bf16).
- Solo funciona en Apple silicon; no hay soporte indicado para GPU NVIDIA u otras plataformas en esta version.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas en dominios alejados de los datos de entrenamiento; se desconoce la composicion del dataset.
- La licencia apache-2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen3.5-4B y de los componentes descargados por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tachara-ai/Decisio-mini-4b-v1-mlx8
- Modelo base bf16: https://huggingface.co/tachara-ai/Decisio-mini-4b-v1
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio decisio: https://github.com/aminry/decisio
- Documentacion de decisio: https://github.com/aminry/decisio (documentacion referenciada en la model card)
