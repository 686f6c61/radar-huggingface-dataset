# Qtensor/Qwen3.5-9B-qtensor-GGUF

## Resumen

Qtensor/Qwen3.5-9B-qtensor-GGUF es una coleccion de cuantizaciones GGUF de posentrenamiento (PTQ) del modelo Qwen/Qwen3.5-9B, publicado por Qtensor bajo licencia Apache 2.0. El modelo base es un transformer hibrido de 8.953.803.264 parametros que combina capas de atencion completa con capas Gated DeltaNet en una proporcion 3:1 (24 de 32 capas son DeltaNet), lo que reduce el coste de memoria KV y permite ventanas de contexto amplias en hardware modesto.

La aportacion diferencial de esta ficha es el metodo de cuantizacion: Role-Constrained Fisher-MILP con error cuadratico ponderado por activaciones normalizado por tensor (E_norm) y suelos arquitectonicos por rol, sin entrenamiento por gradiente, sin ajuste fino KL y sin factorizacion de pesos. El repo ofrece tres niveles de cuantizacion (IQ4_XS, IQ3_S, IQ3_XS) con manifiestos de asignacion por capa auditables, junto con dos proyectores de vision (Q8_0 y F16), y esta pensado para ejecutar inferencia multimodal texto-imagen en GPUs de 4 a 6 GB.

Su relevancia actual radica en que demuestra que un modelo de ~9B con vision puede caber en portatiles con 6 GB de VRAM manteniendo 8K de contexto con KV en q8_0, algo poco habitual en modelos multimodales de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: atencion completa + Gated DeltaNet en proporcion 3:1 (24 de 32 capas DeltaNet) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16K documentado en 6 GB con vision; 8K recomendado con KV q8_0; 4K en GPU de 4 GB |
| Tipos de cuantizacion | IQ4_XS (4,26 BPW), IQ3_S (3,58 BPW), IQ3_XS (3,43 BPW); proyectores de vision Q8_0 y F16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas mmproj GGUF para vision |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida en la que solo 8 de las 32 capas usan atencion completa (con un coste de KV de 32 KiB/token en F16 o ~17 KiB/token en q8_0), mientras que las 24 capas restantes son Gated DeltaNet con un estado recurrente fijo de 50,25 MiB independiente de la longitud de contexto. Esta combinacion permite ventanas largas con huella de memoria estable. Los pesos MTP se excluyeron de la conversion (`--no-mtp`).

La cuantizacion se realizo con Role-Constrained Fisher-MILP: se minimiza un error cuadratico ponderado por activaciones normalizado por tensor (E_norm), con suelos de precision por rol arquitectonico para respetar la sensibilidad de cada tipo de capa. No hubo entrenamiento por gradiente, ni KL fine-tuning, ni factorizacion de pesos. Cada GGUF incluye su receta exacta por tensor en un archivo `.milp-allocation.txt`, lo que permite auditar la asignacion de bits capa por capa antes de la descarga. El proyecto reporta una mejora del 24,5% en KLD de generacion frente a Unsloth UD-IQ3_XXS en el tier de 3,73 GiB (p = 0,009 frente a IQ3_XXS estandar).

## Capacidades

- Generacion de texto conversacional multi-turno con modo thinking (etiquetas think en la plantilla Jinja) y modo rapido sin deliberacion.
- Razonamiento multi-paso y cadenas de pensamiento controlables mediante `enable_thinking`.
- Comprension de imagenes (pipeline image-text-to-text) mediante el proyector mmproj, con OCR y vision sintetica verificados por el autor.
- Tool calling y function calling, siempre que se pase `--jinja` en llama.cpp para renderizar correctamente las plantillas.
- Soporte de agentes y razonamiento multi-paso, con recomendacion de `presence_penalty=1.5` en modo thinking para evitar bucles de sobre-deliberacion en cadenas DeltaNet.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Servido multi-slot (`-np > 1`) con `--ctx-checkpoints 4` para acotar los checkpoints del estado recurrente DeltaNet (~50 MiB cada uno).

## Casos de uso

- Asistente local con vision en portatil de 6 GB: servir el tier IQ4_XS junto con `mmproj-Q8_0` permite describir capturas, extraer texto de imagenes y mantener conversaciones de 8K tokens con un pico de 5,42 GiB de VRAM, o 4,50 GiB desactivando `--no-mmproj-offload`.
- Procesamiento de documentos escaneados en el borde: el modelo puede hacer OCR y responder preguntas sobre el contenido usando el proyector Q8_0, que mantiene paridad 5/5 frente a F16 en las pruebas del autor ahorrando 280 MiB.
- Atencion al cliente automatizada en entornos con privacidad estricta: al ejecutarse en llama-server con API compatible con OpenAI, se integra en Open WebUI o LM Studio sin salida de datos a la nube, con contexto de 8K y estado recurrente fijo para conversaciones largas.
- Agentes de codigo y automatizacion: con `--jinja` y tool calling activo, el modelo puede encadenar llamadas a funciones en pipelines locales; el modo no-thinking con temperatura 0,6-0,7 esta recomendado para codigo y chat general.
- Despliegue en GPU de 4 GB solo texto: el tier IQ3_XS (3,58 GiB, 3,75 GiB de pico a 4K) permite ejecutar el modelo en GPUs de gama baja con 193,9 tok/s de decodificacion en RTX 5080.
- Servido multi-cliente en un solo equipo: con `-np > 1` y `--ctx-checkpoints 4`, el estado DeltaNet se acota por slot, lo que hace viable atender varias sesiones concurrentes en un servidor pequeno.
- Evaluacion y auditoria de cuantizaciones: los manifiestos `.milp-allocation.txt` permiten a investigadores reproducir o comparar recetas de precision mixta capa por capa.

