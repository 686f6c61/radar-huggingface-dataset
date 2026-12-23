# tidux/Laguna-S-2.1-MXFP4_MOE-loom

## Resumen

Laguna-S-2.1-MXFP4_MOE-loom es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por el usuario `tidux` a partir del checkpoint GGUF sin modificar `unsloth/Laguna-S-2.1-GGUF`, en su variante `MXFP4_MOE/Laguna-S-2.1-MXFP4_MOE-00001-of-00003.gguf`. El paquete esta orientado a ejecutar el modelo en hardware AMD, concretamente en un Ryzen AI Max+ 395 "Strix Halo" con GPU integrada Radeon 8060S (gfx1151), mediante el runtime `loom-serve` y el ecosistema Loom (`hrx-system` de ROCm).

El modelo base es un transformer de tipo mixture-of-experts (MoE) cuantizado en MXFP4, con una ventana de contexto de 262.144 tokens por peticion, soporte de tool calling estilo OpenAI, modo de razonamiento activado por defecto y decodificacion especulativa DFlash con profundidad 3 usando como drafter `poolside/Laguna-S-2.1-GGUF`. La relevancia de este paquete es que ofrece una ruta de inferencia optimizada para APUs AMD de memoria unificada, con mediciones de rendimiento publicadas frente a llama.cpp ROCm en la misma maquina.

La licencia declarada es MIT. El paquete tiene 53 descargas y ningun "like" en el momento de la consulta, y fue creado y actualizado el 19 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE); el numero de capas, dimensiones y expertos no esta disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el checkpoint es MoE, pero no se publica el ratio de activacion) |
| Longitud de contexto | 262.144 tokens por peticion |
| Tipos de cuantizacion | MXFP4 (variante `MXFP4_MOE` del GGUF base); no se documentan otras cuantizaciones en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base de 3 shards) empaquetado como paquete Loom (`.loom` + `model.json`) |
| Modelo base | `unsloth/Laguna-S-2.1-GGUF` (shard `MXFP4_MOE/Laguna-S-2.1-MXFP4_MOE-00001-of-00003.gguf`) |
| Drafter para decodificacion especulativa | `poolside/Laguna-S-2.1-GGUF` |
| Tokens maximos de salida | 65.536 (preset `max_tokens`) |
| Concurrencia | 4 peticiones concurrentes |
| Runtime | `loom-serve` (paquete `hrx-loom[hf]==0.3.0`) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (Radeon 8060S, gfx1151) |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo base como un transformer MoE cuantizado en MXFP4 y empaquetado en GGUF. No se publican en la model card el numero de parametros totales ni activos, el numero de capas, la dimension del modelo, el numero de expertos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO. Tampoco se documenta la arquitectura de atencion (por ejemplo, si usa atencion lineal, sliding window o atencion completa) mas alla de la ventana de contexto declarada de 262.144 tokens.

