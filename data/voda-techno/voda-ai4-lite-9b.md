# VoDa-Techno/VoDa-AI4-Lite-9b

## Resumen

VoDa-AI4-Lite-9b es un modelo de generacion de texto afinado para instrucciones y conversacion, publicado por VoDa-Techno bajo licencia Apache 2.0. Forma parte de la familia VoDa-AI4-Lite, una linea escalonada que va desde 0,3b hasta 27b y que el autor distribuye principalmente en formato GGUF para su uso con Ollama. El modelo esta orientado a dos idiomas: ruso (principal) e ingles, con un enfasis explicito en el seguimiento literal de instrucciones, la brevedad de las respuestas y la calidad del ruso coloquial.

La relevancia del modelo reside en su propuesta de eficiencia: el autor afirma que el ajuste reduce el tiempo de respuesta alrededor de un 30 % frente al modelo base del mismo tamano, al eliminar tokens de razonamiento intermedio, manteniendo la validez del codigo y del JSON generados. La model card incluye mediciones propias sobre seis tareas (Python, SQL, depuracion, explicacion, JSON y resumen) y una bateria de 17 tareas con autoverificacion.

Existe una discrepancia importante entre la informacion disponible: el identificador del repositorio y la model card hablan de un modelo "9b", pero el recuento real de parametros en safetensors es de 456.010.480 (aproximadamente 0,46 mil millones). Esta ficha refleja ambos datos y advierte de la inconsistencia en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only); detalles internos no disponibles |
| Parametros totales | 456.010.480 (segun safetensors); la model card lo denomina "9b" |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye pesos GGUF); niveles concretos no disponibles |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Tamano del repositorio | 6,6 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna mas alla de que es un modelo de generacion de texto de tipo transformer para chat. La model card no especifica el numero de capas, dimensiones ocultas, mecanismos de atencion ni si emplea tecnicas como attention lineal o decodificacion especulativa.

El entrenamiento descrito consiste en un ajuste fino (fine-tuning) sobre un modelo base no identificado, orientado a un perfil de chat: se define un system prompt propio, una plantilla de chat especifica y unos parametros de generacion recomendados (temperature 0,7, top_p 0,95, repeat_penalty 1,08). El autor menciona que el ajuste busca eliminar las "introducciones de servicio" (frases como "el usuario pide..." o "ahora buscando...") para que el modelo entregue directamente el resultado. No se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO. La model card menciona un parametro `think:false` en las evaluaciones, lo que sugiere la existencia de un modo de razonamiento con etiquetas think, aunque no se documenta su funcionamiento.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con enfasis en ruso natural y comprension de formulaciones coloquiales y erratas.
- Seguimiento estricto de instrucciones de formato, longitud, tono y estructura (por ejemplo, respuestas de exactamente N palabras o JSON valido sin explicaciones adicionales).
- Generacion de codigo en Python y SQL, segun las tareas evaluadas por el autor.
- Generacion de JSON valido para integracion en pipelines.
- Depuracion y explicacion de errores (tarea "analisis de bug" en las mediciones del autor).
- Resumen y condensacion de texto.
- Modo de razonamiento con etiquetas think (mencionado indirectamente mediante `think:false`), sin documentacion adicional.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Asistente de chat en ruso para atencion al cliente: el modelo esta afinado para responder de forma directa y sin preambulos, lo que encaja en conversaciones donde se espera una respuesta concisa y en ruso natural.
- Generacion de JSON para APIs: la model card reporta 1/1 en validez de JSON en sus pruebas, lo que lo hace util para extraer datos estructurados en flujos automatizados.
- Generacion y revision de codigo Python y SQL en entornos de desarrollo: el autor reporta 2/2 en codigo dentro de bloque en sus seis tareas de medicion, adecuado para asistencia de programacion ligera.
- Resumen de documentos y condensacion de texto: una de las tareas evaluadas por el autor, util para preprocesar informes o correos antes de su revision humana.
- Explicacion de errores y depuracion: el modelo aborda la tarea de "analisis de bug" segun las mediciones del autor, apropiado para asistencia a desarrolladores noveles.
- Despliegue local en equipos de gama media: al distribuirse en GGUF y ejecutarse con Ollama, puede correr en portatiles y estaciones de trabajo sin GPU dedicada de gran capacidad.
- Prototipado rapido de chatbots bilingues ru/en: la licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones de uso.

