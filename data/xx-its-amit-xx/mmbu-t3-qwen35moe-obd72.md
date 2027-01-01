# xX-its-amit-Xx/mmbu-t3-qwen35moe-obd72

## Resumen
mmbu-t3-qwen35moe-obd72 es un modelo vision-lenguaje de tipo mixture-of-experts publicado por el usuario xX-its-amit-Xx como participacion en el Track 3 (Domain Adaptation and Efficient Inference) del MMBU Challenge. Parte del modelo base Qwen/Qwen3.5-35B-A3B (licencia Apache-2.0) y aplica una poda a nivel de experto mediante Optimal Brain Damage: de los 256 expertos enrutados por capa del modelo original se conservan los 72 mas salientes, lo que reduce el total de pesos a 11.939.550.576 parametros (11,94 B) con 3,887 B parametros activos por token. El modelo es relevante porque demuestra un flujo completo de compresion y recuperacion de capacidad en un MoE multimodal para dominio biomedico con un presupuesto de computo muy reducido (una H200 durante unas 6 horas) y sin codigo personalizado.

Tras la poda, el autor recupera rendimiento con GRPO (reinforcement learning) usando un LoRA de rango 16 que posteriormente se fusiona en los pesos, de modo que el checkpoint final se carga con la clase estandar `AutoModelForImageTextToText` de `transformers` sin `trust_remote_code`. El entrenamiento y la evaluacion se centran en tareas medicas de dos pasadas (clasificacion de tareas sobre imagen y extraccion de contexto: dominio, modalidad, submodalidad, especimen, parte del cuerpo, tincion).

El modelo es una entrada de competicion con muy poca traccion en el Hub (2 descargas, 0 likes en la fecha de consulta), por lo que debe tratarse como un artefacto de investigacion reproducible mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) enrutada, vision tower + proyector + modelo de lenguaje; clase `qwen3_5_moe` de `transformers` |
| Parametros totales | 11.939.550.576 (11,94 B) |
| Parametros activos | 3,887 B por token (vision 0,447 B; embeddings 0,509 B; lm_head 0,509 B; atencion, normas, routers y expertos compartidos 1,416 B; expertos enrutados 1,007 B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor publica y evalua en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 23,9 GB) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen3.5 MoE con torre de vision: 72 expertos enrutados por capa (frente a los 256 del base Qwen/Qwen3.5-35B-A3B), router top-k de 8 sin cambios, expertos compartidos, atencion y normas. La poda se hizo a nivel de experto con saliencia de Optimal Brain Damage (0,5 x suma de F_ii * w_i^2, con Fisher diagonal calculado a partir de gradientes al cuadrado sobre el corpus de entrenamiento propio, nunca sobre el dev set publico); se conservaron los 72 expertos mas salientes por capa y se eliminaron las filas del router correspondientes a los expertos descartados.

La recuperacion de capacidad se realizo con GRPO: LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion y MLP del modelo de lenguaje (21,2 M parametros entrenables), 16 prompts por paso, 8 respuestas muestreadas por prompt, recompensa basada en coincidencia exacta o sinonimo/subtipo mas especifico frente a la etiqueta del dataset, mas terminos pequenos por formato JSON y contra respuestas ambiguas, con penalizacion KL de 0,04 respecto al modelo de partida y tasa de aprendizaje 2e-5. El reparto de prompts fue 80 % items de la tarea de Pass 1 y 20 % items de contexto de Pass 2, con un 15 % extra de items de texto de MedMCQA. Se ejecutaron 763 pasos en un presupuesto de unas 6 horas sobre una NVIDIA H200 (6 h 17 min en total, con rollouts mediante vLLM co-localizado) y despues se fusiono el LoRA. La plantilla de chat se modifico para dejar el modo de razonamiento (etiquetas think) desactivado por defecto, de forma que el harness de evaluacion obtiene una respuesta directa sin pasar argumentos de plantilla. El entrenamiento usa exclusivamente etiquetas de datasets publicos bajo licencias abiertas (AMOS22, BBBC, BCCD, BUS-BRA, ecografia de carotida comun, Brain tumor MRI, ChestX-Det, Dresden Surgical Anatomy, FETAL_PLANES_DB, FIVES, HyperKvasir, ISIC, ISLES 2022, Kermany 2018 OCT, NCT-CRC-HE-100K, celulas sanguineas perifericas y MedMCQA en modo texto), con deduplicacion via MD5 y hash perceptual de 64 bits (distancia de Hamming <= 4) frente al dev set publico `mmbu/mmbu-public`.

