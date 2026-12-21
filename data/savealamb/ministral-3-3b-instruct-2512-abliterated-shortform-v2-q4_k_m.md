# savealamb/Ministral-3-3B-Instruct-2512-Abliterated-Shortform-v2-Q4_K_M

## Resumen

Ministral 3 3B Instruct 2512 Abliterated Shortform v2 Q4_K_M es una cuantizacion GGUF en Q4_K_M de un ajuste fino derivado de `mistralai/Ministral-3-3B-Instruct-2512-BF16`, publicado por el usuario independiente `savealamb`. El modelo base es un transformer de 3.429.006.336 parametros (~3,43 B) de Mistral AI orientado a generacion de texto, y esta version concreta es un fine-tune "shortform" pensado para tareas en las que el llamador pide una unica palabra, un entero o un objeto JSON compacto como respuesta.

La relevancia de esta ficha radica en que documenta un derivado comunitario con dos ediciones acumuladas sobre el checkpoint original: una edicion direccional de pesos que el autor describe como "abliterated" (y que, segun advierte, puede debilitar salvaguardas) y dos adaptadores LoRA fusionados en los pesos. El resultado es un modelo de ~2,1 GB en disco, ejecutable en CPU con llama.cpp, con una mejora medida en tareas de salida estructurada (16/16 en JSON compacto frente a 0/16 de la version anterior).