## Benchmarks y rendimiento

Los unicos datos disponibles son las mediciones internas del autor, no comparables con benchmarks estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion.

Mediciones sobre 6 tareas (Python, SQL, depuracion, explicacion, JSON, resumen), con `think:false`:

| Modelo | Tiempo medio | Codigo en bloque | Respuesta en ruso | JSON valido |
|---|---|---|---|---|
| Base 4b | 2152 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite:4b | 1523 ms | 2/2 | 5/5 | 1/1 |
| Base 9b | 7076 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite:9b | 5067 ms | 2/2 | 4/5 | 1/1 |

Bateria "VoDa AI Test" de 17 tareas con autoverificacion (`think:false`, temperature 0,1):

| Modelo | Programacion | Matematicas / ruso / cultura | Total |
|---|---|---|---|
| qwen3.8:27b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Coder:9b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Lite:9b | 3/5 | 5/12 | 8/17 |

No se han publicado resultados en benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 456 millones de parametros reales, una cuantizacion de 4 bits ocuparia aproximadamente 0,25-0,3 GB, y en FP16 alrededor de 0,9 GB; estas cifras son estimaciones a partir del recuento de parametros, no datos del autor.
- GPU recomendadas: no especificadas. Por tamano, el modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Cabe en GPU consumer: si, segun el recuento real de parametros; el autor indica que funciona en PC convencional, servidor y nube.
- Opciones de despliegue: Ollama (comando oficial documentado: `ollama run beebosofficial/VoDa-AI4-Lite:9b`); al distribuirse en GGUF, es compatible con llama.cpp y otros runners GGUF. No se documenta soporte de vLLM o TGI.
- Latencia y throughput: el autor reporta tiempos medios de 5067 ms para la variante 9b y 1523 ms para la 4b en sus seis tareas de prueba, en hardware no especificado. No se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

La model card compara el modelo con el modelo base sin identificar y con otras variantes de la propia familia. No se dispone de informacion suficiente para compararlo con alternativas externas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento (VoDa AI Test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoDa-AI4-Lite:9b | 456 M (segun safetensors) | no disponible | 8/17 | Apache 2.0 | Hugging Face, Ollama |
| VoDa-AI4-Coder:9b | no disponible | no disponible | 11/17 | no disponible | no disponible |
| qwen3.8:27b | 27 B (nominal) | no disponible | 11/17 | no disponible | no disponible |

## Limitaciones y advertencias

- Discrepancia de tamano: el nombre del modelo y la model card indican "9b", pero el recuento real en safetensors es de 456 millones de parametros. Debe verificarse antes de planificar recursos.
- Los benchmarks son mediciones internas del autor, sin metodologia publica detallada ni comparacion con benchmarks estandar; no son directamente comparables con resultados de terceros.
- El modelo esta orientado a ruso e ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea limitado.
- No se documenta la longitud de contexto, lo que impide garantizar el comportamiento en conversaciones o documentos largos.
- El autor afirma que el modelo "no inventa hechos ni referencias", pero no se aportan datos que cuantifiquen la tasa de alucinacion; debe tratarse como una afirmacion de marketing.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no se identifican restricciones adicionales.
- La model card contiene erratas y afirmaciones no verificables (por ejemplo, la comparacion de velocidad frente a un modelo base no identificado); conviene validar el modelo en el caso de uso concreto antes de produccion.
- El repositorio tiene 1150 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion todavia muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/VoDa-Techno/VoDa-AI4-Lite-9b
- Ollama: `ollama run beebosofficial/VoDa-AI4-Lite:9b` (referencia en la model card)
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos.
