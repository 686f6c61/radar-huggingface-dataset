# Wasabipapi223/Rebound-gemma-4-E4B

## Resumen

Rebound-gemma-4-E4B es una variante del modelo multimodal Gemma 4 E4B-it de Google, publicada por el usuario Wasabipapi223 (Matt Kraus). No se trata de un fine-tuning convencional: el autor ha modificado dos matrices de pesos (`mlp.down_proj.weight` en las capas 23 y 29) sin entrenamiento ni gradientes, afectando a menos del 1 % de los parametros del modelo. El objetivo es corregir un fallo de comportamiento de Gemma 4 E4B: cuando una llamada a herramienta devuelve un error reparable, el modelo original se detiene y pide al usuario que corrija el dato, en lugar de reintentar con el formato adecuado.

El modelo tiene 7.996.156.490 parametros (aproximadamente 8 000 millones), un repositorio de 16,0 GB en formato safetensors y se distribuye bajo licencia Apache 2.0, la misma que Gemma 4. La arquitectura subyacente es la de Gemma 4 E4B-it, un modelo multimodal de tipo image-text-to-text con soporte de tool calling, function calling y agentes. La relevancia de esta ficha radica en que documenta una intervencion de edicion de pesos orientada a mejorar el comportamiento agéntico en tareas multi-turno con errores de herramienta, un escenario frecuente en pipelines de automatizacion.

El autor reporta mejoras sustanciales en benchmarks de uso de herramientas (BFCL v4 multi-turn de 16,0 % a 29,1 % con thinking desactivado) manteniendo el resto de capacidades casi intactas, a costa de un mayor numero de reintentos en tareas sin solucion y una ligera perdida en el seguimiento de instrucciones detalladas (IFEval de 84,7 % a 83,3 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Gemma 4 E4B (image-text-to-text); no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 7.996.156.490 (aproximadamente 8 000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (8,0 GB) y Q6_K (6,2 GB); no se ofrece 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,0 GB); GGUF en repositorio separado para llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un modelo multimodal de Google disenado para entrada de imagen y texto con soporte de tool calling y function calling. La intervencion de Rebound no implica entrenamiento: no hay gradientes ni fine-tuning, sino una edicion directa de dos matrices de pesos en la proyeccion descendente de los bloques MLP (`mlp.down_proj.weight`) de las capas 23 y 29 (contadas desde 0). La edicion de la capa 29 se orienta a que el modelo actue tras un error que puede corregir y permanezca en silencio cuando falta informacion; la de la capa 23 se orienta a que finalice cuando el mismo error se repite de forma persistente.

El autor documenta que la edicion afecta a menos del 1 % de los numeros del modelo y que la mitad de las tareas de BFCL usadas para evaluar ayudaron a dar forma a las ediciones, mientras que en la otra mitad (no usada para disenar la edicion) la puntuacion pasa de 15,8 % a 31,0 %. Como controles, el autor reporta que la mejor de 20 ediciones aleatorias alcanza 18,6 % en BFCL y que un fine-tuning ordinario con LoRA en un solo intento alcanza 22,4 %, frente al 29,1 % de este modelo. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base, ya que la informacion proporcionada no los incluye.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text), heredados de Gemma 4 E4B-it.
- Soporte de tool calling y function calling, con gestion de errores devueltos por herramientas y reintento con formato corregido.
- Soporte de agentes y razonamiento multi-paso en conversaciones multi-turno con llamadas a herramientas.
- Capacidad de "thinking mode" (etiquetas think) heredada del modelo base, aunque el autor indica que el modelo esta disenado para funcionar con thinking desactivado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad de vision (entrada de imagen) heredada del modelo base; el autor indica que las imagenes y el audio no fueron probados en esta variante.
- Capacidad de decidir cuando reintentar tras un error reparable y cuando detenerse ante errores persistentes.
- Capacidad de invocar la herramienta correcta en el momento adecuado (evaluada con When2Call).

