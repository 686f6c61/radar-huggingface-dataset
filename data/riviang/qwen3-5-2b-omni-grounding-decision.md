# RivianG/Qwen3.5-2B-Omni-Grounding-Decision

## Resumen

Qwen3.5-2B-Omni-Grounding-Decision es un adaptador multimodal publicado por el usuario RivianG sobre el backbone congelado Qwen/Qwen3.5-2B. No es un modelo base nuevo, sino un conjunto de pesos de adaptacion (dos checkpoints independientes que suman unos 91 MB) que anaden dos capacidades de una sola pasada al modelo original: grounding visual de vocabulario abierto (deteccion de objetos, expresiones referenciales, elementos de interfaz grafica y OCR de documentos) y un motor de decision multimodal calibrado con salidas tipadas.

La propuesta tecnica se apoya en extraer los mapas de atencion texto-a-imagen de las seis capas de atencion completa del backbone hibrido de Qwen3.5 (18 capas Gated DeltaNet de atencion lineal y 6 capas de atencion completa en las posiciones 3, 7, 11, 15, 19 y 23), combinarlos con caracteristicas visuales multi-escala y alimentar con ellos una cabeza CenterNet con FPN y dos etapas de RoIAlign. El segundo checkpoint implementa un LoRA causal de 24 capas sobre el decodificador para elegir entre opciones con puntuaciones calibradas.

Su relevancia actual es que demuestra que un modelo de 2B parametros con backbone hibrido puede resolver tareas de grounding y decision calibrada compartiendo un unico backbone congelado en unos 4,61 GB de VRAM, lo que lo hace desplegable en GPUs de consumo y util para pipelines de agentes GUI y automatizacion documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone hibrido Qwen3.5-2B (18 capas Gated DeltaNet de atencion lineal + 6 capas Full Gated Attention en capas 3, 7, 11, 15, 19 y 23) con cabezas adaptadoras: CenterNet + FPN + 2x Cascade RoIAlign (grounding) y LoRA causal de 24 capas (decision) |
| Parametros totales | Backbone Qwen/Qwen3.5-2B (tamano exacto no disponible) mas 16,82 M de parametros entrenables en el LoRA de decision y 1,29 M en el refinador Stage-2 de RoIAlign |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en fp16 y pt; no se documentan cuantizaciones GGUF o AWQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt): `weights/omni_grounding_v8/best_fp16.pt` (26 MB) y `weights/system1_decision_v4/best.pt` (65 MB); repo de 0,1 GB |

## Arquitectura y entrenamiento

El backbone Qwen3.5-2B emplea una pila hibrida 3:1 con 18 capas Gated DeltaNet de atencion lineal y 6 capas de atencion completa gated. El adaptador de grounding engancha esas seis capas de atencion completa para extraer mapas softmax texto-a-imagen (6 capas x 8 cabezas x 2 vistas = 96 canales, combinando atencion media de la frase de consulta y atencion del token disparador del asistente). Los mapas crudos presentan sumideros de atencion en las cuatro esquinas, que se mitigan con estandarizacion z espacial en espacio logaritmico por cabeza en el rango [-4, 4], conservando estadisticas previas de masa visual y contraste de pico (192 dimensiones) para la compuerta de presencia. El selector de canales aprendible (`AttentionChannelSelector`) prioriza sistematicamente las capas intermedias (L11, L7, L15) sobre la capa final (L23).

Sobre esas senales se construye una FPN multi-escala que fusiona estados ocultos visuales del LLM a stride 32 (2048 dimensiones), caracteristicas ViT pre-merge a stride 16 (1024 dimensiones, desordenadas del layout de fusion espacial 2x2 de Qwen) y un tensor RGB alineado a pixel, con modulacion FiLM por la consulta textual. La cabeza CenterNet predice mapas de calor, tamano y desplazamiento subcelda entrenados con focal loss con penalizacion reducida, L1, GIoU y BCE auxiliar de presencia. Las versiones v6 y v7 anaden un refinador RoIAlign 7x7 de 1,29 M de parametros con contexto expandido 1,25x, regresion de cuatro bordes independientes (l, t, r, b) al estilo FCOS, supervision multi-positiva adaptativa en el interior y aumento de datos nocturno y con volteo. Los datos de entrenamiento citados son COCO, RefCOCO, RefCOCO+ y RefCOCOg, ademas de Wave-UI y FUNSD para interfaz grafica y documentos.

El segundo adaptador, System-1 Multimodal Decision v4, es un LoRA causal de 24 capas (16,82 M de parametros) con la torre de vision y el `lm_head` congelados, entrenado con destilacion de objetivos suaves KL y calibracion Brier. Produce decisiones tipadas (`choice`, `noul`, `score`) sobre texto e imagen unica o multiple, con hasta 624 opciones. No se documenta el numero de tokens de entrenamiento ni la composicion completa del dataset en la informacion disponible.

## Capacidades

