# White-Wolf13/Inkling-2-Mini-Uncensored-APEX-GGUF

## Resumen

Inkling-2-Mini-Uncensored-APEX-GGUF es una suite de cuantizaciones GGUF del modelo Thinking Machines Inkling-2-Mini, un transformer disperso de tipo MoE (mixture of experts) de aproximadamente 26.000 millones de parametros. La publica el usuario White-Wolf13 y su rasgo diferencial es que incorpora pesos de atencion procedentes de una variante "uncensored" del modelo base, de modo que elimina los rechazos y las advertencias moralizantes del original. El resto de la arquitectura y de los pesos coincide con el modelo oficial de Thinking Machines.

El modelo base emplea una arquitectura poco habitual denominada `inkling2_loop`: 48 bloques, de los cuales 24 son bloques MoE con 128 expertos enrutados cada uno (top-8 activos, sin experto compartido) y 24 son bloques de atencion completa. Un nucleo recurrente reejecuta los bloques intermedios en cada pasada. Con un vocabulario de 201.000 tokens y una ventana de contexto nativa de 1 millon de tokens, esta pensado para razonamiento de largo alcance y cargas de trabajo con contexto masivo.

La relevancia de esta publicacion es practica: ofrece seis builds cuantizados con perfiles de precision por tensor ajustados a mano y guiados por una importance matrix, desde 11,06 GiB (NANO, 3,64 BPW) hasta 17,79 GiB (PRO, 5,86 BPW), lo que permite ejecutar un MoE de 26B en GPUs de consumo de 12, 16 o 24 GB mediante offload de expertos. Alrededor del 94% de la masa de pesos son expertos enrutados, lo que hace que el reparto hibrido (tronco y atencion en GPU, expertos en RAM del sistema) sea especialmente eficaz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con nucleo recurrente (`inkling2_loop`): 48 bloques, 24 MoE (128 expertos enrutados, top-8, sin experto compartido) y 24 de atencion completa |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | no disponible (top-8 de 128 expertos por bloque MoE; el numero exacto de parametros activos no se indica) |
| Longitud de contexto | 1.000.000 tokens (nativa del modelo base) |
| Tipos de cuantizacion | GGUF con perfiles APEX-I por tensor: 3,64 BPW (NANO), 4,10 BPW (MINI), 4,48 BPW (COMPACT), 4,83 BPW (BALANCED), 5,41 BPW (QUALITY), 5,86 BPW (PRO) |
| Idiomas soportados | Ingles, multilingue, polaco (segun metadatos; el corpus de calibracion es predominantemente ingles con algo de polaco y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); maestro BF16 del que derivan las cuantizaciones |
| Vocabulario | 201.000 tokens |
| Tamano del repositorio | 92,4 GB |
| Plantilla de chat | Embebida en metadatos GGUF, con control nativo de esfuerzo de razonamiento |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos y una innovacion estructural denominada `inkling2_loop`. De los 48 bloques totales, 24 son bloques MoE con 128 expertos enrutados cada uno y enrutamiento top-8 sin experto compartido, y los otros 24 son bloques de atencion completa. Un nucleo recurrente reejecuta los bloques intermedios en cada pasada, lo que da al modelo capacidad de computo iterativo sin aumentar linealmente el numero de parametros. Los expertos enrutados concentran aproximadamente el 94% de la masa de pesos, lo que explica la eficacia del offload selectivo.

Esta publicacion concreta no entrena el modelo: parte de un maestro BF16 "uncensored" en el que los pesos de atencion de los bloques intermedios (capas 4 a 23) provienen de un derivado sin censura del Inkling-2-Mini; el resto coincide con el oficial. Sobre ese maestro se aplica una unica pasada de cuantizacion con perfiles de precision por tensor ajustados a mano, guiados por una importance matrix calculada sobre un corpus de calibracion amplio predominantemente en ingles con algo de polaco y chino. Se mantienen a precision completa, en todos los builds, los enrutadores MoE, las escalas de normalizacion y los controles de estado del bucle recurrente. No hay fine-tuning ni fusiones de modelos. La perplejidad se mantiene dentro del ruido de medida respecto a los builds limpios (+0,10 a +0,19 PPL en todos los tamanos). Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1 millon de tokens.
- Razonamiento con control nativo de esfuerzo de razonamiento a traves de la plantilla de chat (etiquetas think gestionadas por la plantilla).
- Generacion de codigo y tareas de instrucciones generales, segun el pipeline text-generation declarado.
- Capacidades multilingues: ingles, multilingue y polaco declarados; la prosa en polaco supero revision humana sin errores segun el autor.
- Modo sin censura: responde directamente a cualquier prompt, sin rechazos ni advertencias moralizantes.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp y LM Studio, que aplican la plantilla de chat automaticamente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Vision y audio: no disponibles; el modelo es solo de texto.

## Casos de uso

