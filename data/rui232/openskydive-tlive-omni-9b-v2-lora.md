# rui232/openskydive-tlive-omni-9b-v2-lora

## Resumen

OpenSkydive TLive-Omni-9B v2 es un conjunto de adaptadores LoRA más cabezales auxiliares desarrollado por el proyecto OpenSkydive (autor `rui232`) sobre el modelo multimodal `TaoLiveAIGC/TLive-Omni-9B`, de la familia Qwen3.5 según las etiquetas del repositorio. No es un modelo autónomo: es un paquete de checkpoint que se carga sobre el modelo base y que especializa al modelo para actuar como política de acciones (*action policy*) en tareas de *computer use* y agentes de interfaz gráfica (GUI agents).

El modelo emite el protocolo `openskydive.model_output.v2` / `openskydive.actions.v3` en formato compacto: una línea de comando por acción en coordenadas `norm1000` (rango 0..1000), sin campo de confianza en el texto, ya que esta se obtiene de un cabezal dedicado. El paquete incluye tres componentes principales: un LoRA de SFT (r=32, alpha=64) con 245,8 M de parámetros entrenables, una pila de predicción multi-token (*MTP*) de 3 capas (~1,42 GB en bf16) y un cabezal de confianza calibrada con un calibrador isotónico por longitud de respuesta.

Su relevancia radica en que combina tres piezas poco habituales en un mismo paquete: predicción multi-token para acelerar la generación de secuencias de acciones, un cabezal de confianza a nivel de respuesta entrenado sobre rollouts reales y una calibración por longitud que permite fijar umbrales de aceptación por paso. El repositorio ocupa 1,8 GB y se distribuye bajo licencia Apache-2.0, aunque con una salvedad importante respecto a una porción de los datos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5 según etiquetas) con torre de visión, torre de audio y pila MTP de 3 capas de atención completa |
| Parámetros totales | No disponible para el paquete completo; el LoRA tiene 245,8 M de parámetros entrenables y cada capa MTP 245 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en bf16 para la pila MTP; LoRA en safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (con restricción no comercial heredada de la porción `game_action`, CC-BY-NC-4.0) |
| Formato de pesos | `adapter_model.safetensors` (LoRA PEFT), `mtp_stack.pt` (bf16), `confidence_head.pt`, `length_calibrator.json`, `model_meta.json` |

## Arquitectura y entrenamiento

El paquete se construye sobre `TaoLiveAIGC/TLive-Omni-9B`, un modelo de 9B con rama de lenguaje (hidden size 4096, vocabulario de 248.320 tokens) y torres de visión y audio. El LoRA de SFT (r=32, alpha=64, dropout=0,05) se aplica a las proyecciones de atención y MLP de la rama de lenguaje y a las proyecciones de atención de visión; la torre de audio queda excluida. El desglose de parámetros entrenables es de ~58,2 M en la rama de lenguaje, ~6,0 M en visión y el resto hasta 245,8 M corresponde a la capa MTP activa.

La pila MTP de 3 capas se entrenó en tres etapas secuenciales: MTP1 se copió de la última capa de atención completa del modelo base, MTP2 se copió de MTP1 congelada y MTP3 de MTP2 congelada, afinando en cada etapa únicamente la capa recién añadida. El cabezal de confianza (`ResponseConfidenceHead`, 4096 → 1024 → 1, sigmoide × 100) predice el éxito de un rollout completo y se entrenó con 287 rollouts estrictamente no vistos; el calibrador isotónico por longitud se ajustó sobre una partición disjunta de 146 rollouts (116 de longitud 1 y 30 de longitud 3).

Los datos de entrenamiento S2 constan de 5.000 filas de cinco dominios más 5.000 negativos contrastivos RLCD (`rlcd_weight=0,1`): `grounding` (1.250 filas, GroundCUA + OSWorld-G), `multistep_gui` (1.500, grabaciones reales VideoCUA), `drawing_ink` (900, tutoriales de Krita), `vector_annotation` (600, tutoriales de Inkscape) y `game_action` (750, Apex Legends D2E y Markov Solitaire). La mezcla contiene 3.518 registros de un paso y 1.482 fragmentos multi-acción (1.381 de tres acciones para MTP y 101 de dos acciones). Los 14 conjuntos de evaluación congelados se filtraron para garantizar solapamiento cero en imagen, `prev_image`, identificador, `base_task_id` y texto de tarea.

## Capacidades