La innovacion tecnica destacable de este paquete no esta en el modelo sino en el runtime: Loom implementa decodificacion especulativa DFlash con profundidad 3 y un drafter dedicado (`poolside/Laguna-S-2.1-GGUF`), activada por defecto. En las mediciones publicadas, la tasa de aceptacion de tokens del drafter fue del 39 % en decodificacion de contexto corto, 42 % a 2k de contexto y 40 % a 32k. El paquete tambien expone un preset con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `pool_backing=fixed` (reserva fija del pool de memoria), que son los ajustes usados en las mediciones de rendimiento.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento ("thinking") activado por defecto, desactivable con `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling / function calling con esquema estilo OpenAI (`tools` y `tool_calls`).
- Contexto largo de hasta 262.144 tokens por peticion, con hasta 65.536 tokens de salida.
- Concurrencia de 4 peticiones simultaneas.
- Decodificacion especulativa DFlash (profundidad 3) con drafter dedicado, activada por defecto.
- No se documenta soporte de vision, audio, ni entrada multimodal (marcado como "not applicable" en la model card).
- No se documenta el nivel de razonamiento configurable ("reasoning effort" aparece como no aplicable).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en un equipo con APU Strix Halo: el paquete se sirve con `loom-serve` o mediante Lemonade (`lemonade pull tidux/Laguna-S-2.1-MXFP4_MOE-loom`) y expone una API compatible con OpenAI, lo que permite integrarlo en clientes de chat existentes sin adaptar el codigo.
- Procesamiento de documentos largos: con 262.144 tokens de contexto y un prefill medido de 814 a 1.088 tok/s entre 1k y 32k de documento, el modelo puede resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo extensas en una sola peticion.
- Agentes con tool calling: el soporte de `tools` y `tool_calls` estilo OpenAI permite construir agentes que invoquen APIs externas, bases de datos o funciones locales, con el modo de razonamiento activado para planificacion multi-paso.
- Generacion de codigo asistida en local: el modelo puede integrarse en un servidor local compatible con OpenAI y usarse desde extensiones de editor o pipelines de CI/CD que necesiten un endpoint de chat sin salida a la nube.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en una APU AMD con memoria unificada y licencia MIT, es adecuado para escenarios donde los datos no pueden salir de la maquina (sanidad, legal, analisis interno).
- Servicio multiusuario ligero: con 4 peticiones concurrentes y 80,9 tok/s agregados en decodificacion de 4 streams, puede atender a un pequeno equipo de desarrollo o a un unico usuario con varias sesiones abiertas.
- Evaluacion y benchmarking de runtimes AMD: el paquete incluye mediciones frente a llama.cpp ROCm en la misma maquina, por lo que sirve como referencia reproducible para comparar motores de inferencia en gfx1151.

## Benchmarks y rendimiento

Las mediciones publicadas comparan Loom frente a llama.cpp ROCm en la misma maquina (AMD Ryzen AI Max+ 395 con Radeon 8060S, Fedora Linux 45, limite de 85 W), con el mismo GGUF y los mismos prompts. Los valores son medianas de una sesion; en decodificacion a 2k se tomaron 4 muestras y en el resto una muestra. Loom uso DFlash profundidad 3 en las filas de un stream; llama.cpp ROCm no uso drafting.

| Metrica | Loom | % del roofline |
|---|---|---|
| Decode tok/s, prompt corto | 29,9 | 84 % |
| Decode tok/s, contexto 2k | 27,0 | 74 % |
| Decode tok/s, contexto 32k | 24,3 | 75 % |
| Prefill tok/s, documento 1k | 874,5 | 33 % |
| Prefill tok/s, documento 2k | 1.001,6 | 38 % |
| Prefill tok/s, documento 8k | 1.087,9 | 45 % |
| Prefill tok/s, documento 16k | 945,7 | 43 % |
| Prefill tok/s, documento 32k | 814,3 | 44 % |
| 4 streams, decode agregado tok/s | 80,9 | 61 % |
| Tokens aceptados del drafter | 39 % (corto), 42 % (2k), 40 % (32k) | n/a |

El roofline se calcula para este GGUF en Strix Halo (gfx1151) a 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W. La columna "margin vs best llama.cpp" aparece vacia en la tabla publicada (no se registraron los valores de llama.cpp ROCm por fila), por lo que no se dispone de la comparacion numerica directa frente a llama.cpp. Tampoco se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El paquete esta disenado para memoria unificada de APU (Ryzen AI Max+ 395, hasta 128 GB compartidos entre CPU y GPU); el checkpoint GGUF consta de 3 shards en MXFP4, pero no se publica el tamano exacto en GB.
- GPU recomendadas: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado y el hardware de las mediciones. No se documenta compatibilidad con GPUs NVIDIA ni con otras GPUs AMD discretas.
- GPU de consumo: el modelo esta pensado para una APU de gama alta con memoria unificada; no hay datos sobre si cabe en GPUs de consumo con VRAM dedicada (por ejemplo, RTX 4090) ni sobre su ejecucion en ellas.
- Opciones de despliegue: `loom-serve` (runtime Loom, paquete `hrx-loom[hf]==0.3.0`), Lemonade (`lemonade pull tidux/Laguna-S-2.1-MXFP4_MOE-loom`) y, para el GGUF base, llama.cpp ROCm como referencia comparativa. No se documenta vLLM, TGI ni Ollama para este paquete.
- Latencia y throughput: decodificacion de 29,9 tok/s en contexto corto, 27,0 tok/s a 2k y 24,3 tok/s a 32k; prefill entre 814 y 1.088 tok/s segun longitud; 80,9 tok/s agregados con 4 streams. Mediciones a 85 W de limite de potencia.
- Ajustes relevantes: `completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Laguna-S-2.1-MXFP4_MOE-loom (este paquete) | no disponible (MoE) | 262.144 tokens | MIT | Hugging Face, runtime Loom | Paquete de despliegue para Strix Halo; rendimiento medido frente a llama.cpp ROCm |
| unsloth/Laguna-S-2.1-GGUF | no disponible (MoE) | no disponible en la informacion | no disponible en la informacion | Hugging Face | Checkpoint GGUF base del que deriva este paquete |
| poolside/Laguna-S-2.1-GGUF | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face | Usado como drafter para decodificacion especulativa DFlash |
| llama.cpp ROCm (motor, no modelo) | n/a | n/a | MIT (proyecto llama.cpp) | GitHub | Motor de referencia; los valores por fila no se registraron en la model card |

