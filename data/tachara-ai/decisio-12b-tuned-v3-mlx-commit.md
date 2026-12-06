# tachara-ai/Decisio-12b-tuned-v3-mlx-commit

## Resumen

Decisio-12b-tuned-v3-mlx-commit es un modelo afinado a partir de google/gemma-4-12B-it, desarrollado por tachara-ai, especializado en responder preguntas cerradas sobre un texto (si/no, eleccion unica entre opciones, puntuacion en una escala) devolviendo una probabilidad para cada opcion en un unico forward pass, sin generar texto. No es un modelo conversacional al uso: es un clasificador de decision calibrado que se integra con el servidor open source decisio (a partir de la version 0.51.1) y que sustituye la generacion autoregresiva por una lectura directa de probabilidades sobre las opciones definidas por el usuario.

El modelo parte de Gemma 4 12B (11.907.350.272 parametros) y se ha afinado con un adaptador LoRA fusionado en los pesos. Esta variante concreta es el sabor "commit" en cuantizacion MLX de 6 bits (unos 9 GB de repo), pensada para ejecutarse en Macs con Apple Silicon. El autor reporta una mejora de +11,1 puntos de precision sobre el modelo base en 5.000 preguntas reservadas (78,8% frente a 67,7%), manteniendo el rendimiento fuera de distribucion (83,9% frente a 83,2% del base en 1.178 preguntas).

Su relevancia radica en el enfoque: en lugar de pedir a un LLM que "responda" y parsear la salida, expone probabilidades directamente utilizables en pipelines de decision (enrutado de tickets, moderacion, scoring), con calibracion declarada y un calculador determinista para importes y fechas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), afinado con LoRA fusionado; cabecera de decision sobre opciones |
| Parametros totales | 11.907.350.272 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6 bits (esta variante); el autor publica tambien bf16, FP8 y MLX 8 bits en otros repositorios |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 6 bits); repo de 9,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 4 (12B) al que se le ha aplicado un ajuste fino supervisado mediante LoRA, posteriormente fusionado en los pesos. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El ajuste esta orientado a una tarea concreta: dado un texto de estado y un conjunto de preguntas tipadas (si/no, eleccion entre hasta 255 opciones, puntuacion en una escala definida por el usuario), el modelo produce una distribucion de probabilidad sobre las opciones en un solo forward pass, sin decodificacion autoregresiva.

La innovacion principal es el paradigma de "decision en un paso": no hay texto que parsear ni alucinacion de formato, y las probabilidades se pueden usar directamente. El autor declara calibracion: cuando el modelo indica 80%, acierta aproximadamente el 80% de las veces a las temperaturas con las que se distribuye el repositorio. Existen dos sabores, "commit" (para respuestas si/no sobre las que actuar) y "calibrated" (cuando se usan las probabilidades como tales). Ademas, el servidor decisio incorpora un calculador determinista para lineas de factura, nominas y fechas que se antepone al modelo, y un modo de imagenes que usa el adaptador de vision del modelo base (unos 100 MB, descargado automaticamente); el ajuste de esta variante es solo textual.

## Capacidades

- Clasificacion binaria (si/no) con probabilidad de "si" en el campo `noul`.
- Eleccion unica entre hasta 255 opciones con distribucion de probabilidades y nivel de confianza.
- Puntuacion en una escala definida por el usuario, devolviendo el nivel esperado y su distribucion.
- Multiples preguntas por peticion en un solo forward pass.
- Calibracion de probabilidades declarada por el autor (fiabilidad cercana a la diagonal).
- Calculador determinista para importes de facturas, nominas, fechas y horas (via decisio 0.51.1).
- Lectura de imagenes mediante el adaptador de vision del modelo base (no afinado en esta variante; el calculador, las tareas y el modo thinking no se ejecutan en peticiones con imagen).
- Sin soporte documentado de tool calling generativo, agentes multi-paso ni modo thinking en esta variante: el modelo no genera texto.

## Casos de uso

