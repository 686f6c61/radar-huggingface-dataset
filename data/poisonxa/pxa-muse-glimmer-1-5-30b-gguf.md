# poisonxa/PXA-Muse-Glimmer-1.5-30B-GGUF

## Resumen

PXA-Muse-Glimmer-1.5-30B-GGUF es una cuantizacion en formato GGUF de Muse-Glimmer 1.5 30B, un modelo base multimodal de Meta (image-text-to-text) de 27.854.794.240 parametros, publicada por el usuario poisonxa bajo licencia Apache 2.0. Resuelve el problema de ejecutar un modelo de 30.000 millones de parametros en GPU de consumo y de gama de centro de datos antigua (GTX 1080 Ti de 11 GB, Tesla P100 y V100 de 16 GB) mediante el formato propietario PXQN/PXQS del autor.

A diferencia de las cuantizaciones GGUF habituales, estos ficheros solo se abren con el runtime PXA 6.0 o superior (6.1.0 para el fichero de 12,15 GB), disponible en el repositorio GitHub del autor. Se ofrecen cuatro tamanos de peso (11,96 GB, 12,15 GB, 13,92 GB y 16,02 GB) mas un proyector multimodal `mmproj` de 2,06 GB para capacidades de imagen. El modelo es denso (no MoE): los 30.000 millones de pesos se activan en cada token, por lo que es mas lento que un MoE de tamano equivalente.

Es relevante ahora porque demuestra inferencia multimodal de 30B sobre hardware con 16 GB de VRAM con decodificacion especulativa opcional mediante el fichero `dflash` de Meta, y porque la ficha publica datos propios de fidelidad frente al original y de velocidad por tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (sin expertos); multimodal image-text-to-text con proyector `mmproj` |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | Configurable; hasta 262.144 tokens en una P100 con el fichero de 12,15 GB y el `dflash`; 65.536 en P100/V100; 32.768 en el fichero de 16,02 GB; 8.192 (GTX 1080 Ti) |
| Tipos de cuantizacion | PXQN y PXQS (formatos propietarios de PXA); proyector multimodal en Q8_0; `dflash` en INT4-Q4_K |
| Idiomas soportados | no disponible (la model card cita pruebas en ocho idiomas sin listarlos) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, exclusivamente compatible con el runtime PXA |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer 1.5 30B de Meta, un transformer denso con 27.854.794.240 parametros y modulo de vision adicional que se carga como fichero proyector independiente (`mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf`, 2,06 GB). Al no ser una arquitectura MoE, todos los pesos participan en cada token, lo que implica un coste por token mayor que el de modelos dispersos como Qwen4 35B-A3B de tamano comparable. El modelo dispone de una fase de razonamiento previa a la respuesta: PXA corta los razonamientos a los 2.000 tokens para reservar presupuesto a la respuesta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron RLHF o DPO. La cuantizacion PXA se evalua por KL divergence frente al original en 8 bits sobre 20 textos escritos por personas: 0,019 y 94,6 % de coincidencia en el siguiente token para el fichero de 16,02 GB; 0,051 y 91,4 % para el de 12,15 GB; 0,053 y 91,0 % para el de 13,92 GB; 0,098 y 88,5 % para el de 11,96 GB. Se admite decodificacion especulativa con el fichero `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` de Meta (1,88 GB, Apache 2.0), que consume unos 1,7 GB adicionales de VRAM y cuyo ajuste se obtiene de un servidor del autor en el primer arranque, por lo que requiere conexion a internet en ese momento.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto muy largo (hasta 262.144 tokens segun configuracion).
- Razonamiento previo a la respuesta (etiquetas think), con corte configurable a 2.000 tokens en PXA.
- Comprension de imagenes (image-text-to-text) mediante el fichero `mmproj` en Q8_0; sin el, solo texto.
- Generacion de codigo: la model card reporta pruebas con un programa largo en regimen de decodificacion especulativa (hasta 96 tokens/s en V100).
- Soporte de herramientas y JSON: la lista de pruebas del autor incluye "tools", "JSON" y "four chats at once".
- Multilenguaje: pruebas superadas en ocho idiomas no especificados.
- Decodificacion especulativa opcional con `dflash` para aumentar el rendimiento sin cambiar las respuestas del modelo.
- Compatible con endpoints del Hub (tag `endpoints_compatible`).

## Casos de uso

- Asistente multimodal en estacion de trabajo con una GTX 1080 Ti de 11 GB: cargando el fichero de 11,96 GB y el `mmproj` se pueden describir imagenes y responder preguntas de seguimiento, con 8.192 tokens de contexto y un coste de 54 s + 28 s para dos turnos en la prueba del autor.
- Analisis de documentos largos en una P100 de 16 GB: el fichero de 12,15 GB permite 262.144 tokens de contexto sin `dflash`, o 65.536 con el, adecuado para resumir y consultar textos de decenas de miles de tokens.
- Generacion de codigo en un servidor con V100 16 GB y decodificacion especulativa: ~96 tokens/s en codigo segun la tabla del autor, viable para autocompletado y programacion asistida en local.
- Procesamiento por lotes con varias conversaciones simultaneas: el autor verifico cuatro chats concurrentes en una P100 con el fichero de 13,92 GB y unos 5 GB de memoria de sistema.
- Integracion de herramientas mediante JSON y function calling: el modelo puede emitir cargas JSON estructuradas y llamar a APIs, util en pipelines de automatizacion internos.
- Pruebas de arranque y recuperacion en entornos sin conectividad permanente: el autor valido detencion y reinicio del servicio en P100 y GTX 1080 Ti, aunque el primer arranque con `dflash` necesita internet.
- Despliegue en infraestructura con hardware antiguo y presupuesto limitado: permite ejecutar un modelo de ~28B multimodal en tarjetas de 16 GB de generacion amplia en lugar de exigir A100 o H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos son las pruebas de fidelidad a la cuantizacion original y las medidas de velocidad del autor:

