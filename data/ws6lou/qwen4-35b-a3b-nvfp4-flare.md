# ws6lou/Qwen4-35B-A3B-NVFP4-Flare

## Resumen

ws6lou/Qwen4-35B-A3B-NVFP4-Flare es una cuantizacion en formato NVFP4 del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario ws6lou mediante la herramienta automatizada quant-factory. El modelo original es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, orientado a tareas de razonamiento, generacion de codigo y uso agente con ventanas de contexto muy largas.

La ficha que nos ocupa no es el modelo original, sino su variante cuantizada a 4 bits en el formato propietario flare_nvfp4, disenada para caber integramente en una GPU de consumo de 32 GB (objetivo declarado: RTX 5090). El paquete ocupa 25,95 GiB en VRAM con cache KV en FP8 E4M3 y un drafter de decodificacion especulativa incluido, lo que permite sostener contextos de hasta 524.288 tokens dentro de esos 32 GB.

Su relevancia actual radica en que demuestra que un MoE de 35B con contexto de 512k puede ejecutarse en hardware de consumo con una perdida de fidelidad medida (KLD media de 0,02407 nats frente al BF16 de referencia) y con degradaciones de benchmark inferiores al 1 % en la mayoria de tareas, salvo Terminal-Bench 2.1, donde cae 5 puntos. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atencion completa y atencion lineal (hibrida) |
| Parametros totales | 35.000 millones (35B), segun el nombre del modelo base |
| Parametros activos | 3.000 millones (3B), segun el nombre del modelo base |
| Longitud de contexto | 131.072 tokens en la configuracion de referencia; hasta 524.288 tokens en el perfil 32GB_5090 |
| Tipos de cuantizacion | NVFP4 (4 bits) para expertos enrutados; BF16 para el resto de modulos; FP8 E4M3 para embeddings n-grama y cache KV |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | flare_nvfp4 (formato propietario de Hyperflare); tambien se publican variantes EXL3 y GGUF dinamico segun la model card |
| Tamano en VRAM | 25,95 GiB (pesos 20,145 GiB + drafter 2,212 GiB + CUDA Graphs 1,43 GiB + KV/estado) |
| Bits por peso efectivos | 5,27 bpw |
| Calibracion | local_hessian, 2048 muestras a 8192 tokens, enrutamiento MoE natural |
| Cache KV | fp8_e4m3 a 131.072 tokens (1,25 GiB KV + 0,0604 GiB estado recurrente) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture of Experts con atencion hibrida: combina capas de atencion completa (full_attention) con capas de atencion lineal (linear_attention), lo que reduce el coste computacional en contextos largos. Incluye ademas un modulo de prediccion multi-token (MTP) que actua como drafter para decodificacion especulativa, un codificador de vision (vision_encoder) y un modulo de embeddings n-grama (ple_ngram) que se almacena en NVMe/SSD en lugar de VRAM.

