# stealth-model/Qwen3.8-Flash-Next__Qwen4-news

## Resumen

Qwen3.8-Flash-Next__Qwen4-news es un repositorio de la organizacion stealth-model que actua como distribucion GGUF de dos modelos Qwen: por un lado, los pesos cuantizados de Qwen4-35B-A3B, el primer modelo Qwen 4 con pesos abiertos publicado por Alibaba el 4 de diciembre de 2026; por otro, Qwen3.8-Flash-Next, la vista previa anterior de la arquitectura Qwen 4. El repositorio se presenta como un paquete de noticias, linea temporal y ficheros listos para llama.cpp, con configuraciones para GPUs de 8 GB hasta Macs de 64 GB.

El modelo principal es un MoE de 35 000 millones de parametros totales con solo 3000 millones activos por token, lo que permite mantener la mayor parte de los expertos en RAM del sistema y aun asi obtener velocidad de decodificacion alta. Incorpora una tabla de n-gramas de 20 000 millones de parametros que llama.cpp lee bajo demanda desde el SSD, contexto nativo de 1 millon de tokens, entrada de imagen y video, y modos de razonamiento configurables (xhigh, high, low, off). La licencia es qwen-community-1.0, aunque la model card menciona Apache 2.0 para Qwen4-35B-A3B, lo que constituye una discrepancia relevante para uso comercial.

El interes actual es doble: por un lado, la aparicion del primer Qwen 4 abierto con vision y contexto de 1M; por otro, la existencia de este repositorio como punto de entrada practico para ejecucion local con llama.cpp, con cuantizaciones IQ3, IQ4, Q4, Q5 y Q8 ya validadas. La metadata de Hugging Face declara 176 943 899 520 parametros reales en safetensors, cifra que no coincide con los 35B descritos en la model card y que probablemente refleja el total del repositorio (incluida la tabla n-gram), no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen 4), con tabla n-gram auxiliar de 20B y vision encoder |
| Parametros totales | 35B (Qwen4-35B-A3B); 176,9B declarados en safetensors del repo completo |
| Parametros activos | 3B por token |
| Longitud de contexto | 1 000 000 tokens nativo |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL, Q8_K_XL (y Q2_K_XL, IQ1_S mencionados como referencia) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (la model card menciona Apache 2.0 para Qwen4-35B-A3B) |
| Formato de pesos | GGUF (llama.cpp); mmproj Q4_K, Q5_K, Q6_K, Q8_0, F16 para vision |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) de 35B totales y 3B activos por token. Segun la model card, incorpora una tabla n-gram de 20B parametros que llama.cpp carga bajo demanda desde SSD, de modo que no consume VRAM y apenas RAM. El contexto nativo es de 1M tokens. Dispone de vision encoder separado en formato mmproj (Q4_K a F16), lo que habilita entrada de imagen y video. Los modos de razonamiento (xhigh, high, low, off) son configurables en tiempo de inferencia.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o tecnicas de RL. La unica informacion sobre calibracion de cuantizaciones procede de Unsloth, que midio divergencia KL media respecto a BF16 sobre 11 conjuntos de texto: IQ3_XXS 0,076; IQ4_XS 0,053; Q4_K_XL 0,038; Q5_K_XL 0,028; Q8_K_XL 0,017. Por debajo de IQ3_XXS la perdida crece con rapidez (Q2_K_XL 0,096; IQ1_S 0,301). El soporte en llama.cpp llega a partir del PR #33626 (build del 3 de diciembre de 2026 o posterior).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento con modos configurables: xhigh, high, low y desactivado.
- Entrada de imagen y video mediante proyector multimodal mmproj.
- Capacidades de codigo y matematicas (no se publican cifras concretas en la informacion disponible).
- Soporte de tool calling y function calling a traves de plantilla Jinja (`--jinja` en llama-server).
- Capacidad de agente y razonamiento multi-paso (implicita en los modos de pensamiento y en el contexto largo; no se detalla en la model card).
- Multilingue: no se especifican idiomas soportados.
- Compatible con endpoints (`endpoints_compatible` en los tags de Hugging Face).

## Casos de uso

