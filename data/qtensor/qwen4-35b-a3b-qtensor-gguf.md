# Qtensor/Qwen4-35B-A3B-qtensor-GGUF

## Resumen

Qwen4-35B-A3B-qtensor-GGUF es una cuantizacion experimental publicada por Qtensor del modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros nominales con aproximadamente 3.000 millones activos por token, segun la nomenclatura del propio identificador. La release esta disenada para caber en una GPU consumer de 16 GB bajo Windows WDDM mediante una combinacion de cuantizacion agresiva del trunk (2,69 bits por peso, esquema bautizado por el autor como All-256) y descarga de la tabla Engram y del proyector multimodal a RAM del sistema.

La innovacion principal de esta release no es el modelo en si, sino su metodologia de cuantizacion y verificacion: el autor aplica QTensor Role-Constrained Fisher-MILP con reglas por capa (pesos de salida en Q6_K, convoluciones PLE en BF16, embeddings de parches de vision en F32 sobre un mmproj Q8_0), prohibe buses de cuantizacion IQ2_XS, conserva intacta la cabeza MTP de decodificacion especulativa de blk.40 y no poda ningun experto. Ademas, acompaña los pesos con un certificado criptografico `.qcert` firmado con Ed25519 que permite verificar la integridad de cada shard, y publica metricas de calidad (KLD, top-1 agreement, tool calling) frente al modelo BF16 de referencia.

Es relevante para desarrolladores porque demuestra un caso extremo de despliegue local de un MoE de 35B con vision, tool calling y contexto de 32K en hardware de consumo, con trazabilidad forense de la degradacion introducida por la cuantizacion, algo poco habitual en el ecosistema GGUF. La contrapartida es que las metricas admitidas por el propio autor muestran una divergencia significativa respecto al original (KLD medio de 0,269 y top-1 agreement de 0,816), por lo que se trata de un artefacto para evaluacion, no de un reemplazo sin mas del modelo BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), basado en Qwen/Qwen4-35B-A3B; incluye cabeza MTP (multi-token prediction) para decodificacion especulativa y tabla Engram para contexto |
| Parametros totales | 35B nominales en el nombre del modelo; 20.480.458.752 parametros reportados en los metadatos del Hub |
| Parametros activos | ~3B (segun la nomenclatura A3B del modelo base; sin desglose detallado en la informacion disponible) |
| Longitud de contexto | 32.768 tokens verificados (KV cache en q8_0); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Trunk GGUF All-256 a 2,69 bits por peso (IQ2_XS prohibido, output.weight en Q6_K, ple_conv1d en BF16); tabla Engram por defecto en IQ4_NL y opcional en Q8_0; mmproj de vision en Q8_0 con v.patch_embd.weight en F32 |
| Idiomas soportados | No disponible (los idiomas no figuran en la model card ni en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), principalmente 2 shards default; vision via mmproj GGUF; certificado `.qcert` Ed25519 adjunto |

Otros datos de la release: tamano total del repositorio de 47,6 GB, fecha de creacion 28 de diciembre de 2026, 1 descarga y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un Mixture of Experts con la nomenclatura habitual de Qwen para expertos dispersos, en el que solo una fraccion de los parametros se activa por token. De la model card se deduce que la arquitectura incluye al menos tres componentes reseñables: una cabeza MTP en blk.40 que se conserva intacta y permite decodificacion especulativa (especulacion draft-mtp con hasta 2 tokens de draft, con una tasa de aceptacion medida del 85,19 %), una tabla Engram de embeddings de contexto largo almacenada en un segundo shard aparte, y una torre de vision exportada en un mmproj separado con embeddings de parches en F32 para preservar calidad visual.

