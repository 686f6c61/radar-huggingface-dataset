# sfxnz/GLM-5.3-Flash-EXL3-4bpw

## Resumen

GLM-5.3-Flash-EXL3-4bpw es una cuantizacion de 4 bits del modelo GLM-5.3-Flash-BF16 de Z.ai, publicada por el usuario sfxnz. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidad de vision (pipeline image-text-to-text) y soporte de MTP (multi-token prediction). La cuantizacion solo afecta a los expertos enrutados de las capas 3 a 44 y a la capa MTP, codificados en EXL3 a 4,00 bpw sobre el codebook `mcg`; el resto de tensores (embeddings, LM head, atencion, capas densas 0 a 2, expertos compartidos, routers, normas y torre de vision) se copian sin cambios en BF16 y F32.

El modelo cuenta con 87.811.119.966 parametros segun los metadatos del Hub, y el pack ocupa 175,7 GB repartidos en 120 shards. Esta disenado especificamente para el motor TensorFold 1.2.2 (rama CUDA nativa para la familia GLM), que solo lee el formato EXL3 en este layout concreto. Su relevancia actual radica en que permite servir un modelo MoE de gran tamano con capacidad multimodal y contexto muy largo (hasta 1.048.576 tokens) en hardware local de gama alta como dos DGX Spark, con velocidades de decodificacion de 40 a 75 tok/s segun concurrencia.

La licencia es MIT, lo que facilita el uso comercial y la redistribucion, y el proceso de cuantizacion es reproducible a partir de fuentes MIT con exllamav3 v1.6.6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con vision tower y capa MTP; capas 3 a 44 con 288 expertos enrutados por capa |
| Parametros totales | 87.811.119.966 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (configuracion de referencia del recipe); KV pool residente de 2.056 paginas por rank (~1,05M tokens) |
| Tipos de cuantizacion | EXL3 4,00 bpw (codebook `mcg`) para expertos enrutados; BF16 y F32 para el resto; opcion de empaquetar lineales densos y head a 8 bits al cargar (TF_GLM_DENSE_BITS=8, TF_GLM_HEAD_BITS=8) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (120 shards, 175.642.102.880 bytes); requiere TensorFold 1.2.2 para lectura EXL3 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 45 capas (capas 0 a 44, mas una capa MTP adicional), donde las capas 0 a 2 son densas y las capas 3 a 44 contienen 288 expertos enrutados cada una, con proyecciones `gate_proj`, `up_proj` y `down_proj`. En total se cuantizan 37.152 proyecciones EXL3 (43 capas x 288 expertos x 3 proyecciones). La cuantizacion se realizo con exllamav3 v1.6.6 y un ensamblador propio a partir de fuentes MIT, y los 1.618 tensores no expertos son byte-identicos al modelo base `zai-org/GLM-5.3-Flash-BF16` en la revision `f9fed3bbc82291073373d67452e9f25317ef7577`.

La innovacion tecnica destacable es el formato EXL3 con codebook `mcg` almacenado como trellis I16, `suh` y `svh` F16 y un marcador I32 `mcg`. El `config.json` anade un bloque `quantization_config` con `quant_method: exl3`, `bits: 4`, `codebook: mcg` y `head_bits: 16`; TensorFold 1.2.2 exige que `bits` sea el entero JSON 4 (rechaza el `4.0` que escribe exllamav3 estandar). El modelo incluye torre de vision, modo thinking y borradores MTP para decodificacion especulativa. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo thinking (activado por defecto en el recipe de referencia, desactivable).
- Comprension de imagenes (pipeline image-text-to-text, torre de vision incluida).
- Generacion de codigo (medido con un benchmark propio K1 code decode).
- Decodificacion especulativa mediante MTP (multi-token prediction) con borradores propios.
- Capacidad de recuperacion en contextos muy largos: needle a 250K y 500K tokens (1/1 en ambos), y needle a 37% de profundidad en un prompt de 1.045.624 tokens.
- Soporte de concurrencia: hasta 8 peticiones simultaneas con KV pool compartido.
- Capacidades multilingues: no disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat multimodal en local: el modelo puede gestionar conversaciones multi-turno con imagenes y texto gracias a su torre de vision y su contexto de hasta 1M tokens, desplegado en dos DGX Spark con API compatible con OpenAI.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto y recuperacion verificada a 500K tokens, es adecuado para resumir o responder preguntas sobre libros, expedientes o bases de codigo completas en una sola pasada.
- Generacion de codigo asistida: el modelo alcanza 54,74 tok/s en decodificacion de codigo (K1, thinking off) en dos DGX Spark, lo que permite integrarlo en flujos de autocompletado o revision de codigo con latencia interactiva.
- Investigacion sobre cuantizacion: al ser un pack reproducible con evidencia verificable (`evidence/quant/full/verify.txt`), sirve como referencia para estudiar el impacto de EXL3 a 4 bpw en modelos MoE de gran escala.
- Evaluacion de agentes con contexto largo: la prueba de soak de 4 peticiones concurrentes de 500K tokens con reanudacion en Turn-2 (PASS 4/4, TTFT 1,6-6,1 s) lo hace apto para prototipos de agentes que mantienen estado conversacional extenso.
- Despliegue en hardware local de gama alta: con 82,87 GiB de pesos por rank a TP=2 (lineales densos y head empaquetados a 8 bits al cargar), cabe en dos DGX Spark conectados por cable directo, evitando costes de nube.
- Procesamiento por lotes de vision y texto: el pipeline image-text-to-text permite clasificar o describir imagenes en lote junto con instrucciones textuales.