## Benchmarks y rendimiento

Evaluaciones ejecutadas por el autor en una RTX 5080 (16 GB), con `-np 1` y decodificacion greedy serializada. La metrica "Held-Out Combined (614)" corresponde a un conjunto interno de 614 ejemplos; no se detalla su composicion.

| Build | Tamano | BPW | Held-Out Combined (614) | Decode (RTX 5080) |
|---|---|---|---|---|
| QTensor-6G-IQ4_XS | 4,44 GiB (4,77 GB) | 4,26 | 82,74% (508/614) | 166,7 tok/s |
| QTensor-4G-Plus-IQ3_S | 3,73 GiB (4,01 GB) | 3,58 | 79,15% (486/614) | 190,0 tok/s |
| QTensor-4G-IQ3_XS | 3,58 GiB (3,84 GB) | 3,43 | 78,18% (480/614) | 193,9 tok/s |

Comparativa declarada por el autor: el tier IQ3_S reduce el KLD de generacion un 24,5% frente a Unsloth UD-IQ3_XXS (p = 0,009 frente a IQ3_XXS estandar). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5,42 GiB de pico con IQ4_XS + vision Q8_0 a 8K con KV q8_0; 4,50 GiB si se usa `--no-mmproj-offload`; 3,75 GiB (4K) y 3,87 GiB (8K) con IQ3_XS solo texto; 4,75 GiB con IQ3_XS y vision a 16K.
- GPU recomendadas: RTX 5080 (16 GB) para las mediciones publicadas; cualquier GPU de 6 GB o mas para el tier IQ4_XS con vision; GPU de 4 GB para IQ3_XS solo texto.
- Cabe en GPU consumer: si, en tarjetas de 4 GB (solo texto) y 6 GB (con vision), incluidos portatiles.
- Opciones de despliegue: llama.cpp (`llama-server`, build con soporte qwen35/qwen3vl, verificado en b13171 con CUDA 13.5), Ollama (tags `:IQ4_XS`, `:IQ3_S`, `:IQ3_XS`), LM Studio y cualquier cliente compatible con OpenAI (Open WebUI, Pi, OpenClaw).
- Ahorro adicional: con `-ngl 99`, llama.cpp mantiene `token_embd.weight` (371-515 MiB) en RAM del host via `CPU_Mapped`, liberando VRAM.
- Latencia y throughput: 166,7 tok/s (IQ4_XS), 190,0 tok/s (IQ3_S) y 193,9 tok/s (IQ3_XS) en RTX 5080 con decodificacion greedy y `-np 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (Qtensor GGUF, este) | 8,95B | 8K-16K segun VRAM | 78,18-82,74% en set interno 614; 166-194 tok/s en RTX 5080 | Apache 2.0 | GGUF en HF, Ollama, LM Studio |
| Unsloth UD-IQ3_XXS de Qwen3.5-9B | 8,95B | Depende del runtime | KLD de generacion 24,5% peor que QTensor IQ3_S segun el autor | Apache 2.0 | GGUF en HF |
| IQ3_XXS estandar de Qwen3.5-9B | 8,95B | Depende del runtime | Peor que QTensor IQ3_S (p = 0,009) segun el autor | Apache 2.0 | GGUF en HF |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados son internos (conjunto de 614 ejemplos no descrito) y no sustituyen a evaluaciones estandar como MMLU o HumanEval.
- El modo thinking puede entrar en bucles de sobre-deliberacion en cadenas Gated DeltaNet; el autor recomienda `presence_penalty=1.5` y temperatura 1,0 con top_p 0,95 y top_k 20.
- El soporte de vision depende de un proyector mmproj separado; sin el, el modelo es solo texto.
- Requiere una build de llama.cpp con soporte qwen35/qwen3vl y `--jinja` para tool calling y plantillas think; versiones antiguas no funcionaran.
- Los idiomas soportados no estan documentados en la informacion disponible, por lo que no se puede garantizar calidad multilingue.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos para esta cuantizacion; al ser PTQ sin ajuste KL, las cuantizaciones de 3 bits pueden degradar tareas sensibles.
- En servido multi-slot, el estado recurrente DeltaNet consume ~50 MiB por slot; sin `--ctx-checkpoints` el uso de memoria puede crecer.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y aviso deben respetarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qtensor/Qwen3.5-9B-qtensor-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Manifiesto IQ4_XS: https://huggingface.co/Qtensor/Qwen3.5-9B-qtensor-GGUF/blob/main/Qwen3.5-9B-QTensor-6G-IQ4_XS.milp-allocation.txt
- Manifiesto IQ3_S: https://huggingface.co/Qtensor/Qwen3.5-9B-qtensor-GGUF/blob/main/Qwen3.5-9B-QTensor-4G-Plus-IQ3_S.milp-allocation.txt
- Manifiesto IQ3_XS: https://huggingface.co/Qtensor/Qwen3.5-9B-qtensor-GGUF/blob/main/Qwen3.5-9B-QTensor-4G-IQ3_XS.milp-allocation.txt
