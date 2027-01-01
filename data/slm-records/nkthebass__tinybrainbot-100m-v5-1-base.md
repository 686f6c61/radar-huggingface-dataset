# SLM-Records/nkthebass__tinybrainbot-100m-v5.1-base

## Resumen

TinyBrainBot-100M-v5.1-Base es un modelo de lenguaje base de 100,1 millones de parametros entrenado desde cero por el autor nkthebass (publicado bajo el perfil SLM-Records en Hugging Face). Se distribuye como un `LlamaForCausalLM` estandar, sin codigo personalizado, con encoder SentencePiece de 32.000 tokens y una ventana de contexto de 1.024 tokens. Es la continuacion de TinyBrainBot-100M-v3-Base, al que se anadieron 4,56B tokens de datos densos en conocimiento hasta totalizar 29,6B tokens de entrenamiento.

El modelo destaca por su enfoque de eficiencia extrema: con solo 100M de parametros supera a su version anterior en todas las tareas de la Open SLM Leaderboard y compite con modelos de 135M-140M como MobileLLM-R1-140M-base o BananaMind-2-Pro en tareas de razonamiento, sentido comun y aritmetica. Su licencia Apache 2.0, los pesos en safetensors y GGUF (F16, Q8_0, Q4_K_M) y la compatibilidad con llama.cpp, LM Studio, Ollama y Jan lo convierten en una opcion interesante para entornos con restricciones severas de memoria o para investigacion de modelos de lenguaje pequenos.