La cuantizacion aplicada por quant-factory sigue una receta selectiva: solo los expertos enrutados (*.mlp.experts*) se cuantizan a NVFP4 con grupo de 16 y escalas CSF; el resto de modulos (expertos compartidos, MLP denso, atencion completa, atencion lineal, embeddings, lm_head, vision encoder, MTP, normas y routers) permanecen en BF16. Esta decision preserva la precision de los componentes criticos para el enrutamiento y la atencion, mientras comprime la parte dominante del peso. La calibracion se realizo con el metodo local_hessian sobre 2048 muestras de 8192 tokens respetando el enrutamiento MoE natural.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, ya que la model card de esta cuantizacion no los detalla.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) verificado en los harnesses de prueba.
- Generacion y edicion de codigo, con soporte de terminal y ejecucion de comandos en sandbox (Terminal-Bench 2.1 evaluado con sandbox runsc).
- Tool calling y function calling en los protocolos OpenAI Chat, OpenAI Responses y Anthropic Messages, con parsers recomendados `--tool-call-parser qwen4` y `--reasoning-parser qwen4`.
- Uso agente en CLI: compatibilidad verificada con claude, codex, opencode, omp, pi y agy.
- Razonamiento matematico (GSM8K) y cientifico (GPQA Diamond).
- Seguimiento de instrucciones complejas (IFBench).
- Contexto largo de hasta 524.288 tokens en el perfil 32GB_5090 (evaluado en AA-LCR a 32k).
- Capacidad de vision heredada del modelo base (vision_encoder en BF16), aunque no se detallan benchmarks de vision en la informacion disponible.
- Decodificacion especulativa integrada mediante el drafter MTP (2,212 GiB en VRAM).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en terminal: el modelo puede ejecutar tareas de edicion y ejecucion de comandos en sandbox (runsc) con tool calling verificado en protocolos OpenAI y Anthropic, integrándose en harnesses CLI como codex u opencode para automatizar refactorizaciones y depuracion.
- Atencion al cliente con contexto largo: con hasta 524.288 tokens de ventana y cache KV en FP8, puede mantener conversaciones multi-turno con historiales extensos, documentacion de producto y registros de tickets sin perder el hilo.
- Analisis de repositorios completos: la ventana de 512k tokens permite cargar arboles de codigo enteros y realizar preguntas sobre arquitectura, dependencias o cambios, con una caida de solo 0,7 puntos en AA-LCR respecto al BF16.
- Razonamiento matematico y cientifico en produccion: con 94,00 % en GSM8K y 67,90 % en GPQA Diamond (deltas de -0,5 puntos frente al BF16), es adecuado para pipelines de resolucion de problemas cuantitativos y verificacion cientifica.
- Agentes autonomos multi-paso: la combinacion de tool calling, modo de pensamiento limpio (thinking clean) y finish reason correcto en todos los harnesses probados lo hace apto para bucles de planificacion-ejecucion en entornos controlados.
- Despliegue en estacion de trabajo con RTX 5090: al ocupar 25,95 GiB, cabe en una unica GPU de 32 GB con CUDA Graphs activados, lo que permite inferencia local de un MoE de 35B sin infraestructura de servidor.
- Evaluacion de fidelidad de cuantizacion: los datos de KLD por token y PPL pareados con BF16 sirven como referencia para validar recetas de cuantizacion en proyectos de investigacion.

## Benchmarks y rendimiento

Resultados pareados BF16 de referencia frente a la variante cuantizada (cache KV fp8_e4m3, contexto 131.072):

| Benchmark | Subconjunto | BF16 referencia | Cuantizado | Delta |
|---|---|---:|---:|---:|
| Terminal-Bench 2.1 | tb21_fast20 | 75,00 % | 70,00 % | -5,00 % |
| GSM8K | 200-det | 94,50 % | 94,00 % | -0,50 % |
| IFBench | full | 81,20 % | 80,50 % | -0,70 % |
| GPQA Diamond | full | 68,40 % | 67,90 % | -0,50 % |
| AA-LCR | long-ctx-32k | 73,10 % | 72,40 % | -0,70 % |

Metricas de fidelidad de cuantizacion (KLD de vocabulario completo, FP32/FP64):

| Formato | Cache KV | Contexto | KLD media (nats) | KLD mediana | P95 KLD | Top-1 agree | PPL (BF16 -> Quant) | VRAM (GiB) |
|---|---|---:|---:|---:|---:|---:|---|---:|
| flare_nvfp4 | fp8_e4m3 | 131.072 | 0,02407 | 0,02360 | 0,02983 | 78,91 % | 14,355 -> 15,309 | 25,95 |
| flare_nvfp4 | nvfp4 | 131.072 | 0,04474 | 0,04388 | 0,05530 | 74,22 % | 14,355 -> 15,859 | 25,60 |
| exl3 | fp8_e4m3 | 131.072 | 0,03108 | 0,03043 | 0,03852 | 77,34 % | 14,355 -> 15,501 | 28,54 |
| gguf_dynamic | fp8_e4m3 | 131.072 | 0,03108 | 0,03043 | 0,03852 | 77,34 % | 14,355 -> 15,501 | 22,48 |

