# rezraf/Qwen4-35B-A3B-Cyber-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-GGUF es la distribucion en formato GGUF del modelo rezraf/Qwen4-35B-A3B-Cyber (v4), un modelo multimodal de tipo Mixture of Experts (MoE) afinado para ciberseguridad, AppSec y operaciones blue-team, con soporte de ingles y ruso. Lo publica el usuario rezraf en Hugging Face bajo licencia MIT y esta pensado para ejecutarse con llama.cpp (build b13145 o superior), LM Studio y cualquier runtime compatible con GGUF.

El modelo parte de una arquitectura Qwen4 MoE con 35.000 millones de parametros totales y 3.000 millones activos por token (segun la nomenclatura A3B), e incorpora una tabla PLE/Engram separada que debe cargarse como fichero adicional. La distribucion incluye tres cuantizaciones del tronco (Q4_K_M, IQ4_XS e IQ3_XXS), un proyector de vision BF16 (mmproj), la tabla PLE en IQ4_NL y una LoRA opcional de correccion para conversaciones exclusivamente en ruso.

Su relevancia actual radica en que ofrece un modelo especializado en tareas defensivas de ciberseguridad (analisis de logs, generacion de reglas YARA y Sigma, scripts de Python) con cuantizaciones verificadas en llama-server que eliminan bucles de generacion (0/12 loops) y fugas de tokens no rusos en respuestas en ruso, algo poco habitual en modelos afinados de este nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con tabla PLE/Engram separada y proyector multimodal |
| Parametros totales | 35B (segun nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de arranque usa -c 32768) |
| Tipos de cuantizacion | Q4_K_M (4.88 bpw), IQ4_XS (4.34 bpw), IQ3_XXS (3.19 bpw); PLE en IQ4_NL; mmproj en BF16; LoRA RU-fix en GGUF |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con ficheros auxiliares mmproj, PLE y LoRA |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture of Experts de Qwen4 con 35B parametros totales y 3B activos, complementado con una tabla PLE/Engram compartida de la familia Qwen4 20B que se carga como fichero aparte y se recomienda mantener en RAM de CPU mediante `-ot per_layer_token_embd=CPU`. El modelo es multimodal (pipeline image-text-to-text) gracias a un proyector de vision BF16 de 861 MiB que se activa con `--mmproj`. La capa `blk.1.ple_conv1d.weight` se conserva en BF16 sin perdida y las salidas `output_hc_*` en Q8_0.

El afinado se realizo con LoRA sobre el modelo base rezraf/Qwen4-35B-A3B-Cyber, orientado a ciberseguridad, AppSec y blue-team, con datos en ingles y ruso. Las cuantizaciones emplean una matriz de importancia nativa de 120 fragmentos (imatrix) especifica para el dominio cyber, ruso y Fable-5, con 633 entradas. La model card menciona una metodologia de entrenamiento denominada Frozen-GDN con evaluacion en conjunto estrictamente reservado (held-out), asi que como innovacion tecnica destacan la imatrix especifica de dominio, la verificacion en vivo anti-bucles (0/12 loops en las tres cuantizaciones) y la LoRA Rank-1 de correccion en `lm_head` para suprimir caracteres CJK y tokens extranos en conversaciones en ruso. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y ruso con plantilla de chat embebida (`tokenizer.chat_template`).
- Razonamiento y asistencia en tareas de ciberseguridad: analisis de seguridad, AppSec y operaciones blue-team.
- Generacion de codigo Python (evaluado en el conjunto de pruebas con 21/24, 87,5 % en Q4_K_M).
- Generacion de reglas YARA (4/4 y 5/6 en las pruebas publicadas) y reglas Sigma (5/6).
- Analisis de logs de seguridad (SecLog, 27,8 % en Q4_K_M).
- Capacidad multimodal de entrada imagen-texto mediante el proyector mmproj BF16.
- Soporte de LoRA en tiempo de ejecucion (`--lora-scaled`) para restriccion estricta de idioma ruso.
- Compatibilidad con endpoints estilo OpenAI a traves de llama-server (`--jinja`).
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Analisis de logs de seguridad: el modelo puede procesar registros de eventos y alertas para resumir incidentes y proponer hipotesis de triaje, aprovechando su afinado en blue-team y su ventana de contexto configurable (el ejemplo de despliegue usa 32.768 tokens).
- Generacion de reglas de deteccion: creacion de reglas YARA y Sigma a partir de indicadores o descripciones de amenazas, con resultados medidos de 4/4 y 5/6 en YARA y 5/6 en Sigma en las pruebas del autor.
- Automatizacion de tareas AppSec: redaccion y revision de scripts de Python para analisis de vulnerabilidades, parsing de artefactos o comprobaciones de configuracion, con un 87,5 % de acierto en el conjunto Python evaluado.
- Asistente de operaciones en ruso: atencion y consultas tecnicas en ruso con supresion de caracteres CJK y tokens extranos mediante la LoRA RU-fix, adecuado para equipos SOC o de soporte en entornos rusoparlantes.
- Analisis de capturas o diagramas de red: con el proyector mmproj BF16 el modelo acepta imagenes junto al texto, util para interpretar diagramas de arquitectura o capturas de paneles de alertas.
- Despliegue en estaciones de trabajo con GPU de 16-24 GB: la cuantizacion IQ3_XXS (13,34 GiB) permite ejecutar el modelo en GPU de 16 GB y la Q4_K_M (20,42 GiB) en GPU de 24 GB o Mac con 36 GB o mas de RAM, lo que facilita entornos de analisis locales sin conexion.
- Evaluacion y formacion en ciberseguridad: generacion de escenarios de defensa, explicaciones de tecnicas de ataque y material didactico en ingles y ruso, con la licencia MIT permitiendo su integracion en plataformas internas.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a evaluaciones propias del autor (suite held-out) y no a benchmarks estandar como MMLU o HumanEval:

