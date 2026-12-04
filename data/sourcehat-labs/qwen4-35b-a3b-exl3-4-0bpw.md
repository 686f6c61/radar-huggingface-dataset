# SourceHat-Labs/Qwen4-35B-A3B-EXL3-4.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-4.0bpw es una cuantizacion calibrada en formato EXL3 del checkpoint post-entrenado Qwen4-35B-A3B, desarrollada por SourceHat-Labs. Se trata de una conversion que modifica la precision de determinados pesos sin aplicar entrenamiento adicional ni edicion de comportamiento: los expertos enrutados se almacenan a 4,0 bits por peso (4,039 bpw con escalas) y el conjunto de pesos de texto alcanza 5,004 bpw efectivos. El modelo base pertenece a la familia Qwen4 y emplea una arquitectura de mezcla de expertos (MoE) con 32.742.714.003 parametros totales y 256 expertos por capa en las 40 capas objetivo.

La relevancia de esta release radica en su objetivo de despliegue: apunta a un presupuesto de 32 GiB de memoria, con 262.144 tokens en una unica peticion de texto y cache Q8 entera, manteniendo la configuracion nativa de 1.048.576 tokens de contexto y el esquema RoPE original. El payload de pesos ocupa 65.501.756.584 bytes distribuidos en 64 ficheros safetensors, e incluye una tabla Engram en BF16 original que un cargador compatible puede leer desde NVMe bajo demanda, ademas de pesos de vision y MTP a precision de origen.