## Casos de uso

- Atencion al cliente automatizada con herramientas: el modelo gestiona conversaciones multi-turno en las que una herramienta devuelve errores de formato (por ejemplo, fechas en DD.MM.YYYY) y reintenta con el dato corregido en lugar de devolver la pregunta al usuario, reduciendo la friccion en flujos de pedidos, reservas o cambios de datos.
- Automatizacion de back-office con APIs: en pipelines donde una llamada falla por validacion de campos, el modelo puede corregir y reintentar la llamada dentro del mismo turno, lo que disminuye el numero de intervenciones humanas en tareas repetitivas como programar entregas o actualizar registros.
- Agentes de soporte en CI/CD y operaciones: el modelo puede integrarse como agente que invoca funciones de despliegue o consulta de estado y reacciona a errores de API reintentando con parametros corregidos, siempre con un limite de pasos para evitar bucles.
- Asistentes de reservas y agenda: escenarios donde el usuario da una fecha en formato natural y la herramienta exige un formato concreto; el modelo reformatea y reintenta, lo que mejora la tasa de exito en tareas de agenda y planificacion.
- Evaluacion de comportamiento agéntico en investigacion: el modelo sirve como caso de estudio de edicion de pesos sin entrenamiento para mejorar el uso de herramientas, util en experimentos sobre interpretabilidad y control de comportamiento en LLM pequenos.
- Despliegue local en entornos con recursos limitados: al ser un modelo de aproximadamente 8 000 millones de parametros con versiones GGUF Q8_0 y Q6_K, puede ejecutarse en llama.cpp en equipos de consumo para prototipos de agentes con tool calling, aceptando la perdida de calidad frente a cuantizaciones de mayor precision.
- Tareas de vision y texto combinados: al heredar el pipeline image-text-to-text de Gemma 4 E4B-it, puede usarse en escenarios que combinan imagen y texto, aunque el autor advierte que las imagenes no fueron probadas en esta variante.

## Benchmarks y rendimiento

