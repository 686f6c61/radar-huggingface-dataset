# VoDa-Techno/VoDa-AI4-Lite-2b

## Resumen

VoDa-AI4-Lite-2b es un modelo de lenguaje de tipo instruct orientado a conversacion, publicado por VoDa-Techno y derivado de la familia Qwen3. Se trata de un ajuste fino con un perfil de chat propio: system prompt propio, plantilla de chat definida y parametros de generacion preconfigurados (temperature 0.7, top_p 0.95, repeat_penalty 1.08). El modelo se distribuye principalmente en formato GGUF y esta pensado para ejecucion local en hardware modesto.

El objetivo declarado por el autor es reforzar el seguimiento de instrucciones literales (formato, longitud, estructura, JSON valido), la calidad del ruso y la concision de las respuestas, evitando preambulos y razonamientos intermedios. Forma parte de una linea de modelos con variantes de 0,3b, 0,8b, 2b, 4b, 9b y 27b, todas bajo licencia Apache 2.0 y con soporte de ruso e ingles.

El dato de parametros declarado en el repositorio (331.416.576) es notablemente inferior a lo que sugiere la nomenclatura "2b", por lo que conviene verificar el tamano real de los pesos antes de planificar el despliegue. La relevancia actual del modelo radica en su orientacion a inferencia rapida en CPU y a tareas de chat con formato estricto, no en capacidades de razonamiento de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3; detalles de capas y atencion no disponibles) |
| Parametros totales | 331.416.576 (segun safetensors del repositorio; la nomenclatura "2b" sugiere un tamano superior, no confirmado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye pesos GGUF; niveles concretos no disponibles) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors |
| Modelo base | Qwen/Qwen3 |
| Tamano del repositorio | 2,7 GB |
| Descargas | 1086 |
| Fecha de creacion | 2026-11-24 |
| Ultima actualizacion | 2026-12-01 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base Qwen/Qwen3, una familia de transformers decoder-only. La model card no detalla el numero de capas, la dimension oculta, el mecanismo de atencion ni la longitud de contexto soportada, por lo que estos datos deben considerarse no disponibles. Tampoco se especifica si el ajuste se realizo mediante SFT, DPO o RLHF, ni el volumen o la composicion del dataset de entrenamiento.

La innovacion declarada por el autor no es arquitectonica sino de perfilado: se ha definido un system prompt y una plantilla de chat propios, junto con parametros de generacion ajustados, con el objetivo de reducir tokens de relleno y mejorar la adherencia al formato solicitado. La model card menciona el uso de la opcion de desactivar el modo de razonamiento (etiquetas think desactivadas) en sus mediciones, lo que sugiere que el modelo base expone ese modo y que el ajuste lo desactiva por defecto para priorizar latencia.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con enfasis en ruso natural y comprension de formulaciones coloquiales y erratas.
- Seguimiento estricto de instrucciones de formato: longitud exacta, estructura, tono y salida JSON valida sin texto adicional.
- Generacion de codigo en Python y SQL, segun las pruebas internas del autor.
- Respuestas concisas sin preambulos ni razonamiento intermedio visible.
- Modo de razonamiento opcional heredado del modelo base (etiquetas think), desactivado en las mediciones publicadas.
- Declaracion de incertidumbre: el autor afirma que el modelo evita inventar hechos y referencias.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el pipeline declarado es text-generation.

## Casos de uso

- Chat de atencion al cliente en ruso: el modelo esta ajustado para interpretar lenguaje coloquial y erratas, y para responder de forma directa sin preambulos, lo que encaja en conversaciones de soporte de varios turnos siempre que la ventana de contexto (no documentada) sea suficiente.
- Generacion de JSON para integracion en pipelines: la model card reporta validacion correcta en las pruebas internas, lo que lo hace util para extraccion de campos estructurados a partir de texto libre en entornos de baja latencia.
- Asistente de codigo ligero en local: genera fragmentos de Python y SQL y puede ejecutarse en un portatil, adecuado para autocompletado o borradores en editores sin conexion.
- Clasificacion y resumen de textos en ruso: su enfasis en concision y en seguir instrucciones de longitud lo hace apropiado para resumenes con limite de palabras o tokens.
- Despliegue en dispositivos con recursos limitados: al distribuirse en GGUF y con un tamano de repositorio de 2,7 GB, puede ejecutarse en CPU mediante Ollama o llama.cpp para tareas de chat de baja complejidad.
- Prototipado rapido de asistentes conversacionales: la configuracion de generacion ya viene predefinida, lo que reduce el trabajo de ajuste inicial en demos y pruebas de concepto.
- Traduccion informal ru-en y en-ru en contextos de chat: el modelo declara soporte de ambos idiomas, aunque no se documenta calidad de traduccion.