- Enrutado de tickets de soporte: enviar el texto del ticket y preguntas de tipo choice (equipo: billing, access, bug, other) y noul (urgente si/no) para asignar cola y prioridad automaticamente, usando las probabilidades como umbral de escalado.
- Triaje de incidencias en produccion: clasificar alertas por severidad en una escala (none, minor, major, critical) y decidir si se pagina al equipo de guardia segun la probabilidad del nivel superior.
- Moderacion de contenido: preguntas si/no sobre politicas concretas (spam, toxicidad, suplantacion) con probabilidad de "si" como senal para revision humana o bloqueo automatico.
- Extraccion de decisiones en formularios: dado un texto libre de solicitud, responder preguntas cerradas sobre elegibilidad, categoria o documentacion faltante, sin necesidad de parsear respuestas generadas.
- Verificacion de facturas y nominas: combinar el calculador determinista con preguntas de tipo noul (importe correcto si/no) para validar lineas de factura o nominas en un pipeline de contabilidad.
- Analisis de imagenes en inspeccion: con el modo images activado, responder preguntas cerradas sobre una foto (por ejemplo, "el cielo esta despejado si/no") usando el adaptador de vision del base, util en triaje visual.
- Scoring de leads o riesgo: puntuar oportunidades o solicitudes en una escala definida y usar la distribucion de probabilidad para priorizar colas de trabajo.

## Benchmarks y rendimiento

Datos publicados en la model card (precision sobre preguntas reservadas, lectura en bf16 con el mismo formato de prompt):

| Metrica | Base Gemma 4 12B | Decisio 12B anterior | Decisio v3 |
|---|---|---|---|
| Precision en 5.000 preguntas reservadas | 67,7% | 71,6% | 78,8% |
| Precision en 1.178 preguntas fuera de distribucion | 83,2% | no disponible | 83,9% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no esta orientado a generacion de texto.

## Requisitos de hardware

- VRAM/RAM estimada: unos 9 GB para esta variante MLX 6 bits; 12 GB para FP8 y MLX 8 bits; 22 GB para bf16 (segun el autor).
- Ejecucion en Mac con Apple Silicon mediante MLX (requisito de esta variante); en GPU con vLLM u Ollama segun la model card.
- Cabe en GPUs de consumo con 12-16 GB de VRAM en cuantizaciones de 6-8 bits; en Macs con memoria unificada de 16 GB o mas.
- Despliegue: servidor decisio (`decisio[mlx]`, backend MLX) o vLLM; tambien Ollama segun la model card.
- Latencia: el tagger del calculador se ejecuta en CPU y anade decenas de milisegundos a las peticiones cuyo texto lee; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decisio-12b-tuned-v3-mlx-commit | 11,9B | no disponible | Clasificacion por probabilidades en un forward pass | Apache 2.0 | Hugging Face (8 variantes) |
| google/gemma-4-12B-it | 12B | no disponible | LLM generativo conversacional | Gemma (terminos propios) | Hugging Face |
| Decisio 12B tuned anterior | 12B | no disponible | Clasificacion por probabilidades | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar con otras familias de clasificadores; la comparacion disponible es la del propio autor frente al base y la version anterior.

## Limitaciones y advertencias

- El modelo no genera texto: solo responde preguntas cerradas definidas por el usuario; no sirve para chat, redaccion ni codigo.
- El ajuste es solo textual; la lectura de imagenes depende del adaptador de vision del base y no esta afinada.
- No se declaran idiomas soportados; el rendimiento fuera del ingles no esta documentado.
- Riesgo de calibracion degradada fuera de la distribucion de entrenamiento; el autor solo garantiza calibracion a las temperaturas con las que se distribuye el repositorio.
- Requiere decisio 0.51.1 o superior; esta variante MLX esta atada a Macs con Apple Silicon.
- El calculador, las tareas y el modo thinking no se ejecutan en peticiones con imagenes.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propios terminos que deben respetarse.
- Con 81 descargas y 0 likes, es un modelo muy reciente y poco validado por la comunidad; conviene evaluarlo en el dominio propio antes de produccion.
- No se documenta la longitud de contexto, lo que limita el diseno de pipelines con textos largos.

## Enlaces

- Hugging Face: https://huggingface.co/tachara-ai/Decisio-12b-tuned-v3-mlx-commit
- Repositorio decisio: https://github.com/aminry/decisio
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorios del autor (ocho variantes de Decisio v3): https://huggingface.co/tachara-ai