- Generación de acciones de interfaz gráfica en formato compacto v2, con una línea de comando por acción y coordenadas normalizadas en el rango 0..1000.
- Localización de elementos (*grounding*) a partir de capturas de pantalla, con error mediano de 7,21 px en el conjunto agregado de GUI.
- Planificación multi-paso sobre historial de pantallas, con coincidencia de longitud del 100 % en los conjuntos `multistep_gui` y `game_action`.
- Generación de trazos de dibujo (`drawing_ink`) y anotaciones vectoriales (`vector_annotation`), con acciones de tipo `pen` y `append`.
- Predicción multi-token (*MTP*) de hasta tres tokens por paso, con tasas de aceptación top-1 del 60,70 % (MTP1), 54,47 % (MTP2) y 56,78 % (MTP3).
- Estimación de confianza a nivel de respuesta mediante cabezal dedicado, con calibración isotónica por longitud de rollout y umbrales por longitud para `target_per_step=0,90`.
- Capacidad multimodal de entrada imagen-texto (pipeline `image-text-to-text`), con presupuesto de imagen de 2.359.296 px.
- Soporte de idioma inglés únicamente.
- No se documenta soporte de *tool calling* genérico, modo de razonamiento extendido ni capacidades de audio en este adaptador (la torre de audio queda excluida del entrenamiento).

## Casos de uso

- Automatización de tareas de escritorio y navegador: el modelo actúa como política de acciones que, dada una captura de pantalla y el historial previo, emite la siguiente acción en coordenadas normalizadas. Su formato compacto de una línea por acción reduce el número de tokens generados y facilita el parseo determinista en el bucle del agente.
- Agentes GUI multi-paso con verificación de confianza: el cabezal `ResponseConfidenceHead` permite descartar o reintentar rollouts cuya confianza calibrada quede por debajo del umbral por longitud (90,74 para longitud 1, 90,72 para longitud 2, 100,0 para longitud 3 con `target_per_step=0,90`), lo que es útil en pipelines donde una acción errónea tiene coste alto.
- Aceleración de la generación de secuencias de acciones mediante MTP: la pila de tres capas permite decodificación especulativa con aceptación top-1 de entre el 54 % y el 61 %, adecuada para reducir la latencia en bucles de control interactivos.
- Anotación vectorial asistida: el dominio `vector_annotation` (tutoriales de Inkscape) entrena al modelo para emitir secuencias de comandos de dibujo vectorial; puede integrarse en herramientas de edición para automatizar la creación de logotipos o figuras simples a partir de instrucciones.
- Generación de trazos de dibujo en aplicaciones de ilustración: el dominio `drawing_ink` (tutoriales de Krita con extracción de trazos RGB) permite asistir en la creación de trazos y pinceladas, aunque con la limitación de recorte a 128 tokens en trayectorias largas.
- Investigación en políticas de acción para videojuegos: el dominio `game_action` (Apex Legends y Markov Solitaire) sirve como banco de pruebas para estudiar generalización de políticas GUI a entornos de juego, si bien su rendimiento es bajo (42,7 % de precisión de tipo de acción) y su uso queda restringido a investigación no comercial.
- Evaluación de calibración de confianza en agentes: el paquete incluye informes de calibración (ECE de 0,1365 sin calibrar a 0,1191 calibrado sobre 1.186 filas no vistas), lo que lo convierte en material útil para estudiar métodos de calibración de confianza en modelos de acción.

## Benchmarks y rendimiento

### Benchmarks GUI (decodificación greedy, formato compacto, `max_new_tokens=128`; checkpoint S2 SFT)

| Suite | n | Parse | Precisión de tipo de acción | Hit | Error mediano (px) |
|---|---:|---:|---:|---:|---:|
| gc73 | 73 | 100,0 % | 100,0 % | 75,3 % | 6,67 |
| videocua120 | 120 | 95,8 % | 90,8 % | 77,5 % | 8,06 |
| osworldg100 | 100 | 100,0 % | 100,0 % | 78,0 % | 2,25 |
| holo_history_val | 240 | 95,4 % | 90,0 % | 77,9 % | 8,03 |
| **Total GUI** | **533** | **97,0 %** | **93,4 %** | **77,5 %** | **7,21** |

### Dominios nativos v2 (checkpoints S2 / S2b, 128 tokens)

| Suite | n | Parse | Precisión de tipo de acción | Nota |
|---|---:|---:|---:|---|
| multistep_gui | 131 | 100,0 % | 83,2 % | len_match 100,0 % |
| game_action | 394 | 100,0 % | 42,7 % | len_match 100,0 % |
| vector_annotation | 86 | 80,2 % | 94,6 % | filas sin parsear: trayectorias `pen` largas recortadas a 128 tokens |
| drawing_ink | 42 | 33,3 % | 78,6 % | filas sin parsear: trayectorias `pen`/`append` largas recortadas a 128 tokens |

### Aceptación de la pila MTP de 3 capas (653 filas reservadas, 62.355 posiciones de token)

| Capa | Aceptación top-1 | Aceptación top-3 |
|---|---:|---:|
| MTP1 (profundidad 1) | 60,70 % | 78,27 % |
| MTP2 (profundidad 2) | 54,47 % | 72,45 % |
| MTP3 (profundidad 3) | 56,78 % | 72,84 % |

### Calibración de confianza S3 (1.186 filas de evaluación no vistas)

