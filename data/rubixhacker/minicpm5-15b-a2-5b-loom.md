# rubixhacker/minicpm5-15b-a2.5b-loom

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 15.000 millones de parametros totales y 2.500 millones activos por token, desarrollado por OpenBMB y empaquetado aqui en formato GGUF Q4_K_M por bartowski. Esta ficha concreta, publicada por el usuario rubixhacker, no contiene pesos nuevos: es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) que permite servir el checkpoint GGUF sin modificar sobre GPU AMD Radeon AI PRO R9700 y sobre el SoC AMD Ryzen AI Max+ 395 "Strix Halo".

El valor del paquete reside en el motor de inferencia: Loom, con decodificacion especulativa propia (DFlash, profundidad 3) y presets de memoria ajustados al hardware. La model card reporta mejoras de hasta el +39 % en decodificacion y hasta el +197 % en prefill frente a llama.cpp ROCm b1408 sobre Strix Halo, con un contexto nativo de 524.288 tokens (262.144 tokens por peticion segun el preset).

Es relevante ahora porque demuestra que el ecosistema de inferencia para hardware AMD integrado (APUs con memoria unificada) ya compite en rendimiento con las pilas CUDA-centricas, y porque el modelo base, con licencia MIT y modo de razonamiento opcional, es un candidato practico para despliegues locales de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer; detalles de capas no disponibles |
| Parametros totales | 15B |
| Parametros activos | 2.5B |
| Longitud de contexto | 524.288 tokens nativos; 262.144 tokens por peticion segun el preset del paquete |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones disponibles en el repositorio base de bartowski |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programa Loom (`.loom`) + `model.json` |
| Modelo base | bartowski/MiniCPM5-15B-A2.5B-GGUF |
| Motor de inferencia | Loom (`hrx-loom[hf]==0.3.0`, `loom-serve`), compatible con Lemonade |
| Decodificacion especulativa | DFlash, profundidad 3 (drafter del mismo checkpoint base) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 15B de parametros totales y 2,5B activos por token, lo que reduce el coste computacional por token a un sexto del de un modelo denso equivalente. La model card de este paquete no documenta la arquitectura interna (numero de capas, dimension de atencion, mecanismo de enrutamiento) ni los datos de entrenamiento del modelo base: no hay informacion sobre numero de tokens, composicion del dataset, ni si se aplico RLHF o DPO.

La innovacion tecnica documentada en esta ficha es de despliegue, no de entrenamiento: el paquete incluye presets de memoria (`--pool_backing=fixed` reserva el pool al arranque en lugar de crecer de forma elastica), espera activa de completaciones GPU (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en vuelo) y decodificacion especulativa DFlash con profundidad 3. El drafter es el mismo checkpoint GGUF, y en carga de 4 flujos el paquete decide dinamicamente si redacta (tasa de aceptacion medida del 32 %).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional, controlable con `chat_template_kwargs: {"enable_thinking": false}` (etiquetas think).
- Contexto largo: hasta 262.144 tokens por peticion en los presets de Strix Halo y R9700, con 524.288 tokens nativos.
- Decodificacion especulativa integrada (DFlash) con puerta adaptativa en escenarios multi-flujo.
- Servicio multi-flujo: 4 peticiones en paralelo con decodificacion agregada de 213,8 tok/s en Strix Halo.
- Capacidades de codigo, matematicas, tool calling o agentes: no documentadas en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Analisis de repositorios y documentos extensos: con 262.144 tokens por peticion, el modelo puede ingerir bases de codigo o expedientes completos en una sola pasada; el prefill de 32k tokens a 1.989 tok/s en Strix Halo hace viable el procesamiento de documentos largos en hardware de escritorio.
- Asistente local de desarrollo sobre GPU AMD: el paquete se sirve con `loom-serve` en Radeon AI PRO R9700 o Strix Halo y expone una API compatible con OpenAI, por lo que se integra en extensiones de editor y scripts existentes sin cambios de cliente.
- Servicio conversacional multi-usuario en un solo equipo: el preset soporta 4 flujos paralelos con 213,8 tok/s agregados, suficiente para un equipo pequeno o un entorno de pruebas interno.
- Evaluacion de decodificacion especulativa: el paquete incluye drafter DFlash y metricas de aceptacion, lo que lo convierte en una base reproducible para medir el impacto de la especulacion en cargas reales.
- Despliegue en APU con memoria unificada: Strix Halo comparte memoria entre CPU y GPU, y el preset con pool fijo evita fragmentacion; es adecuado para estaciones de trabajo sin GPU dedicada.
- Prototipado de aplicaciones con modo de razonamiento conmutable: el flag `enable_thinking` permite alternar entre respuestas directas y razonamiento extendido sin cambiar de modelo, util para comparar latencia y calidad en pipelines propios.
- Inferencia en el borde con requisitos de licencia permisivos: la licencia MIT del paquete y del modelo base facilita su inclusion en productos comerciales sin restricciones de uso.

