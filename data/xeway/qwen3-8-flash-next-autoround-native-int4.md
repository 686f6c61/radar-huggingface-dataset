# XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT4

## Resumen

Qwen3.8-Flash-Next-AutoRound-Native-INT4 es un paquete de pesos cuantizados en INT4 publicado por el usuario XeWay a partir del checkpoint Intel/Qwen3.8-Flash-Next-W4A16-AutoRound, una variante W4A16 generada con AutoRound de un modelo multimodal de la familia Qwen3.8-Flash-Next. El paquete esta pensado para ejecutarse en GPUs Intel Arc (Battlemage y Alchemist) sobre Linux mediante el motor propio de XeWay, e incluye un runtime nativo de decodificacion especulativa (MTP) y la torre de vision de Qwen3-VL.

El repositorio no distribuye pesos en formatos convencionales como GGUF o safetensors completos: emplea un formato propietario con manifiesto `xeway_model.json`, ficheros `dense.bin`, `experts.bin`, `ple.bin` y un `vision.safetensors` aparte. Los expertos enrutados conservan la cuantizacion de 4 bits con escalas fp16 por grupo de 128 (4,125 bits por peso), mientras que las capas densas, la cabeza de salida y la tabla PLE estan en Q8_0. El tamano total del repositorio es de 127,1 GB.

Su relevancia es acotada pero tecnica: demuestra una via de despliegue de un modelo multimodal de gran tamano (con arquitectura MoE y tabla PLE) sobre hardware Intel Arc, con mediciones publicadas de rendimiento y una comparativa frente a una cuantizacion GGUF de Unsloth. No obstante, el proyecto es privado, requiere autenticacion con token del Hub y no declara el numero de parametros del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), tabla PLE y runtime MTP para decodificacion especulativa; torre de vision Qwen3-VL |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K medidos en las pruebas del autor; limite maximo no disponible |
| Tipos de cuantizacion | INT4 (4,125 bpw en expertos, Q8_0 en densas/cabeza/PLE); variantes INT3 (3,25 bpw) e INT2 (2,25 bpw) en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | other (license_name: qwen), enlazada a la licencia de Qwen/Qwen3.8-Flash-Next |
| Formato de pesos | Formato nativo XeWay (`dense.bin`, `experts.bin`, `ple.bin`, `model.meta`, `index.txt`, `native_experts.txt`) mas `vision.safetensors` y `mtp-rt/` |

## Arquitectura y entrenamiento

El modelo base es una variante cuantizada con AutoRound del checkpoint Qwen3.8-Flash-Next, con expertos en GPTQ simetrico de grupo 128 y capas densas, PLE y vision en BF16. El paquete XeWay no mezcla pesos de otros modelos: los tensores densos, la tabla PLE de n-gramas en BF16 y la torre de vision proceden del mismo checkpoint de Intel, y el conversor propio de XeWay (`tools/autoround_qwen4_native.py`) genera las formas Q8_0 internas y los disenos nativos de expertos.

La cuantizacion mantiene los expertos enrutados en palabras de 4 bits con escalas fp16 por grupo de 128 (4,125 bpw). Las variantes INT3 e INT2 se derivan del mismo checkpoint mediante el escritor nativo de XeWay con disenos afines por grupo 128 (3,25 y 2,25 bpw respectivamente), compartiendo densas, cabeza, PLE, MTP, vision y tokenizador con el paquete INT4. El tokenizador promueve los literales de protocolo de la plantilla (etiquetas think, etiquetas tool_call y etiquetas tool_response) a tokens CONTROL para reutilizar los IDs propios del checkpoint. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activable (etiquetas think), medido en una sonda de 24 preguntas.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante la torre de vision Qwen3-VL incluida.
- Soporte de protocolo de llamada a herramientas mediante etiquetas tool_call y tool_response promovidas a tokens de control.
- Decodificacion especulativa nativa mediante el runtime MTP incluido en `mtp-rt/`.
- Servicio mediante API compatible con Anthropic, segun la prueba de humo del autor (SSE stream y Anthropic API).
- Capacidades matematicas basicas verificadas en la prueba de humo (5/5 en math, capital, SSE stream, Anthropic API y vision).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal de gran tamano en estaciones con GPU Intel Arc: el paquete esta disenado especificamente para Battlemage y Alchemist en Linux, con un formato que evita GGUF y aprovecha el motor XeWay para cargar expertos y PLE desde almacenamiento local.
- Asistentes con vision en entornos de escritorio o servidor local: la torre Qwen3-VL incluida permite tareas image-text-to-text sin depender de servicios en la nube, con una ventana de 32K tokens suficiente para documentos e imagenes con contexto extenso.
- Razonamiento con modo de pensamiento en tareas de analisis: la sonda de 24 preguntas con pensamiento activado alcanzo 19/24 aciertos, lo que lo hace util para evaluaciones internas de razonamiento donde se prioriza la trazabilidad del proceso.
- Integracion en pipelines con llamada a herramientas: los literales tool_call y tool_response estan promovidos a tokens de control con los IDs del checkpoint, lo que facilita implementar agentes que invocan funciones dentro de un servidor compatible con la API de Anthropic.
- Evaluacion comparativa de cuantizaciones: al existir paquetes INT4, INT3 e INT2 del mismo checkpoint, se pueden medir compromisos de calidad y velocidad en el mismo hardware antes de fijar una configuracion de produccion.
- Servicio de generacion con decodificacion especulativa: el runtime MTP permite aumentar el throughput en escenarios de concurrencia moderada; el autor midio 38,2 tok/s con concurrencia 1 y 40,9 tok/s con concurrencia 2 en una Arc Pro B70.