- Procesamiento de documentos masivos: con 1M tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo extensas en una sola pasada y responder preguntas sobre ellos sin fragmentacion ni recuperacion externa.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido para adultos donde el modelo oficial rechazaria la peticion; el modo uncensored responde directamente, con la responsabilidad legal enteramente en el operador.
- Asistencia en polaco: generacion y revision de prosa en polaco con calidad verificada por revisores humanos, util para localizacion de contenidos o atencion al cliente en ese idioma.
- Razonamiento de largo alcance en estaciones de trabajo de 24 GB: el build PRO (17,79 GiB, 5,86 BPW) cabe entero en una RTX 4090 o similar y ofrece la mayor fidelidad de la suite para tareas analiticas que requieren contexto largo.
- Despliegue en GPU de 12 GB con reparto hibrido: el build NANO con `-ot "exps=CPU"` mantiene tronco y atencion en GPU y expertos en RAM del sistema, alcanzando aproximadamente 17 tok/s de generacion y 37 tok/s de procesamiento de prompt, suficiente para asistentes interactivos en hardware de consumo.
- Investigacion sobre alineacion y seguridad: al ser una variante sin censura con perplejidad casi identica al original, sirve para estudiar como se distribuyen los comportamientos de rechazo en los pesos de atencion de las capas intermedias.
- Analisis de codigo en local: pipelines de revision o explicacion de repositorios con contexto muy largo, ejecutados en infraestructura propia sin dependencia de API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta datos de calidad de cuantizacion: la perplejidad se mantiene dentro del ruido de medida respecto a los builds limpios (+0,10 a +0,19 PPL en todos los tamanos) y la prosa en polaco supero revision humana sin errores. Como dato de rendimiento practico, el build NANO en una GPU de 12 GB con expertos en RAM sostiene aproximadamente 17 tok/s de generacion y 37 tok/s de procesamiento de prompt.

## Requisitos de hardware

- VRAM estimada segun build: PRO 17,79 GiB (24 GB de VRAM con todo en GPU), QUALITY 16,42 GiB (24 GB con contexto largo), BALANCED 14,68 GiB (24 GB con contexto muy largo, o 16 GB con offload), COMPACT 13,61 GiB (16 GB con offload de expertos o reparto hibrido), MINI 12,46 GiB (16 GB con offload o reparto hibrido), NANO 11,06 GiB (reparto hibrido en GPU de 12 GB).
- GPU recomendadas: RTX 4090, RTX 3090 o A100/H100 de 24 GB o mas para los builds PRO y QUALITY sin offload; RTX 4080, RTX 4070 Ti Super o similares de 16 GB para COMPACT y MINI con offload; GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) para NANO en reparto hibrido.
- Cabe en GPU de consumo: si, desde 12 GB con el reparto hibrido que mantiene tronco y atencion en GPU y envia los expertos a RAM del sistema mediante `-ot "exps=CPU"`.
- Opciones de despliegue: llama.cpp (requiere una build reciente con soporte de Inkling-2, `inkling2_loop`) y LM Studio, que aplica la plantilla de chat automaticamente. Otros runners (vLLM, TGI, Ollama) no se mencionan en la informacion disponible.
- Latencia y throughput: en una GPU de 12 GB, el build NANO sostiene aproximadamente 17 tok/s de generacion y 37 tok/s de procesamiento de prompt con los expertos en RAM. Para el resto de builds no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-APEX (esta ficha) | 26,07B (MoE, top-8 de 128) | 1M tokens | GGUF, Apache 2.0 | Variante sin censura, seis builds de 11 a 18 GiB, offload de expertos eficaz |
| thinkingmachines/Inkling-2-Mini (base oficial) | 26,07B (MoE, top-8 de 128) | 1M tokens | Pesos oficiales, Apache 2.0 | Conserva los rechazos y salvaguardas; referencia de calidad para esta suite |
| Derivado uncensored de Inkling-2-Mini (origen de los pesos) | 26,07B | 1M tokens | no disponible | Fuente de los pesos de atencion de las capas 4 a 23 de esta publicacion |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de otros desarrolladores con el mismo tamano o tarea.

## Limitaciones y advertencias

- Modelo sin censura: genera contenido que el modelo oficial rechazaria, incluido material maduro, controvertido o danino, sin advertencias. El operador asume toda la responsabilidad legal y etica sobre sus salidas.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; como todo modelo generativo de este tamano, puede producir afirmaciones falsas con aparente seguridad, especialmente con contextos de 1M tokens.
- Sesgos: el corpus de calibracion es predominantemente ingles con algo de polaco y chino, lo que puede sesgar la calidad hacia esos idiomas y degradar otros no representados.
- Cobertura idiomatica limitada: los metadatos declaran ingles, multilingue y polaco; no hay evaluacion publicada del rendimiento en castellano.
- Dependencia de runtime: requiere una build reciente de llama.cpp con soporte de `inkling2_loop`; versiones antiguas no cargaran el modelo.
- Rendimiento condicionado al hardware: los builds grandes exigen 24 GB de VRAM para funcionar sin offload; con reparto hibrido el throughput cae a decenas de tokens por segundo.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de censura traslada al operador la obligacion de cumplir la normativa aplicable y de implantar sus propias salvaguardas.
- Procedencia de los pesos: los pesos de atencion uncensored provienen de un derivado de terceros del modelo base, no de Thinking Machines; conviene auditar su comportamiento antes de usarlos en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/White-Wolf13/Inkling-2-Mini-Uncensored-APEX-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Metodologia de cuantizacion APEX: https://github.com/mudler/apex-quant
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