## Capacidades
- Comprension de imagen y texto (pipeline `image-text-to-text`) aplicada a imagenes medicas y biomedicas: radiologia, TC/RM, ecografia, histopatologia, endoscopia, oftalmologia y citologia.
- Clasificacion de tareas sobre imagen (Pass 1) y extraccion de contexto estructurado (dominio, modalidad, submodalidad, especimen, parte del cuerpo, tincion) en JSON (Pass 2).
- Generacion de texto conversacional con el formato JSON exigido por el harness del MMBU Challenge.
- Respuestas directas por defecto: la plantilla de chat desactiva el modo de razonamiento (etiquetas think) salvo indicacion contraria.
- Razonamiento textual complementario en dominio medico gracias a los items de texto de MedMCQA incluidos en el entrenamiento.
- Soporte de despliegue con `AutoModelForImageTextToText` de `transformers` sin `trust_remote_code`.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, audio ni generacion de imagen.

## Casos de uso
- Evaluacion y reproduccion de experimentos de poda de MoE: el modelo sirve como referencia para comparar una poda de 256 a 72 expertos por capa con recuperacion via GRPO frente al base Qwen3.5-35B-A3B en tareas medicas.
- Clasificacion de tareas de imagen medica: para un lote de imagenes de distintas modalidades (TC, RM, histologia, fondo de ojo), el modelo devuelve la tarea y el contexto asociado en JSON, lo que permite enrutar cada estudio a un especialista o a un pipeline de analisis concreto.
- Extraccion estructurada de metadatos de estudios: obtener dominio, modalidad, submodalidad, especimen, parte del cuerpo y tincion de una imagen para poblar un catalogo o un DICOM secundario sin anotacion manual.
- Filtrado y control de calidad en repositorios de datos biomedicos: pasar cada imagen por el modelo para detectar imagenes mal etiquetadas o fuera de la modalidad declarada antes de incorporarlas a un dataset de entrenamiento.
- Prototipado con presupuesto de GPU limitado: al tener menos de 12 B de parametros totales y 3,887 B activos por token, cabe en una sola GPU con bf16 y permite iterar en investigacion con un coste muy inferior al de modelos MoE de 35 B activo 3 B sin podar.
- Investigacion clinica asistida por imagen: generacion de descripciones y clasificaciones preliminares en entornos de investigacion (no diagnostico) con un modelo de licencia permisiva Apache-2.0 que facilita su integracion y redistribucion.
- Comparativa de metodos de destilacion o recuperacion en MoE: servir como baseline de "poda + RL" frente a tecnicas de pruning alternativas sobre el mismo modelo base.

