# Theunixroot/Qwen2.5-0.5B-FrankenEvo-FastFIM-25L

## Resumen

Qwen2.5-0.5B-FrankenEvo-FastFIM-25L es un modelo de lenguaje de 508,9 millones de parametros obtenido mediante un proceso de fusion evolutiva (frankenmerge) a partir de dos modelos base de Qwen: Qwen2.5-0.5B-Instruct y Qwen2.5-Coder-0.5B-Instruct. Lo publica el usuario Theunixroot bajo licencia Apache-2.0 y esta especializado en autocompletado de codigo con Fill-in-the-Middle (FIM) para entornos locales y de baja capacidad de computo.

El resultado es un modelo de 25 capas (una mas que los 24 de los modelos base) que combina capas puras del modelo Coder con cuatro capas fusionadas linealmente entre Instruct y Coder, y una capa looped. Segun la model card, supera a Qwen2.5-Coder-0.5B-Instruct en su conjunto de evaluacion a ciegas G3 (43,2% frente a 36,4%) y en la tarea FIM de ese conjunto (9/18 frente a 8/18), manteniendo un rendimiento de hasta 102,65 tok/s en Q4_K_M sobre una GTX 1050 de 2 GB.

Su relevancia radica en el nicho concreto que ocupa: autocompletado de codigo en local, con pesos GGUF listos para llama.cpp, LM Studio, Ollama y Continue.dev, pensado para maquinas con GPU de gama baja o consumer. No obstante, el repositorio tiene 0 descargas y 0 likes, y el modelo presenta regresiones notables en tareas JSON y de razonamiento formal frente a uno de sus modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 con fusion evolutiva (frankenmerge), 25 capas, capa looped y capa MLP pruned |
| Parametros totales | 508.945.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama-server usa `-c 4096`; los modelos base Qwen2.5 soportan 32.768 tokens) |
| Tipos de cuantizacion | BF16 (safetensors y GGUF), Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (BF16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero sino que se construye mediante una fusion evolutiva sin gradientes ("zero-gradient evolutionary merge") documentada con un genoma reproducible (`genome_id: fd19b71f449c701d`, guardado como `genome.json` en el repositorio). La anatomía de las 25 capas es la siguiente: 21 capas provienen puras del modelo Coder, cero capas puras del modelo Instruct y cuatro capas en L18-L21 son fusiones lineales del tipo `LINEAR(Instruct, Coder, t=0.778)`, es decir, un 22,2% de Instruct y un 77,8% de Coder. Ademas, se ha introducido un paso looped (`loop_1` en la posicion `step[9]`) y una sublayer podada a ceros exactos (`step[19].alpha_mlp=0.0` en `down_proj`). Las capas `0`, `1` y `23` se mantienen protegidas durante el proceso.

Los modelos base son Qwen/Qwen2.5-0.5B-Instruct y Qwen/Qwen2.5-Coder-0.5B-Instruct, ambos de 24 capas y 0,5B parametros. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO, dado que el modelo es resultado de una fusion y no de un entrenamiento adicional documentado. La especializacion en FIM se implementa con los tokens especiales `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`.

## Capacidades

- Generacion de texto y autocompletado de codigo en modo Fill-in-the-Middle (FIM) con los tokens `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`.
- Generacion de codigo verificado en pruebas locales (por ejemplo, la funcion `fibonacci` pasa el test de sandbox con Q8_0).
- Salida conversacional, heredada del modelo Instruct (el 22,2% de mezcla Instruct en capas L18-L21).
- Soporte de inferencia via `transformers`, `llama.cpp`, LM Studio, Ollama y Continue.dev, con API compatible con OpenAI (`/v1`).
- Modo determinista (greedy decoding con `temp=0`), orientado a autocompletado reproducible.
- Capacidades multilingues: no disponibles / no documentadas.
- Tool calling / function calling: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo thinking o razonamiento extendido: no disponible.

## Casos de uso

- Autocompletado en el editor con Continue.dev: el modelo se expone como servidor `llama.cpp` local (`llama-server -hf ...:Q8_0`) y se configura como modelo de `tabAutocompleteModel`, usando la plantilla FIM para sugerir codigo en linea mientras se escribe.
- Asistencia de codigo en maquinas con GPU antigua: con 81,64 tok/s en Q8_0 y 389,76 MiB (Q4_K_M) o 521,59 MiB (Q8_0) cabe en una GTX 1050 de 2 GB y en portatiles consumer, lo que lo hace adecuado para entornos sin GPU moderna.
- Generacion de codigo dentro de entornos air-gapped: los formatos GGUF permiten ejecutar el modelo 100% en local sin depender de APIs externas, con una licencia Apache-2.0 permisiva para uso interno y comercial.
- Prototipado rapido de funciones a partir de firma y sufijo: con el formato FIM se puede completar el cuerpo de una funcion dado el prefijo (firma y llamadas previas) y el sufijo (resto del archivo), util para generar tests unitarios o stubs.
- Integracion en pipelines de CI para sugerencias de relleno de huecos: por su bajo coste y modo determinista (`temp=0`), puede usarse en scripts que completen secciones de codigo repetitivas (por ejemplo, entradas de configuracion o migraciones) con resultados reproducibles.
- Demo de evaluacion de fusiones de modelos: el repositorio incluye `genome.json` y un suite de evaluacion reproducible (Evo N=84 y G3 ciego N=44), util para investigadores que quieran validar el enfoque de fusión evolutiva sin gradientes.
- Embedding de autocompletado en un portatil sin cuota de red: 102,65 tok/s en Q4_K_M y ~521 MiB permiten mantener una ventana de contexto local en una estacion de trabajo con 2 GB de VRAM.
- Evaluacion docente de modelos: al incluir benchmarks explicitos con un holdout ciego, sirve como caso de estudio para analizar el compromiso entre especializacion FIM y capacidad conversacional/JSON.

## Benchmarks y rendimiento

La model card reporta resultados sobre un suite de evaluacion local determinista (greedy decoding, `temp=0`) con dos particiones: un conjunto "Evo" (N=84) usado durante la evolucion y un holdout ciego "G3" (N=44). Con N=44, cada caso vale 2,27 puntos.

| Modelo | Capas | Evo (84) | Evo FIM (36) | Evo JSON (26) | Evo Formal (22) | G3 Blind (44) | G3 FIM (18) | G3 JSON (12) | G3 Formal (14) | Gap Evo→G3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct | 24 | 30/84 (35,7%) | 0/36 (0,0%) | 19/26 (73,1%) | 11/22 (50,0%) | 17/44 (38,6%) | 2/18 (11,1%) | 9/12 (75,0%) | 6/14 (42,9%) | +2,9 pts |
| Qwen2.5-Coder-0.5B-Instruct | 24 | 33/84 (39,3%) | 23/36 (63,9%) | 0/26 (0,0%) | 10/22 (45,5%) | 16/44 (36,4%) | 8/18 (44,4%) | 0/12 (0,0%) | 8/14 (57,1%) | −2,9 pts |
| Este modelo (Qwen2.5-0.5B-FrankenEvo-FastFIM-25L) | 25 | 34/84 (40,5%) | 14/36 (38,9%) | 12/26 (46,2%) | 8/22 (36,4%) | 19/44 (43,2%) | 9/18 (50,0%) | 3/12 (25,0%) | 7/14 (50,0%) | +2,7 pts |

Ademas, la model card reporta los siguientes resultados de smoke test y velocidad en `llama.cpp` sobre GTX 1050 (`sm_61`, 2 GB):

| Formato | Tamano (MiB) | pp512 | tg128 | Smoke FIM (`fibonacci`) | Smoke JSON estricto |
|---|---:|---:|---:|---|---|
| GGUF BF16 | 976,55 | no ejecutado | no ejecutado | no ejecutado | no ejecutado |
| GGUF Q8_0 | 521,59 | 2845,88 ± 26,01 tok/s | 81,64 ± 0,40 tok/s | PASS | FAIL (`markdown_fence_forbidden`) |
| GGUF Q4_K_M | 389,76 | 2591,59 ± 22,69 tok/s | 102,65 ± 0,31 tok/s | FAIL (`AssertionError`, `range(2, n)`) | FAIL (`markdown_fence_forbidden`) |
| safetensors BF16 | 970,77 | no ejecutado | no ejecutado | `finite=true`, `top1_match=true` vs FP32 | no ejecutado |

Nota de velocidad del autor: comparado con el modelo hermano de 30 capas (`Qwen2.5-0.5B-FrankenEvo-CoderInstruct-Hybrid-30L`), la mejora medida en `llama.cpp` es de 1,14× en `tg128` (81,64 frente a 71,48 tok/s en Q8_0; 102,65 frente a 90,34 tok/s en Q4_K_M) y 1,19× en `pp512`.

## Requisitos de hardware

- VRAM estimada para inferencia: 976,55 MiB en BF16 GGUF; 521,59 MiB en Q8_0; 389,76 MiB en Q4_K_M; 970,77 MiB en safetensors BF16.
- GPU recomendadas: GTX 1050 (2 GB, sm_61) verificada empíricamente por el autor con 81,64 y 102,65 tok/s. Para BF16 GGUF, la model card sugiere Ampere o superior (pero no se proporcionan medidas en esa arquitectura).
- Cabe en GPU consumer: sí, en tarjetas de 2 GB o mas (GTX 1050, GTX 1650, RTX 2050, RTX 3050, RTX 4090, etc.), en cualquiera de las cuantizaciones Q8_0 o Q4_K_M.
- Opciones de despliegue: `llama.cpp` (`llama-server`), LM Studio, Ollama, Continue.dev (API compatible OpenAI) y `transformers` con `dtype=torch.bfloat16` y `trust_remote_code=False`.
- Latencia y throughput medidos (GTX 1050, llama.cpp): Q8_0 2845,88 tok/s en `pp512` y 81,64 tok/s en `tg128`; Q4_K_M 2591,59 tok/s en `pp512` y 102,65 tok/s en `tg128`.
- Recomendacion del autor: para autocompletado de codigo con Q8_0 (recomendado). Q4_K_M ofrece mayor velocidad pero presenta regresion en el test FIM (`range(2, n)` en lugar de `range(2, n)` correcto).

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Contexto | Licencia | G3 blind (%) | G3 FIM (%) | G3 JSON (%) | G3 Formal (%) | Formatos / disponibilidad |
|---|---:|---:|---|---|---:|---:|---:|---:|---|
| Qwen2.5-0.5B-Instruct | 508M | 24 | no disponible en este documento (32.768 segun Qwen2.5) | Apache-2.0 | 38,6 | 11,1 | 75,0 | 42,9 | transformers, GGUF |
| Qwen2.5-Coder-0.5B-Instruct | 508M | 24 | no disponible en este documento (32.768 segun Qwen2.5) | Apache-2.0 | 36,4 | 44,4 | 0,0 | 57,1 | transformers, GGUF |
| Qwen2.5-0.5B-FrankenEvo-FastFIM-25L (este) | 508.945.152 | 25 | no disponible | Apache-2.0 | 43,2 | 50,0 | 25,0 | 50,0 | safetensors, GGUF (BF16, Q8_0, Q4_K_M) |

El modelo gana en G3 blind total y G3 FIM frente a sus dos bases, pero pierde de forma notable en JSON estricto (25,0% frente a 75,0% del Instruct) y queda por debajo del Coder en Formal (50,0% frente a 57,1%). El modelo hermano de 30 capas `Qwen2.5-0.5B-FrankenEvo-CoderInstruct-Hybrid-30L` se cita como alternativa mas equilibrada para FIM + JSON estricto, pero no se dispone de sus metricas completas en la informacion proporcionada.

## Limitaciones y advertencias

- Escala 0,5B: el modelo tiene capacidad limitada para razonamiento complejo, codigo de varios archivos y contexto muy largo. Su rendimiento en tareas generales es bajo comparado con modelos de 7B o superiores.
- Regresion significativa en JSON estricto: en el smoke test falla con `markdown_fence_forbidden`, y en el G3 JSON solo obtiene 3/12 (25,0%) frente a 9/12 (75,0%) del Qwen2.5-0.5B-Instruct.
- Regresion en Q4_K_M: el smoke FIM de `fibonacci` falla con `AssertionError` (genera `range(2, n)` con un off-by-one). El autor recomienda Q8_0 para autocompletado.
- El modelo no es un modelo instruct generalista completo: solo conserva 22,2% de mezcla Instruct en L18-L21 y ninguna capa Instruct pura, por lo que el dialogo y el seguimiento de instrucciones complejas pueden degradarse frente a Qwen2.5-0.5B-Instruct.
- Benchmark limitado: los datos publicados son sobre un suite local propio (N=84 y N=44), sin resultados en MMLU, HumanEval, GSM8K ni otras metricas estandar. La generalizacion a otros dominios no esta verificada.
- Riesgo de alucinacion y errores sintacticos: al tratarse de un modelo pequeno, la probabilidad de codigo incorrecto o alucinado en tareas no vistas es alta. Conviene validar con tests automaticos.
- Contexto: la model card no declara una longitud de contexto explicita; el ejemplo de despliegue usa `-c 4096`. No asumir 32.768 tokens sin verificar los ficheros de configuracion del repositorio.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- Idioma: no hay informacion sobre soporte multilingue; el foco observable es codigo y texto tecnicos en ingles.
- Licencia Apache-2.0, permisiva para uso comercial y modificacion, siempre que se conserven los avisos de copyright y atribucion correspondientes. Los modelos base (Qwen2.5-0.5B-Instruct y Qwen2.5-Coder-0.5B-Instruct) tambien son Apache-2.0.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Theunixroot/Qwen2.5-0.5B-FrankenEvo-FastFIM-25L
- Modelo base Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base Coder Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Modelo hermano (30 capas, hibrido FIM+JSON): https://huggingface.co/Theunixroot/Qwen2.5-0.5B-FrankenEvo-CoderInstruct-Hybrid-30L
- Codigo y genoma reproducible (GitHub): https://github.com/TheUnixRoot/franken-evo
