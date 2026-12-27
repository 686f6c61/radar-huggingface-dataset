# Renesas/ARWKV-R1-1.5B-GGUF

## Resumen

ARWKV-R1-1.5B-GGUF es una distribucion cuantizada y empaquetada del modelo ARWKV-R1-1B5 de RWKV-Red-Team, publicada por Renesas para ejecutarse en la NPU NPX6 del SoC R-Car X5H (familia x5h) mediante el SDK NPX_Toolkit, un fork de llama.cpp con backend de NPU. Renesas no entrena un modelo nuevo: toma el GGUF en FP16 publicado por mradermacher, lo valida y genera un fichero W8A8 (Q8_0 con escala por fila) para el hardware objetivo, documentando cifras de rendimiento medidas en placa con `llama-bench`.

El modelo cuenta con 1.901.465.088 parametros segun los metadatos del Hub (de ahi la etiqueta "1.5B" del repositorio, frente al nombre "1B5" del modelo base) y esta pensado para inferencia local en el borde, con decodificacion de 12,7 tok/s en FP16 y 17,1 tok/s en W8A8 sobre una instancia de NPU (12 nucleos a 1066 MHz, batch 1). Su relevancia ahora es que demuestra un flujo de despliegue reproducible y verificable por SHA-256 para LLM generativos en silicon de automocion/industrial, con API compatible con OpenAI y soporte de contexto de hasta 4096 tokens en la configuracion recomendada.

La ficha del repositorio es deliberadamente escasa en informacion sobre arquitectura, datos de entrenamiento o capacidades: no incluye idiomas, ni resultados de benchmarks estandar, ni descripcion de la arquitectura del modelo base. Todo lo que sigue distingue explicitamente entre datos verificados en la informacion disponible y datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base RWKV-Red-Team/ARWKV-R1-1B5; la model card no describe la arquitectura) |
| Parametros totales | 1.901.465.088 (metadatos del Hub) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo del SDK; no se documenta la longitud maxima nativa del modelo base |
| Tipos de cuantizacion | FP16 (GGUF) y W8A8 (Q8_0 con escala por fila y `ffn_down` en FP16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`ARWKV-R1-1B5.f16.gguf`, `ARWKV-R1-1B5-Q8_0-rowscale.gguf`) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna del modelo base en la documentacion proporcionada. El identificador del proyecto (ARWKV) sugiere relacion con la familia RWKV, pero la model card de este repositorio no describe el tipo de capa, la atencion o los mecanismos de estado, por lo que no se puede confirmar. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otra fase de alineamiento.

Lo unico tecnico que si se detalla es el proceso de cuantizacion y despliegue: el fichero W8A8 se genera a partir del FP16 con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`, es decir, pesos a enteros de 8 bits con una escala por fila y la proyeccion `ffn_down` mantenida en FP16. El SDK permite ademas cuantizar al vuelo al cargar con `NPX_W8A8=1`. La precision resultante se valida con `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 ventanas de 256 tokens: divergencia KL de 0,0016 en FP16 y 0,0076 en W8A8, con coincidencia del top-1 token del 99,0 % y 96,3 % respectivamente. El fichero W8A8 pregenerado se comprobo en placa contra esa ejecucion: perplejidad dentro del 2 % o inferior y respuestas de chat correctas. Ambas ejecuciones usan `-fa on` (flash attention), `-t 4`, `-nkvo` (sin cache KV en tensores) y `NPX_MEMORY_MB=18432`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento: el sufijo R1 del nombre apunta a un modelo de razonamiento, pero la model card no lo detalla ni describe etiquetas think en este repositorio.
- Servidor con API compatible con OpenAI mediante `llama-server` del SDK NPX_Toolkit.
- Herramientas de linea de comandos: `llama-cli`, `llama-server`, `llama-bench`, `llama-perplexity` y `llama-quantize`, todas expuestas por el SDK.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Tool calling, function calling y uso de agentes: no disponible (no se documenta soporte).
- Vision, audio u otras modalidades: no disponible; el pipeline es solo texto.
- Contexto de trabajo de hasta 4096 tokens en la configuracion de ejemplo del SDK.

