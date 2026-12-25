# stigma604/clef-2-iqr-v4

## Resumen

Clef-2 (IQR-V4 para Radiance) es una cuantizacion no oficial de `Cloudflare/clef-2`, un modelo de decision que, dado un estado textual o JSON, devuelve probabilidades para preguntas tipadas sobre ese estado. Lo publica el usuario `stigma604` como contenedor listo para el motor de inferencia Radiance (version 2.13.0), con el objetivo de ejecutarlo en una unica GPU de 32 GB.

El paquete ocupa 39,3 GiB en disco y sirve contexto de 32K consumiendo 28,7 GiB de VRAM en una Radeon AI PRO R9700. La cuantizacion es IQR-V4 (receta de StillDeadcode para arquitecturas MoE tipo Qwen4-35B-A3B, con la cabeza de salida en BF16) y el contenedor repackea pesos, cabeza Clef y tokenizador en un archivo `.rad`, eliminando el bloque de prediccion multi-token.

Su relevancia es practica: permite autoalojar un modelo de decision con probabilidades calibradas para preguntas con tipo, sin depender del servicio hospedado en OpenRouter, a cambio de una pequena deriva en las respuestas (8,3% de respuestas cambiadas frente al modelo alojado en una prueba de 651 preguntas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (receta Qwen4-35B-A3B) con cabeza Clef de decision; no se detalla la arquitectura exacta en la informacion disponible |
| Parametros totales | no disponible (receta asociada a Qwen4-35B-A3B, sin cifra confirmada para este checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (contexto servido segun el autor) |
| Tipos de cuantizacion | IQR-V4 (pesos cuantizados, cabeza de salida en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance `.rad` (`clef-2-iqr-v4.rad`, 39,3 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `Cloudflare/clef-2` en BF16, convertido con `rad-convert` de Radiance 2.13.0. La receta IQR-V4 aplicada es la de StillDeadcode para Qwen4-35B-A3B, modificada para mantener la cabeza de salida en BF16, ya que la cabeza Clef lee directamente esa salida. El contenedor repackea pesos cuantizados, cabeza Clef y tokenizador en un unico archivo `.rad` y omite el bloque de prediccion multi-token del modelo base.

La calibracion se hizo en CPU con 76 secuencias y 65.195 tokens, generadas a partir de `HuggingFaceH4/no_robots` (CC BY-NC 4.0). De los 10.240 expertos, 3.081 vieron suficiente texto para calcular sus propias estadisticas; el resto usa la media de su capa. La conversion se ejecuto en dos tarjetas distintas con resultado byte a byte identico. No hay informacion sobre el entrenamiento original de `Cloudflare/clef-2` (datos, RLHF/DPO o innovaciones de atencion) en la informacion disponible.

## Capacidades

- Modelo de decision: recibe un estado (texto o JSON) y una o varias preguntas tipadas, y devuelve probabilidades por opcion o por respuesta si/no.
- API especifica `/v1/systemone` del motor Radiance, con campos `state` y `questions` y tipos de pregunta como `noul`.
- Procesamiento de estados textuales y JSON; las entradas de imagen y video no se han probado.
- Ejecucion sobre una sola GPU AMD (ROCm, arquitectura gfx1201) con `tp: 1`.
- Soporte de batching (hasta ocho peticiones simultaneas en las pruebas del autor), aunque con deriva en las respuestas.
- No se documentan capacidades de generacion libre, tool calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Clasificacion de incidencias en operaciones: enviar el estado de un sistema (por ejemplo, "The server room is on fire.") y preguntas tipadas como "Is this an emergency?" para obtener una probabilidad y disparar alertas con umbral configurable.
- Enrutado de tickets de soporte: pasar el texto del ticket como estado y preguntas de tipo opcion multiple (categoria, prioridad, equipo) para asignar colas de forma automatica con puntuaciones calibradas.
- Moderacion y politicas de contenido: evaluar un texto frente a preguntas si/no tipadas y usar la probabilidad resultante como senal en un pipeline de revision.
- Validacion de datos estructurados: usar estados JSON (por ejemplo, registros de formularios) para comprobar condiciones logicas mediante preguntas tipadas en lugar de escribir reglas ad hoc.
- Triage en entornos sanitarios o de emergencias: con contexto de 32K se pueden incluir historiales largos y consultar varias preguntas de decision sobre el mismo estado en una sola peticion.
- Automatizacion de QA sobre registros: dado un log o salida JSON, formular preguntas como "hay un error critico" y agregar las probabilidades en un panel de monitorizacion.
- Evaluacion reproducible en local: al ser un contenedor autocontenido en Radiance, sirve para pruebas de regresion en un solo equipo con GPU de 32 GB, siempre enviando peticiones de una en una si se necesita repetibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica comparativas de fidelidad frente al modelo alojado en OpenRouter sobre 150 peticiones de texto con 651 preguntas:

| Comparativa | Respuestas cambiadas | Desplazamiento medio de probabilidad | Mayor desplazamiento |
|---|---|---|---|
| Este archivo, una peticion a la vez | 54 de 651 (8,3%) | 0,047 | 0,44 |
| Este archivo, ocho peticiones a la vez | 59 de 651 (9,1%) | 0,048 | 0,50 |
| IQ8R, una peticion a la vez | 49 de 651 (7,5%) | 0,042 | 0,39 |
| Modelo alojado, preguntado dos veces | 8 de 651 (1,2%) | 0,007 | 0,15 |

Desglose por margen: con margen del modelo alojado superior a 0,3 (409 preguntas) cambiaron 3 respuestas (0,7%); con margen inferior a 0,1 (111 preguntas) cambiaron 37. El autor advierte que no existe referencia en precision completa, por lo que estas cifras mezclan el efecto de la cuantizacion con diferencias entre Radiance y el servicio alojado.

Latencia con prompts unicos de unos 1.400 tokens en una R9700:

| Escenario | Este archivo | Alojado (OpenRouter) |
|---|---|---|
| Una peticion, mediana / p95 | 150 / 355 ms | 239 / 303 ms |
| Ocho a la vez, mediana / p95 | 1.057 / 1.832 ms | 267 / 372 ms |
| Ocho a la vez, peticiones por segundo | 7,3 | 27,9 |

## Requisitos de hardware

- VRAM: 28,7 GiB en servicio con contexto de 32K en una Radeon AI PRO R9700; tamano en disco de 39,3 GiB.
- GPU recomendadas: una Radeon AI PRO R9700 (gfx1201, 32 GB) es el objetivo declarado; no hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: cabe en tarjetas de 32 GB; el autor indica que el modelo cabe "en una tarjeta de 32 GB", sin confirmar modelos concretos de consumo.
- Opciones de despliegue: contenedor Docker `stilldeadcode/radiance:2.13.0` con ROCm (`/dev/kfd`, `/dev/dri`, `ROCR_VISIBLE_DEVICES=0`), sin plugins adicionales; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 150 ms y p95 de 355 ms por peticion en serie; 7,3 peticiones por segundo con ocho concurrentes en una R9700.
- Tensor parallel: fijado a `tp: 1` (la cabeza Clef solo se ejecuta en una tarjeta).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Fidelidad frente al alojado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-iqr-v4 (este) | Cuantizacion IQR-V4 de clef-2 | 32K | 8,3% de respuestas cambiadas | Apache 2.0 | Hugging Face, contenedor `.rad` |
| clef-2-iq8r | Cuantizacion IQ8R de clef-2 | no disponible | 7,5% de respuestas cambiadas | Apache 2.0 | Hugging Face, contenedor `.rad`; mas grande |
| Cloudflare/clef-2 | Modelo base (BF16) | no disponible | referencia | Apache 2.0 | Hugging Face; servicio en OpenRouter |

## Limitaciones y advertencias

- Las respuestas dependen del batching: en serie dos ejecuciones fueron identicas, pero con ocho peticiones a la vez 35 de 651 respuestas difirieron respecto a la ejecucion en serie; la causa es desconocida. Enviar de una en una si se necesita repetibilidad.
- Radiance 2.13.0 anade un token por pregunta al codificar el prompt frente al modelo alojado; usar identificadores de pregunta que empiecen por digito (`0urgent`, no `urgent`) evita el problema. El efecto medido es pequeno (57 respuestas cambiadas con ids simples frente a 54 con ids con digito).
- Imagenes y video no se han probado; solo se validaron estados de texto y JSON.
- Los datos de calibracion proceden de `HuggingFaceH4/no_robots` (CC BY-NC 4.0) y las peticiones de prueba se construyeron con el mismo dataset, por lo que puede haber solapamiento entre calibracion y prueba.
- No hay referencia en precision completa, por lo que la fidelidad medida no aisla el efecto de la cuantizacion.
- La calibracion solo cubrio 3.081 de los 10.240 expertos; el resto usa la media de su capa, lo que puede degradar la precision en dominios poco representados.
- Riesgo de alucinacion y sesgos: no se han documentado sesgos conocidos en la informacion disponible, pero al ser un modelo de probabilidades, una respuesta puede variar con pequenos cambios de contexto cerca del umbral de 0,5.
- Licencia Apache 2.0, pero esta es una cuantizacion no oficial: no es una publicacion de Cloudflare ni de Qwen, y el bloque de prediccion multi-token se ha eliminado.
- La dependencia del motor Radiance y de la arquitectura gfx1201 limita el despliegue a entornos ROCm compatibles.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica escaso uso validado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stigma604/clef-2-iqr-v4
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Construccion alternativa IQ8R: https://huggingface.co/stigma604/clef-2-iq8r
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Receta de cuantizacion: `clef-2-iqr-v4.recipe` (incluida en el repositorio del modelo)
- Licencia: `LICENSE` (incluida en el repositorio del modelo)