## Benchmarks y rendimiento

| Prueba | Resultado XeWay INT4 | Referencia Unsloth UD-Q4_K_XL |
|---|---|---|
| Prueba de humo basica (math, capital, SSE stream, Anthropic API, vision) | 5/5 | no disponible |
| Decodificacion emparejada, concurrencia 1 | 38,2 tok/s | 29,6 tok/s |
| Decodificacion emparejada, concurrencia 2 | 40,9 tok/s | 30,5 tok/s |
| Sonda fija de 24 preguntas con pensamiento activado | 19/24 (10/12 greedy + 9/12 muestreado) | 20/24 |

Condiciones de medida: una Arc Pro B70, SSD local, contexto de 32K, motor xe0.2.23-3, decodificacion emparejada con paralelismo 2, prefill de 4096, presupuesto residente de 52 GiB, 4 prompts de 512 tokens y mediana de 2 repeticiones. En la sonda de 24 preguntas, la pregunta 11 agoto el limite de 1200 s y se conto como no respondida. Las variantes INT3 e INT2 obtuvieron 5/5 en la prueba de humo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica un presupuesto residente de 52 GiB en las pruebas emparejadas; el paquete completo ocupa 127,1 GB en disco, por lo que se requiere almacenamiento local para los ficheros de modelo, PLE y expertos.
- GPU recomendadas: Intel Arc Battlemage y Alchemist sobre Linux. La medicion publicada corresponde a una unica Arc Pro B70.
- Configuraciones con varias tarjetas, con menos VRAM y con Alchemist estan sin medir segun el autor (sin limite de catalogo).
- Opciones de despliegue: motor XeWay mediante `xeway get` o su TUI, con la entrada `qwen38-flash-next-autoround-native` (familia Qwen3.8-Flash-Next, cuantizaciones INT4, INT3 e INT2). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 38,2 tok/s con concurrencia 1 y 40,9 tok/s con concurrencia 2 en Arc Pro B70 con prefill de 4096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XeWay Qwen3.8-Flash-Next-AutoRound-Native-INT4 | no disponible | 32K medidos | 38,2 / 40,9 tok/s; 19/24 en sonda | other (qwen) | Repositorio privado con token del Hub |
| Intel Qwen3.8-Flash-Next-W4A16-AutoRound | no disponible | no disponible | no disponible | other (qwen) | Checkpoint base en el Hub |
| Unsloth UD-Q4_K_XL (referencia del autor) | no disponible | no disponible | 29,6 / 30,5 tok/s; 20/24 en sonda | no disponible | Cuantizacion GGUF citada por el autor |

No se dispone de datos de parametros ni de contexto de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es privado y requiere autenticacion con token del Hub para descargar el paquete.
- El formato de pesos es propietario de XeWay; no es compatible con GGUF, safetensors estandar, vLLM, llama.cpp ni Ollama, lo que limita su portabilidad.
- El despliegue documentado se limita a GPUs Intel Arc en Linux; otras configuraciones no estan medidas.
- La licencia es `other` con nombre `qwen`; las condiciones exactas de uso comercial dependen del texto enlazado de Qwen, que no se reproduce en la informacion disponible.
- En la sonda de 24 preguntas el modelo obtuvo 19/24 frente a 20/24 de la referencia Unsloth, con un timeout en la pregunta 11; el margen es pequeno y no permite conclusiones firmes sobre calidad.
- No se declaran idiomas soportados ni datos de sesgo; el riesgo de alucinacion no esta cuantificado.
- El contexto maximo no esta documentado; las mediciones se hicieron a 32K.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar la calidad de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT4
- Modelo base: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- Variante INT3: https://huggingface.co/XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT3
- Variante INT2: https://huggingface.co/XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT2
- Licencia Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