## Benchmarks y rendimiento

La model card incluye mediciones internas del autor, no benchmarks estandarizados. Se presentan a continuacion tal como se publicaron, con la advertencia de que no son comparables con MMLU, HumanEval o GSM8K.

Prueba de 6 tareas (Python, SQL, depuracion, explicacion, JSON y reduccion de texto), mismo hardware, modo de razonamiento desactivado:

| Modelo | Tiempo medio | Codigo en bloque | Respuesta en ruso | JSON valido |
|---|---|---|---|---|
| Base 4b | 2152 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite 4b | 1523 ms | 2/2 | 5/5 | 1/1 |
| Base 9b | 7076 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite 9b | 5067 ms | 2/2 | 4/5 | 1/1 |

Prueba "VoDa AI Test" de 17 tareas con verificacion automatica (temperature 0.1, razonamiento desactivado):

| Modelo | Programacion | Matematicas / ruso / cultura | Total |
|---|---|---|---|
| qwen3.8:27b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Coder 9b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Lite 9b | 3/5 | 5/12 | 8/17 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores corresponden a las variantes 4b y 9b de la linea, no a la variante 2b objeto de esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con un repositorio de 2,7 GB y pesos GGUF, es plausible su ejecucion en CPU con 4-8 GB de RAM, pero el dato no esta confirmado por el autor.
- GPU recomendadas: no disponibles. Por tamano, cabria en GPUs de consumo como RTX 3060, RTX 4060 o superiores con cuantizacion, aunque no hay especificacion oficial.
- Cabe en GPU de consumo: probablemente si, en cuantizaciones de 4-8 bits, sujeto a verificacion del tamano real de los pesos.
- Opciones de despliegue: Ollama (comando indicado en la model card: `ollama run beebosofficial/VoDa-AI4-Lite:2b`), llama.cpp por el formato GGUF. vLLM y TGI no estan confirmados para este modelo.
- Latencia y throughput: la model card reporta tiempos de 1,5 a 5 s por tarea en las variantes 4b y 9b; no hay datos especificos de la variante 2b.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VoDa-AI4-Lite-2b | 331 M declarados (nomenclatura 2b) | no disponible | Apache 2.0 | Hugging Face, Ollama | Ajuste de Qwen3 orientado a ruso y formato estricto |
| Qwen3 (base, variante pequena) | no disponible | no disponible | Apache 2.0 (segun familia Qwen3) | Hugging Face | Modelo base del que deriva; incluye modo de razonamiento |
| VoDa-AI4-Lite 4b | no disponible | no disponible | Apache 2.0 | Hugging Face, Ollama | Variante superior de la misma linea; la model card reporta 5/5 en ruso |
| VoDa-AI4-Lite 9b | no disponible | no disponible | Apache 2.0 | Hugging Face, Ollama | Variante superior; 8/17 en la prueba interna de 17 tareas |

No se dispone de datos de benchmarks estandarizados que permitan una comparacion objetiva con alternativas de otros desarrolladores. La comparacion con la familia Qwen3 base se limita a las mediciones internas del autor.

## Limitaciones y advertencias

- Discrepancia de tamano: el numero de parametros declarado (331 M) no concuerda con la nomenclatura "2b"; verificar los pesos reales antes de dimensionar el despliegue.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que impide garantizar conversaciones largas o procesamiento de documentos extensos.
- Idiomas limitados: solo ruso e ingles declarados; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion: aunque el autor afirma que el modelo evita inventar hechos, no hay evaluaciones independientes que lo respalden.
- Benchmarks no estandarizados: las cifras publicadas son mediciones internas del autor, sin reproducibilidad externa ni comparacion con MMLU, HumanEval o GSM8K.
- Datos de las variantes superiores: las mediciones de la model card corresponden a las variantes 4b y 9b, no a la 2b.
- Sin soporte documentado de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines automatizados complejos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3 y las obligaciones de atribucion.
- Modelo de muy reciente publicacion (noviembre de 2026) y con cero likes en Hugging Face: comunidad y validacion externa practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/VoDa-Techno/VoDa-AI4-Lite-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3
- Ejecucion via Ollama: `ollama run beebosofficial/VoDa-AI4-Lite:2b` (repositorio de Ollama, URL no disponible en la informacion proporcionada)
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