## Benchmarks y rendimiento
El autor describe el modelo como entrada del MMBU Challenge Track 3 y explica la metodologia de evaluacion (bf16, una GPU, una llamada a `generate()` por ejemplo), pero no se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en bf16: del orden de 24 GB solo para pesos (11,94 B x 2 bytes), mas activaciones y cache KV; presupuesto practico recomendado de 32 a 48 GB para inferencia comoda con imagenes.
- Cuantizaciones: el repositorio solo publica safetensors en bf16; no se ofrecen GGUF ni versiones cuantizadas oficiales. A 8 bits (no suministrado) los pesos rondarian los 12 GB y a 4 bits los 6 GB, contando licencias y calidad de cuantizacion no disponibles.
- GPU recomendadas: NVIDIA H200 o H100 (el autor entreno y evaluo en una H200), A100 80 GB o L40S 48 GB como alternativa.
- GPU de consumo: el modelo no cabe en una RTX 4090 (24 GB) en bf16 sin descarga a memoria del sistema o cuantizacion, que no esta disponible.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` (unico camino verificado por el autor, sin `trust_remote_code`); vLLM se uso para los rollouts de entrenamiento, por lo que es un despliegue razonable, pero no hay configuracion publicada. No se documentan Ollama, llama.cpp ni TGI.
- Latencia y throughput: no disponibles; el autor no publica cifras de tok/s.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos por token | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| mmbu-t3-qwen35moe-obd72 | 11,94 B | 3,887 B | no disponible | Apache-2.0 | MoE podado a 72 expertos por capa, vision, GRPO |
| Qwen/Qwen3.5-35B-A3B (base) | 35 B (aprox.) | 3 B (aprox.) | no disponible | Apache-2.0 | 256 expertos por capa; mayor coste de memoria y rendimiento general superior |
| Qwen3.5-122B-A10B | no disponible | no disponible | no disponible | Apache-2.0 | Citado en la model card como generador de la lista de sinonimos; magnitudes fuera de categoria |

Los modelos comparables de vision-lenguaje biomedicos de tamano similar no estan documentados en la informacion proporcionada.

## Limitaciones y advertencias
- Artefacto de competicion: solo 2 descargas y 0 likes en el Hub; no hay validacion externa del rendimiento y la model card no reporta metricas numericas.
- La poda agresiva de 256 a 72 expertos por capa puede degradar conocimientos generales fuera del dominio medico; no se documenta el efecto en tareas no biomedicas.
- Riesgo de alucinacion en salidas de clasificacion y en JSON: la recompensa se diseno para penalizar respuestas ambiguas, pero no elimina errores de formato ni etiquetas incorrectas.
- Modo de razonamiento desactivado por defecto (etiquetas think): quien quiera el comportamiento original de Qwen3.5 debe activarlo explicitamente en la plantilla de chat.
- Sesgo y cobertura: el entrenamiento se apoya en una lista cerrada de datasets publicos y en etiquetas de los propios datasets; el modelo puede fallar con modalidades, tinciones o anatomias poco representadas.
- La lista de sinonimos de la recompensa (890 terminos) fue generada por un modelo externo (Qwen3.5-122B-A10B) y filtrada por coincidencia con gpt-oss-120b; es una entrada hecha por modelo y no texto de entrenamiento, pero introduce sesgo de vocabulario.
- No se garantiza que el dev set publico de MMBU sea identico a los datasets fuente usados en entrenamiento; el autor lo declara pero no puede verificar solapamiento con el set privado.
- Uso comercial: la licencia Apache-2.0 lo permite, pero el caracter experimental, la ausencia de evaluacion clinica y la procedencia de los datos hacen imprescindible revisar el cumplimiento en contextos regulados.
- No hay datos de contexto maximo, idiomas ni cuantizaciones verificadas; estos huecos deben cubrirse con pruebas propias antes de cualquier despliegue.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/xX-its-amit-Xx/mmbu-t3-qwen35moe-obd72
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Dev set publico del challenge: https://huggingface.co/datasets/mmbu/mmbu-public
- AMOS22: https://doi.org/10.5281/zenodo.7262581
- Broad Bioimage Benchmark Collection: https://bbbc.broadinstitute.org
- BCCD: https://github.com/Shenggan/BCCD_Dataset
- BUS-BRA: https://doi.org/10.5281/zenodo.8231412
- Ecografia de carotida comun: https://doi.org/10.17632/d4xt63mgjm.1
- Brain tumor MRI: https://figshare.com/articles/dataset/brain_tumor_dataset/1512427
- ChestX-Det: https://github.com/Deepwise-AILab/ChestX-Det-Dataset
- Dresden Surgical Anatomy Dataset: https://doi.org/10.6084/m9.figshare.21702600
- FETAL_PLANES_DB: https://zenodo.org/records/3904280
- FIVES: https://doi.org/10.1038/s41597-022-01564-3
- HyperKvasir: https://osf.io/mh9sj
- ISIC Archive: https://isic-archive.com
- ISLES 2022: https://doi.org/10.5281/zenodo.7153326
- Kermany 2018 OCT: https://data.mendeley.com/datasets/rscbjbr9sj/2
- NCT-CRC-HE-100K: https://zenodo.org/records/1214456
- Celulas sanguineas perifericas: https://data.mendeley.com/datasets/snkd93bnjr/1
- MedMCQA: https://github.com/medmcqa/medmcqa