| Benchmark | Original (thinking off) | Este modelo | Notas |
|---|---:|---:|---|
| BFCL v4 multi-turn (800 tareas largas de tool-use) | 16,0 % | 29,1 % | Thinking desactivado |
| BFCL v4 multi-turn con sampling normal (media de dos ejecuciones) | 12,6 % | 25,3 % | Thinking desactivado |
| Retry, Repeat or Quit (96 tareas con fallo de herramienta) | 74 % | 98 % | Tareas donde una herramienta falla |
| When2Call: usa la herramienta correcta | 75 % | 81 % | Evaluado en el primer movimiento del modelo |
| When2Call: actua aunque falte algo (menor es mejor) | 14 % | 16 % | Empeora ligeramente |
| BFCL, mitad no usada para disenar la edicion | 15,8 % | 31,0 % | Generalizacion fuera de la mitad de diseno |
| Mejor de 20 ediciones aleatorias (BFCL) | 18,6 % | — | Control |
| Fine-tune ordinario (LoRA), un intento (BFCL) | 22,4 % | — | Control |
| Original con thinking on (BFCL) | 32,5 % | — | Escribe aproximadamente 5 veces mas |
| Este modelo con thinking on (BFCL) | — | 30,9 % | No gana frente a thinking off |
| IFEval (seguimiento de instrucciones detalladas) | 84,7 % | 83,3 % | Ligera perdida |
| Matematicas | sin cambios | sin cambios | Segun el autor |
| GGUF Q8_0 (BFCL, 800 tareas) | 15,4 % | 26,9 % | Tamano 8,0 GB |
| GGUF Q6_K (BFCL, 800 tareas) | 15,9 % | 27,3 % | Tamano 6,2 GB |
| GGUF 4-bit (BFCL) | 14,6 % | 22,8 % | No se ofrece por conservar poco de la mejora |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio safetensors ocupa 16,0 GB, por lo que la inferencia en precision completa requiere al menos aproximadamente 16 GB de VRAM mas margen para activaciones y cache. Con GGUF Q8_0 (8,0 GB) se puede ejecutar en GPU con 8-10 GB de VRAM; con Q6_K (6,2 GB) en GPU con 6-8 GB de VRAM.
- GPU recomendadas: A100, H100 o GPUs de datacenter para precision completa; en consumer, RTX 4090 (24 GB) permite precision completa o Q8_0 con margen, y RTX 3090/4080 (16 GB) permiten precision completa ajustada o Q8_0.
- Cabe en consumer GPU: si, en tarjetas con 8 GB o mas usando GGUF Q8_0 o Q6_K; con 4-bit no se ofrece, por lo que no se recomienda bajar de Q6_K.
- Opciones de despliegue: transformers (AutoProcessor y AutoModelForMultimodalLM, segun el ejemplo de la model card), llama.cpp con los GGUF del repositorio `Wasabipapi223/Rebound-gemma-4-E4B-GGUF`; vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v4 multi-turn (thinking off) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Rebound-gemma-4-E4B (este modelo) | 7.996.156.490 | no disponible | 29,1 % | Apache 2.0 | Hugging Face, GGUF en repo separado |
| google/gemma-4-E4B-it (original) | no disponible en la informacion | no disponible | 16,0 % | Apache 2.0 (Gemma 4) | Hugging Face |
| Gemma 4 E4B-it con fine-tune LoRA (control del autor) | no disponible | no disponible | 22,4 % | Apache 2.0 | No disponible como artefacto publicado |
| Gemma 4 E4B-it con thinking on | no disponible | no disponible | 32,5 % | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de la misma categoria (por ejemplo, otros modelos de aproximadamente 8 000 millones de parametros con tool calling) en la informacion proporcionada, por lo que la comparativa se limita a las variantes de Gemma 4 E4B reportadas por el autor.

## Limitaciones y advertencias

- Sigue fallando aproximadamente 7 de cada 10 tareas largas de BFCL; si no importa el tiempo de espera, el original con thinking activado obtiene una puntuacion ligeramente superior (32,5 % frente a 30,9 %).
- Adivina ligeramente mas cuando falta informacion (When2Call: 16 % frente a 14 % del original). El autor recomienda preguntar al usuario antes de pagos, borrados o cualquier accion permanente.
- Abandona menos tareas sin solucion: 62 % frente a 99 % del original. Se recomienda imponer un limite de pasos en agentes.
- Sigue instrucciones detalladas ligeramente peor: IFEval 83,3 % frente a 84,7 %. Las matematicas no cambian.
- Disenado para thinking desactivado; con thinking activado no gana nada (30,9 % en BFCL frente a 32,5 % del original).
- Imagenes y audio no fueron probados en esta variante.
- La cuantizacion 4-bit no se ofrece porque conserva poco de la mejora (22,8 % frente a 14,6 % del original).
- Licencia Apache 2.0, la misma que Gemma 4; el autor indica que no esta afiliado ni respaldado por Google y que Gemma es una marca de Google LLC.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se reportan datos especificos; el autor advierte del riesgo de actuar con informacion incompleta.
- Limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wasabipapi223/Rebound-gemma-4-E4B
- GGUF para llama.cpp: https://huggingface.co/Wasabipapi223/Rebound-gemma-4-E4B-GGUF
- Modelo base: google/gemma-4-E4B-it (referenciado en los metadatos del Hub)
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio con todos los tests, incluidos los fallos: https://github.com/Mateo610/Weight-Manipulation
- BFCL (Gorilla): https://github.com/ShishirPatil/gorilla
- Retry, Repeat or Quit: https://github.com/farhab9738/Retry-Repeat-Quit
- When2Call (NVIDIA): https://github.com/NVIDIA/When2Call