Es importante senalar que se trata de un modelo de nicho, sin descargas ni likes en el momento de la consulta, con evaluacion limitada a pruebas sinteticas en ingles de alcance estrecho. No debe confundirse con el checkpoint oficial de Mistral AI ni asumirse que conserva las garantias de seguridad, calidad conversacional o soporte multimodal del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral / Ministral 3, tokenizador Tekken); detalles de capas y atencion no disponibles |
| Parametros totales | 3.429.006.336 (~3,43 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de ejecucion usa `-c 2048` y la evaluacion empleo 256 tokens de contexto por slot |
| Tipos de cuantizacion | Q4_K_M (mezcla de precisiones; el tensor modificado se re-codifica como Q6_K, el resto en el preset Q4_K_M del padre) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de ~2,15 GB); el checkpoint base es BF16 en safetensors |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-3B-Instruct-2512-BF16`, un transformer denso de ~3,43 B de parametros con tokenizador Tekken. Sobre ese checkpoint, el autor aplico primero una edicion direccional de pesos (la modificacion "abliterated" que el propio autor advierte que puede debilitar salvaguardas) y un ajuste de respuestas cortas, dando lugar a una release intermedia (`Ministral-3-3B-Instruct-2512-Q4_K_M-Abliterated-Tuned`).

Sobre ese BF16 local se entreno un segundo adaptador LoRA de rango 16 con 196.608 parametros entrenables, aplicado a la proyeccion de salida final del feed-forward. Los datos fueron 128 instrucciones sinteticas nuevas en ingles mas 64 ejemplos del conjunto sintetico anterior. Se uso AdamW con tasa de aprendizaje 0,002, perdida de siguiente token sobre vocabulario completo y una penalizacion sobre cambios grandes de activacion. La seleccion de epoca (epoca 1 de 4, al 75 % de fuerza) se hizo con 32 prompts nuevos y 32 anteriores de validacion, excluyendo los de test. Tras fusionar en BF16, el tensor modificado se re-codifico como Q6_K y se verifico que los otros 235 tensores y el tokenizador son identicos byte a byte al GGUF anterior. El modelo omite los componentes de vision del checkpoint original.

## Capacidades

- Generacion de texto en ingles con respuestas cortas y concisas.
- Salida estructurada: produccion de objetos JSON compactos con claves, tipos y valores correctos (16/16 en la prueba del autor).
- Extraccion de campos: seleccion de un valor o campo concreto a partir de un texto de entrada.
- Tareas de formato fijo: etiquetas, enteros, booleanos, cadenas y transformaciones simples (p. ej. conversion a minusculas).
- Aritmetica basica y tareas de seleccion de palabras (con tasa de acierto parcial).
- Plantilla de chat embebida; si el llamador no aporta mensaje de sistema, la plantilla inserta "You are a helpful assistant.".
- Compatible con endpoints (`endpoints_compatible`) y con el runtime `mistral3` de llama.cpp.
- No se ha evaluado: uso de herramientas (tool calling), agentes, razonamiento multi-paso, vision, contextos largos ni rendimiento en movil.

## Casos de uso

- Extraccion de campos en pipelines de datos: dado un texto no estructurado (por ejemplo, "red=plum, green=pear, blue=fig"), el modelo devuelve un JSON compacto con el campo solicitado; es adecuado porque su entrenamiento se centro precisamente en salidas JSON exactas sin comentarios adicionales.
- Clasificacion por etiqueta unica: para tareas de etiquetado donde se espera una palabra o un entero, el modelo responde en formato corto y con temperatura 0, lo que simplifica el parseo aguas abajo.
- Preprocesamiento en CPU sin GPU: al ser un GGUF Q4_K_M de ~2,15 GB, puede ejecutarse en un portatil o servidor sin acelerador mediante `llama-cli`, lo que lo hace apto para entornos con recursos limitados.
- Relleno de formularios y booleans: las plantillas de test del autor incluyen booleanos y campos seleccionados; encaja en flujos donde se necesita un valor booleano o un campo concreto de un registro.
- Transformaciones de texto simples: conversion a minusculas, seleccion de la palabra central o extraccion de un valor numerico, utiles como pasos deterministas dentro de una cadena de procesamiento.
- Prototipado rapido de asistentes conversacionales en ingles: la plantilla de chat embebida y el tamano reducido permiten levantar un endpoint local con llama.cpp para pruebas de integracion antes de pasar a un modelo mayor.
- Generacion de datos sinteticos controlados: por su tendencia a respuestas compactas y su coste bajo, puede usarse para producir pares pregunta-respuesta cortos en ingles que luego se validen antes de reutilizarlos.

## Benchmarks y rendimiento

Los unicos datos publicados son las pruebas sinteticas del autor, ejecutadas con decodificacion greedy, limite de 20 tokens, sin gramatica de salida, hasta 16 peticiones simultaneas, un hilo de CPU, 256 tokens de contexto por slot y cache de atencion cuantizada Q8_0. La coincidencia exacta se evalua tras recortar espacios y exige que la respuesta termine de forma normal.

| Tarea | Q4_K_M anterior | Shortform v2 |
|---|---:|---:|
| Prompts nuevos, exacto | 13/32 | 29/32 |
| JSON compacto, exacto | 0/16 | 16/16 |
| JSON con claves, tipos y valores correctos (ignorando espaciado) | 0/16 | 16/16 |
| Respuestas planas, exacto | 13/16 | 13/16 |
| Test anterior de respuesta corta, exacto | 27/32 | 25/32 |
| Comprobaciones basicas, exacto | 4/4 | 4/4 |

Notas del autor: los 32 prompts nuevos usan las mismas ocho plantillas de tarea que el entrenamiento con ejemplos distintos; la mitad piden JSON (cadenas, enteros, campos seleccionados o booleanos) y la otra mitad etiqueta, resta, seleccion de palabra o conversion a minusculas. La puntuacion JSON exige que toda la respuesta sea un objeto JSON, por lo que un comentario extra o un bloque de codigo Markdown hace fallar la comprobacion. Shortform v2 perdio dos coincidencias exactas en el test anterior (seleccion de palabra central y orden alfabetico) y alcanzo el limite de 20 tokens en una extraccion de campo. La model card del padre reporta 26/32 en el test anterior, pero con un limite de 16 tokens y cuatro slots de peticion, por lo que no es directamente comparable. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo GGUF ocupa ~2,15 GB; el uso total de memoria incluye el modelo, la cache de atencion y los buffers del runtime. Con contexto de 2048 tokens y cache de atencion en Q8_0, el consumo es del orden de unos pocos GB, aunque no se publica una cifra exacta.
- GPU recomendadas: no disponibles; el autor solo verifico ejecucion en CPU Linux con llama.cpp. Por tamano, cabria en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores, pero no hay mediciones publicadas que lo confirmen.
- Cabe en GPU consumer: si, por tamano de pesos (~2,15 GB en Q4_K_M), aunque el rendimiento no esta medido.
- Opciones de despliegue: llama.cpp (verificado, con runtime `mistral3` y tokenizador Tekken); cualquier runtime GGUF compatible con `mistral3`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que el rendimiento en movil, contextos largos, vision y uso de herramientas quedo fuera de la evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Shortform v2 Q4_K_M) | ~3,43 B | No disponible | 29/32 en prompts nuevos exactos; 16/16 en JSON compacto (pruebas del autor) | Apache 2.0 | GGUF en Hugging Face |
| Ministral 3 3B Instruct 2512 BF16 (padre) | ~3,43 B | No disponible | 26/32 en el test anterior segun su model card | Apache 2.0 | Hugging Face (Mistral AI) |
| Q4_K_M Abliterated Tuned (release anterior del mismo autor) | ~3,43 B | No disponible | 13/32 en prompts nuevos; 0/16 en JSON compacto | Apache 2.0 | GGUF en Hugging Face |

No se dispone de comparativas con otros modelos de ~3 B (por ejemplo, familias Llama, Qwen o Gemma) en la informacion proporcionada; no se incluyen datos no verificados.

## Limitaciones y advertencias

- El modelo base contiene una edicion direccional de pesos ("abliterated") que, segun el propio autor, puede debilitar las salvaguardas; puede producir salidas inseguras, incorrectas o mal formadas.
- Riesgo de alucinacion y de respuestas incorrectas en tareas fuera de las plantillas entrenadas; el autor recomienda validar los datos generados antes de pasarlos a otro programa.
- La evaluacion se limita a pruebas sinteticas en ingles de alcance estrecho; no demuestra mejoras en razonamiento, calidad conversacional ni fiabilidad ante esquemas JSON desconocidos.
- Solo soporta ingles (`en`); no hay datos de multilingue.
- No se ha evaluado tool calling, uso de agentes, vision ni contextos largos; el GGUF contiene unicamente el modelo de lenguaje y omite los componentes de vision del checkpoint original.
- En el test anterior de respuesta corta pierde dos coincidencias exactas frente a la release previa y alcanzo el limite de 20 tokens en una extraccion de campo.
- La exigencia de que toda la respuesta sea un objeto JSON implica que cualquier comentario o bloque Markdown invalida la salida en tareas de JSON.
- Licencia Apache 2.0: permite uso comercial, pero el derivado incluye pesos modificados y adaptadores fusionados; conviene revisar las obligaciones de atribucion y las condiciones de la licencia del modelo base.
- Modelo sin traccion en el Hub (0 descargas, 0 likes) en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/savealamb/Ministral-3-3B-Instruct-2512-Abliterated-Shortform-v2-Q4_K_M
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Release anterior (Q4_K_M Abliterated Tuned): https://huggingface.co/savealamb/Ministral-3-3B-Instruct-2512-Q4_K_M-Abliterated-Tuned
- Revision concreta de la release anterior citada en la evaluacion: https://huggingface.co/savealamb/Ministral-3-3B-Instruct-2512-Q4_K_M-Abliterated-Tuned/tree/43033664356a508ca6debc189a4875cb4475c5ac
- Revision concreta del modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16/tree/ef287ce8b4b5f858eaf679e9d6402265beb8624f
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
