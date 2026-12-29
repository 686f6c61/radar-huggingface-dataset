# Qtensor/Qwen3.5-9B-qtensor-GGUF

## Resumen

Qwen3.5-9B-qtensor-GGUF es un paquete de cuantizacion post-entrenamiento (PTQ) en formato GGUF del modelo multimodal Qwen/Qwen3.5-9B, publicado por Qtensor el 17 de diciembre de 2026 con licencia Apache 2.0. El modelo base tiene 8.953.803.264 parametros (unos 8,95 mil millones) y una arquitectura hibrida 3:1 de atencion completa y capas Gated DeltaNet, lo que reduce de forma drastica el coste de la clave-valor (KV) en contextos largos. QTensor distribuye tres builds de cuantizacion (IQ4_XS, IQ3_S e IQ3_XS) auditables capa por capa mediante manifiestos de asignacion de precision.

El problema que resuelve es desplegar un modelo de casi 9 GB en GPUs de 4 a 6 GB de VRAM manteniendo un contexto utilizable (4K-16K tokens) y capacidades de vision mediante un proyector multimodal separado (`mmproj`). La relevancia actual radica en la metodologia de cuantizacion: Role-Constrained Fisher-MILP con error cuadratico ponderado por activaciones normalizado por tensor (`E_norm`) y umbrales por rol arquitectonico, sin entrenamiento por gradiente, sin ajuste KL y sin factorizacion de pesos.

El repositorio ocupa 14,2 GB e incluye pesos GGUF combinados, dos proyectores de vision y manifiestos `.milp-allocation.txt` que documentan la precision exacta asignada a cada tensor. En el momento de redactar esta ficha el modelo acumula 4666 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: atencion completa y capas Gated DeltaNet (proporcion 3:1; 8 de 32 capas con atencion completa) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card como limite oficial; se documentan configuraciones verificadas de 4K, 8K y 16K tokens |
| Tipos de cuantizacion | IQ4_XS (4,26 BPW), IQ3_S (3,58 BPW), IQ3_XS (3,43 BPW), todos en formato convertido a GGUF; proyectores de vision en Q8_0 y F16; tokens KV en q8_0 o F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama), mas archivos `mmproj` para vision |

Tamano de los archivos publicados:

| Archivo | Tamano | BPW | Soporte |
|---|---|---|---|
| Qwen3.5-9B-QTensor-6G-IQ4_XS.gguf | 4,44 GiB (4,77 GB) | 4,26 | GPU de 6 GB con vision |
| Qwen3.5-9B-QTensor-4G-Plus-IQ3_S.gguf | 3,73 GiB (4,01 GB) | 3,58 | Equivalente en tamano a IQ3_XXS |
| Qwen3.5-9B-QTensor-4G-IQ3_XS.gguf | 3,58 GiB (3,84 GB) | 3,43 | GPU de 4 GB, solo texto |
| mmproj-Qwen3.5-9B-Q8_0.gguf | 595 MiB | - | Proyector de vision recomendado |
| mmproj-Qwen3.5-9B-F16.gguf | 876 MiB | - | Proyector de vision a precision completa |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida de 32 capas en la que solo 8 usan atencion completa y 24 son capas Gated DeltaNet. La atencion completa consume aproximadamente 32 KiB por token en KV F16 y unos 17 KiB por token en KV `q8_0`; las 24 capas Gated DeltaNet mantienen un estado recurrente de tamano fijo `O(1)` de 50,25 MiB. Ademas, `token_embd.weight` esta destado (untied) con un peso de 371-515 MiB, que bajo `-ngl 99` en llama.cpp se mantiene en RAM del host por mapeo de CPU. El modelo es multimodal mediante un proyector de vision externo (`mmproj`).

No hay entrenamiento adicional en todo el pipeline de cuantizacion: la model card indica explicitamente "zero gradient training, zero KL fine-tuning, and zero weight factorization". La cuantizacion se realiza mediante Role-Constrained Fisher-MILP, una formulacion de programacion lineal-entera mixta (MILP) que minimiza el error cuadratico ponderado por activaciones normalizado por tensor (`E_norm`) sujeto a umbrales de precision minima segun el rol arquitectonico de cada capa y tensor, respetando el layout hibrido 3:1 de Qwen3.5. Cada GGUF publicado viene acompanado de un manifiesto `.milp-allocation.txt` con la receta por tensor para auditar la asignacion. Los pesos MTP (multi-token prediction) se excluyen con `--no-mtp`. No se documentan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO sobre el modelo base en esta ficha.

## Capacidades

