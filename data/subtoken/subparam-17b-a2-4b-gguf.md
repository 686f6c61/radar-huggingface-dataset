# SubToken/SubParam-17B-A2.4B-GGUF

## Resumen

SubParam-17B-A2.4B-GGUF es una coleccion de cuantizaciones GGUF del modelo Param2-17B-A2.4B-Thinking, desarrollado por BharatGen (consorcio DST/MeitY IndiaAI liderado por IIT Bombay junto a otros ocho institutos indios). El modelo base es un transformer MoE hibrido de 17.400 millones de parametros totales con 2.400 millones activos por token, disenado para generar texto en 22 idiomas, con enfasis en lenguas indicas y modo de razonamiento extenso.

El trabajo de SubToken es una redistribucion independiente que comprime el checkpoint bf16 original de 32,45 GiB a 9,00 GiB (-72,3 %) mediante cuantizacion selectiva guiada por sondas de divergencia KL y matrices de importancia (imatrix), manteniendo la plantilla de chat corregida dentro del propio archivo GGUF. La relevancia practica es directa: permite ejecutar un MoE de 17,4B en portatiles con 6 GB de VRAM a 48,3 tok/s y en GPUs de 12-24 GB a 118,83 tok/s con 47,91 W de consumo medido.

El proyecto se publica bajo licencia Apache 2.0, con dos builds principales diferenciados por el equilibrio entre fidelidad de logits y precision en tareas de conocimiento y MCQ, y con registros de evaluacion publicos sobre 29.296 filas de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (64 expertos enrutados + 2 compartidos; GQA de 8 cabezas) |
| Parametros totales | 17,4B |
| Parametros activos | 2,4B |
| Longitud de contexto | LV cache compacto de ~42 KB por token; evaluacion realizada hasta 16K (KLD a 8K y 16K) |
| Tipos de cuantizacion | GGUF con cuantizacion dinamica guiada por imatrix y sonda dKL; builds de 8,196 GiB, 9,00 GiB, 9,18 GiB y 9,82 GiB |
| Idiomas soportados | 22 idiomas en el modelo base; la model card declara en, hi, bn, ta, te, kn, ml, mr, gu, pa y or |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat en jinja embebida en ambos GGUF principales |
| Build por defecto | SubParam-9G-dKL.gguf, 9,00 GiB, SHA-256 6af257fee7ffcd976b67f29ce157dd4af4dcb69bc6d1acb8fc1e7c5beee38551 |
| Build "Max" ciencia/MCQ | SubParam-Max-9.8G.gguf, 9,82 GiB |
| Libreria | llama-cpp |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El backbone, disenado por BharatGen, es un MoE hibrido con 17,4B de parametros totales de los que se activan 2,4B por token, repartidos entre 64 expertos enrutados y 2 expertos compartidos. Comparte la atencion con Grouped-Query Attention de 8 cabezas y una cache KV especialmente compacta (~42 KB por token), lo que explica las tasas de generacion observadas en GPUs de gama de consumo. El modelo base fue preentrenado con aproximadamente 22,5 billones (22,5T) de tokens en 22 idiomas, y se libero como checkpoint temprano de post-entrenamiento ("Thinking") adaptable por terceros.

SubToken no ha reentrenado pesos: aplica cuantizacion post-entrenamiento con sonda de divergencia KL (dKL-probe) para detectar capas y tensores con alta sensibilidad. La documentacion del proyecto describe una "ley de sensibilidad frontal" concentrada en los bloques 1-20, lo que motiva una cuantizacion mas agresiva en el resto y explica una perdida de KLD de 0,04557 a 8K (un 43,8 % menor que una cuantizacion de 4 bits uniforme) y una mediana de 0,00977 a 16K. La plantilla de chat se ha corregido y embebida, permitiendo conmutar el modo de razonamiento por peticion con chat_template_kwargs.enable_thinking=false; la plantilla usa etiquetas think para delimitar el razonamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de razonamiento ("Thinking") activable por peticion.
- Matematicas en lenguas indicas y romanizadas: 59,7 % en GSM8K indic y 39,2 % en GSM8K romanizado para el build de 9 GiB.
- Seguimiento estricto de instrucciones: 60,67 % en IFEval y 50,0 % en pass^3 con el build de 9 GiB.
- Conocimiento y respuesta a preguntas: 50,7 % en arc_challenge_indic y 59,0 % en gsm8k_indic con el build Max de 9,82 GiB.
- Multilingue: 22 idiomas en el preentrenamiento del modelo base; la model card declara once idiomas verificados (ingles, hindi, bengali, tamil, telugu, kannada, malayalam, marathi, guyaratí, punyabi y oriya).
- Chat conversacional multi-turno con plantilla jinja embebida y soporte de stop tokens (<<|EOS|>>, |im_end|, |im_start|).
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes en la informacion disponible.