- Grounding visual de vocabulario abierto en una sola pasada: deteccion de multiples objetos a partir de consultas en lenguaje natural.
- Grounding referencial: localizacion de expresiones referenciales (RefCOCO/RefCOCO+/RefCOCOg).
- Grounding de interfaz grafica: localizacion de elementos en interfaces web, de escritorio y moviles (Wave-UI).
- OCR y comprension de documentos estructurados (FUNSD).
- Decision multimodal calibrada con salidas tipadas: eleccion entre opciones (`choice`), rechazo (`noul`) y puntuacion (`score`), con hasta 624 alternativas.
- Entrada de texto e imagen unica o multiple (pipeline `image-text-to-text`).
- Modo de chat nativo del backbone (System-2 Native Chat) en la interfaz unificada tri-modo.
- Compuerta de presencia de objeto que suprime picos falsos en consultas negativas o ausentes.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Automatizacion de agentes GUI: el adaptador de grounding localiza botones, campos y elementos de interfaz a partir de instrucciones en lenguaje natural, lo que permite a un agente de escritorio o movil generar acciones de clic sobre coordenadas concretas sin depender de selectores DOM.
- Testing de accesibilidad y QA visual: dado un conjunto de capturas de pantalla, el modelo detecta elementos de interfaz y verifica su presencia o ausencia mediante la compuerta de presencia, util en pipelines de integracion continua de aplicaciones.
- Digitalizacion de formularios y documentos: el OCR con grounding sobre documentos tipo FUNSD extrae campos y sus valores con cajas delimitadoras, adecuado para facturacion y archivo documental.
- Enrutado y clasificacion calibrada con rechazo: el motor de decision puntua hasta 624 opciones y devuelve `noul` cuando ninguna es valida, lo que sirve para triaje de tickets o clasificacion de imagenes con umbral de confianza controlado por ECE.
- Deteccion de objetos en imagenes naturales: el modo de vocabulario abierto localiza categorias no vistas en el entrenamiento sin reentrenar la cabeza, util en catalogacion de inventario o analisis de imagenes de campo.
- Asistente multimodal con chat integrado: el servidor unificado expone los tres modos (grounding, decision y chat nativo) sobre un unico backbone en unos 4,6 GB de VRAM, lo que permite desplegar un asistente visual completo en una sola GPU de consumo.
- Verificacion de calidad en lineas de produccion: la combinacion de deteccion y decision calibrada permite inspeccionar piezas y emitir una decision tipada con puntuacion de confianza, integrándose en un servidor HTTP local.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Jev Decision Index (Vision, publico) | 50,09 |
| Jev Decision Index (Vision, `--perms 2`) | 54,61 |
| Jev Decision Index (Text, publico) | 29,26 |
| Jev Decision Index (Text, `--perms 2`) | 33,52 |
| ECE (calibracion, Vision) | 0,0358 |
| Throughput de entrenamiento Stage-2 con `--freeze-stage1` | ~4,4 img/s con 4,79 GB de VRAM |
| Coste del backbone espacial opcional `convnext_tiny.dinov3_lvd1689m` | 118 MB de VRAM, 7,3 ms/img |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de grounding estandar (AP de COCO o precision de RefCOCO) en la informacion disponible. Las metricas Jev Decision Index corresponden a un indice propio del autor y no son comparables con benchmarks publicos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 4,61 GB compartiendo un unico backbone Qwen/Qwen3.5-2B congelado para los tres modos; el entrenamiento del refinador Stage-2 con Stage-1 congelado consume 4,79 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para inferencia; el autor no especifica modelos concretos (A100, H100, RTX 4090), por lo que no disponible.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (el dato concreto de modelos no esta documentado).
- Opciones de despliegue: `unified_server.py` incluido en el repositorio, que expone System-1 v4, Omni-Grounding v8 y System-2 Native Chat en el puerto 8080; tambien un servidor HTTP compatible con Jev para el modo de decision. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible para inferencia; el backbone espacial opcional consume 7,3 ms por imagen y el entrenamiento con Stage-1 congelado alcanza unas 4,4 imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding / decision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Omni-Grounding-Decision | Backbone 2B + 16,82 M LoRA + 1,29 M refinador | No disponible | Grounding de vocabulario abierto y decision calibrada | Apache 2.0 | Hugging Face y GitHub del autor |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible | No incluye cabezas de grounding ni decision calibrada | No disponible en la informacion | Hugging Face |
| Florence-2 (referencia de grounding y OCR) | 0,23B a 0,77B | No disponible en la informacion | Grounding, deteccion y OCR | MIT | Hugging Face |
| Grounding DINO (referencia de grounding abierto) | No disponible en la informacion | No disponible | Deteccion de vocabulario abierto | Apache 2.0 | GitHub y Hugging Face |

La comparativa se limita a datos de categoria porque la informacion proporcionada no incluye benchmarks estandar que permitan contrastar el rendimiento real frente a Florence-2 o Grounding DINO.

## Limitaciones y advertencias

- Los mapas de atencion crudos de Qwen3.5 presentan sumideros de atencion en las cuatro esquinas; sin la estandarizacion z espacial del adaptador, los picos de objeto en primer plano se pierden. Cualquier reimplementacion debe replicar ese preprocesado.
- El indice Jev Decision Index es una metrica propia del autor, no un benchmark estandar, por lo que no permite comparaciones directas con otros modelos.
- La calibracion (ECE 0,0358) solo esta documentada para Vision; no hay dato equivalente para Text.
- El modelo es un adaptador sobre un backbone congelado: no se documenta el numero de tokens de entrenamiento, la composicion del dataset ni los idiomas soportados, lo que limita evaluar su robustez fuera de los dominios de entrenamiento (COCO, RefCOCO, Wave-UI, FUNSD).
- Riesgo de alucinacion: no disponible en la informacion; la compuerta de presencia reduce falsos positivos en consultas negativas, pero no se reportan tasas de error en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base Qwen/Qwen3.5-2B debe verificarse por separado antes de desplegar.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ) ni integracion con servidores de inferencia estandar como vLLM, lo que dificulta el despliegue en infraestructura convencional.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y los pesos se publicaron en 2026-12-17: el ecosistema de soporte es minimo y no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RivianG/Qwen3.5-2B-Omni-Grounding-Decision
- Repositorio GitHub: https://github.com/UygarUsta/attention_detector
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
