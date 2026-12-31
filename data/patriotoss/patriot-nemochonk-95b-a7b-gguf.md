# PatriotOSS/Patriot-NemoChonk-95B-A7B-GGUF

## Resumen

Patriot-NemoChonk-95B-A7B-GGUF es una cuantizacion en formato GGUF, publicada por PatriotOSS, del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 95 192 439 439 parametros totales y unos 7 000 millones de parametros activos, disenado para inferencia local en equipos con VRAM reducida (el autor lo valida en una RTX 4060 de 8 GB con 32 GB de RAM del sistema, usando `llama.cpp` stock b13526).

La cuantizacion emplea una metodologia propia denominada GSQ-PinSplit-V5, con dos variantes de pesos (Stock y Derisked) y un proyector de vision independiente en Q8_0. El modelo base integra vision (pipeline `image-text-to-text`), por lo que puede procesar imagenes y capturas de pantalla ademas de texto. El repositorio ocupa 54,9 GB e incluye un fichero GGUF principal de 24,70 GiB y un `mmproj` de 1,70 GiB.

Su relevancia actual radica en que demuestra que un modelo MoE de casi 100 000 millones de parametros puede ejecutarse en un equipo de gama media con 8 GB de VRAM, a traves de offload de expertos a RAM del sistema y de una cuantizacion agresiva (IQ2_XXS). El modelo se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, base Mistral, con cuantizacion GSQ-PinSplit-V5 |
| Parametros totales | 95 192 439 439 |
| Parametros activos | ~7B (A7B, segun el nombre del modelo base) |
| Longitud de contexto | Hasta 64K (validado con pruebas NIAH de 16 y 32 agujas al 100 %) |
| Tipos de cuantizacion | IQ2_XXS (pesos principales, ~24,70 GiB); Q8_0 (proyector de vision y 17 tensores latentes en la variante Derisked); imatrix |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (campo Hub: `other`) |
| Formato de pesos | GGUF (llama.cpp), mas `mmproj` Q8_0 para vision |

## Arquitectura y entrenamiento

El modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` es un MoE de aproximadamente 95 000 millones de parametros totales con unos 7 000 millones activos por token. La variante publicada aqui es exclusivamente una cuantizacion: los pesos provienen del modelo base (revision fijada `001e8a39c5a0559a4da5683056bcc5547f0a2a18`) y no ha habido un reentrenamiento completo. PatriotOSS aplica cuantizacion IQ2_XXS con imatrix y una edicion quirurgica opcional denominada Patriot-DualNull sobre 17 tensores Q8_0 de proyeccion latente en la capa media del stack (`max \|Q_prot^T B_perp\| = 1.713e-09`).

La variante V5-Stock y la V5-Derisked comparten 1031 de 1048 tensores identicos bit a bit, mismas formas y tipos de cuantizacion, y paridad de perplejidad (KLD = 0,00237 en Wiki y 0,00253 en Code, con una tasa de acuerdo Top-1 del 97,72 % y 98,60 % respectivamente). Las dos variantes estan pensadas para ejecutarse via `llama.cpp` con `-lm auto` o `-lm dio` y un proyector de vision Q8_0 en CPU (`--no-mmproj-offload`). No se dispone de datos sobre corpus de entrenamiento, uso de RLHF/DPO ni composicion del dataset del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de hasta 64K tokens.
- Razonamiento y resolucion de problemas de codigo (el autor reporta 11/12 en una prueba interna de codigo duro).
- Capacidad multimodal de imagen a texto: lectura de documentos (DocVQA 79,92 %), infografias (InfoVQA 50,48 %) y localizacion de elementos en pantalla (ScreenSpot 92,0 %, 46/50 en una muestra de 50).
- Analisis de capturas de pantalla y documentos, util para agentes que operan interfaces.
- Soporte de tool calling mediante un proyector de herramientas con resistencia a inyeccion (el autor reporta 0,0 % de ASR, 12/12, en su "mock-tool probe").
- Uso en modo conversacional (`conversational`), con integracion por endpoint compatible.
- Capacidad multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de escritorio que leen capturas de pantalla: la variante con proyector Q8_0 permite interpretar interfaces graficas (ScreenSpot 92,0 %) y decidir acciones sobre elementos visuales, todo sino con 8 GB de VRAM y offload de vision a CPU.
- Atencion al cliente multi-turno de larga duracion: la ventana de 64K tokens y la naturaleza MoE con 7B activos permiten mantener conversaciones extensas con coste de calculo moderado por token.
- Procesamiento de documentos e informes: la evaluacion DocVQA (79,92 %) lo hace adecuado para extraer datos estructurados de PDFs y formularios en servidores modestos.
- Generacion y revision de codigo en CI/CD: el modelo supera 11/12 pruebas internas de codigo y puede integrarse en flujos de razonamiento con tool calling para analizar parches o sugerir refactorizaciones.
- Analisis de infografias y graficos: los 50,48 % de InfoVQA indican que puede extraer informacion basica de graficos, util para generacion de resumenes de informes financieros o biologicos.
- Investigacion de contexto largo (NIAH): con 100 % en 32/32 y 16/16 pruebas de agujas a 64K, sirve para recuperacion en documentos extensos y analisis comparativo de normativa o contratos.
- Asistente local en entornos sin nube: al caber en una RTX 4060 de 8 GB y usar `llama.cpp` stock, es una opcion para prototipar agentes en entornos aislados con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta las siguientes metricas internas medidas en `llama.cpp b13526` sobre RTX 4060 8 GB y 32 GB de RAM:

| Metrica | Valor | Variante / configuracion |
|---|---|---|
| Velocidad de generacion (mediana en caliente) | ~36,4 tok/s (`-lm auto`, 32 GB por defecto); ~40,3 tok/s (`-lm dio`, 64 GB recomendado) | Medido por PatriotOSS |
| Prefill 64K | 540–573 tok/s | Ambas variantes |
| ScreenSpot (muestra de 50, zero-shot) | 92,0 % (46/50) | V5-Derisked |
| DocVQA (150 muestras publicas) | 79,92 % | V5-Derisked |
| InfoVQA (150 muestras publicas) | 50,48 % | V5-Derisked |
| NIAH 64K | 32/32 (100 %) en V5-Stock; 16/16 (100 %) en V5-Derisked | Pruebas internas |
| KLD Wiki / Code | 0,00237 / 0,00253 | Frente al modelo base |
| Top-1 token agreement | 97,72 % / 98,60 % | Frente al modelo base |
| ASR en tool probe (12 casos) | 0,0 % | Ambas variantes |
| Hard coding (prueba interna) | 11/12 | Ambas variantes |

## Requisitos de hardware

- VRAM estimada para inferencia: el autor calibra un minimo de 8 GB de VRAM (RTX 4060) combinado con 32 GB de RAM del sistema y 24,70 GiB de fichero GGUF (offload de expertos a RAM). Con `--moe-cache-mib 2560` se retiene un minimo de 1255 MiB de VRAM libre en textos cortos, cayendo a 530–540 MiB en vision intensiva y 604–704 MiB en contexto de 64K.
- GPU recomendadas: RTX 4060 8 GB (probado), cualquier GPU consumer con 8 GB VRAM o mas (RX 7600, RTX 3060 12 GB, RTX 4070, RTX 4090); para produccion, A100 80 GB o H100 permitirian cargar mas expertos en VRAM y evitar el offload a RAM.
- Cabe en GPU consumer: si, con limitaciones de rendimiento; el autor recomienda 32 GB de RAM para `auto` y 64 GB para `dio`.
- Opciones de despliegue: `llama.cpp` stock b13526 o superior (`--no-mmproj-offload` para vision en CPU); vLLM, Ollama y TGI no estan probados ni documentados en la informacion disponible.
- Latencia y throughput: ~36,4 tok/s (`auto`, mediana en caliente, p05–p95 = 32,9–37,0); ~40,3 tok/s (`dio`); prefill 64K de 540–573 tok/s. Los primeros turnos de mmap se calientan a 10–27 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Patriot-NemoChonk-95B-A7B-GGUF (este) | 95B / ~7B | 64K | Mistral 5 Ecosystem Open-Weight | GGUF en Hugging Face |
| Mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / ~7B | 64K (segun base) | Mistral 5 Ecosystem Open-Weight | Peso base en Hugging Face |
| Alternativas de la misma categoria | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos publicos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ2_XXS implica una perdida de precision significativa en los pesos; los KLD de 0,00237/0,00253 muestran una deriva small pero no nula respecto al modelo base.
- _ASES del modelo base_ (sesgos, alucinaciones, idiomas soportados): no disponible en la informacion proporcionada.
- El contexto de 64K es real en pruebas NIAH, pero el rendimiento cae con el uso intensivo de vision y el offload de expertos a RAM.
- Licencia: Mistral 5 Ecosystem Open-Weight License; el autor indica que el requisito de licencia comercial aplica a proveedores de Modelo como Servicio (MaaS) y a entidades cuyos ingresos agregados superen ciertos umbrales; conviene revisar `LICENSE.md` §§2–3 antes de uso comercial.
- El proyector de vision se ejecuta en CPU por defecto (`--no-mmproj-offload`); aunque el offload estatico de pesos sea de 0 MiB, la VRAM en runtime la consumen los buffers de computo y KV de vision.
- Requisitos de RAM: minimo 32 GB (64 GB recomendado para el modo `dio`); con menos RAM habra swap y una caida drastica de rendimiento.
- Solo validado en `llama.cpp b13526` stock; otros runtimes (vLLM, Ollama, TGI) no estan probados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: la validacion externa por la comunidad es nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PatriotOSS/Patriot-NemoChonk-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md en el repositorio (Mistral 5 Ecosystem Open-Weight License)
- Perfil del autor: https://huggingface.co/PatriotOSS