- Asistente de codigo local en estaciones de trabajo: con IQ4_XS cabe en una RTX 4090 de 24 GB y permite autocompletado, refactorizacion y explicacion de repositorios completos gracias al contexto de 1M tokens.
- Analisis de documentos largos: contratos, expedientes o bases de codigo de cientos de miles de tokens se pueden procesar en una sola pasada sin chunking, lo que reduce perdida de contexto entre fragmentos.
- Atencion al cliente con historial extenso: el contexto de 1M tokens permite mantener conversaciones multi-sesion con memoria practicamente ilimitada, con tool calling para consultar sistemas internos.
- Procesamiento de video e imagen en local: con el proyector mmproj-Q8_0 (0,61 GB) se pueden describir escenas, extraer texto de capturas o resumir grabaciones sin enviar datos a la nube.
- Despliegue en hardware de consumo: en una GPU de 8-16 GB con 32 GB de RAM se ejecuta Q4_K_XL usando `--n-cpu-moe` para descargar expertos a CPU, lo que hace viable un MoE de 35B en equipos modestos.
- Razonamiento agentico con pasos multiples: los modos high y xhigh permiten tareas de planificacion y uso de herramientas en pipelines automatizados, con la posibilidad de bajar a "off" para reducir latencia.
- Inferencia en Mac y dispositivos tipo Strix Halo o DGX Spark: los ficheros IQ4_XS y Q5_K_XL estan pensados para Macs de 32-48 GB con memoria unificada, utiles para prototipado sin GPU dedicada.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B | Qwen3.8-27B | Qwen3.6-35B-A3B |
|---|---|---|---|
| StealthMark 1.9.2 (global) | 45,7 | 49,0 | 18,4 |
| StealthMark - inteligencia general | 41,6 | no disponible | no disponible |
| StealthMark - inteligencia visual | 55,6 | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar. Las cifras de StealthMark proceden del propio autor del repositorio (Stealth Models) y deben tomarse con cautela por posible conflicto de interes.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (en memoria, sin contar tabla n-gram): IQ3_XXS 17,2 GB; IQ4_XS 20,5 GB; Q4_K_XL 24,7 GB; Q5_K_XL 27,8 GB; Q8_K_XL 40,5 GB.
- Tamano de descarga: IQ3_XXS 28,7 GB; IQ4_XS 32,0 GB; Q4_K_XL 36,2 GB; Q5_K_XL 43,2 GB; Q8_K_XL 62,3 GB. La tabla n-gram ocupa 11,5 GB adicionales (21,8 GB en Q8_K_XL) y se lee desde SSD.
- Proyector de vision: 0,46 GB (Q4_K), 0,50 GB (Q5_K), 0,52 GB (Q6_K), 0,61 GB (Q8_0), 0,90 GB (F16).
- GPU recomendadas: RTX 3090, 4090 o RX 7900 XTX (24 GB) con IQ4_XS; RTX 5090 (32 GB) con Q5_K_XL; 48 GB o mas con Q8_K_XL.
- Cabe en GPU de consumo: si, desde 8 GB de VRAM con 32 GB de RAM usando Q4_K_XL y `--n-cpu-moe 38` a 128k de contexto (20,2 GB de RAM para expertos). En 16 GB de VRAM y 32 GB de RAM, `--n-cpu-moe 23` a 128k.
- Mac: 24 GB con IQ3_XXS; 32-36 GB con IQ4_XS; 48 GB con Q5_K_XL; 64 GB o mas con Q8_K_XL. En Macs con poca memoria unificada puede requerir `sudo sysctl iogpu.wired_limit_mb`.
- Opciones de despliegue: llama.cpp (llama-server) a partir del build del 3 de diciembre de 2026 (PR #33626). No se mencionan vLLM, TGI, Ollama ni otros motores en la informacion disponible.
- Parametros de muestreo recomendados: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`, con KV cache q8_0 (`-ctk q8_0 -ctv q8_0`) y `-fa on`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | StealthMark | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B | 3B | 1M | 45,7 | qwen-community-1.0 / Apache 2.0 (segun model card) | GGUF en este repo |
| Qwen3.8-27B | 27B | no disponible | no disponible | 49,0 | no disponible | no disponible |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | 18,4 | no disponible | no disponible |

La comparativa se limita a los modelos medidos por Stealth Models en su propio benchmark. No se dispone de datos frente a otros modelos abiertos de tamano similar (por ejemplo, familias Llama, Mistral o DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de licencia: los tags de Hugging Face indican `license:other` con `qwen-community-1.0`, mientras que la model card afirma Apache 2.0 para Qwen4-35B-A3B. Es imprescindible verificar la licencia real antes de uso comercial.
- Discrepancia de parametros: la metadata safetensors declara 176,9B parametros, muy por encima de los 35B descritos. Probablemente incluye la tabla n-gram y otros artefactos del repo, pero conviene no asumirlo sin verificacion.
- El repositorio mezcla dos modelos base (Qwen/Qwen4-35B-A3B y Qwen/Qwen3.8-Flash-Next), lo que puede generar confusion sobre que pesos se descargan en cada subcarpeta.
- Los benchmarks StealthMark los publica el propio distribuidor del modelo, no Alibaba; riesgo de sesgo de medicion.
- Requiere llama.cpp muy reciente (build posterior al 3 de diciembre de 2026); versiones anteriores no cargaran los pesos.
- El contexto de 1M tokens es nativo, pero la KV cache a esa longitud exige planificacion cuidadosa de memoria; la model card solo documenta configuraciones hasta 256k con `--n-cpu-moe`.
- No se especifican idiomas soportados, por lo que el rendimiento en castellano no esta garantizado.
- No hay informacion sobre sesgos, alineacion, RLHF ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La tabla n-gram depende de lectura desde SSD; en almacenamiento lento puede degradar la latencia.
- El uso de modos de razonamiento xhigh incrementa el consumo de tokens y la latencia; en produccion conviene medir el coste por consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/Qwen3.8-Flash-Next__Qwen4-news
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/stealth-model/Qwen4/blob/main/Qwen3.8-Flash-Next/LICENSE
- Resultados StealthMark de Qwen4-35B-A3B: https://stealthmodels.com/benchmarks/models/qwen4-35b-a3b
- Sitio del autor: https://stealthmodels.com
- PR de soporte Qwen 4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