Al ser un modelo **base**, no esta alineado para conversacion: continua texto y no mantiene dialogos estructurados. Su idioma unico soportado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (`LlamaForCausalLM`) con GQA, SwiGLU, RMSNorm y RoPE |
| Parametros totales | 100.092.672 (75,5M no-embedding + 24,6M embedding compartido) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | GGUF F16, Q8_0 y Q4_K_M; safetensors en precision nativa (float32/float16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Tamano del repositorio | 0,6 GB |
| Vocabulario | 32.000 tokens (SentencePiece) |
| Dimension interna | hidden 768, 12 capas, 12 cabezas de query de 64 y 4 cabezas KV (GQA) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de Llama, sin modulos propietarios: 12 capas de atencion con GQA (12 cabezas Q y 4 KV), dimension oculta de 768, FFN SwiGLU con dimension intermedia de 2048, normalizacion RMSNorm y embeddings posicionales rotatorios (RoPE). El embedding de tokens esta atado (tied) al de salida, lo que concentra 24,6M parametros en esa matriz compartida. No emplea mecanismos de attention lineal, MoE ni decodificacion especulativa; el tokenizador es un SentencePiece con 32.000 entradas, coherente con el modelo base Llama original.

El entrenamiento total cubre 29,6B tokens: los 25,06B del checkpoint v3-Base mas 4,56B adicionales repartidos en cinco etapas, cada una con re-calentamiento del learning rate (maximo entre 3e-4 y 6e-4) y decaimiento posterior. Los pesos publicados corresponden al paso final de la ultima etapa (step 113.000), no a un merge. La mezcla de datos de continuacion se reparte aproximadamente en: 30% Q&A y hechos (GooAQ, FactBase-DCLM, finephrase FAQ, ELI5 y conjuntos destilados propios), 23% web (DCLM-Ultra-1.1, ClimbMix y paginas FineWeb-Edu con puntuacion 4-5), 21% libros de texto (Cosmopedia, WikiHow), 11% Wikipedia, 6,5% sentido comun/how-to, 4,5% aritmetica (drills propios, Orca-Math, UltraData-Math), 3% Q&A de ciencias de primaria (solo en la etapa final) y 1% narrativa (Gutenberg, BookCorpus). La etapa final incluye unas 420.000 preguntas de ciencias de primaria con respuestas breves generadas por Ling-3.0-Flash, sin opciones multiples y con filtrado previo de cualquier item que compartiera una frase de 8 palabras con una pregunta de ARC. El autor declara que no se uso ningun conjunto de entrenamiento o test de benchmark durante la continuacion.

## Capacidades

- Generacion de texto en ingles, con foco en continuacion y finalizacion de pasajes.
- Sentido comun y razonamiento aritmetico basico, segun los resultados en HellaSwag, PIQA y ArithMark-3.
- Resolucion de problemas aritmeticos de primaria y educativos: la mezcla incluye datos de Orca-Math, UltraData-Math y drills propios.
- Razonamiento cientifico de nivel escolar, reforzado en la etapa final con Q&A de ciencias de primaria.
- Generacion de explicaciones y textos divulgativos (Cosmopedia, WikiHow, Simple English Wikipedia).
- Continuacion de texto con `max_new_tokens` y decodificacion greedy, con salida identica entre transformers y GGUF.
- **No soporta** tool calling, function calling, modo agente ni razonamiento multi-paso estructurado.
- **No es multimodal**: no hay vision, audio ni thinking mode.
- **No es un modelo de chat**: no esta alineado con RLHF/DPO para dialogos.
- Multilingue: no. Solo ingles.

## Casos de uso

- **Autocompletado sensible al contexto**: con 1.024 tokens de contexto, el modelo puede utilizarse para completar parrafos o frases en editores, formularios o generadores de documentacion en ingles; su tamano minimo permite respuestas en milisegundos en CPU.
- **Generacion aumentada de texto divulgativo**: gracias al entrenamiento con Cosmopedia y Wikipedia, es util para redactar explicaciones de nivel escolar o resumenes de temas basicos en ingles.
- **Prototipos de investigacion de SLMs**: investigar tecnicas de entrenamiento continuado, currículos multi-etapa o destilacion desde modelos grandes sin necesitar hardware de datacenter.
- **Tutoria educativa de matematicas basicas**: apto para ejercicios aritmeticos y problemas de primaria explicados paso a paso en ingles, aprovechando los 4,5% de datos de aritmetica y el refuerzo de ciencias.
- **Generacion de preguntas y respuestas factuales de baja complejidad**: con 30% de Q&A y hechos en el corpus, puede responder preguntas generales en contextos donde la memoria es critica (dispositivos embebidos, Raspberry Pi, movil).
- **Filtrado y puntuacion de texto**: util como generador de candidatos en pipelines de completado para seleccion de frases o ranking de finales probables en tareas de sentido comun.
- **Clasificacion via prompts de completado**: al ser base, admite tecnicas de zero-shot con plantillas `Entrada: ... / Respuesta: ...` para tareas de categorizacion binaria o multiple en ingles.
- **Base para fine-tuning ligero**: role de checkpoint de partida para LoRA/QLoRA sobre tareas de dominio especifico con un coste de entrenamiento minimo y licencia permisiva.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (zero-shot, full test sets, metrica acc_norm).

| Benchmark | Metrica | TinyBrainBot-100M-v5.1-Base | v3-Base (anterior) | void.1 (90,2M) | MobileLLM-R1-140M-base | BananaMind-2-Pro (139M) | GPT-X2.5-135M |
|---|---|---:|---:|---:|---:|---:|---:|
| Intelligence Index (Open SLM Leaderboard) | indice | 26,07 | 20,97 | 24,38 | 24,64 | 24,96 | 25,17 |
| HellaSwag | acc_norm | 34,98 | 32,62 | 39,5 | 33,8 | 42,8 | 40,6 |
| ARC-Easy | acc_norm | 57,15 | 54,67 | 49,3 | 49,9 | 53,6 | 51,8 |
| ARC-Challenge | acc_norm | 34,47 | 30,12 | 29,4 | 24,7 | 27,8 | 29,2 |
| PIQA | acc_norm | 67,52 | 66,21 | 67,2 | 63,2 | 67,5 | 69,4 |
| ArithMark-3.0 | acc_norm | 47,00 | 37,40 | 43,7 | 65,7 | 38,2 | 38,4 |

Los datos de los modelos comparados son los publicados por el autor a partir de la Open SLM Leaderboard. En ArithMark-3, el autor reporta una variante "held-out" con 1.380 problemas aritmeticos no vistos por el modelo en tematicas y formulaciones, donde obtiene 40,7 frente a 47,0 en el benchmark publico.

No hay datos de MMLU, HumanEval, GSM8K u otros benchmarks habituales en la informacion proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia**: inferior a 1 GB en cualquier cuantizacion. F16 ocupa aproximadamente 201 MB de pesos; Q8_0 algo menos de 110 MB y Q4_K_M en torno a 66 MB en disco, ambos con overhead adicional para KV cache (12 capas, 4 KV heads, ventana de 1.024 tokens: menos de 20 MB).
- **GPU recomendadas**: cualquiera, incluida una GTX 1060 6GB, RTX 3060, RTX 4090 o incluso iGPU con soporte CUDA/Metal. En A100 o H100 el modelo es trivialmente pequeno y solo tendria sentido con batching masivo.
- **Cabida en consumer GPU**: si, con margen amplio en cualquier GPU con al menos 1 GB de VRAM dedicada; en CPU tambien funciona con throughput aceptable.
- **Opciones de despliegue**: `transformers`, llama.cpp (via GGUF), LM Studio, Ollama, Jan y Text Generation Inference (el Hub declara `text-generation-inference` y `endpoints_compatible`).
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada. Con 100M de parametros y greedy decoding, la generacion es sub-segundo por token incluso en CPU en condiciones normales, pero el autor no publica cifras medidas.

## Comparativa con modelos similares

Comparativa con los modelos que el autor lista en la model card (todos en el rango 90M-140M):

| Modelo | Parametros | Contexto | Intelligence Index | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| **TinyBrainBot-100M-v5.1-Base** | 100,1M | 1.024 | 26,07 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| TinyBrainBot-100M-v3-Base | 100,1M | 1.024 | 20,97 | Apache 2.0 | Hugging Face |
| void.1 | 90,2M | no disponible | 24,38 | no disponible | no disponible |
| MobileLLM-R1-140M-base | 140M | no disponible | 24,64 | no disponible | no disponible |
| BananaMind-2-Pro | 139M | no disponible | 24,96 | no disponible | no disponible |
| GPT-X2.5-135M | 135M | no disponible | 25,17 | no disponible | no disponible |

En terminos de indice agregado, TinyBrainBot-100M-v5.1-Base lidera el grupo con 26,07 a pesar de ser el mas pequeno o cercano al menor; la contrapartida es que en HellaSwag y ArithMark-3 los modelos de 135M-140M obtienen mejores marcas. No se dispone de datos de contexto ni licencias de los modelos competidores en la informacion proporcionada.

## Limitaciones y advertencias

- **Es un modelo base, no un chat**: no esta alineado para conversacion; cualquier uso como asistente requiere fine-tuning o formateo de plantillas cuidado. El autor lo indica explicitamente.
- **Solo ingles**: la model card no declara soporte de castellano ni de otros idiomas; no se ha evaluado su comportamiento multilingue.
- **Ventana de contexto de 1.024 tokens**: insuficiente para documentos largos, conversaciones extensas o agentes con memoria.
- **Riesgo de alucinacion**: como cualquier SLM de 100M, genera afirmaciones plausibles sin base garantizada; los datos de entrenamiento incluyen una mezcla web y Q&A destilada que puede introducir errores.
- **Sesgos**: no se han publicado analisis de sesgos ni de seguridad; el corpus (DCLM, ClimbMix, FineWeb-Edu, Wikipedia) hereda los sesgos de la web en ingles.
- **Aritmetica limitada**: el resultado held-out de ArithMark-3 baja a 40,7 frente a 47,0 publico, y GSM8K no esta evaluado, lo que sugiere dominios de matematicas mas avanzadas fuera del alcance.
- **Sin tool calling, agentes, multimodalidad ni thinking mode**: no apto para pipelines que requieran uso de herramientas, funcionamiento agentico o vision.
- **Licencia Apache 2.0**: permite uso comercial y modificacion con atribucion y clausulas habituales; no hay restricciones especificas en la model card mas alla de la licencia, pero el autor no ha publicado condiciones adicionales de uso responsable.
- **Caveat de produccion**: el autor indica que existe un modelo posterior, TinyBrainBot-100M-v6-Base (continuado con 10B tokens adicionales). Para nuevos proyectos conviene evaluar la v6 antes de adoptar la v5.1.
- **Hardware minimo**: no se requiere GPU; el escollo, no obstante, es la calidad, no el coste de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/nkthebass__tinybrainbot-100m-v5.1-base
- Modelo posterior referenciado (TinyBrainBot-100M-v6-Base): https://huggingface.co/nkthebass/tinybrainbot-100m-v6-base
- Modelo anterior (TinyBrainBot-100M-v3-Base): https://huggingface.co/nkthebass/tinybrainbot-100m-v3-base
- Open SLM Leaderboard (Space): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Repositorio de datasets usados (referencias en tags): https://huggingface.co/HuggingFaceFW/fineweb-edu, https://huggingface.co/HuggingFaceTB/smollm-corpus, https://huggingface.co/HuggingFaceTB/cosmopedia, https://huggingface.co/ArrowLabs/DCLM-Ultra-1.1, https://huggingface.co/karpathy/climbmix-400b-shuffle, https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/sentence-transformers/gooaq, https://huggingface.co/sentence-transformers/eli5, https://huggingface.co/AxiomicLabs/FactBase-DCLM, https://huggingface.co/HuggingFaceFW/finephrase, https://huggingface.co/microsoft/orca-math-word-problems-200k, https://huggingface.co/openbmb/UltraData-Math, https://huggingface.co/nkthebass/tinybrainbot-3m-math-data