No se dispone de datos suficientes para comparar este modelo con alternativas de la misma categoria (mismo tamano o misma tarea) en parametros, contexto y rendimiento de calidad, ya que la model card no publica especificaciones del modelo base ni resultados de benchmarks de calidad.

## Limitaciones y advertencias

- La model card no publica el numero de parametros, la composicion del entrenamiento ni resultados de benchmarks de calidad; no es posible evaluar su rendimiento en tareas como MMLU o HumanEval a partir de la informacion disponible.
- El paquete esta orientado y medido exclusivamente en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); no hay evidencia de funcionamiento en otras GPUs ni en entornos CUDA.
- Las mediciones comparativas frente a llama.cpp ROCm no incluyen los valores por fila de llama.cpp (la columna de margen aparece vacia) y se basan en una unica sesion con una muestra en la mayoria de filas, por lo que la variabilidad no esta caracterizada.
- La decodificacion especulativa DFlash solo se activo en las filas de un stream; en el caso de 4 streams el preset no aplico drafting, lo que afecta a la comparacion con llama.cpp.
- El ajuste `completion_spin_ns=4294967295` implica espera activa y consume CPU mientras hay trabajo en GPU; en equipos con CPU limitada o en modo bateria puede no ser adecuado.
- No se documenta soporte de vision, audio ni multimodalidad; las entradas son exclusivamente de texto.
- Los idiomas soportados no estan declarados, por lo que no se puede garantizar calidad multilingue fuera del idioma de entrenamiento.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de fiabilidad; como en cualquier modelo generativo, las salidas deben validarse en produccion.
- La licencia MIT del paquete aplica al empaquetado Loom; las condiciones del modelo base (`unsloth/Laguna-S-2.1-GGUF`) y del drafter (`poolside/Laguna-S-2.1-GGUF`) no se detallan en la informacion disponible y deben verificarse antes de uso comercial.
- El paquete tiene un historial muy limitado (53 descargas, 0 likes) y fue publicado en diciembre de 2026; no hay evidencia de mantenimiento continuado.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/tidux/Laguna-S-2.1-MXFP4_MOE-loom
- Checkpoint GGUF base: https://huggingface.co/unsloth/Laguna-S-2.1-GGUF
- Drafter para decodificacion especulativa: https://huggingface.co/poolside/Laguna-S-2.1-GGUF
- Runtime Loom (hrx-system, ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