Es un artefacto dirigido a desarrolladores que necesitan ejecutar un MoE de ~32,7 mil millones de parametros con contexto muy largo en hardware limitado, aceptando las contrapartidas de una cuantizacion agresiva. La licencia es Apache 2.0 y el pipeline declarado es text-generation con tags de conversational.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; 40 capas objetivo con 256 expertos enrutados por capa |
| Parametros totales | 32.742.714.003 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configuracion nativa sin cambios); release orientada a 262.144 tokens por peticion de texto |
| Tipos de cuantizacion | EXL3 4,0 bpw en expertos enrutados (4,039 bpw almacenados con escalas); 5,004 bpw efectivos en pesos de texto; resto de tensores de texto a precision de origen; Engram en BF16; vision y MTP a precision de origen |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (64 ficheros, 65.501.756.584 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 32.742.714.003 parametros totales y 256 expertos enrutados en cada una de las 40 capas objetivo. Esta release no entrena ni modifica el comportamiento del modelo: es una conversion calibrada a EXL3 que altera unicamente la precision de pesos seleccionados. Los expertos enrutados se almacenan a 4,0 bits por peso antes de escalas y 4,039 bpw con escalas incluidas; los tensores de texto no expertos (incluida la cabeza de salida y la atencion) conservan la precision del checkpoint de origen, dando un total de 5,004 bpw efectivos en pesos de texto, excluyendo Engram, vision y MTP.

La configuracion nativa de 1.048.576 tokens de contexto y el esquema RoPE se mantienen intactos. La tabla Engram se conserva en BF16 original y un cargador compatible puede leer sus 128 tensores desde NVMe bajo demanda, lo que permite no residentes en VRAM. Los pesos de vision y MTP tambien se mantienen a precision de origen. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada. La release declara explicitamente que no se han evaluado el ajuste de memoria, la longitud de contexto ni la calidad de esta conversion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y procesamiento de contexto muy largo: la configuracion nativa soporta hasta 1.048.576 tokens, con 262.144 tokens por peticion en el objetivo de despliegue de esta release.
- Capacidades de vision: la release conserva los pesos de vision a precision de origen, aunque no se detalla su alcance funcional.
- Soporte de prediccion multi-token (MTP): los pesos MTP se conservan a precision de origen.
- Memoria externa Engram: tabla BF16 de 128 tensores con lectura bajo demanda desde NVMe mediante un cargador compatible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos extensos: con 262.144 tokens por peticion en el objetivo de esta release y hasta 1.048.576 en la configuracion nativa, el modelo puede ingerir codigos completos, expedientes o corpus documentales en una sola pasada sin fragmentacion ni recuperacion externa.
- Analisis de repositorios de codigo: la ventana de contexto permite cargar arboles de proyecto enteros y razonar sobre dependencias cruzadas entre ficheros, adecuado para revisiones arquitectonicas y auditorias.
- Despliegue en un unico nodo de 32 GiB: la cuantizacion EXL3 a 4,0 bpw en expertos y 5,004 bpw efectivos en texto esta disenada para encajar en ese presupuesto de memoria, lo que habilita servir un MoE de 32,7 mil millones de parametros en hardware de gama alta de una sola GPU o en configuraciones multi-GPU de consumo.
- Inferencia con streaming de pesos desde NVMe: la tabla Engram en BF16 con lectura bajo demanda permite mantener fuera de VRAM los 128 tensores de memoria externa, util en entornos donde la VRAM es el recurso escaso y el almacenamiento NVMe es rapido.
- Investigacion sobre cuantizacion: al publicar la precision exacta por componente (4,039 bpw en expertos, 5,004 bpw en texto) y conservar tensores criticos a precision de origen, sirve como punto de comparacion reproducible frente a otras tecnicas de cuantizacion post-entrenamiento.
- Experimentacion multimodal ligera: los pesos de vision se conservan a precision de origen, lo que permite evaluar tareas de imagen-texto sin recuantizar esa torre, aunque el autor no detalla el alcance funcional.
- Generacion especulativa con MTP: la conservacion de los pesos MTP a precision de origen permite experimentar con decodificacion multi-token sobre la version cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el ajuste de memoria, la longitud de contexto y la calidad no fueron evaluados para esta release.

## Requisitos de hardware

- VRAM estimada: la release apunta a un presupuesto de 32 GiB de memoria, con 262.144 tokens totales en una peticion de texto y cache Q8 entera. El payload de pesos es de 65,50 GB, por lo que el ajuste a 32 GiB depende del cargador EXL3 y del streaming de la tabla Engram desde NVMe.
- GPU recomendadas: no especificadas por el autor. Por presupuesto de memoria, el objetivo de 32 GiB encaja con A100 40 GB, L40S 48 GB, RTX A6000 48 GB o configuraciones multi-GPU de 24 GB; no se confirma compatibilidad con GPU de consumo de 24 GB o menos.
- GPU de consumo: no confirmado. El objetivo declarado de 32 GiB queda por encima de una RTX 4090 (24 GB) en una sola unidad; seria necesario repartir el modelo entre varias GPU o recurrir al streaming desde NVMe.
- Opciones de despliegue: se requiere un cargador EXL3 que soporte MoE de Qwen4 y streaming en disco de la tabla Engram nativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput: no disponibles; el autor no publico mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SourceHat-Labs/Qwen4-35B-A3B-EXL3-4.0bpw | 32.742.714.003 | 1.048.576 nativo; 262.144 por peticion en el objetivo de la release | EXL3 4,0 bpw en expertos; 5,004 bpw efectivos en texto | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 32.742.714.003 | 1.048.576 | BF16 (precision de origen) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado entre esta release y el checkpoint base ni con otras cuantizaciones, ya que el autor no publico benchmarks.

## Limitaciones y advertencias

- La cuantizacion EXL3 a 4,0 bpw en los expertos enrutados puede degradar la calidad frente al checkpoint BF16 original; el autor no ha evaluado la calidad de esta release.
- El ajuste de memoria y la longitud de contexto no fueron verificados por el autor: el objetivo de 32 GiB y 262.144 tokens por peticion es una meta de diseno, no un resultado medido.
- Requiere un cargador EXL3 especifico con soporte de MoE de Qwen4 y streaming en disco de la tabla Engram; no es compatible con runtimes de inferencia genericos sin adaptacion.
- La tabla Engram en BF16 y los pesos de vision y MTP se mantienen a precision de origen, lo que incrementa el peso total del repositorio (65,50 GB) por encima de lo que sugiere la cuantizacion de los expertos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de los modelos generativos de gran escala.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Soporte de tool calling y comportamiento agentico: no documentado.
- Licencia Apache 2.0, permisiva para uso comercial, pero sujeta a los terminos del modelo base Qwen4-35B-A3B; conviene revisar la model card original fijada en el repositorio upstream.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint base fijado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia Apache 2.0: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-4.0bpw/blob/main/LICENSE