| Metrica | 11,96 GB | 12,15 GB | 13,92 GB | 16,02 GB |
|---|---|---|---|---|
| Distancia al original (KL, menor es mejor) | 0,098 | 0,051 | 0,053 | 0,019 |
| Coincidencia del siguiente token | 88,5 % | 91,4 % | 91,0 % | 94,6 % |
| V100 16 GB, sin `dflash` (tok/s) | 49 | no medido | 47 | no cabe |
| V100 16 GB, textos cotidianos con `dflash` | 73 | no medido | 69 | no cabe |
| V100 16 GB, codigo con `dflash` | 96 | no medido | 88 | no cabe |
| P100 16 GB, sin `dflash` | 35 | 26 | 31 | 27 (PXA 6.0.0) |
| P100 16 GB, con `dflash` | 56 | 52 | 53 | sin espacio |
| P100 16 GB, lectura (~3.300 tokens) | 243 | 222 | 242 | 255 |
| GTX 1080 Ti 11 GB, sin `dflash` | 25 | no medido | no medido | no medido |
| GTX 1080 Ti 11 GB, lectura | 138 | no medido | no medido | no medido |

## Requisitos de hardware

- VRAM minima: 11 GB para el fichero de 11,96 GB (GTX 1080 Ti, con 142 MiB libres); 16 GB para el resto de ficheros.
- El `mmproj` anade 2,06 GB si se requiere vision; el `dflash` anade aproximadamente 1,7 GB.
- GPU probadas por el autor: Tesla P100 16 GB, Tesla V100 16 GB y GTX 1080 Ti 11 GB. No hay datos de consumo para RTX 4090, A100 ni H100.
- GPU de consumo: solo el fichero de 11,96 GB cabe en una tarjeta de 11 GB de generacion antigua (GTX 1080 Ti); no se reportan pruebas en GPU consumer modernas.
- Memoria de sistema: unos 5 GB con el fichero de 13,92 GB en P100 y unos 4 GB con el de 11,96 GB en GTX 1080 Ti.
- Software de despliegue: exclusivamente PXA 6.0 o superior (6.1.0 recomendado para el fichero de 12,15 GB). Otras herramientas GGUF (llama.cpp, vLLM, Ollama, TGI) no abren PXQN ni PXQS segun la model card. PXA 5.1.0 o anteriores no reconocen el modelo.
- Latencia de vision: una imagen de prueba tardo 34 s en P100 y 25 s + 13 s de procesador segun la variante; en GTX 1080 Ti, 54 s.
- Throughput medido: entre 25 y 96 tokens/s en generacion segun tarjeta, fichero y uso de `dflash`; lectura de contexto a 138-255 tokens/s. PXA puede seleccionar nombres cortos (PXQN3 = 11,96 GB, PXQN4L = 16,02 GB) cuando el modelo no cabe entero.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados de benchmarks con alternativas. El propio autor senala unicamente que, al ser un modelo denso de 30B, es mas lento que un MoE de 35B-A3B como Qwen4 35B-A3B. Comparativa de caracteristicas disponibles:

| Modelo | Parametros | Contexto | Licencia | Runtime | Formatos |
|---|---|---|---|---|---|
| PXA-Muse-Glimmer-1.5-30B-GGUF | 27,85B densos | hasta 262.144 tokens (segun configuracion) | apache-2.0 | PXA 6.0+ | PXQN/PXQS |
| Muse-Glimmer 1.5 30B (original, Meta) | 27,85B densos | no disponible | apache-2.0 | no disponible | `dflash` INT4-Q4_K (GGUF estandar) |
| Qwen4 35B-A3B (mencionado por el autor) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de razonamiento circular: la model card reporta que el modelo piensa en circulos mas a menudo con el fichero mas pequeno (3 de unas 60 respuestas en las pruebas del autor), aunque las respuestas finales fueron correctas; PXA corta la fase de razonamiento a los 2.000 tokens.
- El fichero de 16,02 GB fallo en una prueba de una P100, con un caso de razonamiento en circulos antes de acertar.
- Compatibilidad muy restringida: los ficheros PXQN/PXQS no se abren con llama.cpp, Ollama ni otras herramientas GGUF estandar; exigen el runtime PXA del autor.
- Dependencia de red: el ajuste de la decodificacion especulativa con `dflash` se descarga de un servidor del autor en el primer arranque, lo que impide un despliegue totalmente aislado en ese momento.
- Capacidad de vision condicionada: sin cargar el `mmproj` de 2,06 GB el modelo solo procesa texto.
- Contexto efectivo dependiente de la VRAM: 8.192 tokens en GTX 1080 Ti, 32.768 en el fichero de mayor tamano en 16 GB y 65.536 con `dflash` activo en P100/V100.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: solo se indica que supero pruebas en ocho idiomas sin identificarlos; el castellano no se confirma explicitamente.
- Rendimiento del proyecto: la ficha del Hub muestra 0 likes y 7.156 descargas, con autor individual no afiliado al modelo base.
- Licencia Apache 2.0 en la cuantizacion, pero la distribucion y soporte del runtime PXA dependen de un proyecto personal con historial de versiones incompatibles (PXA 5.1.0 no reconoce el modelo).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/poisonxa/PXA-Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Fichero de decodificacion especulativa `dflash`: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/blob/main/dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf
- Runtime PXA: https://github.com/poisonxa16/pxa