## Benchmarks y rendimiento

Rendimiento medido en Framework Desktop con AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), perfil de energia por defecto, frente a llama.cpp ROCm b1408 con el mismo GGUF y las mismas peticiones (medido el 2026-12-16):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 107,0 | +39 % | 88 % |
| Decode tok/s, contexto 2k | 87,3 | +20 % | 76 % |
| Decode tok/s, contexto 32k | 58,4 | +23 % | 76 % |
| Prefill tok/s, documento 1k | 4057,0 | +113 % | 44 % |
| Prefill tok/s, documento 2k | 4064,8 | +141 % | 46 % |
| Prefill tok/s, documento 8k | 3585,7 | +154 % | 52 % |
| Prefill tok/s, documento 16k | 2902,0 | +197 % | 54 % |
| Prefill tok/s, documento 32k | 1988,9 | +118 % | 54 % |
| 4 flujos, decode agregado tok/s | 213,8 | no medido en llama.cpp ROCm | 25 % |
| Tokens redactados aceptados | 32 % (4 flujos) | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son exclusivamente de rendimiento de inferencia. No hay mediciones publicadas para Radeon AI PRO R9700.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint Q4_K_M de un MoE de 15B ocupa del orden de 9-10 GB, mas el pool de contexto configurado por el preset (que reserva memoria al arranque con `--pool_backing=fixed`).
- GPU soportadas por el paquete: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: no hay soporte documentado para RTX 4090 ni otras GPU NVIDIA en este paquete; el modelo base GGUF podria ejecutarse con llama.cpp, pero fuera del alcance de esta ficha.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0), Lemonade (`lemonade pull rubixhacker/minicpm5-15b-a2.5b-loom`) y, para el GGUF subyacente, llama.cpp ROCm como referencia comparada.
- Latencia y throughput: en Strix Halo, 107 tok/s de decodificacion con prompt corto y 4.065 tok/s de prefill con documentos de 2k; en contexto de 32k, 58,4 tok/s de decodificacion y 1.989 tok/s de prefill. En R9700 no hay datos publicados.
- Nota de rendimiento: la espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo GPU en vuelo; las cifras de la tabla se midieron con esa configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (paquete Loom) | 15B totales / 2,5B activos | 524.288 nativos; 262.144 por peticion | MIT | Paquete Loom para Strix Halo y R9700; GGUF en bartowski | Decodificacion especulativa DFlash; +20-39 % decode y +113-197 % prefill vs llama.cpp ROCm en Strix Halo |
| MiniCPM5-15B-A2.5B (GGUF Q4_K_M de bartowski) | 15B / 2,5B | Segun motor | MIT | GGUF generico | Mismo modelo sin empaquetado Loom; ejecutable en llama.cpp, Ollama y similares |
| Alternativas MoE de tamano comparable | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento del modelo frente a alternativas de la misma categoria; la comparativa se limita a formato de distribucion y motor de inferencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de calidad publicados para este paquete ni para el modelo base en la informacion proporcionada.
- Idiomas: la lista de idiomas soportados no esta disponible; no se puede garantizar calidad multilingue.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia del modelo base OpenBMB/MiniCPM5-15B-A2.5B de forma independiente, ya que el paquete hereda el checkpoint de terceros.
- Dependencia de hardware: el paquete solo esta probado en Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201); no hay garantia de funcionamiento en otras GPU AMD ni en NVIDIA.
- Contexto efectivo: aunque el modelo declara 524.288 tokens nativos, los presets limitan el servicio a 262.144 tokens por peticion; el consumo de memoria del pool fijo crece con el contexto configurado.
- Rendimiento en R9700: sin mediciones publicadas; las cifras de la model card corresponden exclusivamente a Strix Halo.
- Decodificacion especulativa: la puerta adaptativa solo redacto en el escenario de 4 flujos con una tasa de aceptacion del 32 %; en cargas de un solo flujo el beneficio depende de la configuracion del drafter.
- Espera activa: `completion_spin_ns=4294967295` incrementa el uso de CPU; en equipos con poca CPU disponible puede degradar otras cargas.
- Fecha de creacion del repositorio: 2026-12-15, con 92 descargas y 0 likes en el momento de la consulta; ecosistema y soporte comunitario limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rubixhacker/minicpm5-15b-a2.5b-loom
- Modelo base GGUF: https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Datos brutos de rendimiento: `info.json` dentro del repositorio
