# yablokolabs/Yabloko-Sales-4B

## Resumen

Yabloko-Sales-4B es un adaptador LoRA experimental desarrollado por Yabloko Labs sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su tarea es concreta: a partir de una transcripcion corta en ingles de una llamada comercial, localiza una promesa destacada hecha por el representante y la devuelve como un objeto JSON con la accion prometida, el plazo literal (si existe) y la marca temporal de la intervencion del representante.

El conjunto de acciones soportadas es cerrado (`send_quote`, `call_back`, `send_info`, `book_visit`) y el modelo debe devolver los tres campos a null cuando no hay ninguna promesa firme pendiente. El adaptador se entrenó con 200 transcripciones sinteticas y se evaluó con 24 llamadas escritas por separado, lo que da una idea del alcance acotado del proyecto: no es un modelo de proposito general, sino una prueba de concepto de extraccion de informacion estructurada en el dominio de ventas.

Es relevante ahora porque muestra un patron recurrente en 2026: adaptar modelos pequenos (4.000 millones de parametros) con LoRA de rango bajo para tareas de extraccion con salida JSON validable, aptas para ejecutarse en una sola GPU de gama profesional. El repositorio contiene unicamente los pesos del adaptador, no los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA |
| Parametros totales | 4.866.048 parametros de adaptador (sobre Qwen3-4B-Instruct-2507) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de prompt y 128 tokens de generacion (limites del CLI incluido) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507 en precision BF16. El LoRA tiene rango 8 y se aplica a las proyecciones query, value y output. El entrenamiento se realizo en una sola NVIDIA L40S durante tres epocas, con tamano de lote 8, pico de tasa de aprendizaje 0,00015 y semilla 410. Solo los tokens de respuesta y el token de fin contribuyeron a la perdida, lo que es coherente con una tarea de generacion estructurada donde el prompt se enmascara.

Los datos de entrenamiento provienen de un generador (fichero `sales.py`) que contiene la instruccion de tarea, casos ficticios y etiquetas de evaluacion. Se usaron 200 transcripciones sinteticas; no se emplearon llamadas reales de clientes. El procedimiento es reproducible mediante `python train.py sales`. La evaluacion se hizo con decodificacion greedy y sin ejemplos en contexto.

## Capacidades

- Generacion de texto en ingles con foco en extraccion de informacion.
- Salida estructurada en JSON con tres campos: `action`, `deadline` y `timestamp`.
- Clasificacion cerrada en cuatro acciones: `send_quote`, `call_back`, `send_info` y `book_visit`.
- Deteccion de ausencia de promesa mediante respuesta todo a null.
- Localizacion de la marca temporal exacta de la intervencion del representante.
- Extraccion literal del plazo cuando aparece en la transcripcion.
- Validacion integrada en el CLI: comprueba que la marca temporal predicha identifica un turno unico del representante y que el plazo aparece en ese turno; una prediccion invalida provoca salida con error.

## Casos de uso

- Control de calidad de llamadas comerciales: procesar transcripciones cortas en ingles y extraer la promesa pendiente de cada llamada para alimentar un panel de seguimiento. El adaptador esta entrenado especificamente para elegir una sola promesa destacada y devolver un JSON con accion, plazo y timestamp, lo que facilita el filtrado automatico.
- Auditoria de compromisos con clientes: generar un registro estructurado de promesas hechas por comerciales con el proposito de revisarlas manualmente antes de cualquier contacto posterior. La model card advierte explicitamente de que una grabacion por si sola no permite saber si la promesa se cumplio, por lo que el sistema debe verificarse contra registros de actividad.
- Enrutamiento a tareas con plazo: cuando el modelo detecta un plazo literal (`deadline` no nulo), crear un recordatorio con esa fecha para que un humano confirme y programe la accion correspondiente.
- Analisis de cartera de oportunidades: ejecutar el adaptador en lote sobre transcripciones de reunion para clasificar intentos de cierre por accion (`send_quote`, `call_back`, `send_info`, `book_visit`) y priorizar el seguimiento comercial.
- Monitorizacion de falsos avisos: usar la deteccion de negativos (transcripciones sin promesa) para descartar llamadas sin compromiso antes de que lleguen a un revisor humano. En la evaluacion del autor, los falsos avisos sobre negativos bajaron de 3/8 a 2/8 con el adaptador.
- Integracion en pipelines de analisis de llamadas con validacion automatica: el CLI valida que el timestamp corresponda a un turno del representante y que el plazo aparezca en ese turno, de modo que cualquier salida invalida falla de forma explicita y puede marcarse para revision en lugar de propagarse a un sistema de CRM.
- Prototipado de extraccion de informacion estructurada sobre modelos de 4B: sirve como referencia reproducible (codigo de entrenamiento, generador de datos y scripts de verificacion incluidos) para equipos que quieran replicar el enfoque LoRA sobre Qwen3-4B en otros dominios.

