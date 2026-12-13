# nondescriptusername/Qwen4-35B-A3B-UD-Q4_K_XL-loom

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF cuantizado `UD-Q4_K_XL` del modelo Qwen4-35B-A3B, publicado por el usuario nondescriptusername. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de empaquetado que envuelve el GGUF sin modificar de unsloth/Qwen4-35B-A3B-GGUF para ejecutarlo sobre la pila de inferencia Loom en hardware AMD Strix Halo (Ryzen AI Max+ 395, gfx1151). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parametros totales y 3 000 millones de parametros activos por token, con capacidades de vision (pipeline image-text-to-text).

La relevancia de esta ficha es practica: documenta una configuracion de inferencia optimizada para GPUs integradas AMD de gran ancho de memoria, con decodificacion especulativa, soporte de decodificacion multi-token (MTP) y una comparativa de rendimiento frente a llama.cpp en el mismo hardware. El paquete incluye presets de memoria, ajustes de concurrencia (hasta 64 peticiones pendientes) y valores medidos de throughput y latencia que resultan utiles para quien evalue desplegar el modelo en un equipo de sobremesa con memoria unificada.

El repositorio se publico el 13 de diciembre de 2026, no registra descargas ni likes, y la licencia declarada es MIT. La informacion disponible sobre el modelo base (datos de entrenamiento, composicion del dataset, benchmarks academicos) no esta incluida en la model card, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y vision (image-text-to-text); empaquetado para Loom |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3 000 millones (3B) por token |
| Longitud de contexto | Hasta 256k segun las mediciones de prefill del autor; valor maximo nativo no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, 4 bits, dinamico de Unsloth); otras cuantizaciones del modelo base no detalladas |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint `UD-Q4_K_XL/Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf`), empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos: 35B parametros totales de los que solo 3B se activan por token, lo que reduce el coste computacional de decodificacion a cambio de mantener una huella de memoria cercana a la de un modelo denso de 35B. El checkpoint empaquetado conserva los pesos sin modificar; el trabajo del autor se limita al empaquetado para Loom con presets de memoria (`fixed` y `elastic`), decodificacion especulativa y decodificacion multi-token (MTP). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica del paquete reside en el motor de ejecucion: `loom-serve` con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU), un pool de memoria fijo que reserva aproximadamente 51,7 GiB en reposo y 68,2 GiB en pico de GTT, y decodificacion especulativa con una tasa de aceptacion del 70 % de tokens redactados. El preset `vision-mtp` combina vision y decodificacion multi-token. La variante `elastic` permite reducir la reserva a aproximadamente 1,25 GiB en reposo y 50,9 GiB en pico, con un coste de prefill del 2 % al 12 % en contextos frios de 8k a 256k.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (`reasoning_effort = "high"`), desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Capacidades de vision: el pipeline declarado es image-text-to-text y el preset incluye `vision-mtp`.
- Generacion de codigo: el autor mide decodificacion sobre prompts de codigo y menciona continuacion de mensaje final del asistente para tareas tipo `code-debug`.
- Razonamiento matematico: se incluyen prompts de soluciones matematicas trabajadas en las mediciones.
- Tool calling: se evalua con cuatro esquemas OpenAI y se mide el rendimiento en ese escenario.
- Decodificacion especulativa y decodificacion multi-token (MTP) integradas en el motor Loom.
- Servicio concurrente: hasta 64 peticiones pendientes en cola con el preset incluido en `model.json`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 256k en las mediciones de prefill) y mantener hasta 64 peticiones en cola, lo que encaja con un servicio de chat concurrente sobre un unico equipo Strix Halo.
- Generacion de codigo en produccion: con tool calling compatible con esquemas OpenAI y continuacion de mensaje final, puede integrarse en pipelines de CI/CD para generar parches, explicar errores o completar funciones, con un throughput medido de 140,9 tok/s en prompts de codigo.
- Asistente de documentacion tecnica con vision: al aceptar entrada image-text-to-text, puede procesar capturas de pantalla, diagramas o documentacion escaneada y responder preguntas sobre ellos.
- Despliegue local en estacion de trabajo: con 68,2 GiB de memoria GTT en pico y un consumo de 123 W, es viable en un equipo de sobremesa con Ryzen AI Max+ 395 sin GPU discreta, para prototipado y desarrollo sin depender de la nube.
- Razonamiento matematico asistido: las mediciones muestran 180,1 tok/s en soluciones matematicas con muestreo recomendado, adecuado para tutoria o verificacion de calculos paso a paso.
- Servicio de agentes con multiples pasos: la combinacion de tool calling, modo de pensamiento y decodificacion especulativa con 70 % de aceptacion permite cadenas de razonamiento y llamadas a herramientas con latencia controlada.
- Evaluacion comparativa de motores de inferencia: el paquete incluye scripts y registros (`concurrency/`) para reproducir las comparativas frente a llama.cpp ROCm y Vulkan, util para equipos que evaluen migrar su pila de servicio.

## Benchmarks y rendimiento

