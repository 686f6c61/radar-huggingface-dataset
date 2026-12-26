# zeddius1983/Muse-Glimmer-1.5-30B-loom

## Resumen

Muse-Glimmer-1.5-30B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Muse-Glimmer-1.5-30B-GGUF`, en su variante `UD-Q4_K_XL`. Lo publica el usuario zeddius1983 en Hugging Face y su proposito no es aportar pesos nuevos, sino ofrecer un preset listo para ejecutar el modelo sobre GPUs integradas AMD mediante el runtime Loom (`loom-serve`) y el servidor Lemonade.

El modelo subyacente es un multimodal de tipo image-text-to-text de 30.000 millones de parametros en cuantizacion Q4_K_XL (formato GGUF), con soporte de entrada de imagen mediante el proyector `mmproj-Muse-Glimmer-1.5-30B-BF16.gguf`. La tarjeta declara una ventana de contexto de 1.048.576 tokens por peticion, razonamiento siempre activo con niveles de esfuerzo (`reasoning_effort`: low, medium, high, xhigh), tool calling al estilo OpenAI, concurrencia de 4 peticiones y un limite de salida de 4.096 tokens en el preset.

Su relevancia ahora es practica: el autor publica mediciones de rendimiento frente a llama.cpp ROCm (build `llamacpp-rocm/b1413`) sobre un AMD Ryzen AI Max+ 395 "Strix Halo" a 85 W, con mejoras declaradas de hasta +80 % en prefill de 32k tokens y +52 % en decode agregado con 4 hilos. Es un caso de interes para quienes despliegan modelos grandes en hardware AMD de memoria unificada y buscan alternativas al stack GGUF habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF multimodal image-text-to-text; la model card no detalla la arquitectura interna) |
| Parametros totales | 30B (segun el nombre del modelo; no se publica desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (variante `UD-Q4_K_XL` del GGUF base); proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`); conversor compatible con Lemonade y `loom-serve` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: la tarjeta solo identifica el checkpoint de origen (`unsloth/Muse-Glimmer-1.5-30B-GGUF`, cuantizacion dinámica UD-Q4_K_XL) y el componente multimodal (proyector `mmproj-Muse-Glimmer-1.5-30B-BF16.gguf` para entrada de imagen). No se indican numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

Lo que si se documenta es la capa de despliegue: el paquete se genero con el flujo `loom-skills` sobre un AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y compila kernels propios que se validan contra implementaciones de referencia (77/77 tests unitarios superados). El runtime expone espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria fijo (`--pool_backing=fixed`) que reserva memoria al arrancar; ambas opciones son las usadas en las mediciones publicadas. El razonamiento esta siempre activo y se controla mediante `reasoning_effort`.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento siempre activo y cuatro niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`; por defecto `xhigh`).
- Entrada de imagen multimodal al estilo OpenAI (`image_url`), servida mediante el proyector BF16.
- Tool calling y function calling con el esquema OpenAI (`tools` y `tool_calls`).
- API compatible con OpenAI en `/v1/chat/completions`.
- Contexto de hasta 1.048.576 tokens por peticion.
- Concurrencia de 4 peticiones simultaneas.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`, `min_p`, `presence_penalty`, `frequency_penalty`, `repeat_penalty`.
- Limite de 4.096 tokens de salida por defecto en el preset.
- Entrada o salida de audio: no determinada.
- Decodificacion especulativa: no aplicable en este paquete.
- Idiomas soportados: no disponibles.

## Casos de uso

- Analisis de documentos largos en local: con 1.048.576 tokens de contexto por peticion, el modelo puede cargar contratos, informes o expedientes completos y responder preguntas sobre ellos sin troceado, usando el prefill medido de 564,9 tok/s a 32k tokens en Strix Halo.
- Procesamiento de imagenes con descripcion textual: la entrada `image_url` permite clasificar, resumir o extraer informacion de capturas, diagramas y fotografias dentro de un flujo de chat OpenAI-compatible.
- Asistentes con razonamiento configurable por coste: ajustando `reasoning_effort` entre `low` y `xhigh` se puede degradar la profundidad de razonamiento en tareas rutinarias y elevarla en tareas complejas, manteniendo el mismo despliegue.
- Agentes con herramientas: el soporte de `tools`/`tool_calls` permite encadenar llamadas a APIs externas (busqueda, calculo, acceso a bases de datos) en bucles multi-paso.
- Servicio de chat multiusuario en un solo equipo: con 4 peticiones concurrentes y 56,3 tok/s agregados medidos en decode, un Ryzen AI Max+ 395 puede atender un pequeno equipo interno sin GPU discreta.
- Despliegue en entornos AMD sin CUDA: Loom sirve el GGUF sobre ROCm/amdgpu con kernels generados, lo que permite reutilizar hardware Strix Halo que no tiene soporte practico en otros stacks.
- Integracion como backend OpenAI-compatible: cualquier cliente que hable `/v1/chat/completions` (SDKs de OpenAI, frameworks de orquestacion) puede apuntar a `127.0.0.1:8080` sin cambios de codigo.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (Ubuntu 24.04, limite de 85 W), frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF y las mismas peticiones:

| Metrica | Loom | Margen vs mejor llama.cpp | Loom % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 12,7 | +5 % | 83 % |
| Decode tok/s, contexto 2k | 13,0 | -88 % | 86 % |
| Decode tok/s, contexto 32k | 13,6 | +18 % | 92 % |
| Prefill tok/s, documento 1k | 465,2 | +24 % | 54 % |
| Prefill tok/s, documento 2k | 495,4 | +43 % | 58 % |
| Prefill tok/s, documento 8k | 588,0 | +71 % | 70 % |
| Prefill tok/s, documento 16k | 583,4 | +77 % | 71 % |
| Prefill tok/s, documento 32k | 564,9 | +80 % | 71 % |
| Decode agregado, 4 flujos | 56,3 | +52 % | 92 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

Notas de metodologia: valores medianos de 2 sesiones; Loom se sirve con espera activa (`completion_spin_ns=4294967295`) y los pesos de este paquete; llama.cpp con sus valores por defecto mas `--spec-type ngram-simple` en las filas de un flujo. El margen del 2k es negativo (-88 %): en ese punto llama.cpp ROCm supera ampliamente a Loom. El techo roofline se calcula con 228 GB/s y 44 TFLOP/s sostenidos a 85 W. Mediciones del 24 de diciembre de 2026. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM/memoria estimada: no se publica el tamano del GGUF en la tarjeta (el repo ocupa 0,0 GB porque solo contiene el paquete Loom, no los pesos). Un modelo de 30B en Q4_K_XL requiere del orden de 17-18 GB de pesos mas el proyector BF16; el autor no da cifras exactas.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 con Radeon 8060S ("Strix Halo", gfx1151), con memoria unificada y 228 GB/s de ancho de banda; todas las mediciones son sobre ese chip.
- Compatibilidad con GPU NVIDIA o discretas AMD: no documentada en la tarjeta.
- Despliegue: servidor Lemonade (`lemonade pull zeddius1983/Muse-Glimmer-1.5-30B-loom`) o `loom-serve` con `hrx-loom[hf]==0.3.0` via pipx. No se menciona compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: 12,7-13,6 tok/s en decode de un flujo; 56,3 tok/s agregados con 4 flujos; 465-588 tok/s de prefill entre 1k y 32k tokens; 465,2 tok/s con documento de 1k tokens.
- Memoria: el preset usa `--pool_backing=fixed`, que reserva el pool de memoria completo al arrancar.
- La espera activa de finalizaciones (`completion_spin_ns=4294967295`) consume CPU mientras la GPU trabaja, a cambio del rendimiento medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y despliegue | Cifras publicadas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-loom (este) | 30B | 1.048.576 | MIT | Loom (`.loom` + `model.json`), Lemonade, `loom-serve` | 12,7-13,6 tok/s decode y 465-588 tok/s prefill en Strix Halo |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B | no disponible | no disponible | GGUF; ejecutable con llama.cpp (empleado como referencia) | Es la referencia contra la que se mide Loom; el rendimiento depende del motor |
| Muse-Glimmer-1.5-30B (modelo original) | 30B | no disponible | no disponible | no disponible | no disponible |

No se dispone de mas comparativas: la tarjeta no menciona modelos alternativos de distinto origen, y no hay datos de calidad para situarlo frente a otros modelos de su tamano.

## Limitaciones y advertencias

- Repo sin pesos: el tamano del repositorio es 0,0 GB; el paquete descarga el GGUF `unsloth/Muse-Glimmer-1.5-30B-GGUF` aparte, por lo que el usuario necesita acceso al checkpoint de origen.
- Rendimiento irregular: en decode con contexto 2k el margen frente a llama.cpp ROCm es de -88 %, es decir, Loom es mucho mas lento que llama.cpp en esa configuracion concreta; las mediciones son de una sola maquina y no se han verificado en otros equipos.
- Ecosistema restringido: la tarjeta solo documenta Lemonade y `loom-serve` sobre ROCm/amdgpu; no hay soporte declarado para CUDA, vLLM, Ollama o TGI.
- La espera activa de GPU consume CPU y el pool de memoria fijo reserva memoria desde el inicio, lo que puede penalizar el despliegue junto a otras cargas.
- La decodificacion especulativa no esta disponible en este paquete; no se puede mejorar el decode por esa via sin cambiar de motor.
- Razonamiento siempre activo: los tokens de razonamiento se generan en todas las respuestas, lo que reduce los tokens utiles dentro del limite de 4.096 de salida salvo que se ajuste `reasoning_effort`.
- Contexto gigante declarado (1.048.576 tokens) pero no documentado en cuanto a memoria real necesaria ni calidad de recuperacion a larga distancia.
- Idiomas soportados, sesgos y riesgo de alucinacion: no disponibles.
- Licencia MIT declarada para el paquete, pero el modelo base proviene de otro repositorio; conviene revisar los terminos del checkpoint de origen antes de uso comercial.
- Soporte de audio sin determinar ("?" en la tabla de caracteristicas).
- Las claves de correctitud (tests de kernels, `golden`, `compare`, `kl`) aparecen truncadas en la tarjeta; solo consta que las tres primeras pasan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeddius1983/Muse-Glimmer-1.5-30B-loom
- Checkpoint base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Repositorio de Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