## Benchmarks y rendimiento

Evaluacion sobre 24 llamadas escritas por separado (16 positivas, 8 negativas), con la misma instruccion de tarea, decodificacion greedy y sin ejemplos en contexto. La coincidencia exacta (exact match) exige que todos los campos sean correctos; una validacion fallida cuenta como error en todos los campos.

| Comprobacion | Qwen sin modificar | Con adaptador |
|---|---:|---:|
| Pasa validacion | 17/24 | 23/24 |
| Objeto JSON exacto | 8/24 | 19/24 |
| Accion | 14/24 | 19/24 |
| Plazo (deadline) | 9/24 | 22/24 |
| Timestamp | 14/24 | 20/24 |
| Falsos avisos en negativos | 3/8 | 2/8 |
| Perdidos o invalidos en positivos | 3/16 | 2/16 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte de que la muestra sintetica de 24 casos no permite establecer el rendimiento sobre llamadas reales.

## Requisitos de hardware

- GPU con soporte BF16 y CUDA, segun la model card. El ejemplo usa Python 3.12.
- El adaptador pesa unicamente 4.866.048 parametros, pero la inferencia requiere cargar los pesos completos de Qwen3-4B-Instruct-2507 en BF16, que se descargan por separado en el primer uso.
- Entrenamiento del adaptador: una unica NVIDIA L40S en tres epocas.
- VRAM estimada para inferencia en BF16: no disponible en la informacion proporcionada. Como referencia general, un modelo de 4B en BF16 ocupa en torno a 8 GB de pesos, pero este dato no aparece en la documentacion del modelo.
- Opciones de despliegue: el repositorio incluye `infer.py` y `verify.py`. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI; los pesos del adaptador estan en formato PEFT/safetensors.
- Latencia y throughput: no disponibles.
- El modo de rescoring (`python verify.py sales`) puede ejecutarse sin GPU sobre las predicciones incluidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yabloko-Sales-4B (LoRA sobre Qwen3-4B-Instruct-2507) | 4.866.048 de adaptador sobre base 4B | 4.096 tokens de prompt (limite del CLI) | Extraccion de promesa comercial en ingles con salida JSON | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4B | no disponible en esta ficha | Generacion de texto general | no disponible en esta ficha (modelo base referenciado) | Hugging Face |
| Otros modelos de extraccion de informacion de ventas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros modelos comparables en la informacion proporcionada. La unica comparacion documentada es con el propio base Qwen3-4B-Instruct-2507 sin adaptador, cuyos resultados aparecen en la tabla de benchmarks.

## Limitaciones y advertencias

- Muestra de evaluacion muy pequena y sintetica (200 transcripciones de entrenamiento, 24 de prueba); no demuestra rendimiento sobre llamadas reales.
- Falsos avisos conocidos: el adaptador se activa ante promesas hechas por otra persona y ante tareas ya completadas durante la llamada.
- Parafraseo: en un caso el modelo parafraseo el plazo en lugar de copiarlo literalmente, lo que provoco fallo de validacion.
- Un unico compromiso: el modelo esta disenado para designar una sola promesa destacada; las llamadas con multiples compromisos estan fuera de la evaluacion.
- Llamadas largas, errores de transcripcion, habla multilingue y etiquetas de hablante ambiguas quedan fuera del alcance evaluado.
- Idioma: solo ingles. No hay soporte documentado para castellano ni otros idiomas.
- Riesgo de alucinacion en campos JSON: la model card recomienda verificar la transcripcion y los registros de actividad antes de contactar con un cliente, y evitа cualquier alcance automatico.
- Restricciones de licencia: el adaptador, ejemplos y codigo de referencia usan Apache 2.0. El adaptador debe cargarse con la version fijada del modelo base; el repositorio contiene solo los pesos del adaptador. Deben respetarse las condiciones del base (ver fichero NOTICE para la atribucion).
- Uso recomendado con entradas sinteticas o aprobadas y revision manual de resultados.
- Metadatos de uso: 0 descargas y 0 likes en el momento de recoger la informacion, lo que indica que no existe evidencia publica de uso en produccion.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/yablokolabs/Yabloko-Sales-4B)
- [Modelo base Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554)
- [Yabloko Labs](https://yablokolabs.com/)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