## Benchmarks y rendimiento

Resultados medidos en 2x DGX Spark con TensorFold parcheado (`V6-m4`), GPU bloqueadas a 2.200 MHz, `other < 1,1` cores y `swapout = 0`:

| Metrica | Valor |
|---|---|
| Arranque en caliente | 37,9 s (`loaded in`) / 43 s (`ready_s`) |
| KV pool residente | 5.984-7.809 paginas FP8 shardeadas (3,06M-4,00M tokens) |
| TTFT corto | 134,8 ms |
| Decodificacion C1 prosa (T=1,0, thinking off) | 40,30 tok/s mediana (pico 42,55) |
| Decodificacion C4 prosa agregada | 67,14 tok/s mediana (pico 68,15; mixto 69,43) |
| Decodificacion K1 codigo | 54,74 tok/s mediana (pico 58,55) |
| Prefill en frio 4K / 32K / 162K / 262K | 1.463,5 / 1.622,6 / 1.614,7 / 1.613,8 tok/s |
| Soak 4 x 500K concurrente + Turn-2 | PASS 4/4, `max waiting 0`, TTFT 1,6-6,1 s |
| Needles de contexto largo | PASS 250K 1/1, 500K 1/1, `smoke.py` 10/10 |
| Prosa greedy (T=0,0) C1 / C4 / C8 | 43,32 / 75,09 / 88,96 tok/s agregados |

Con los valores por defecto del recipe (8 peticiones simultaneas, 512 tokens, thinking off, 5 ejecuciones por celda):

| Streams | tok/s agregados, mediana (rango) |
|---|---|
| 1 | 33,8 (32,4-36,2) |
| 4 | 45,5 (44,6-48,8) |
| 8 | 58,8 (51,8-61,0) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 86,41 GiB de pesos por rank a TP=2 con lineales densos en BF16; 82,87 GiB por rank si se empaquetan lineales densos y head a 8 bits al cargar (opcion por defecto del recipe).
- GPU recomendadas: el recipe de referencia usa 2x DGX Spark (GB10) unidos por cable directo. No se documentan otras configuraciones.
- Cabe en consumer GPU: no disponible; el pack completo (175,7 GB) y los pesos por rank (~83-86 GiB) exceden la VRAM de GPUs de consumo convencionales.
- Opciones de despliegue: TensorFold 1.2.2 (rama CUDA nativa para GLM) con el recipe `run.sh` que expone una API estilo OpenAI en `http://<head>:8000/v1` con modelo `glm-5.3-flash`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT corto de 134,8 ms; decodificacion de 33,8 a 88,96 tok/s agregados segun concurrencia y modo; prefill de 1.463-1.623 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-EXL3-4bpw (este) | 87,8B | hasta 1.048.576 tokens | EXL3 4 bpw + BF16/F32 | MIT | Hugging Face (35 descargas) |
| zai-org/GLM-5.3-Flash-BF16 (base) | 87,8B | no disponible | BF16 | no disponible | Hugging Face |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El pack solo es legible por TensorFold 1.2.2 en su rama CUDA para la familia GLM; otros motores de inferencia no leen este layout EXL3.
- TensorFold 1.2.2 rechaza el pack si el campo `bits` de `quantization_config` no es el entero JSON 4; el `4.0` que escribe exllamav3 estandar provoca el rechazo (comportamiento leido del codigo fuente, no ejecutado).
- Los resultados de rendimiento se han medido exclusivamente en 2x DGX Spark con TensorFold parcheado; no hay datos en otras configuraciones de hardware.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion.
- El modelo tiene solo 35 descargas y 0 likes en el Hub, por lo que la validacion comunitaria es muy limitada.
- La cuantizacion a 4 bpw de los expertos puede degradar la calidad frente al modelo base BF16; no se han publicado evaluaciones comparativas de calidad.
- El despliegue requiere una configuracion compleja (dos nodos, cable directo, imagen TensorFold construida por el recipe) que no se ha validado fuera del entorno del autor.
- No se dispone de informacion sobre tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de esas funciones.

## Enlaces

- Hugging Face: https://huggingface.co/sfxnz/GLM-5.3-Flash-EXL3-4bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Recipe y evidencia: https://github.com/sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark
- TensorFold: https://github.com/ashhart/TensorFold