Rendimiento medido en un EVO-X2 `halo3` con Strix Halo a 123 W, frente al mejor resultado de llama.cpp:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decodificacion tok/s, prompt corto, muestreo recomendado | 98,0 | +84 % | 76 % |
| Decodificacion tok/s, prompt corto, greedy | 93,5 | +64 % | 67 % |
| Decodificacion tok/s, contexto 2k, muestreo recomendado | 93,3 | +48 % | 63 % |
| Decodificacion tok/s, contexto 32k, muestreo recomendado | 86,2 | +65 % | 63 % |
| Prefill tok/s, documento 1k | 3173,2 | +213 % | 38 % |
| Prefill tok/s, documento 8k | 4066,5 | +265 % | 54 % |
| Prefill tok/s, documento 32k | 4217,8 | +355 % | 73 % |
| 4 flujos, decodificacion agregada, muestreo recomendado | 202,3 | +72 % | 17 % |
| Tokens redactados aceptados (especulativa) | 70 % | no aplica | no aplica |

Decodificacion en prompts estructurados (DFlash2 hybrid):

| Carga | Loom greedy | Loom muestreo | llama.cpp ROCm | llama.cpp Vulkan |
|---|---:|---:|---:|---:|
| Generacion de codigo (4 prompts) | 144,7 | 140,9 | 71,2 / 69,3 | 76,6 / 76,3 |
| Soluciones matematicas (4 prompts) | 178,4 | 180,1 | 82,0 / 79,3 | 88,4 / 83,8 |
| Tool calling (4 esquemas OpenAI) | 115,2 | 112,8 | 86,3 / 83,6 | 91,6 / 84,2 |

Concurrencia (peticiones de chat de una linea, 400 tokens de salida, mediana de 3 ejecuciones):

| Peticiones concurrentes | Motor | Completadas | tok/s agregados | Latencia mediana (s) | Latencia maxima (s) |
|---|---|---|---|---|---|
| 32 | Loom (esta tarjeta) | 32 de 32 | 396,1 | 31,1 | 32,3 |
| 32 | llama.cpp ROCm b1397 | 32 de 32 | 244,6 | 52,3 | 52,3 |
| 64 | Loom (esta tarjeta) | 64 de 64 | 504,2 | 48,6 | 50,8 |
| 64 | llama.cpp ROCm b1397 | 64 de 64 | 363,4 | 70,4 | 70,4 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: con `--pool_backing=fixed`, aproximadamente 51,7 GiB en reposo y 68,2 GiB en pico de GTT; con `elastic`, aproximadamente 1,25 GiB en reposo y 50,9 GiB en pico (opcionalmente `--memory_bytes=48gib`).
- GPU: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; el autor indica que no se midio en R9700.
- No cabe en GPUs de consumo con VRAM discreta convencional (24 GB o menos) por la huella de 68 GiB en pico; requiere un equipo con memoria unificada de al menos 64 GB, y el autor advierte que en maquinas de 64 GB conviene usar `elastic`.
- Despliegue: `loom-serve` (hrx-loom 0.3.0, instalable con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom`).
- Latencia y throughput: 98,0 tok/s en decodificacion con prompt corto y muestreo recomendado; 4217,8 tok/s de prefill con documento de 32k; 504,2 tok/s agregados con 64 peticiones concurrentes y latencia mediana de 48,6 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q4_K_XL-loom | 35B totales / 3B activos | Hasta 256k medido | MIT | Hugging Face (0 descargas) | Paquete Loom para Strix Halo |
| Qwen4-35B-A3B-GGUF (unsloth) | 35B totales / 3B activos | No disponible | No disponible | Hugging Face | Checkpoint GGUF base sin empaquetar |
| llama.cpp ROCm b1397 (motor) | No aplica | 32k/64k segun configuracion | No disponible | Repositorio llama.cpp | Referencia de rendimiento: 244,6 tok/s agregados a 32 concurrentes |

La comparacion con otros modelos de la misma categoria (por ejemplo, alternativas MoE de 30-40B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de empaquetado, no un modelo nuevo: cualquier limitacion del checkpoint Qwen4-35B-A3B subyacente se hereda sin cambios.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad; no hay base para afirmar nada sobre alucinacion o sesgos mas alla de lo habitual en modelos de lenguaje.
- El rendimiento medido corresponde a un unico equipo (EVO-X2, Strix Halo a 123 W, Linux, gfx1151); no se midio en R9700 ni en otras GPUs, por lo que la extrapolacion es arriesgada.
- En maquinas de 64 GB es necesario usar `--pool_backing=elastic`, con un coste de prefill del 2 % al 12 % en contextos frios de 8k a 256k.
- El modo de pensamiento esta activado por defecto (`reasoning_effort = "high"`), lo que incrementa el consumo de tokens si no se desactiva explicitamente.
- El repositorio no registra descargas ni likes y el tamano declarado es 0,0 GB, lo que sugiere que los pesos no estan alojados en el propio repositorio sino que se obtienen mediante `loom-fetch`; conviene verificar la integridad de la descarga.
- Licencia MIT declarada, sin restricciones conocidas para uso comercial, aunque la licencia del checkpoint base de Qwen no se detalla en la informacion disponible.
- Idiomas soportados no disponibles: no hay garantia documentada de calidad multilingue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nondescriptusername/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
