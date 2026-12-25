# wallawalla47/Ornith-1.5-122B-UNCENSORED-NVFP4-Infernix

## Resumen

Ornith-1.5-122B-UNCENSORED-NVFP4-Infernix es un artefacto cuantizado preparado por el usuario wallawalla47 para el motor de inferencia [Infernix](https://github.com/Wallawalla47/Infernix), un runtime en C++/CUDA que permite ejecutar modelos MoE de gran tamanio con expertos residiendo en RAM anfitriona y una cache VRAM. El modelo subyacente es una exportacion NVFP4 con los rechazos eliminados (abliterated) de Ornith-1.5-122B, un modelo de arquitectura `Qwen3_5MoeForCausalLM` con geometria Qwen3.5-122B-A10B (48 capas, hidden size 3072, 256 expertos enrutados por capa, top-8).

La propuesta principal de este artefacto es permitir la inferencia de un MoE de 122B parametros con aproximadamente 12288 expertos enrutados (60,75 GiB) sobre **una unica RTX 5090 de 32 GB**, colocando los expertos en RAM anfitriona paginada, manteniendo una cache VRAM de los expertos calientes y computando en CPU parte de los "misses" mientras la GPU lee el resto por PCIe. Es relevante como prueba de concepto de ejecucion local de modelos masivos en hardware consumer Blackwell (`sm_120a`) y como ejemplo de pipeline de cuantizacion NVFP4 con verificacion bit-exacta.

El paquete incluye tambien el drafter MTP del modelo, el drafter DFlash2 de Inco AI, la torre de vision y una cabeza de propuesta Q4 para `--lm-head-draft`, lo que lo convierte en un checkpoint multimodal (image-text-to-text) conversacional ejecutable con decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Qwen3_5MoeForCausalLM`), geometria Qwen3.5-122B-A10B: 48 capas, hidden size 3072, 256 expertos enrutados por capa, top-8; incluye capas GDN, torre de vision y cabezas MTP/DFlash2 |
| Parametros totales | 122B (geometria nominal); 12.288 expertos enrutados ocupan 60,75 GiB |
| Parametros activos | No disponible (top-8 de 256 expertos por capa; el nombre de geometria sugiere ~10B activos, no confirmado explicitamente en la model card) |
| Longitud de contexto | 262.144 tokens en configuracion de servidor recomendada (`--max-context 262144`); solo los primeros 32.768 tokens de KV se mantienen al arranque |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 E4M3 con una escala FP32 por fila (proyecciones de atencion, GDN, output, expertos compartidos y head), router/norms/embeddings/torre de vision bit-exactos al checkpoint; drafters MTP y DFlash2 requantizados a Q4/Q8; cabeza de propuesta Q4 de 131.072 filas |
| Idiomas soportados | No disponible (la metadata de idiomas no esta publicada en la ficha de Hugging Face) |
| Licencia | MIT |
| Formato de pesos | Formato propietario `.infernix` en tres partes (`00001-of-00003` a `00003-of-00003`), ~75,9 GB en total |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture-of-Experts con 48 capas, hidden size de 3072 y 256 expertos enrutados por capa con activacion top-8, sumando 12.288 expertos enrutados (60,75 GiB) y una cabeza con 131.072 filas. Ademas de la ruta MoE, el modelo incluye capas GDN (recurrentes/gated), torre de vision (entrada multimodal image-text-to-text), un drafter MTP propio y el drafter DFlash2 externo de Inco AI para decodificacion especulativa. El checkpoint es una exportacion "uncensored" (abliterated) de Ornith-1.5-122B: la model card advierte que responde a peticiones que el modelo base rechaza, incluidas daninhas.

El proceso de conversion usa la receta `qwen3_5_moe_nvfp4_modelopt` de Infernix y fue verificado con `python -m tools.convert.verify_qwen3_5`, que comparo 12.288 registros de expertos y 1.322 tensores sin discrepancias. Son bit-exactos al checkpoint los expertos enrutados (palabras NVFP4, escalas de bloque y multiplicadores), las proyecciones FP8 E4M3 (atencion, GDN, output, expertos compartidos y head), el router, las normas, los embeddings y la torre de vision. Solo los drafters se requantizaron: 777 tensores MTP a Q4/Q8 y 55 tensores DFlash2 a Q4/Q8, mas la cabeza de propuesta Q4. En aritmetica, el checkpoint original cuantiza activaciones por token en tiempo de ejecucion (`FP8_PER_CHANNEL_PER_TOKEN`); Infernix ejecuta las proyecciones de atencion y GDN con activaciones de 8 bits por token en prefill y de 16 bits en decode, y los expertos compartidos y la cabeza con activaciones de 16 bits. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de contexto de hasta 262.144 tokens en servidor.
- Razonamiento con dos modos de "thinking"; la card recomienda los mismos hiperparametros de muestreo en ambos: temperature 0.6, top-p 0.95, top-k 20, min-p 0, presence penalty 0.
- Entrada multimodal image-text-to-text mediante torre de vision incluida en el artefacto.
- Decodificacion especulativa con dos drafters: MTP (recomendado, `--spec mtp --draft-tokens auto`, con ganancia declarada del +18 % en decode greedy y +7,5 % con el muestreo recomendado) y DFlash2 (`--spec dflash2`).
- Modos de ejecucion deterministas: `--reproducible` (ruta bit-exacta) y `--lossless` (redondeo correcto).
- Servidor de inferencia (`infernix-serve`) con concurrencia (`--max-concurrency 2`), cache de prefijo en RAM (`--host-context-mib 4096`) y KV int8 (`--kv-dtype int8`).
- Comportamiento sin rechazos (abliteracion), lo que permite respuestas que el modelo base declina.

## Casos de uso

- Inferencia local de un MoE de 122B en una sola GPU consumer: con Infernix y una RTX 5090 (32 GB) mas ~70 GiB de RAM anfitriona, es viable ejecutar el modelo en un equipo de escritorio, algo inviable con un runtime convencional que exige los pesos completos en VRAM.
- Desarrollo y evaluacion de pipelines de cuantizacion NVFP4: el paquete incluye `conversion.json` con el informe de conversion por objeto y una verificacion bit-exacta reproducible (`--reproducible`), util para validar recetas `qwen3_5_moe_nvfp4_modelopt` frente al checkpoint.
- Asistentes conversacionales con contexto muy largo: la configuracion de servidor recomienda `--max-context 262144` con KV int8 y cache de prefijo de 4 GiB, adecuada para conversaciones de muchas vueltas o analisis de documentos extensos.
- Aplicaciones multimodales image-text-to-text: la torre de vision integrada permite tareas de descripcion de imagenes, preguntas sobre imagenes o extraccion de informacion en un flujo conversacional.
- Investigacion sobre decodificacion especulativa en hardware Blackwell: el artefacto permite comparar empiriamente MTP frente a DFlash2 con `--spec mtp` y `--spec dflash2` y diferentes valores de `--draft-tokens`.
- Servicios internos de generacion con requisitos de control de seguridad propios: al ser un modelo sin rechazos, es util como motor para pruebas de robustez, red-teaming o filtros de moderacion externos, siempre con controles de seguridad adicionales.
- Evaluacion de estrategias de gestion de memoria de expertos: `--expert-ram-mib` permite configurar el reparto entre RAM fijada y el nivel de disco (SSD expert tier), util para estudiar el rendimiento bajo distintos perfiles de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Solo se conocen datos de rendimiento relativos a la decodificacion especulativa: la model card indica una ganancia de +18 % en decode greedy y +7,5 % con el muestreo recomendado al usar `--spec mtp --draft-tokens auto`, sin cifras absolutas de tokens por segundo ni latencia.

## Requisitos de hardware

- GPU: RTX 5090 (32 GB) u otra GPU `sm_120a` con 32 GB de VRAM.
- RAM anfitriona: unos 70 GiB libres para el modo all-in-RAM; con menos, el ledger de RAM conserva tantos expertos como quepan y lee el resto desde el artefacto en disco (nivel SSD expert tier), ajustable con `--expert-ram-mib`. En Windows, la memoria paginada esta limitada al 80 % de la RAM.
- Disco: unos 76 GB para el artefacto en tres partes.
- Software: compilacion de Infernix desde `main` en el commit `20e3229a` o posterior.
- Opciones de despliegue: motor Infernix (`infernix` para CLI, `infernix-serve` para servidor). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI; de hecho, la metadata del repo marca `inference: false` y la libreria es `infernix`, por lo que no es directamente consumible por otros runtimes.
- Latencia y throughput: no disponibles en valores absolutos; solo las mejoras relativas de especulacion mencionadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Rendimiento comparado |
|---|---|---|---|---|---|
| Ornith-1.5-122B-UNCENSORED-NVFP4-Infernix (este) | 122B (MoE, top-8 de 256 expertos) | 262.144 tokens | MIT | `.infernix`, runtime Infernix sobre RTX 5090 | +18 % decode greedy con MTP frente a sin especulacion |
| dealignai/Ornith-1.5-122B-UNCENSORED-NVFP4 (modelo base de este artefacto) | 122B | No disponible | MIT (via repo Ornith) | NVFP4 para otro runtime; no disponible | No disponible |
| ornith-ai/Ornith-1.5-122B (original con rechazos) | 122B | No disponible | MIT (via LICENSE enlazada) | Checkpoint original | No disponible |
| incoai/Ornith-1.5-122B-DFlash2 (drafter) | No disponible (777 tensores MTP + 55 tensores DFlash2 en este paquete) | No disponible | Apache-2.0 (segun `LICENSE-APACHE-2.0` incluido) | Drafter para especulacion | No disponible |

No se dispone de benchmarks comparativos publicados en la informacion disponible; las comparaciones de rendimiento con modelos de tamano similar no pueden realizarse con datos.

## Limitaciones y advertencias

- Modelo sin rechazos (abliterated): segun la propia model card, responde a solicitudes que el modelo base rechaza, incluidas peticiones daninhas. No debe desplegarse a usuarios finales sin controles de seguridad propios.
- La model card advierte de que el artefacto, la receta de conversion, el motor y gran parte de la documentacion fueron generados con IA ("hobby work") y es probable que no esten completos ni sean del todo exactos.
- Requiere el motor Infernix especifico; no es utilizable con vLLM, llama.cpp, Ollama, TGI u otros runtimes habituales, y el repo esta marcado `inference: false`.
- Al menos 70 GiB de RAM anfitriona para el modo all-in-RAM y ~76 GB de disco; en Windows el limite de memoria paginada (80 % de la RAM) puede forzar el uso del nivel SSD y degradar el rendimiento.
- Solo los primeros 32.768 tokens de KV se mantienen al arranque; los contextos mas largos toman su KV de la cache de expertos conforme crecen, con implicaciones de memoria y latencia no cuantificadas.
- Aritmetica distinta al checkpoint en decode (activaciones de 16 bits frente a cuantizacion por token de 8 bits del original), aunque la ruta bit-exacta `--reproducible` esta disponible.
- Idiomas soportados no publicados; no hay garantia documentada de calidad multilingue.
- Riesgo de alucinacion no evaluado: no se han publicado benchmarks ni evaluaciones de fiabilidad.
- Sesgos conocidos no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Ornith-1.5-122B-UNCENSORED-NVFP4-Infernix
- Modelo base cuantizado: https://huggingface.co/dealignai/Ornith-1.5-122B-UNCENSORED-NVFP4
- Modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Licencia del modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-122B/blob/main/LICENSE
- Drafter DFlash2: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Infernix Dynamic LoRA: https://github.com/Wallawalla47/Infernix/blob/d01979a