## Casos de uso

- Asistente conversacional embebido en cabina o panel de vehiculo: el modelo corre integramente en la NPU NPX6 del R-Car X5H con un contexto de 4096 tokens, lo que permite conversaciones multi-turno sin salida a la nube y con latencia de decodificacion de 17,1 tok/s en W8A8.
- Clasificacion y enrutado de peticiones de texto en el borde: con prefill de 167-172 tok/s para prompts de 512 tokens, resulta adecuado para procesar lotes pequenos de entradas cortas (logs, ordenes de texto) antes de decidir una accion local.
- Generacion asistida de respuestas en sistemas de atencion tecnica o soporte de campo: el servidor `llama-server` ofrece una API compatible con OpenAI, de modo que una aplicacion existente puede apuntar a la placa sin reescribir el cliente.
- Prototipado y validacion de flujos LLM en hardware automocion: el SDK es el mismo binario para los modelos soportados, con `llama-bench` y `llama-perplexity` incluidos, lo que permite medir rendimiento y deriva de precision (KL, top-1) antes de fijar una cuantizacion.
- Despliegue reproducible con verificacion de integridad: los ficheros se publican con SHA-256 y revision de commit exacta, lo que encaja en pipelines de integracion de firmware donde hay que auditar el binario de pesos que se instala.
- Experimentacion en investigacion con llama.cpp y cuantizacion Q8_0 con escala por fila: el repositorio documenta exactamente el comando de cuantizacion, lo que permite reproducir el fichero W8A8 y usarlo como referencia frente a otras estrategias de cuantizacion.
- Generacion de texto en entornos con memoria limitada: el repo ocupa 2,4 GB y el SDK reserva 18432 MB de memoria NPU, por lo que el modelo cabe en la memoria del SoC sin depender de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de velocidad y de deriva numerica en la NPU NPX6 del R-Car X5H (una instancia de 12 nucleos a 1066 MHz, batch 1):

| SDK | Precision | Decode (tok/s) | Prefill, prompt de 512 tokens (tok/s) | KL vs CPU F32 | Mismo token top-1 |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 12,7 | 167 | 0,0016 | 99,0 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 17,1 | 172 | 0,0076 | 96,3 % |

Mediciones adicionales con 2048 tokens ya en cache: FP16 con prefill de 168 tok/s y decode de 12,6 tok/s; W8A8 con prefill de 174 tok/s y decode de 17,1 tok/s. Las cifras de decode provienen de `llama-bench tg64` y las de prefill de `pp512`; la precision, de `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 x 256 tokens.

## Requisitos de hardware

- Hardware objetivo documentado: SoC Renesas R-Car X5H con NPU NPX6 (instancia de 12 nucleos a 1066 MHz). El SDK se compilo y probo sobre xOS v4.32.
- Memoria: los comandos de ejemplo del SDK reservan 18432 MB de memoria NPU (`NPX_MEMORY_MB=18432`); el repositorio de pesos ocupa 2,4 GB.
- VRAM en GPU convencional: no disponible; la model card no publica requisitos para GPU. Cabe esperar que un GGUF de ~1,9 B de parametros en FP16 (~3,8 GB) o W8A8 (~2 GB) quepa en GPUs de consumo de 8 GB o mas, pero no se proporcionan cifras medidas.
- GPUs recomendadas: no disponible; el despliegue documentado es exclusivamente sobre NPU NPX6.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`), que incluye `llama-cli`, `llama-server` (API compatible con OpenAI), `llama-bench`, `llama-perplexity` y `llama-quantize`. No se documentan recetas para vLLM, Ollama o TGI en esta model card.
- Latencia y throughput: decode de 12,7 tok/s (FP16) y 17,1 tok/s (W8A8); prefill de 167-174 tok/s para prompts de 512 tokens, con y sin cache previa de 2048 tokens.
- Flags de ejecucion empleados: `-fa on`, `-t 4`, `-nkvo` (y `--no-mmap` en la ejecucion FP16 de `llama-cli`), `-c 4096`.
- Requisito previo: el driver de la NPU debe estar cargado y `./start-llama-cli.sh --list-devices` debe listar NPX antes de lanzar inferencia.
- Acceso: el SDK se descarga desde el portal seguro de Renesas con login de myRenesas.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada (ni resultados de benchmarks ni comparaciones con otros modelos del mismo tamano). Las unicas alternativas identificables en el ecosistema de Renesas se mencionan a traves del Renesas AI Dashboard, que enlaza comparativas entre modelos, pero sus cifras no estan incluidas aqui.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARWKV-R1-1.5B-GGUF (este) | 1.901.465.088 | 4096 en configuracion de ejemplo | No hay benchmarks publicados; 12,7/17,1 tok/s decode en NPX6 | Apache 2.0 | Hugging Face, 644 descargas |
| RWKV-Red-Team/ARWKV-R1-1B5 (base) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| mradermacher/ARWKV-R1-1B5-GGUF (FP16) | No disponible | No disponible | No disponible | Apache 2.0 (licencia del modelo base) | Hugging Face |
| Otros modelos Renesas para R-Car X5H | No disponible | No disponible | No disponible | No disponible | Renesas AI Dashboard |

