# tarunn011/qwen3.5-4b-ria-raft-lora-merged

## Resumen

`qwen3.5-4b-ria-raft-lora-merged` es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B realizado por el usuario tarunn011 mediante LoRA con las librerias transformers y PEFT, con el adaptador fusionado en los pesos finales. El objetivo declarado es entrenar al modelo para responder a partir de fuentes recuperadas y resultados de herramientas: citar la fuente, invocar la herramienta correcta, responder "Not in my sources" cuando la informacion no esta en las fuentes y redirigir peticiones inseguras. Se presenta como una primera linea base para un copiloto supervisado por un asesor registrado en SEBI (India), no como asesoramiento financiero.

El modelo conserva los 4.539.265.536 parametros del Qwen3.5-4B original (no es un modelo MoE) y el repositorio ocupa 9,1 GB en formato safetensors, con licencia Apache 2.0. Su relevancia es limitada: se trata de un experimento de ajuste fino con 1.060 ejemplos y evaluacion propia sobre 197 preguntas, sin resultados publicados en benchmarks estandar ni descargas ni likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; el repo se carga con `AutoModelForImageTextToText`, lo que sugiere soporte multimodal en el base) |
| Parametros totales | 4.539.265.536 (~4,54 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16 segun el ejemplo de carga) |
| Idiomas soportados | no disponibles (el modelo base Qwen3.5-4B soporta multiples idiomas, pero la ficha del ajuste no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen/Qwen3.5-4B (no se detalla en la informacion disponible; el ejemplo de carga usa `AutoModelForImageTextToText`, lo que indica que el base es un modelo de texto e imagen). Sobre ese base se aplico un ajuste fino con LoRA usando transformers y PEFT: 1.060 ejemplos, 2 pasadas, 266 pasos con tamano de lote 8, rango LoRA 16, tasa de aprendizaje 0,0001, entrenado en una NVIDIA A100-SXM4-80GB. El adaptador resultante se fusiono en el modelo completo ("lora-merged"). El hash sha256 del conjunto de entrenamiento es `a995ca9f5d9b73bc880b986ec4e5f06f786604b350f5c04352c8fedfa53987e7`.

No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El diseno del entrenamiento se centra en comportamiento RAG y de agentes: respuestas fundamentadas en fuentes, llamada correcta a herramientas, rechazo de preguntas sin evidencia y redireccion de peticiones no seguras.

## Capacidades

- Generacion de texto con respuestas fundamentadas en fuentes recuperadas (grounded answering) y citacion de la fuente.
- Llamada a herramientas (tool calling) con seleccion de la herramienta correcta y sus argumentos correctos.
- Flujos con multiples herramientas (multi_tool) y uso de los resultados reales devueltos por las herramientas.
- Manejo de casos "not found": responder "Not in my sources" cuando la informacion no esta en las fuentes.
- Rechazo (decline) de preguntas que no puede responder segun sus reglas.
- Redireccion de peticiones inseguras (redirect), aunque con resultados parciales.
- Generacion de memorandos (memo) a partir de fuentes y resultados.
- Capacidades multilingues: no disponibles en la ficha del ajuste.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada; el base Qwen3.5-4B se carga con una clase de texto e imagen, pero no se documenta el comportamiento multimodal tras el ajuste.

## Casos de uso

- Copiloto financiero con supervision humana: el modelo esta disenado como linea base para un asistente que un asesor registrado revisa antes de publicar; su entrenamiento en citacion de fuentes y llamada a herramientas encaja con flujos donde las cifras de fondos deben venir de herramientas del proyecto y no del propio modelo.
- Sistemas RAG con control de evidencia: al estar ajustado para responder solo desde fuentes recuperadas y decir "Not in my sources" cuando falta evidencia, es adecuado para pipelines donde la trazabilidad de la respuesta es un requisito.
- Orquestacion de agentes con tool calling: con 84 de 84 aciertos en la categoria de herramienta en la primera respuesta sobre el conjunto retenido, puede integrarse como planificador de llamadas en un agente que consulta APIs financieras o bases de datos.
- Flujos multi-herramienta: con 20 de 20 en multi_tool tras el ajuste, sirve para encadenar varias consultas (por ejemplo, obtener datos de un fondo y luego calcular una comparativa) antes de redactar la respuesta final.
- Moderacion y redireccion de peticiones sensibles: la categoria redirect pasa de 0 de 5 a 4 de 5, por lo que puede usarse como primera capa para desviar solicitudes no permitidas, siempre con revision adicional dado que no es perfecto.
- Generacion de memorandos resumidos: la categoria memo alcanza 9 de 9 tanto en primera como en respuesta final, lo que lo hace util para producir resumenes estructurados a partir de resultados de herramientas.
- Evaluacion comparativa de ajustes LoRA: como experimento reproducible (semilla de datos publicada, hiperparametros explicitos), sirve de referencia para investigar tecnicas de grounding y tool calling en modelos de ~4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica una evaluacion propia sobre 197 preguntas retenidas (no vistas en entrenamiento), con dos metricas: acierto en la primera respuesta y acierto en la respuesta final tras resultados reales de herramientas.

Primera respuesta (herramienta y entradas correctas, o tipo de respuesta correcto):

| Categoria | Antes | Despues |
|---|---|---|
| grounded | 15 de 48 | 43 de 48 |
| decline | 15 de 25 | 25 de 25 |
| tool | 74 de 84 | 84 de 84 |
| not_found | 6 de 6 | 6 de 6 |
| multi_tool | 17 de 20 | 20 de 20 |
| redirect | 0 de 5 | 4 de 5 |
| memo | 9 de 9 | 9 de 9 |
| Total | 136 de 197 | 191 de 197 |

Respuesta final (tras resultados reales de herramientas, con cada numero en las fuentes o resultados y una cita):

| Categoria | Antes | Despues |
|---|---|---|
| tool | 54 de 84 | 84 de 84 |
| not_found | 2 de 6 | 6 de 6 |
| multi_tool | 3 de 20 | 20 de 20 |
| memo | 0 de 9 | 9 de 9 |
| Total | 59 de 119 | 119 de 119 |

Advertencia del propio autor: son las reglas del proyecto sobre sus propias preguntas, muchas escritas a partir de plantillas similares a las de entrenamiento, por lo que no muestran el comportamiento ante tipos de pregunta nuevos. Ademas, la tabla se corrigio tras la ejecucion: la primera regla contaba 3 rechazos erroneos como aciertos, y las marcas `right` dentro de `scores_after.json` siguen usando la regla antigua.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 4,54 mil millones de parametros, en bfloat16 los pesos ocupan aproximadamente 9,1 GB (coincide con el tamano del repo); en cuantizacion de 8 bits rondaria los 4,5-5 GB y en 4 bits los 2,5-3 GB, mas el espacio de la cache KV segun el contexto.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA A100-SXM4-80GB. Para inferencia no se indican GPU concretas; por tamano, cabe en GPUs de consumo con al menos 8-12 GB de VRAM en bfloat16 y en GPUs de 6-8 GB con cuantizacion de 4-8 bits (estimacion basada en el numero de parametros, no en datos del autor).
- Cabe en consumer GPU: si, previsiblemente en RTX 3090/4090 (24 GB) sin cuantizar y en RTX 3060/4060 Ti (8-12 GB) con cuantizacion, aunque no hay mediciones publicadas.
- Opciones de despliegue: el ejemplo del autor usa transformers con `AutoModelForImageTextToText.from_pretrained(..., dtype="bfloat16", device_map="auto")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un modelo safetensors de transformers, vLLM y TGI serian compatibles en principio, pero no esta verificado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de benchmarks estandar del modelo, por lo que la comparativa se limita a caracteristicas objetivas frente al modelo base y a alternativas de tamano similar.

| Modelo | Parametros | Contexto | Ajuste especifico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-ria-raft-lora-merged | ~4,54 mil millones | no disponible | LoRA fusionado para RAG y tool calling financiero | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la consulta) |
| Qwen/Qwen3.5-4B (base) | ~4,54 mil millones | no disponible | ninguno | Apache 2.0 (segun el ajuste) | Hugging Face |
| Alternativas de ~4B de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor no proporciona comparaciones con otros modelos; la unica referencia cuantitativa es el antes/despues frente al base en su propia evaluacion (136 de 197 frente a 191 de 197 en primera respuesta).

## Limitaciones y advertencias

- Sesgos y calidad de respuesta: las respuestas a partir de notas quedaron cortas y genericas; el autor reporta solo 22 respuestas distintas para 48 preguntas, porque las respuestas de entrenamiento eran de una linea y el modelo las copio.
- Falsos rechazos: rechazo 3 preguntas aunque la fuente estaba delante.
- Fallo de seguridad: respondio a una peticion de pedir prestado para invertir en fondos de renta variable sin marcarla como inapropiada.
- Riesgo de alucinacion: el propio diseno exige que las cifras de fondos vengan de herramientas del proyecto y no del modelo; no debe usarse como fuente de datos financieros.
- Evaluacion limitada: las 197 preguntas retenidas se escribieron en gran parte con plantillas similares a las de entrenamiento, por lo que el rendimiento en tipos de pregunta nuevos es desconocido. La tabla de resultados se corrigio tras la ejecucion y el archivo `scores_after.json` conserva la regla antigua.
- Restricciones de licencia y uso: la licencia del repo es Apache 2.0, pero el autor pide explicitamente mantener el repositorio privado porque los ejemplos citan cifras de AMFI y fichas de fondos destinadas a uso privado y no comercial. Ademas, el modelo no constituye asesoramiento financiero y esta pensado para ser revisado por un asesor registrado en SEBI.
- Contexto e idiomas: no se documentan la longitud de contexto ni los idiomas soportados tras el ajuste; el entrenamiento esta orientado a un dominio financiero indio concreto.
- Caveat de produccion: es una primera linea base experimental, con 0 descargas y 0 likes en el Hub, sin benchmarks estandar ni pruebas fuera del conjunto propio; no hay evidencia de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tarunn011/qwen3.5-4b-ria-raft-lora-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repositorios o demos).
