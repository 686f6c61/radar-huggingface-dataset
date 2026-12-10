# zosmaai/Zorro-ThinkCap-35B-A3B-NVFP4-Basalt

## Resumen

Zorro-ThinkCap-35B-A3B-NVFP4-Basalt es un empaquetado en formato `.basalt` del modelo ThinkingCap-Qwen4-35B-A3B de BottleCap AI, que a su vez es un ajuste fino del Qwen4-35B-A3B de Qwen. Lo desarrolla Zosma AI (usuario `zosmaai` en Hugging Face) y su proposito es ofrecer el modelo en un unico fichero optimizado para el motor de inferencia Basalt, con cuantizacion NVFP4 de 4 bits y decodificacion especulativa integrada.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun se deduce del sufijo A3B. El ajuste fino de BottleCap AI se centra en el razonamiento eficiente: consume menos tokens de pensamiento que el modelo original manteniendo las mismas respuestas. Este empaquetado anade un drafter afinado para decodificacion especulativa (etiqueta dflash2) y soporte de contexto largo de hasta 262.144 tokens, ademas de vision.

Su relevancia actual radica en que demuestra que un MoE de 35B puede ejecutarse en una GPU de consumo (RTX 5090) con velocidades de 412 tok/s en prosa y 968 tok/s en JSON estructurado, segun las cifras del autor, manteniendo ocho sesiones concurrentes de 262K tokens. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen4 con ajuste ThinkingCap |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits), KV cache int8 |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (un unico fichero, 42,75 GiB, 18 secciones) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos derivado de Qwen4-35B-A3B, con 35B parametros totales y 3B activos por token. BottleCap AI aplico un ajuste fino orientado al razonamiento eficiente (ThinkingCap) que reduce el consumo de tokens de pensamiento: un 43 % menos con esfuerzo bajo y un 19 % menos con esfuerzo alto, manteniendo las mismas respuestas que el modelo original. Zosma AI repaqueto el resultado en formato `.basalt` y ajusto un drafter para decodificacion especulativa (dflash2) con 8 tokens de especulacion.

El empaquetado incluye una tabla n-gram de 20,3 GiB para la decodificacion especulativa, cache de expertos residente y soporte de vision dinamica. El motor Basalt gestiona el KV cache de forma elastica hasta 23,7 GiB para ocho sesiones de 262K tokens. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset del ajuste fino original.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento configurable mediante `reasoning_effort` (low, medium, high).
- Razonamiento eficiente: reduce tokens de pensamiento respecto al modelo base sin degradar respuestas.
- Generacion de codigo y salida estructurada en JSON a alta velocidad (968 tok/s).
- Vision: soporte de entrada de imagenes mediante flag `--vision` con modo dinamico.
- Contexto largo de hasta 262.144 tokens para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa integrada (dflash2, MTP) para acelerar la inferencia.
- Servidor compatible con API OpenAI (`/v1/chat/completions`).
- Soporte de multiples sesiones concurrentes (hasta 8 configuradas).

## Casos de uso

- Atencion al cliente automatizada: con 262K tokens de contexto puede gestionar historiales largos y multiples sesiones concurrentes en una sola GPU, reduciendo coste de infraestructura.
- Generacion de codigo en produccion: la alta velocidad en JSON estructurado (968 tok/s) y el soporte de API OpenAI lo hacen adecuado para pipelines que requieren salidas parseables.
- Procesamiento de documentos largos con vision: analisis de contratos, informes o capturas combinando contexto largo y entrada de imagenes.
- Agentes autonomos multi-paso: el modo de razonamiento configurable permite ajustar el coste computacional segun la complejidad de la tarea.
- Despliegue en estaciones de trabajo con GPU de consumo: cabe en una RTX 5090 con 21,5 GiB de VRAM, lo que habilita prototipado local de modelos de 35B.
- Servicio de inferencia de bajo coste: ocho sesiones concurrentes de 262K en una sola GPU reducen el numero de nodos necesarios frente a alternativas densas.
- Extraccion de datos estructurados a gran escala: la velocidad en JSON y el razonamiento eficiente reducen el coste por documento procesado.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor en una RTX 5090:

| Metrica | Valor |
|---|---|
| Velocidad en prosa | 412 tok/s |
| Velocidad en JSON estructurado | 968 tok/s |
| Agregado con 8 sesiones de 262K | 968 tok/s |
| Reduccion de tokens de pensamiento (esfuerzo bajo) | 43 % menos |
| Reduccion de tokens de pensamiento (esfuerzo alto) | 19 % menos |
| VRAM en RTX 5090 | 21,5 GiB (hasta 23,7 GiB con KV elastico) |
| RAM de host | ~26 GiB con `--ple-io ram` |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 21,5 GiB en RTX 5090; hasta 23,7 GiB con ocho sesiones de 262K tokens.
- RAM de host: ~26 GiB con `--ple-io ram` (tabla n-gram de 20,3 GiB fijada en memoria); con `--ple-io direct` se evita fijarla pero se anade latencia de lectura de disco.
- GPU recomendadas: RTX 5090 (validada por el autor). Otras GPU con 24 GiB o mas de VRAM podrian funcionar, aunque no se confirma en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 5090. En tarjetas de 16 GiB no cabe con la configuracion descrita.
- Opciones de despliegue: motor Basalt (compilacion con CUDA arch 120), servidor compatible con OpenAI, integracion con llama-swap como gateway.
- Latencia y throughput: 412 tok/s en prosa, 968 tok/s en JSON, 968 tok/s agregados con 8 sesiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zorro-ThinkCap-35B-A3B-NVFP4-Basalt | 35B totales / 3B activos | 262.144 | Apache 2.0 | Hugging Face, formato `.basalt` |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| ThinkingCap-Qwen4-35B-A3B (sin cuantizar) | 35B totales / 3B activos | no disponible en la informacion | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta validado.
- Requiere el motor Basalt especifico; no es compatible con vLLM, llama.cpp, Ollama o TGI de forma directa.
- El formato `.basalt` es propietario del motor Basalt, lo que limita la portabilidad.
- La configuracion con `--ple-io ram` exige ~26 GiB de RAM de host; en equipos con 32 GiB o bajo presion de memoria hay que usar `--ple-io direct`, con posible impacto en latencia.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- El ajuste fino ThinkingCap prioriza eficiencia de tokens de pensamiento; no se detalla si hay degradacion en tareas de razonamiento complejo.
- `enable_thinking` se ignora; es obligatorio usar `reasoning_effort` para controlar el modo de razonamiento.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.
- No se han publicado benchmarks academicos que permitan verificar las afirmaciones de rendimiento del autor.

## Enlaces

- Hugging Face: https://huggingface.co/zosmaai/Zorro-ThinkCap-35B-A3B-NVFP4-Basalt
- Modelo base cuantizado: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Modelo base sin cuantizar: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt (repositorio): https://github.com/jesdga/basalt
- Licencia: https://huggingface.co/zosmaai/Zorro-ThinkCap-35B-A3B-NVFP4-Basalt/blob/main/LICENSE