El proceso de produccion no es un entrenamiento nuevo, sino una recuantizacion de los pesos BF16 originales del modelo base mediante el metodo propietario QTensor Role-Constrained Fisher-MILP. Un problema de optimizacion entera mixta (MILP) guia por bus de cuantizacion (256 niveles, de ahi el nombre All-256) con restricciones de rol por tensor: pesos criticos en precisiones mas altas (Q6_K para la proyeccion de salida, BF16 para ple_conv1d), IQ2_XS vetado, y cero poda de expertos. No hay informacion disponible sobre los datos de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se detalla la arquitectura concreta de los mecanismos de atencion o los parametros de la tabla Engram.

## Capacidades

- Generacion de texto en modo thinking y en modo no-thinking, con recomendaciones de muestreo distintas para cada uno (temperatura 1,0 y top-p 0,95 frente a temperatura 0,7 y top-p 0,80 con presence penalty de 1,5).
- Razonamiento y matematicas: 80/100 en MATH-500 con verificacion SymPy y 58/100 en modo estricto, en 100 problemas de niveles L3 a L5.
- Generacion de codigo: 49/50 en HumanEval (98,00 %, intervalo de Wilson al 95 % [89,50 %, 99,65 %]).
- Tool calling y function calling: 219/240 (91,25 %) en tool_calls_v1 completo sin thinking y 104/120 (86,67 %) en la variante estratificada con thinking.
- Comportamiento agentico y ejecucion multi-paso, con una reliavilidad pass^k medida en tres ensayos: pass^1 = 0,8333 y pass^3 = 0,8333 en targeted_edits_6, y pass^1 = 0,7333 y pass^2 = 0,6333 en tool_calls_hard20 (pass^3 no consta en la informacion proporcionada).
- Recuperacion en contexto largo: 10/10 en una prueba de retrieval fresco de 23,5K tokens con cache apagada dentro de una ventana de 32K.
- Capacidades de vision multimodal via mmproj Q8_0, con un filtro de vision parcial (2/3 en una prueba de cordura, sin NaNs).
- Decodificacion especulativa nativa con cabeza MTP intacta y aceptacion del 85,19 % con draft de 2.
- Soporte de plantilla Jinja y modo servidor de llama.cpp (--jinja, --fit, mmap y lazy mode).
- Capacidad multilingue: no disponible, los idiomas no estan declarados en la informacion proporcionada.

## Casos de uso

- Asistente de codigo con ejecucion de herramientas en local: el modelo supera el 91 % en tool_calls_v1 y alcanza 98 % en HumanEval, por lo que puede integrarse en un bucle agentico de edicion y ejecucion de codigo dentro de un IDE o CLI local sin depender de la nube, usando llama-server con plantilla Jinja.
- Atencion al cliente automatizada con contexto largo: la ventana verificada de 32K tokens y el 10/10 en retrieval de 23,5K permiten mantener historiales de conversacion extensos, fichas de cliente y politicas en un unico prompt servido desde un PC con GPU de 16 GB.
- Analisis documental con recuperacion por contexto: la tabla Engram almacenada en RAM (`--ple` opcional Q8_0) aloja memorias de contexto largo fuera de la VRAM y permite procesar documentos extensos con hasta 32K tokens sin ampliar el presupuesto grafico.
- Razonamiento matematico y verificacion de soluciones: el modo thinking con 80/100 en MATH-500 (SymPy) es adecuado para tutores, asistentes de ejercicios o pipelines que necesitan justificaciones paso a paso y verificacion simbolica.
- Inspeccion visual ligera en el dispositivo: el preset multimodal con el proyector en CPU (0,62-1,14 s por imagen y 15.517 MiB de pico) sirve para OCR, clasificacion de capturas o lectura de documentos escaneados en un entorno aislado sin salida de datos.
- Pruebas de fiabilidad de agentes y evaluacion de cuantizaciones: el `.qcert` firmado, el plan de cuantizacion (`plan.json`) y las metricas de KLD y top-1 agreement permiten usar el artefacto como banco de pruebas reproducible para comparar esquemas de compresion antes de llevar un modelo a produccion.
- Prototipado educativo de decodificacion especulativa: la cabeza MTP conservada y la opcion `--spec-type draft-mtp --spec-draft-n-max 2` con 258,85 tokens por segundo documentados son utiles para estudiar latencia y aceptacion de draft en MoE cuantizados.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre RTX 5080 de 16 GB con Windows WDDM en 648 llamadas reales:

| Suite | Modo | Resultado | IC Wilson 95 % | Bucles / NaN |
|---|---|---|---|---|
| tool_calls_v1 (240/240) | No thinking | 219/240 (91,25 %) | [86,99 %, 94,21 %] | 0 / 0 |
| tool_calls_v1 (120 estratificado) | Thinking | 104/120 (86,67 %) | [79,44 %, 91,62 %] | 0 / 0 |
| forensic_qa_v1 (45/45) | Thinking | 43/45 (95,56 %) | [85,17 %, 98,77 %] | 0 / 0 |
| MATH-500 (100, L3-L5) | Thinking | 80/100 SymPy / 58/100 estricto | [71,12 %, 86,66 %] | 0 / 0 |
| HumanEval (50) | Thinking | 49/50 (98,00 %) | [89,50 %, 99,65 %] | 0 / 0 |
| Retrieval 32K (23,5K ptok, cached=0) | No thinking | 10/10 (100,0 %) | [72,25 %, 100,0 %] | 0 / 0 |
| Estabilidad 5x 4K CoT (max_tokens=4096) | Thinking | 2/5 (40,0 %) | [11,76 %, 76,93 %] | 0 / 0 |
| Cordura de vision (--no-mmproj-offload) | No thinking | 2/3 (66,7 %) | [20,77 %, 93,85 %] | 0 / 0 |

Metricas de fidelidad frente al BF16 original obtenidas por el propio verificador `qtensor`:

| Metrica | Valor | Umbral policy default_agent | Umbral policy strict_enterprise |
|---|---|---|---|
| kld_mean | 0,268952 | max 0,05 (FALLA) | max 0,03 (FALLA) |
| top1_agreement | 0,81642 | min 0,9 (FALLA) | min 0,93 (FALLA) |
| token0_margin_min | 0,2782 | min 0,5 (FALLA) | min 0,7 (FALLA) |
| tool_calls_v1 wilson_95.lower | 0,869945 | min 0,9 (FALLA) | min 0,95 (FALLA) |
| forensic_qa_v1 wilson_95.lower | 0,851725 | no aplica | min 0,9 (FALLA) |

Rendimiento de inferencia publicado: 258,85 tokens por segundo con MTP-2 y ventana de 32.163 tokens llena, con un pico de 15.461 MiB de VRAM (517 MiB libres).

## Requisitos de hardware

