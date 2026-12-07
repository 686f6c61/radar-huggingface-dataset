# rubixhacker/caveling-2-mini-exl3-loom

## Resumen

caveling-2-mini-exl3-loom es un paquete de despliegue en formato Loom para el checkpoint de safetensors caveling-2-mini-exl3-3.60bpw, un modelo multimodal de tipo image-text-to-text. Lo publica el usuario rubixhacker y no se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de empaquetado (programas `.loom` y una tarjeta `model.json`) generado con el flujo de trabajo loom-skills para ejecutar el checkpoint original sobre GPU AMD concretas: el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo base declara una ventana de contexto nativa de 1.048.576 tokens y un preset que, en la R9700, sirve hasta 262.144 tokens por peticion. El paquete incorpora decodificacion especulativa mediante DFlash (profundidad 7) y esta orientado a inferencia de baja latencia sobre hardware AMD con el runtime loom-serve, con soporte de vision y plantilla de chat con modo de razonamiento opcional (etiquetas think).

La relevancia actual es de nicho pero clara: ofrece una via de despliegue optimizada para GPUs AMD de consumo y profesionales, con metricas publicadas frente a llama.cpp ROCm en Strix Halo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, por lo que la disponibilidad practica y la madurez del paquete deben considerarse no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; el paquete no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; hasta 262.144 tokens por peticion en el preset de R9700 |
| Tipos de cuantizacion | no disponible (el checkpoint base se denomina "3.60bpw", lo que sugiere cuantizacion de ~3,6 bits por peso, sin confirmacion adicional) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors; empaquetado adicional en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base: la model card del paquete Loom no describe si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni detalla el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens vistos o si hubo fases de RLHF o DPO. El unico dato estructural inferible es su naturaleza multimodal image-text-to-text, confirmada por el pipeline declarado en Hugging Face y por la etiqueta `vision`.

La innovacion tecnica destacable no esta en el entrenamiento sino en el runtime de despliegue. El paquete integra decodificacion especulativa DFlash con profundidad 7, un mecanismo de "drafting gate" que decide dinamicamente si conviene especular, y dos parametros de servicio relevantes: `completion_spin_ns=4294967295`, que activa espera activa en CPU mientras hay trabajo en la GPU, y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecimiento elastico. El checkpoint base se distribuye sin modificar; el paquete solo anade los programas y la configuracion de servicio.

## Capacidades

- Generacion de texto conversacional multimodal: el pipeline image-text-to-text permite entrada de imagenes junto con texto.
- Razonamiento opcional: la plantilla de chat admite `enable_thinking` (etiquetas think), desactivado por defecto en el ejemplo de la model card.
- Procesamiento de contexto muy largo: ventana nativa de 1.048.576 tokens, con servicio de hasta 262.144 tokens por peticion en la R9700.
- Decodificacion especulativa integrada: aceptacion de tokens draft del 67 % en un flujo y 58 % en carga de 4 flujos segun las mediciones del autor.
- Servicio concurrente: soporte de multiples flujos (medido con 4 peticiones paralelas).
- Compatibilidad con API compatible con OpenAI: endpoint `/v1/chat/completions` en loom-serve.
- Integracion con Lemonade mediante `lemonade pull`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Procesamiento de documentos largos con imagen: el modelo puede analizar documentos escaneados o capturas junto con instrucciones textuales, aprovechando la ventana de hasta 262.144 tokens por peticion en la R9700 para ingerir informes completos en una sola llamada.
- Analisis de imagenes en flujos de accesibilidad: descripcion y transcripcion semantica de imagenes combinadas con texto, desplegado en estaciones de trabajo con GPU AMD Radeon AI PRO R9700.
- Asistentes conversacionales de contexto extendido: conversaciones multi-turno sobre corpus grandes (manuales, expedientes) gracias a la ventana nativa de 1.048.576 tokens, con el modo think activable solo cuando se requiere razonamiento explicito.
- Inferencia local en hardware AMD de consumo: el paquete esta pensado para el Ryzen AI Max+ 395 "Strix Halo", lo que permite ejecutar el modelo en un equipo integrado sin GPU discreta, con decodificacion a 63,3 tok/s en prompt corto segun el autor.
- Servicio por lotes con concurrencia moderada: con 4 flujos en paralelo se miden 105,3 tok/s agregados en Strix Halo, adecuado para equipos pequenos o prototipos internos.
- Evaluacion comparativa de runtimes: util para equipos que quieran medir Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, ya que el autor publica la metodologia completa.
- Prellenado de prompts largos en pipelines RAG: con 1.786 a 1.890 tok/s de prefill en documentos de 16k a 32k tokens, resulta viable indexar y responder sobre fragmentos extensos en hardware integrado.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Strix Halo (gfx1151, 85 W) frente a llama.cpp ROCm b1384, mismo GGUF y mismas prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 63,3 | +160 % | 34 % |
| Decode tok/s, contexto 2k | 55,9 | +211 % | 31 % |
| Decode tok/s, contexto 32k | 54,9 | +289 % | 28 % |
| Prefill tok/s, documento 1k | 1.464,6 | +651 % | 15 % |
| Prefill tok/s, documento 2k | 1.642,6 | +899 % | 18 % |
| Prefill tok/s, documento 8k | 1.870,9 | +852 % | 21 % |
| Prefill tok/s, documento 16k | 1.890,9 | +1.390 % | 22 % |
| Prefill tok/s, documento 32k | 1.786,0 | +1.722 % | 22 % |
| 4 flujos, decode agregado | 105,3 | +131 % | 4 % |
| Tokens draft aceptados | 67 % | n/a | n/a |