## Casos de uso

- Despliegue local en portatil con 6 GB de VRAM: el build de 9,00 GiB funciona en una RTX 4050 con -ncmoe 12 y -lm auto, ofreciendo 48,3 tok/s para asistentes de chat personales en hindi, hinglish o tamil.
- Servidor en GPU de 12-24 GB: a 118,83 tok/s y 47,91 W, es adecuado para un endpoint de chat con varios usuarios concurrentes dentro de una oficina o un laboratorio docente.
- Aplicaciones de matematicas en contextos indicos: la precision en GSM8K indic (59,7 %) permite tutores de matematicas en hindi, tamil o bengali que resuelven problemas paso a paso con el modo de razonamiento activado.
- Generacion con instrucciones estrictas en produccion ligera: con IFEval del 60,67 % y pass^3 del 50,0 %, sirve para tareas de extraccion, resumen estructurado o respuestas con formato fijo en espanol-ingles-indic.
- Evaluacion de MCQ en ciencia india: el build Max-9.8G alcanza 50,7 % en arc_challenge_indic y esta pensado para bancos de preguntas de selectividad y exámenes civiles indios.
- Prototipado de investigacion sobre cuantizacion y eficiencia energetica: la publicacion incluye 29.296 filas de evaluacion, curvas de KLD a 8K/16K y mediciones reales de potencia, utiles para reproducir experimentos de cuantizacion selectiva.
- Inferencia en CPU o GPU integrada de portatiles: al ser GGUF y con KV cache en q4_0, se integra en LM Studio, Jan o Open WebUI con Flash Attention activado.

## Benchmarks y rendimiento

| Metrica | SubParam-9G-dKL | SubParam-Max-9.8G | P1_conservative (9,18 GiB) |
|---|---|---|---|
| Tamano | 9,00 GiB | 9,82 GiB | 9,18 GiB |
| KLD a 8K | 0,04557 (-43,8 % vs 4-bit) | 0,08113 | no disponible |
| KLD mediana a 16K | 0,00977 | no disponible | no disponible |
| top-p a 8K | 89,71 % | 86,69 % | 90,29 % |
| top-p a 16K | 92,33 % | no disponible | no disponible |
| KLD ingles a 8K | 0,02609 (top-p 94,61 %, p99 0,290) | no disponible | no disponible |
| GSM8K indic (tier_F) | 59,7 % | no disponible | no disponible |
| GSM8K romanizado | 39,2 % | no disponible | no disponible |
| IFEval estricto | 60,67 % | no disponible | 65,00 % |
| pass^3 | 50,0 % | no disponible | no disponible |
| arc_challenge_indic | 45,8 % (por debajo del umbral interno de 48 %) | 50,7 % | no disponible |
| Pooled Indic | no disponible | 65,30 % | no disponible |
| gsm8k_indic | no disponible | 59,0 % | no disponible |
| Layer A (tier_P) | 48,91 % | 50,76 % | 50,94 % |
| Ratio de pensamiento | 0,991x | no disponible | no disponible |
| Throughput (6 GB portatil) | 48,3 tok/s | no disponible | no disponible |
| Throughput (12-24 GB GPU) | 118,83 tok/s a 47,91 W | no disponible | no disponible |

Las mediciones se obtuvieron sobre 29.296 filas de evaluacion y con medidores de potencia de GPU en vivo, comparando frente al bf16 del modelo base (32,45 GiB). No se han publicado, en la informacion disponible, cifras de MMLU, HumanEval, HellaSwag ni otros benchmarks fuera del conjunto tier_F y tier_P.

## Requisitos de hardware