Panel de aceptacion multi-arranque (5 boots): KLD media 0,024070, mediana 0,024070, desviacion tipica 0,000548, umbral < 0,06 superado.

## Requisitos de hardware

- VRAM estimada: 25,95 GiB para el perfil completo con cache KV FP8 a 131.072 tokens (pesos 20,145 GiB, drafter 2,212 GiB, CUDA Graphs 1,43 GiB, KV y estado 1,31 GiB).
- GPU objetivo declarada: RTX 5090 de 32 GB (tier 32GB_5090).
- Matriz de ajuste en 32 GB: 128k PASS, 256k PASS, 512k PASS, 1M NO; maximo comprimido 524.288 tokens.
- No cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) con esta configuracion; requeriria reducir contexto o prescindir del drafter.
- Opciones de despliegue: Hyperflare (comando `ignition export qwen4_moe --checkpoint ws6lou/Qwen4-35B-A3B-NVFP4-Flare --gpus 0`), ExLlamaV3 (variante EXL3) y llama.cpp (variante GGUF dinamico, 22,48 GiB de VRAM).
- Almacenamiento: el modulo ple_ngram (embeddings n-grama en FP8) reside en NVMe/SSD, por lo que se requiere disco local rapido.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ws6lou/Qwen4-35B-A3B-NVFP4-Flare (esta ficha) | 35B totales, 3B activos | hasta 524.288 tokens (32 GB) | KLD 0,02407; GSM8K 94,00 %; TB 2.1 70,00 % | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, 3B activos | no disponible | Referencia BF16: GSM8K 94,50 %; TB 2.1 75,00 % | Apache 2.0 | Hugging Face |
| Variante EXL3 de esta misma receta | 35B totales, 3B activos | 131.072 tokens | KLD 0,03108; VRAM 28,54 GiB | Apache 2.0 | Incluida en la publicacion |
| Variante GGUF dinamica de esta misma receta | 35B totales, 3B activos | 131.072 tokens | KLD 0,03108; VRAM 22,48 GiB | Apache 2.0 | Incluida en la publicacion |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida medible: KLD media de 0,02407 nats y caida de PPL de 14,355 a 15,309; el top-1 agreement es del 78,91 %, lo que implica divergencias en aproximadamente uno de cada cinco tokens respecto al BF16.
- Terminal-Bench 2.1 cae 5 puntos porcentuales (75,00 % a 70,00 %), la mayor degradacion observada; debe tenerse en cuenta en flujos agenticos de terminal.
- La cache KV en NVFP4 empeora la fidelidad (KLD 0,04474, top-1 74,22 %) frente a FP8 E4M3; se recomienda FP8 para produccion.
- El formato flare_nvfp4 es propietario de Hyperflare y requiere su runtime; no es portable a vLLM, TGI u otros servidores sin conversion.
- El modulo ple_ngram reside en NVMe/SSD, lo que introduce dependencia de disco y posible latencia adicional en el primer acceso.
- El contexto maximo de 524.288 tokens solo es viable en el perfil 32GB_5090; en GPUs de 24 GB habria que reducirlo.
- No se han publicado datos sobre sesgos, idiomas soportados ni comportamiento fuera de los benchmarks evaluados.
- La publicacion tiene 0 descargas y 0 likes, y fue creada en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente.
- Aunque la licencia del modelo base es Apache 2.0, conviene verificar las condiciones de uso del runtime Hyperflare para despliegue comercial.

## Enlaces

- Hugging Face: https://huggingface.co/ws6lou/Qwen4-35B-A3B-NVFP4-Flare
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