Advertencias sobre estas cifras: son mediciones del propio autor, en una unica sesion, con mediana de 1 sesion y en varios casos una sola muestra; el margen se calcula contra el mejor backend de llama.cpp disponible en esa maquina. No hay benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion proporcionada.

## Requisitos de hardware

- GPUs objetivo declaradas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- VRAM estimada: no disponible con precision; en la R9700 el preset reserva un pool fijo que sirve hasta 262.144 tokens por peticion, lo que condiciona el consumo.
- Cabe en GPU de consumo: si, en el sentido de que Strix Halo es un SoC integrado; no hay datos de ejecucion en RTX 4090, A100 o H100, y el runtime loom-serve esta orientado a AMD.
- Despliegue: loom-serve (pipx install "hrx-loom[hf]==0.3.0"), Lemonade (`lemonade pull`), y comparativamente llama.cpp ROCm como referencia. No se mencionan vLLM, TGI ni Ollama.
- Throughput medido: 63,3 tok/s en decode corto, 54,9 tok/s a 32k de contexto y 105,3 tok/s agregados con 4 flujos en Strix Halo a 85 W.
- Latencia: no se publican cifras de latencia por peticion (time to first token) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| caveling-2-mini-exl3-loom | no disponible | 1.048.576 nativos | MIT | Hugging Face, 0 descargas | Paquete Loom para AMD; sin benchmarks de calidad publicados |
| caveling-2-mini-exl3-3.60bpw (base) | no disponible | no disponible | MIT | Hugging Face | Checkpoint safetensors original, sin empaquetado de runtime |
| llama.cpp ROCm b1384 (runtime) | n/a | configurable (-c 38000 en la comparacion) | MIT | Amplia | Referencia de rendimiento usada por el autor; sin drafting en la comparacion |

No se dispone de informacion sobre otros modelos de la misma categoria (mismo tamano o misma tarea) para establecer una comparativa de calidad. Los datos disponibles solo permiten comparar el rendimiento del runtime Loom frente a llama.cpp con el mismo checkpoint.

## Limitaciones y advertencias

- Ausencia total de benchmarks de calidad: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, por lo que el rendimiento cognitivo del modelo es desconocido.
- Repositorio sin traccion: 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-07), lo que impide validar la reproducibilidad del paquete por terceros.
- Tamano de repo de 0.0 GB: no queda claro si los pesos estan realmente alojados o si el paquete depende de descargar el checkpoint base por separado.
- Riesgo de alucinacion: no cuantificado por el autor; sin evaluaciones, debe asumirse el riesgo habitual de los modelos generativos.
- Sesgos: no se documenta ninguna evaluacion de sesgo ni composicion del dataset de entrenamiento.
- Idiomas: no declarados; no se puede confirmar soporte de castellano ni de otros idiomas.
- Dependencia de hardware AMD: el paquete esta atado a gfx1151 y gfx1201 mediante el runtime loom-serve; no hay soporte documentado para NVIDIA ni para otras GPUs AMD.
- Cifras de rendimiento autopublicadas y con metodologia limitada (una sesion, algunas filas con una sola muestra, comparacion no simetrica en drafting).
- Licencia MIT: permite uso comercial, pero al no conocerse la procedencia ni los datos de entrenamiento del checkpoint base, la seguridad juridica sobre el modelo subyacente no puede confirmarse solo con la licencia del paquete.
- El modo think esta desactivado por defecto en el ejemplo; su comportamiento y calidad no estan documentados.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/rubixhacker/caveling-2-mini-exl3-loom
- Checkpoint base: https://huggingface.co/rubixhacker/caveling-2-mini-exl3-3.60bpw
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- info.json con datos brutos de rendimiento: incluido en el repositorio del modelo (referenciado en la model card)