- Generacion de texto conversacional multi-turno con plantillas Jinja, incluidas etiquetas think para modo de razonamiento.
- Razonamiento con modo thinking activable (`enable_thinking=True`, activado por defecto en la plantilla Jinja) y modo rapido no-thinking (`enable_thinking=False`).
- Procesamiento de imagenes con texto (`image-text-to-text`): pipeline declarado en el Hub, con proyector de vision `mmproj` en Q8_0 o F16 y soporte de offload de vision a GPU.
- Tool calling / function calling: requiere pasar `--jinja` a `llama-server`; compatible con el esquema de chat completions de OpenAI.
- Uso mediante API compatible con OpenAI (`/v1/chat/completions`), consumible desde Open WebUI, LM Studio, Pi y OpenClaw.
- Servicio multi-slot en llama.cpp (`-np > 1`) con `--ctx-checkpoints` para acotar los checkpoints de estado recurrente de las capas DeltaNet (unos 50 MiB cada uno).
- Capacidades OCR segun la comprobacion sintetica de vision del autor (5/5 de paridad del proyector Q8_0 frente a F16).
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de asistente multimodal en portatiles con GPU de 6 GB: la build QTensor-6G-IQ4_XS con `mmproj-Q8_0` pico en 5,42 GiB de VRAM con KV `q8_0` a 8K tokens, ideal para asistentes sobre documentos escaneados o capturas de pantalla sin montar infraestructura cloud.
- OCR y extraccion estructurada en equipos de oficina: el proyector Q8_0 (595 MiB) mantiene 5/5 de paridad frente a F16 en la comprobacion sintetica de OCR y vision del autor, permitiendo procesar recibos, formularios o capturas con latencia de decodificacion de 166,7 tok/s en RTX 5080.
- Servidor de chat privado en hardware modesto: la build QTensor-4G-IQ3_XS pico en 3,75 GiB a 4K y 3,87 GiB a 8K con KV `q8_0`, encaja en GPUs de 4 GB solo texto y ofrece 193,9 tok/s de decodificacion en RTX 5080 (190 tok/s con IQ3_S), suficiente para atender alguna conversacion simultanea en local.
- Integracion con agentes y herramientas mediante llama-server `--jinja`: al exponer `/v1/chat/completions` compatible con OpenAI, se puede conectar a Open WebUI, LM Studio u orquestadores de agentes para hacer function calling multi-paso dentro de una red local.
- Prototipado de aplicaciones en edge-AI: los manifiestos `.milp-allocation.txt` permiten auditar la precision por capa antes de descargar y validar desviaciones frente a IQ3_XXS o UD-IQ3_XXS (reduccion del -24,5% en Gen KLD segun el autor), lo que resulta util para aprobar un modelo en un flujo de evaluacion interno.
- Evaluacion comparativa de tecnicas de cuantizacion: un investigador puede cargar las tres builds (4,44 / 3,73 / 3,58 GiB) y medir impacto en tareas held-out (82,74% en 614 ejemplos para IQ4_XS, 79,15% para IQ3_S, 78,18% para IQ3_XS) para calibrar la relacion BPW-calidad en arquitecturas hibridas con DeltaNet.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones propias del autor (held-out de 614 ejemplos sinteticos y velocidad de decodificacion en RTX 5080), no benchmarks publicos estandar como MMLU o HumanEval.

| Metrica | IQ4_XS (4,44 GiB) | IQ3_S (3,73 GiB) | IQ3_XS (3,58 GiB) |
|---|---|---|---|
| Held-out combinado (614 ejemplos) | 82,74% (508/614) | 79,15% (486/614) | 78,18% (480/614) |
| Decodificacion en RTX 5080 | 166,7 tok/s | 190,0 tok/s | 193,9 tok/s |
| BPW | 4,26 | 3,58 | 3,43 |
| Pico VRAM documentado | 5,42 GiB @ 8K KV q8_0 con vision; 4,50 GiB con `--no-mmproj-offload` | no disponible | 3,75 GiB @ 4K / 3,87 GiB @ 8K solo texto; 4,75 GiB @ 16K con vision |

