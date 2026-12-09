# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-14.7GB es una compilacion cuantizada del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. La cuantizacion la ha realizado el usuario independiente shinmegamiboson mediante su compilador de posentrenamiento LookAtMyQuant, sin reentrenamiento ni ajuste fino, comprimiendo los pesos de 69 GB (111 GB contando la tabla n-gram de 160 millones de filas y el embedding de entrada) hasta 14,7 GB en memoria y 21,69 GB en disco.

El objetivo del autor es ofrecer un "punto dulce" para Macs de 24 GB y GPUs NVIDIA de 16-24 GB: conserva el 88,59 % de acierto agregado en una suite de razonamiento largo de 263 items, frente al 87,07 % del original en 16 bits y al 87,45 % del GGUF UD-Q2_K_XL de Unsloth, que ademas ocupa mas memoria y disco. La divergencia KL de siguiente token frente al original en trazas de razonamiento de 0 a 16K tokens es de 0,0495 nats por token.

La relevancia actual radica en que demuestra que la cuantizacion guiada por sensibilidad con trellis y asignacion mixta de bits puede acercarse al rendimiento del modelo de referencia en un tercio de la memoria, con soporte tanto para Apple Silicon (MLX) como para CUDA, e incluye un drafter especulativo de 51,9 MB que acelera la decodificacion en Apple Silicon sin perdida de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas de atencion dispersa, 256 expertos enrutados por capa |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis y Lloyd-Max con asignacion mixta de bits guiada por sensibilidad (rangos `rtr1`-`rtr4`, `lm4`-`lm8`); tier de 14,7 GB en memoria |
| Idiomas soportados | en (segun la model card y los tags) |
| Licencia | no disponible |
| Formato de pesos | Formato propietario del runtime LookAtMyQuant (libreria `trellis`); no safetensors ni GGUF |
| Tamano en memoria | 14,7 GB |
| Tamano en disco | 21,69 GB (incluye tabla n-gram e input embedding de 7,07 GB) |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 40 capas: 30 capas Gated DeltaNet (un mecanismo de estado lineal recurrente) y 10 capas de atencion dispersa, con 256 expertos enrutados por capa en un esquema MoE que activa 3B de los 35B parametros totales. Esta hibridacion busca reducir el coste computacional del contexto largo manteniendo capacidad de atencion selectiva. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion principal de esta publicacion es el compilador LookAtMyQuant, que aplica un planificador de precision mixta guiado por sensibilidad sobre las 40 capas, el embedding de entrada, la cabeza de salida y la tabla n-gram de 160 millones de filas. Asigna tasas de bits individuales a proyecciones densas, expertos enrutados y buckets de embedding/n-gram estratificados por frecuencia, usando cuantizacion trellis y Lloyd-Max. El resultado es una compilacion sin reentrenamiento con divergencia KL de 0,0495 nats por token frente al original. Ademas, se ofrece un drafter especulativo de 4 bits de 51,9 MB que verifica 1,87 tokens por paso sin perdida de salida.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo de pensamiento (thinking) configurable; el benchmark usa `reasoning_effort="high"` con presupuesto de 14.336 tokens de pensamiento.
- Razonamiento matematico simbolico: resuelve problemas de AIME y MATH-500 con alto acierto.
- Razonamiento cientifico de nivel experto (GPQA Diamond).
- Auditoria y seguimiento multi-hop sobre contextos de 8K a 32K tokens.
- Recuperacion factual mediante tabla n-gram en disco (PopQA y SimpleQA), con 29,0 % de recall en held-out.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Decodificacion especulativa opcional con drafter de 51,9 MB (1,21x en Apple Silicon).
- Ejecucion en Apple Silicon (MLX) y NVIDIA CUDA mediante el runtime LookAtMyQuant.

## Casos de uso

- Razonamiento matematico asistido en entornos con GPU de 16-24 GB: el modelo resuelve problemas de competicion (80 % en AIME 2024+2025) y ecuaciones simbolicas con el modo thinking activado, cabiendo en una RTX 4090 o en un Mac de 24 GB.
- Analisis de documentos largos con seguimiento multi-hop: sus 98,61 % en la prueba de auditoria de 8K-32K tokens lo hacen adecuado para tareas de verificacion de hechos y trazabilidad sobre corpus extensos, aunque la longitud de contexto oficial no este documentada.
- Despliegue en estaciones de trabajo Apple Silicon: con MLX alcanza 64,7 tokens/s en un M5 Max (78,4 con drafter), suficiente para asistentes interactivos locales sin conexion.
- Evaluacion cientifica automatizada: su 75 % en GPQA Diamond permite usarlo como generador de respuestas preliminares en dominios de fisica, quimica y biologia, con revision humana posterior.
- Recuperacion factual en dominios de entidades raras: la tabla n-gram en disco aporta 26,7 % en PopQA de entidades poco frecuentes, util para sistemas de QA que necesitan cubrir colas largas de conocimiento sin reentrenar.
- Servicio de inferencia de bajo coste en H100: a 162,7 tokens/s en decodificacion plana por GPU, permite atender cargas de generacion con un solo acelerador donde el modelo de 16 bits requeriria varios.
- Prototipado de pipelines de razonamiento largo: el presupuesto de pensamiento configurable y la API Python (MLX y CUDA) facilitan experimentar con cadenas de razonamiento de hasta 14K tokens en hardware de consumo.