- Entrenamiento del cabezal: 287 rollouts (tasa de éxito 0,516); ajuste del calibrador: 146 rollouts (tasa de éxito 0,432); mejor BCE de validación 0,335.
- Fuera de muestra: éxito 0,394, ECE bruto 0,1365 → ECE calibrado 0,1191; Brier 0,1967 → 0,1991.
- Umbrales calibrados por longitud con `target_per_step=0,90`: longitud 1 → 90,74; longitud 2 → 90,72; longitud 3 → 100,0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia estructural, el modelo base es de 9B parámetros y el paquete adicional suma ~1,7 GB (LoRA ~245 MB, pila MTP ~1,42 GB en bf16, cabezal 16 MB). En bf16, un modelo de 9B requiere del orden de 18 GB solo para pesos, antes de caché KV y activaciones; no se han publicado mediciones específicas para este paquete.
- GPU recomendadas: no disponible. Por tamaño del modelo base, serían necesarias GPU con 24 GB o más de VRAM para bf16 sin cuantizar (por ejemplo, RTX 4090, A100 40 GB, H100), pero esta afirmación es una estimación basada en el tamaño y no un dato publicado.
- Cabe en GPU de consumo: no disponible de forma explícita; el modelo base de 9B no cabe en bf16 en GPU de consumo con menos de 24 GB, y no se documentan cuantizaciones del adaptador ni del modelo base en este repositorio.
- Opciones de despliegue: se indica dependencia de `transformers==5.2.0` para la carga del paquete. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la pila MTP en formato `.pt` y el cabezal de confianza en `.pt` no son formatos estándar de esos servidores.
- Latencia y throughput: no disponible. Las tasas de aceptación MTP (54-61 % top-1) sugieren ganancias de velocidad en decodificación especulativa, pero no se publican mediciones de latencia o tokens por segundo.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El paquete está especializado en políticas de acción GUI sobre un modelo base concreto (`TaoLiveAIGC/TLive-Omni-9B`) y no se ofrecen resultados frente a otros agentes GUI como SeeClick, CogAgent, OS-Atlas o UGround. La tabla siguiente recoge únicamente los datos disponibles del propio paquete:

| Modelo | Parámetros | Contexto | Rendimiento GUI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive TLive-Omni-9B v2 LoRA | Base 9B + 245,8 M LoRA + 3×245 M MTP | No disponible | Hit 77,5 %, error mediano 7,21 px (533 filas) | Apache-2.0 con restricción no comercial parcial | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio es un paquete de checkpoint, no un modelo autónomo: requiere cargar el modelo base `TaoLiveAIGC/TLive-Omni-9B` y la versión `transformers==5.2.0`. Las rutas de `model_meta.json` apuntan al diseño de entrenamiento original (`/data/stage3/...`) y deben redirigirse para uso independiente.
- Restricción de licencia: aunque el repositorio declara Apache-2.0, la porción `game_action` procede de fuentes CC-BY-NC-4.0 (D2E-Original Apex Legends y Markov Solitaire) usadas solo en entrenamiento privado de investigación; el checkpoint liberado hereda esa restricción no comercial para esa porción, lo que crea ambigüedad para uso comercial.
- Riesgo de alucinación en coordenadas y acciones: el modelo emite comandos en coordenadas normalizadas; no se documentan mecanismos de verificación más allá del cabezal de confianza, y un error de localización de 7,21 px de mediana puede traducirse en clics fuera del objetivo en interfaces densas.
- Recorte de trayectorias largas: en `drawing_ink` solo el 33,3 % de las filas se parsean y en `vector_annotation` el 80,2 %, debido a que las trayectorias `pen`/`append` largas se truncan a 128 tokens. Esto limita el uso en tareas de dibujo con secuencias extensas.
- Rendimiento bajo en videojuegos: la precisión de tipo de acción en `game_action` es del 42,7 %, muy inferior a la de los dominios de escritorio, por lo que no es adecuado para control de juego en producción.
- Idioma: solo inglés. No hay evidencia de generalización a instrucciones en castellano u otros idiomas.
- Sin datos de cuantización: no se documentan versiones GGUF, AWQ, GPTQ ni int8/int4, lo que dificulta el despliegue en hardware limitado.
- Adopción mínima: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia de validación externa independiente.
- Dependencia de protocolo propietario: el formato `openskydive.model_output.v2` / `actions.v3` y la carga mediante `training.train_omni_v2.load_v2_bundle` implican acoplamiento al código del proyecto OpenSkydive.
- La torre de audio queda excluida del entrenamiento, por lo que las capacidades de audio del modelo base no están especializadas ni garantizadas en este adaptador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rui232/openskydive-tlive-omni-9b-v2-lora
- Modelo base: https://huggingface.co/TaoLiveAIGC/TLive-Omni-9B
- Proyecto OpenSkydive en GitHub: https://github.com/wr-web/openskydive