- VRAM estimada: 9,00 GiB para SubParam-9G-dKL y 9,82 GiB para SubParam-Max-9.8G, mas el KV cache con cuantizacion q4_0 (~42 KB por token: ~1,4 GB a 32K tokens).
- Portatil con 6 GB de GPU (RTX 4050): funciona con -ncmoe 12 y -lm auto; NO usar -lm none porque provoca fallo en mmq.cu:311 con 6 GB de VRAM. Throughput de 48,3 tok/s.
- GPU de 12-24 GB (RTX 3060 12 GB, RTX 4070, RTX 4090, L4): 118,83 tok/s a 47,91 W segun la model card.
- GPU de 48-80 GB (L40S, H100, A100): el bf16 original se sirve en TP1; los GGUF cuantizados no aprovechan ese exceso salvo para mas concurrencia o contexto largo.
- Despliegue: llama.cpp (llama-server, llama-cpp-python), LM Studio, Jan, Open WebUI. vLLM y TGI no se mencionan en la informacion disponible.
- Parametros de inferencia recomendados: -ngl 99 -ctk q4_0 -ctv q4_0 -fa on -lm auto --jinja --no-reasoning-preserve.
- Latencia: no se dan valores de TTFT; el throughput proporcionado es 48,3 tok/s en 6 GB y 118,83 tok/s en GPU mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Param2-17B-A2.4B-Thinking (bf16 original, BharatGen) | 17,4B totales / 2,4B activos | 22 idiomas, ~22,5T tokens pretrain | Referencia bf16; necesita 32,45 GiB GGUF (~34,3 GB safetensors) o 1x L40S/H100 en TP1 | Apache 2.0 | Hugging Face, bharatgenai |
| Port comunitario Q4_K_M (militresearch) | 17,4B / 2,4B | igual que el base | 9,82 GiB | Apache 2.0 (derivada) | Hugging Face, comunidad |
| SubParam-9G-dKL | 17,4B / 2,4B | evaluado a 8K y 16K | KLD 8K 0,04557, IFEval 60,67 %, GSM8K indic 59,7 % | Apache 2.0 | Hugging Face, SubToken |
| SubParam-Max-9.8G | 17,4B / 2,4B | evaluacion tier_P | arc_challenge_indic 50,7 %, Pooled Indic 65,30 % | Apache 2.0 | Hugging Face, SubToken |

No se han encontrado en la informacion disponible comparaciones frente a modelos MoE de otros fabricantes (Mixtral, Qwen MoE, DeepSeek) ni cifras MMLU. La comparativa se limita a las variantes del propio Param2 documentadas en la model card.

## Limitaciones y advertencias

- Sesgos: el modelo se entreno sobre 22 idiomas con fuerte enfasis indico; el sesgo hacia lenguas indicas pode producir calidad irregular en espanol o portugues, no declarados en la model card.
- Alucinacion: no hay datos publicados de tasas de alucinacion; el build de 9 GiB reporta un 45,8 % en arc_challenge_indic, por debajo del umbral interno de 48 %, lo que indica degradacion de conocimiento factual frente al build Max.
- Contexto: las evaluaciones de KLD se realizaron a 8K y 16K; el comportamiento por encima de 16K no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero SubToken declara explicitamente no estar afiliado ni respaldado por BharatGen; conviene revisar la atribucion original antes de redistribuir en producto comercial.
- Plantilla de chat: en llama-cpp-python de PyPI, create_chat_completion() no acepta chat_template_kwargs; para el conmutador enable_thinking=false por peticion hay que usar llama-server --jinja.
- Fallo conocido: -lm none con 6 GB de VRAM provoca crash en mmq.cu:311; usar siempre -lm auto.
- Compatibilidad: el build Max-9.8G no se ha evaluado sobre el conjunto completo tier_F; sus cifras de IFEval y GSM8K indic no estan publicadas.
- Rendimiento no validado independientemente: todas las cifras provienen de los logs del propio autor (carpeta results/ del repositorio de GitHub) y no de terceros.
- La model card no documenta soporte de tool calling, agentes ni vision; no asumir estas capacidades en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SubToken/SubParam-17B-A2.4B-GGUF
- Modelo base: https://huggingface.co/bharatgenai/Param2-17B-A2.4B-Thinking
- Repositorio GitHub del proyecto: https://github.com/neerajs22is-ux/SubParam
- Registros crudos de evaluacion: https://github.com/neerajs22is-ux/SubParam/tree/main/results
- Auditoría de atribucion: ATTRIBUTION_AUDIT.md (dentro del repositorio HF)
- BharatGen: https://bharatgen.com