## Benchmarks y rendimiento

Suite de razonamiento largo de 263 items, `reasoning_effort="high"`, presupuesto de 14.336 tokens de pensamiento:

| Benchmark | Esta build (14,7 GB) | Unsloth UD-Q2_K_XL (16,16 GB) | Original 16 bits (69,0 GB) |
|---|---:|---:|---:|
| AIME 2024 + 2025 (60 problemas, % acierto) | 80,00 % | 78,33 % | 78,33 % |
| MATH-500 nivel 5 (67 problemas, % acierto) | 98,51 % | 100,00 % | 97,01 % |
| GPQA Diamond (64 problemas, % acierto) | 75,00 % | 70,31 % | 71,88 % |
| Auditoria multi-hop 8K-32K (72 items, % acierto) | 98,61 % | 98,61 % | 98,61 % |
| Puntuacion combinada (263 items) | 88,59 % | 87,45 % | 87,07 % |

Otras metricas reportadas:

| Metrica | Valor |
|---|---|
| Divergencia KL de siguiente token (0-16K, nats/token) | 0,0495 |
| Recall factual PopQA + SimpleQA (300 items held-out) | 29,0 % |
| Recall PopQA entidades raras | 26,7 % (16 bits: 26,7 %) |
| Decodificacion plana en H100 80 GB | 162,7 tokens/s |
| Decodificacion plana en Apple M5 Max (MLX) | 64,7 tokens/s |
| Decodificacion con drafter en M5 Max | 78,4 tokens/s (1,21x) |
| Verificacion del drafter | 1,87 tokens por paso, sin perdida |

## Requisitos de hardware

- VRAM/RAM estimada: 14,7 GB en memoria para inferencia; 21,69 GB de almacenamiento en disco (incluye tablas n-gram y embedding de 7,07 GB).
- GPUs NVIDIA recomendadas: H100 80 GB (162,7 tokens/s medidos); cabe en RTX 4090, RTX 4080 y GPUs de 16-24 GB segun el autor.
- Apple Silicon: Macs de 24 GB de memoria unificada; medido en M5 Max a 64,7 tokens/s (78,4 con drafter).
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas (el autor lo situa como tier para 16-24 GB NVIDIA).
- Opciones de despliegue: runtime LookAtMyQuant (libreria `trellis`) con backend MLX para Apple Silicon y backend CUDA para NVIDIA; no compatible con vLLM, llama.cpp, Ollama ni TGI al usar un formato de pesos propietario.
- Latencia y throughput: 162,7 tokens/s en H100 (bs=1, suma de kernels por capa, no throughput de servidor); 64,7 tokens/s en M5 Max con MLX.
- Drafter especulativo opcional: 51,9 MB adicionales, sin perdida de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Memoria | Puntuacion combinada (263 items) | Divergencia KL | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Esta build (14,7 GB) | 35B totales / 3B activos | 14,7 GB | 88,59 % | 0,0495 | no disponible | LookAtMyQuant |
| LookAtMyQuant 19,1 GB | 35B / 3B | 19,1 GB | 90,11 % | 0,0206 | no disponible | LookAtMyQuant |
| Unsloth UD-Q2_K_XL | 35B / 3B | 16,16 GB | 87,45 % | no disponible | no disponible | GGUF |
| Original Qwen4-35B-A3B 16 bits | 35B / 3B | 69,0 GB | 87,07 % | 0,0000 | no disponible | safetensors (presumiblemente) |

Dentro de la propia familia LookAtMyQuant, el tier de 11,4 GB baja al 85,17 % y el de 19,1 GB sube al 90,11 %, de modo que el de 14,7 GB ocupa el punto medio de la curva calidad/memoria.

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada; no se puede confirmar el uso comercial sin consultar el modelo base Qwen/Qwen4-35B-A3B y sus terminos.
- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- La longitud de contexto oficial no esta disponible; los benchmarks cubren hasta 32K tokens en tareas de auditoria, pero no se garantiza mas alla.
- Riesgo de alucinacion: el recall factual en PopQA + SimpleQA es del 29,0 %, muy bajo para tareas de recuperacion de conocimiento; no es fiable como fuente de hechos sin verificacion externa.
- Formato de pesos propietario: requiere el runtime LookAtMyQuant; no hay soporte en vLLM, llama.cpp, Ollama ni TGI, lo que limita la integracion en infraestructura estandar.
- Las cifras de velocidad son suma de kernels por capa con batch size 1, no throughput de servidor end-to-end; el rendimiento real en produccion puede diferir.
- El modelo es una cuantizacion de terceros no oficial: no procede de Qwen y no ha pasado por el proceso de validacion del autor original.
- El autor no documenta sesgos conocidos; al ser una compilacion del modelo base, hereda los sesgos de este, no evaluados en la model card.
- La tabla n-gram en disco anade 7,07 GB de almacenamiento y dependencia de E/S; su ausencia degrada el recall factual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Tier de 19,1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Tier de 11,4 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Split de 5,3-13,5 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Split movil de 3,5-10,6 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Drafter especulativo de 4 bits: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
