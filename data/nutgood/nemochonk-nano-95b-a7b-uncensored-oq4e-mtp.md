# nutgood/NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp es una cuantizacion MLX en formato oQ4e de OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, a su vez una version abliterada (sin mecanismos de rechazo) de mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview). Se trata de un modelo multimodal de tipo mixtura de expertos (MoE) con 95.2B parametros totales, 6.7B activos, entrada de texto e imagen y una ventana de contexto de hasta 1M tokens.

La relevancia de esta ficha reside en que permite ejecutar en hardware Apple Silicon (via MLX y oMLX) un modelo de casi 95B parametros con cuantizacion mixta que mantiene los expertos enrutados en su formato nativo MXFP4, incluye el codificador de vision y la cabeza MTP para decodificacion especulativa, y elimina los rechazos del checkpoint original. El checkpoint completo ocupa 58.5 GB en disco con un promedio efectivo de 4.667 bits por peso.

El modelo esta orientado a desarrolladores e investigadores que necesitan un modelo multimodal de gran tamano con razonamiento configurable (`reasoning_effort` en niveles low, high y max) en entornos locales de Apple Silicon, aceptando la licencia Mistral 5 Ecosystem Open-Weight y las implicaciones de una version abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE) multimodal, familia Mistral 5 (etiqueta `mistral_large5`), con cabecera MTP para decodificacion especulativa |
| Parametros totales | 95.2B (modelo base). El checkpoint cuantizado declara 100.162B de peso logico incluyendo vision (1.670B) y cabeza MTP (3.300B) |
| Parametros activos | 6.7B (segun model card del base) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | oQ4e (oQ) con distribucion mixta: MXFP4 grupo 32 (93.264%), affine 8-bit grupo 64 (4.989%), BF16 (1.747%), FP32 (0.000%). Promedio 4.667 bits/peso |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`, `license_name: mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | safetensors (formato MLX), cuantizacion oQ4e; runtime MLX |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview, un modelo de tipo MoE con 95.2B parametros totales y 6.7B activos, con capacidad multimodal (entrada de texto e imagen) y ventana de contexto de 1M tokens. Sobre el se ha aplicado una abliteration para eliminar los rechazos, produciendo la variante OpenUncensored. De ese checkpoint se genera esta cuantizacion MLX oQ4e realizada con oMLX v0.8.9 a partir de los ficheros de publicacion (`consolidated-*.safetensors`, `params.json`, `tekken.json`) y con calibracion de imatrix de 128 muestras.

La cuantizacion conserva los expertos enrutados en el formato nativo MXFP4 de la publicacion y aplica affine 8-bit a una fraccion menor de pesos (4.989%) y BF16 a otra fraccion (1.747%). El paquete de cuantizacion incluye tres componentes: el modelo de lenguaje (95.192B pesos logicos, 49.623 GiB), el codificador de vision (1.670B, 3.110 GiB) y la cabeza MTP (3.300B, 1.690 GiB). La presencia del encabezado MTP habilita decodificacion especulativa en oMLX. No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (niveles low, high y max), con parseo de razonamiento en oMLX.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Decodificacion especulativa via cabeza MTP, con un 59% aproximado de aceptacion de borradores y unos 100 tokens/s en un M5 Ultra segun el autor.
- Conversacion multi-turno y contexto muy largo (hasta 1M tokens).
- Soporte multilingue en 12 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso, chino, arabe e hindi.
- Respuestas sin rechazos por politicas de seguridad (abliterated), incluyendo peticiones que el Preview oQ4e original rechaza.
- Muestreo recomendado por Mistral: `temperature=1.0`, `top_p=1.1`, `min_p=0.005`.

## Casos de uso