Comparativa adicional citada por el autor: la build IQ3_S muestra un -24,5% de Gen KLD frente a Unsloth UD-IQ3_XXS y un valor `p = 0,009` frente a IQ3_XXS estandar. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 3,75-3,87 GiB (4G-IQ3_XS solo texto, 4K-8K); 3,73 GiB de pesos para 4G-Plus-IQ3_S; 4,44 GiB de pesos y 5,42 GiB pico con vision `mmproj-Q8_0` a 8K para 6G-IQ4_XS.
- GPUs recomendadas: RTX 5080 (velocidades medidas: 166,7 a 193,9 tok/s), portatiles con GPU de 6 GB o GPUs de escritorio de 4 GB para texto. No se documentan resultados en A100, H100 ni RTX 4090.
- En consumer GPU: si cabe. Portatiles de 6 GB con vision limitando el contexto a 8K (o 4,50 GiB con `--no-mmproj-offload`); GPUs de 4 GB solo texto con IQ3_XS.
- Ajuste de memoria: bajo `-ngl 99` llama.cpp deja `token_embd.weight` (371-515 MiB) en RAM host via `CPU_Mapped`, liberando esa VRAM adicional.
- Opciones de despliegue: llama.cpp (`llama-server`, build con soporte `qwen35`/`qwen3vl`, verificado en b13171 con CUDA 13.5), Ollama (tags `:IQ4_XS`, `:IQ3_S`, `:IQ3_XS`), LM Studio, Open WebUI y cualquier cliente compatible con OpenAI apuntando a `http://127.0.0.1:8080/v1`.
- Contexto y KV: `-fa on -ctk q8_0 -ctv q8_0 -c 8192 -np 1` es la configuracion recomendada por el autor; KV F16 cuesta 32 KiB/token y q8_0 unos 17 KiB/token.
- Multi-slot: con `-np > 1` conviene pasar `--ctx-checkpoints 4` para limitar los checkpoints recurrentes de DeltaNet (unos 50 MiB cada uno).
- Latencia: no disponible en unidades de tiempo; solo se ofrece throughput de decodificacion en RTX 5080 (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento/calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-qtensor-GGUF (IQ4_XS) | 8,95B | no especificado; 8K verificado | 82,74% held-out propio; 166,7 tok/s RTX 5080 | Apache 2.0 | Hugging Face (4666 descargas), Ollama |
| Qwen/Qwen3.5-9B (base) | 8,95B | no disponible en esta ficha | Referencia sin cuantizar | Apache 2.0 | Hugging Face |
| Unsloth UD-IQ3_XXS (sobre Qwen3.5-9B) | 8,95B | no disponible | Gen KLD +24,5% respecto a QTensor IQ3_S segun el autor | Apache 2.0 | no disponible en esta ficha |
| IQ3_XXS estandar (sobre Qwen3.5-9B) | 8,95B | no disponible | Diferencia frente a QTensor IQ3_S con p = 0,009 (peor para IQ3_XXS) | Apache 2.0 | no disponible en esta ficha |

No se dispone de datos comparativos frente a modelos de otra familia del mismo rango (por ejemplo, 8B-9B de otros proveedores) en la informacion proporcionada; esas metricas no estan disponibles en esta ficha. Todos los datos de la comparativa QTensor frente a Unsloth e IQ3_XXS son aportados por el autor y no estan replicados por terceros segun la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: presente como en cualquier LLM; el autor sugiere `presence_penalty=1.5` en modo thinking para evitar bucles de sobre-deliberacion en las cadenas DeltaNet.
- Cuantizacion agresiva: las builds IQ3_XS e IQ3_S operan a 3,43 y 3,58 BPW, con perdidas medibles (78,18% y 79,15% frente a 82,74% en IQ4_XS). No hay evaluaciones independientes que confirmen estos valores.
- Idiomas soportados: no documentados en la model card. No asumir cobertura multilingue sin validarla.
- Contexto oficial: no se publica el limite maximo nativo de Qwen3.5-9B en esta informacion. Las configuraciones verificadas del autor son 4K, 8K y 16K tokens dependiendo del build.
- Requisito de build especifico: es necesario llama.cpp b13171 o posterior con soporte `qwen35`/`qwen3vl`. Sin `--jinja` el tool calling y las plantillas con etiquetas think no se renderizan correctamente.
- Estado recurrente de DeltaNet: cada slot adicional con `-np > 1` reserva unos 50 MiB por checkpoint; sin `--ctx-checkpoints` se puede consumir VRAM de forma inesperada en despliegues multi-cliente.
- Vision en ventanas ajustadas: en portatiles de 6 GB bajo Windows con uso de GPU de escritorio, el pico de 5,42 GiB puede provocar swap; el propio autor recomienda `--no-mmproj-offload` (4,50 GiB) en esos casos.
- Licencia Apache 2.0: permite uso comercial y modificaciones; sin restricciones adicionales mas alla de conservar avisos de licencia.
- Ausencia de validacion independiente: los benchmarks presentados son held-out propietarios de 614 ejemplos y el autor no reporta evaluaciones en suites publicas. El modelo presenta 0 likes en el Hub al redactar la ficha, senal de escasa validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Qtensor/Qwen3.5-9B-qtensor-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Despliegue local con llama-server: comando mostrado en la model card, requiere build de llama.cpp con soporte `qwen35`/`qwen3vl` (verificado en b13171 / CUDA 13.5)
- Ollama: `ollama run hf.co/Qtensor/Qwen3.5-9B-qtensor-GGUF:IQ4_XS` (tambien `:IQ3_S` e `:IQ3_XS`)
- Manifiestos de asignacion por tensor: `Qwen3.5-9B-QTensor-6G-IQ4_XS.milp-allocation.txt`, `Qwen3.5-9B-QTensor-4G-Plus-IQ3_S.milp-allocation.txt`, `Qwen3.5-9B-QTensor-4G-IQ3_XS.milp-allocation.txt` (en la raiz del repositorio)