| Metrica | Q4_K_M | IQ4_XS | IQ3_XXS | BF16 (modelo base) |
|---|---|---|---|---|
| Bucles en llama-server | 0/12 | 0/12 | 0/12 | no disponible |
| SecBench EN | 82,5 % (83,8 % single) | no disponible | no disponible | 80,0 % |
| Rook | 100,0 % (77/77) | no disponible | no disponible | 97,4 % |
| Python | 21/24 (87,5 %) | no disponible | no disponible | no disponible |
| YARA | 4/4 y 5/6 | no disponible | no disponible | no disponible |
| Sigma | 5/6 | no disponible | no disponible | no disponible |
| SecLog | 27,8 % | no disponible | no disponible | 38,9 % (7,0x) |
| Fugas en ruso (CJK / extranjeros / hibridos) | no disponible | 0 / 0 / 0 | 0 / 0 / 0 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 20,42 GiB en disco; IQ4_XS 18,14 GiB; IQ3_XXS 13,34 GiB. A estos tamanos hay que sumar el proyector mmproj BF16 (861 MiB) si se usa vision y la tabla PLE IQ4_NL (20,27 GiB), que el autor recomienda mantener en RAM de CPU con `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: el autor indica GPU de 24 GB para Q4_K_M e IQ4_XS y GPU de 16 GB para IQ3_XXS; tambien menciona 36+ GB de RAM en Mac para Q4_K_M, 32 GB para IQ4_XS y 24 GB para IQ3_XXS.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB (IQ3_XXS) y de 24 GB (Q4_K_M, IQ4_XS) como RTX 4090 o similares.
- Opciones de despliegue: llama.cpp (build b13145 o superior) mediante llama-server con `--jinja`, LM Studio, y variantes del mismo modelo en FP8 para vLLM/SGLang, MLX 4-bit para Apple Silicon y NVFP4 para GPU Blackwell.
- Latencia y throughput estimados: la model card cita 745 t/s en modo conversacional para la variante BF16 en hardware Blackwell; no hay cifras de throughput para las cuantizaciones GGUF en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-GGUF (este) | 35B totales / 3B activos (MoE) | no disponible (ejemplo con 32K) | SecBench 82,5 %, Rook 100 %, Python 21/24 (Q4_K_M) | MIT | GGUF |
| Qwen4-35B-A3B-Cyber (BF16) | 35B totales / 3B activos (MoE) | no disponible | SecBench 80,0 %, Rook 97,4 %, SecLog 38,9 % | MIT | BF16, NVFP4 |
| Qwen4-REAP192-Cyber-GGUF | MoE reducido (256 a 192 expertos) | no disponible | SecBench 81,0 %, Sigma 6/6, 0/12 loops | MIT | GGUF |
| Cyber-Mini-9B | 9,4B denso | no disponible | SecBench 80,5 %, Rook 94,8 % (Q5_K_M) | MIT | GGUF, MLX |

## Limitaciones y advertencias

- El modelo esta afinado para ciberseguridad defensiva y no se documentan salvaguardas frente a usos ofensivos; conviene aplicar politicas de uso en produccion.
- Riesgo de alucinacion en tareas tecnicas: los resultados de SecLog son bajos (27,8 % en Q4_K_M, 38,9 % en BF16), por lo que no es fiable como unico analizador de logs.
- El soporte de idiomas se limita a ingles y ruso; no hay datos sobre el rendimiento en castellano.
- La cuantizacion IQ3_XXS pierde precision frente a Q4_K_M (no hay cifras de SecBench para ella, solo verificacion anti-bucles y de fugas en ruso).
- La tabla PLE/Engram es obligatoria para el funcionamiento correcto: hay que descargarla y cargarla con `--ple`, lo que anade gestion de memoria en CPU.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos o la VRAM.
- La licencia MIT permite uso comercial, pero el modelo se distribuye sin garantias; el autor no documenta evaluaciones independientes de seguridad ni de sesgo.
- Requiere llama.cpp b13145 o superior; versiones anteriores pueden no soportar la arquitectura Qwen4 MoE o la tabla PLE.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-GGUF
- Modelo base: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Variante FP8: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-FP8
- Variante MLX 4-bit: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-MLX-4bit
- Variante REAP192 GGUF: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-GGUF
- Variante REAP192 MLX: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-MLX-4bit
- Cyber-Mini-9B: https://huggingface.co/rezraf/Cyber-Mini-9B
- Cyber-Mini-9B GGUF: https://huggingface.co/rezraf/Cyber-Mini-9B-GGUF
- Cyber-Mini-9B MLX: https://huggingface.co/rezraf/Cyber-Mini-9B-MLX-4bit
- Informe de benchmarks del autor (referenciado en la model card): `eval/BENCHMARKS.md` dentro del repositorio
- Matriz de importancia (referenciada en la model card): `imatrix/Qwen4-35B-A3B-Cyber-v4-imatrix.gguf` dentro del repositorio