- Analisis de documentos extensos con imagenes: gracias a los 1M tokens de contexto, el modelo puede procesar libros completos, expedientes o informes con capturas y tablas integradas en una sola pasada, algo inviable en modelos con ventanas de 32k o 128k.
- Asistente local en Mac con razonamiento controlado: mediante `reasoning_effort` en niveles low, high y max se puede ajustar el coste de inferencia segun la tarea (low para consultas rapidas, max para problemas complejos) en equipos Apple Silicon con oMLX.
- Atencion al cliente multilingue: el soporte de 12 idiomas permite atender conversaciones en espanol, frances, aleman, portugues, japones, coreano, ruso, chino, arabe e hindi sin modelos separados por idioma.
- Investigacion sobre modelos sin alineamiento de rechazo: util para estudiar comportamiento, sesgos y utilidad en escenarios de investigacion de seguridad y red teaming, dado que se eliminan los rechazos por politica.
- Generacion de codigo asistida por imagen: el codificador de vision permite razonar sobre diagramas, capturas de pantalla de errores o interfaces maquetadas y producir codigo en la conversacion.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP en oMLX acelera la generacion hasta unos 100 tok/s en M5 Ultra, lo que reduce la latencia en bucles multi-paso de agentes locales.
- Traduccion y resumen de contenido mixto: imagenes y texto combinados, por ejemplo documentos escaneados con tablas, usando el contexto largo para mantener consistencia terminologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento indicados por el autor son los de inferencia en oMLX 0.8.9: aproximadamente un 59% de aceptacion de borradores en decodificacion especulativa MTP y unos 100 tokens/s en un M5 Ultra, igual que la version `mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp`.

## Requisitos de hardware

- Tamano en disco del checkpoint: 58.436 GB / 54.423 GiB (tabla del autor). El tamano reportado del repositorio en Hugging Face es 58.5 GB.
- Peso de inferencia estimado: al menos los 54.4 GiB de tensores en memoria, sin contar KV cache ni overcommit de contexto. No se dispone de una cifra de VRAM recomendada publicada; el modelo esta pensado para memoria unificada de Apple Silicon mediante MLX.
- Hardware Apple Silicon: el autor reporta unos 100 tokens/s en un M5 Ultra. No se indican requisitos minimos de RAM publicados; un unico modelo de este tamano excede lo comunmente disponible en equipos con menos de 64 GB de memoria unificada. No disponible un dato oficial de RAM minima.
- GPU NVIDIA/AMD: el repositorio solo esta en formato MLX (safetensors MLX), no se ha publicado version GGUF ni soporte oficial en vLLM, llama.cpp, Ollama, TGI ni similares.
- Runtime obligatorio: oMLX v0.8.6 o superior (el propio autor informa que versiones anteriores no pueden cargarlo); el checkpoint fue probado en oMLX 0.8.9.
- Decodificacion especulativa: opcional, habilitada por la cabeza MTP incluida en el checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nutgood/NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp | 95.2B / 6.7B (checkpoint 100.162B con vision y MTP) | 1M tokens | Texto + imagen | Mistral 5 Ecosystem Open-Weight | Solo MLX/oQ4e, autor nutgood |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95.2B / 6.7B | 1M tokens | Texto + imagen | no disponible en la informacion | Checkpoint completo, autor de la base abliterated |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95.2B / 6.7B | 1M tokens | Texto + imagen | no disponible en la informacion | Checkpoint oficial Mistral 5 Nano Preview |
| mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 95.2B / 6.7B (formato oQ4e) | 1M tokens | Texto + imagen | no disponible en la informacion | Build MLX oQ4e con MTP, version alineada (con rechazos) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Version abliterated (sin rechazos): el modelo responde a peticiones que el Preview original rechaza, lo que implica un riesgo elevado de generar contenido inapropiado, nocivo o sensible a politicas de seguridad. No es apto para productos de cara al usuario sin filtros externos.
- Riesgo de alucinacion: al igual que otros modelos MoE grandes de contexto largo, no hay datos de evaluacion publicados que avalen su precision factual en tareas especificas.
- Contexto 1M tokens: no se publican pruebas de recuperacion en toda la ventana; el rendimiento en extremos del contexto no esta documentado.
- Limitaciones de plataforma: requiere oMLX v0.8.6 o superior y formato MLX; sin ruta oficial para vLLM, llama.cpp ni GPU NVIDIA.
- Licencia Mistral 5 Ecosystem Open-Weight: incluye condiciones de uso (ver `LICENSE.md`); no es una licencia open source generica. Conviene revisar los terminos antes de uso comercial.
- El repositorio original tiene 0 descargas y 0 likes en el momento de la consulta y se creo y actualizo el mismo dia (2026-12-29), por lo que no hay evidencia de comunidad ni de validacion externa.
- La cuantizacion reduce precision en un 4.989% de los pesos (affine 8-bit) y un 1.747% (BF16) mientras mantiene los expertos en MXFP4; puede haber degradacion frente al checkpoint BF16 original no medida en la informacion disponible.
- Advertencia de conteo de parametros: los tamanos declarados no estan verificados por la plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/nutgood/NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original Mistral 5 Nano Preview: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build MLX de referencia: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