## Limitaciones y advertencias

- La model card no documenta arquitectura, datos de entrenamiento, idiomas ni resultados de benchmarks: no hay base para afirmar calidad multilingue, capacidad de codigo o rendimiento en tareas de razonamiento.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente; asumirlo en produccion seria una extrapolacion no respaldada.
- Riesgo de alucinacion: inherente a cualquier LLM generativo; no hay evaluaciones de factualidad en la informacion disponible.
- La cuantizacion W8A8 degrada la precision respecto a FP16 (KL 0,0076 frente a 0,0016; coincidencia top-1 del 96,3 % frente al 99,0 %). El fichero W8A8 se verifico con perplejidad dentro del 2 % o inferior y respuestas de chat correctas, pero esa comprobacion es limitada.
- Las cifras de rendimiento corresponden a una unica configuracion (una instancia de NPX6, 12 nucleos, 1066 MHz, batch 1) y no son extrapolables a otras placas, frecuencias o tamanos de batch.
- El software es un release candidate (NPX_Toolkit 1.0-rc5) compilado y probado sobre xOS v4.32; cualquier cambio de version de xOS o del driver de NPU puede alterar el comportamiento.
- El acceso al SDK requiere cuenta myRenesas y aceptacion del portal seguro de Renesas, lo que anade una dependencia de distribucion frente a un despliegue puramente abierto.
- La licencia Apache 2.0 proviene del modelo base; el repositorio incluye el texto en `LICENSE`, pero no se detallan condiciones adicionales de uso sobre el SDK NPX_Toolkit, que se distribuye por un canal separado.
- Nominal: el repositorio se llama "1.5B" pero los metadatos del Hub reportan 1.901.465.088 parametros; conviene no asumir el tamano a partir del nombre.
- Al tratarse de un modelo orientado a un SoC automocion/industrial, no hay evidencia publicada de su comportamiento en dominios abiertos ni de sesgos conocidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/ARWKV-R1-1.5B-GGUF
- Modelo base: https://huggingface.co/RWKV-Red-Team/ARWKV-R1-1B5
- GGUF FP16 de mradermacher (commit medido `9706ca4`): https://huggingface.co/mradermacher/ARWKV-R1-1B5-GGUF/blob/9706ca4524ed41829db4eaa2cc294cfe4c24bb4e/ARWKV-R1-1B5.f16.gguf
- SDK NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Guia de inicio del SDK: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro de Renesas (Gen5 R-Car X5x SW AI): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