- VRAM: aproximadamente 12,8 GiB para el trunk en GPU mas 10,73 GiB en RAM de sistema para la tabla Engram por defecto (IQ4_NL); pico medido de 15.461 MiB con 32K tokens y KV en q8_0. Con el proyector de vision en CPU se midio un pico de 15.517 MiB.
- RAM del sistema: minimo 32 GB segun el autor (pico de RSS medido de 26.756 MiB, unos 26,1 GiB); recomendado 48-64 GB o mas si se usa la tabla Engram Q8_0 opcional (20,266 GiB adicionales).
- GPU recomendadas: RTX 5080 de 16 GB verificada y citada como objetivo; cualquier GPU de 16 GB con soporte llama.cpp y WDDM deberia poder ejecutar el artefacto, aunque no hay mediciones publicadas para otras tarjetas. Para el modelo base BF16 completo harian falta aproximadamente 70 GB de VRAM, fuera del alcance de GPUs consumer.
- GPU consumer: si cabe en tarjetas de 16 GB (RTX 5080, con margen de unos 517 MiB a 32K); en tarjetas de 8-12 GB no hay datos que confirmen viabilidad.
- Opciones de despliegue: llama.cpp (binario >= bin_b13559) con `llama-server`; no se publican instrucciones para vLLM, TGI, Ollama ni otros motor es.
- Latencia y throughput: 258,85 tok/s en decodificacion con MTP-2 y 85,19 % de aceptacion de draft; codificacion de imagenes en CPU de 0,62 a 1,14 s por imagen; no hay medicion publicada de time-to-first-token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-qtensor-GGUF (este) | 35B nominales / 20,48B reportados Hub, ~3B activos | 32K verificados | 98 % HumanEval, 91,25 % tool_calls_v1, 80 % MATH-500 SymPy, KLD 0,269 frente a BF16 | Apache 2.0 | GGUF en Hugging Face (1 descarga) |
| Qwen/Qwen4-35B-A3B (original BF16) | 35B, ~3B activos | No disponible | Referencia de fidelidad; sus scores absolutos no constan en la informacion proporcionada | Apache 2.0 (heredada de la base) | Peso completo en Hugging Face |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | 35B, ~3B activos | No disponible | No disponible | Apache 2.0 | No disponible |

No hay en la informacion proporcionada datos de modelos comparables de otros laboratorios, como Llama o Gemma de tamano similar, asi que la comparativa se limita al modelo base y a cuantizaciones alternativas del mismo, sin cifras publicadas.

## Limitaciones y advertencias

- Degradacion medible frente al BF16: KLD media de 0,269, top-1 agreement de 0,816 y margen minimo del primer token de 0,278. La propia policy por defecto de `qtensor verify` devuelve exit 2 (POLICY_FAIL), de modo que el artefacto no pasa los umbrales del propio autor para uso agentico por defecto.
- Riesgo de alucinacion y perdida de coherencia: 2 de 5 cadenas de razonamiento de 4K no cerraron bajo el limite de 4096 tokens (40 %), y la prueba de vision solo acerto 2 de 3. Es esperable una tasa de fallo mayor en razonamiento largo que en el modelo de referencia.
- No hay poda de expertos, pero la cuantizacion a 2,69 bits por peso con 256 niveles cerca el limite practico de llama.cpp y exige llama.cpp >= bin_b13559 y el manejo correcto de `--ple` y `--load-mode mmap`. Un cliente o version distinta puede cargar silenciosamente una precision peor.
- Presion de RAM: se necesita un minimo de 32 GB; con la Engram en Q8_0 el uso de RAM puede superar los 45 GiB y, en maquinas de 32 GB con escritorio abierto, provocar swap.
- Requisitos de VRAM ajustados: con el pico de 15.517 MiB deja 461 MiB libres en una RTX 5080 de 16 GB; otras aplicaciones graficas o drivers distintos pueden hacer fallar la carga.
- Idiomas soportados no declarados en la release; no hay forma de verificar el soporte multilingue por debajo de la documentacion oficial del base.
- Licencia Apache 2.0 sin restriccion explicita de uso comercial, pero sin textos adicionales de NOTICE en la informacion consultada; conviene revisar el archivo NOTICE dentro del repositorio antes de distribuir.
- Advertencia de autor: la medicion de rendimiento se hizo en Windows bajo WDDM con una RTX 5080, y la latencia de vision depende de la CPU y no es transferible.
- Verificador `.qcert` con `pki-local`: la cadena de confianza es local del autor, no una autoridad publica estandarizada, por lo que la firma acredita integridad y autoría del propio Qtensor, no auditoria independiente.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Qtensor/Qwen4-35B-A3B-qtensor-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base citada en la card: c93e56b88723044caa5fb44d752795e41f7a0cc8
- Herramienta de verificacion: `qtensor verify` con certificado `Qwen4-35B-A3B-QTensor-16G.qcert` y clave `qtensor_release_pub.pem` (incluidos en el repositorio)
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
