# striding-ai/Lento-1.0

## Resumen

Lento 1.0 es un modelo de vision-lenguaje-accion (VLM) de codigo abierto orientado a robotica, desarrollado por striding-ai como un Robot-Use Agent (RUA) de proposito general y en tiempo real. Se construye mediante ajuste fino supervisado sobre Qwen/Qwen3.8-27B, con 27.781 millones de parametros en pesos completos, y se distribuye bajo licencia Apache-2.0 en formato safetensors compatible con la libreria transformers.

El problema que aborda es la latencia de varios segundos que sufren los agentes roboticos basados en VLM propietarios, causada por el servicio remoto via API, la generacion verbosa de cadenas de pensamiento y el crecimiento del historial visual. Lento 1.0 opera sobre una interfaz minima y completa agente-robot (Min ARI) de cinco primitivas (`ground`, `move_pose`, `move_delta`, `set_gripper`, `finish`, con extensiones moviles y bimanuales) y emite celdas de codigo Python canonicas sin cadena de pensamiento, con una mediana de 80 tokens en total.

Entrenado exclusivamente en simulacion con 6.584 episodios verificados y 108.251 celdas Python, sin refuerzo por aprendizaje (RL) ni demostraciones de robot real, alcanza una latencia mediana de 0,57 s por interaccion en simulacion (1x B300) y 0,89 s de extremo a extremo en mundo real sin contar la red (8x H100), mas de 10 veces mas rapido que los RUA propietarios de referencia. Su relevancia actual radica en que demuestra que un agente robotico de codigo abierto puede igualar o superar a modelos propietarios en benchmarks de manipulacion vistos y generalizar zero-shot a plataformas fisicas no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen/Qwen3.8-27B; pila compuesta con Molmo2-8B (MolmoPoint) congelado, FastSAM-x y SigLIP2 |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Lento 1.0 es un VLM de arquitectura transformer derivado de Qwen/Qwen3.8-27B, con 27,78 mil millones de parametros, que actua como politica y observador compartiendo pesos. Se integra en una pila compuesta junto a un modelo de apuntado congelado Molmo2-8B (MolmoPoint), el segmentador FastSAM-x y el codificador SigLIP2. La interfaz agente-robot Min ARI expone cinco primitivas transversales a distintas morfologias (`ground`, `move_pose`, `move_delta`, `set_gripper`, `finish`) mas extensiones para navegacion (`navigate_to`, `move_base`), torso (`move_torso`) y brazo (`arm`). El modelo reduce la manipulacion a tres capacidades transferibles: grounding semantico-espacial mediante consultas en lenguaje natural encaminadas a un modelo de apuntado congelado y deproyeccion RGB-D calibrada; movimiento relativo 3D con desplazamientos cartesianos metricos canonizados; y verificacion en bucle cerrado con autocorreccion a partir de recibos de ejecucion estructurados e imagenes multivista en vivo.

El entrenamiento consistio en ajuste fino supervisado (SFT) de trayectorias en bucle cerrado, exclusivamente en simulacion, sobre 6.584 trayectorias verificadas (108.251 celdas Python canonicas) procedentes de LIBERO-130, RoboTwin, RoboCasa (visto) y RoboPainter (visto). No se empleo RL ni demostraciones de robot real, y se conservaron transiciones autenticas de fallo a recuperacion. El modelo emite celdas Python concisas sin cadena de pensamiento con `enable_thinking=False` (mediana de 54-97 tokens en manipulacion discreta y 80 tokens en total), pero mantiene compatibilidad con el modo de pensamiento estandar de la base para tareas generales de razonamiento multimodal. Entre las innovaciones destacables estan la caracterizacion del compromiso sesgo-varianza en forma de U invertida sobre interfaces agente-robot, la decodificacion sin CoT para control en tiempo real y la integracion con RUAInfer (serving) y RLark (computacion nube-borde).

## Capacidades

- Generacion de texto y razonamiento general multimodal heredado de Qwen/Qwen3.8-27B.
- Grounding semantico-espacial en imagenes RGB-D con localizacion de objetos mediante lenguaje natural.
- Control de robot por codigo: emite celdas Python canonicas para manipulacion, navegacion movil y control bimanual.
- Verificacion en bucle cerrado y autocorreccion en linea a partir de recibos de ejecucion e imagenes multivista.
- Soporte de multiples morfologias: brazo unico de sobremesa (Franka Panda/FR3, DROID), bimanual (RoboTwin, AgiBot G1, ARX X5, YAM ABC Box), manipulador movil con ruedas (RoboCasa) y control de pincel 3D (RoboPainter).
- Modo de pensamiento opcional: `enable_thinking=False` para control en tiempo real y modo de pensamiento estandar para tareas generales (etiquetas think).
- Capacidades generales de mundo preservadas: dibujo en pizarra fisica, resolucion de ecuaciones, sudoku 4x4, deletreo con bloques de letras y manipulacion condicionada por gestos.
- Soporte de tool calling / function calling mediante las primitivas de la interfaz Min ARI.
- Razonamiento multi-paso y agentes: planificacion y ejecucion iterativa con recuperacion de fallos.
- Capacidades multilingues: solo ingles (en).

## Casos de uso

- Manipulacion robotica en tiempo real en linea de produccion: Lento 1.0 gestiona el bucle percepcion-accion-verificacion con latencia mediana de 0,57 s en simulacion y 0,89 s en mundo real sin red, lo que permite control reactivo en tareas de pick-and-place sobre brazo unico o bimanual.
- Agente de robot movil en entornos domesticos o de almacen: las extensiones `navigate_to`, `move_base` y `move_torso` permiten tareas de navegacion y manipulacion en cocinas o pasillos (evaluado en RoboCasa), con autocorreccion cuando la ejecucion falla.
- Automatizacion de tareas de escritura y dibujo fisico: el control de pincel 3D (RoboPainter) y las capacidades de deletreo con bloques permiten aplicaciones de rotulacion, pizarra o escritura robotizada guiada por instrucciones en lenguaje natural.
- Inspeccion y clasificacion visual con grounding: el modelo localiza objetos mediante consultas semanticas y deproyeccion RGB-D calibrada, util en tareas de recogida selectiva, control de calidad o inventario en almacen.
- Investigacion en embodied AI y desarrollo de politicas: al ser de codigo abierto y entrenado solo en simulacion, sirve como base para experimentar con ajuste fino, nuevas morfologias o interfaces agente-robot en laboratorios con presupuesto limitado.
- Despliegue en nube-borde con RLark y RUAInfer: la pila permite repartir la inferencia entre servidor y dispositivo, adecuada para robots con computo local limitado que delegan el modelo de 27B en un nodo remoto.
- Asistente multimodal general: al preservar las capacidades de Qwen3.8-27B (razonamiento, matematicas, codigo), puede usarse en tareas de vision-lenguaje no roboticas como respuesta a preguntas visuales o resolucion de problemas.

## Benchmarks y rendimiento

| Benchmark | Morfologia | Metrica | Mejor RUA abierto previo | Qwen base (Min ARI) | GPT-6 Astra (sin restricciones) | Lento 1.0 (Min ARI, sin CoT) |
|---|---|---:|---:|---:|---:|---:|
| LIBERO (visto) | Brazo unico sobremesa | SR (%) | 74,4 (PEAR) | 5,38 | 80,00 | 84,87 |
| RoboTwin (visto) | Bimanual sobremesa | SR (%) | 22,6 (CaPtain) | 1,33 | 54,00 | 64,00 |
| RoboCasa-Seen (visto) | Cocina movil con ruedas | SR (%) | no disponible | 0,00 | 55,88 | 39,21 |
| RoboPainter-Seen (visto) | Trayectoria de pincel 3D | Mean IoU | no disponible | 0,00 | 25,25 | 39,50 |
| LIBERO-Pro (zero-shot) | Brazo unico perturbado | SR (%) | 68,6 (CaPtain) | 6,41 | 84,00 | 76,67 |
| RoboCasa-Unseen (zero-shot) | Movil con ruedas OOD | SR (%) | no disponible | 0,00 | 4,17 | 8,33 |
| RoboPainter-Unseen (zero-shot) | Pincel 3D (Caoshu y oleo) | Mean IoU | no disponible | 0,00 | 20,94 | 31,82 |
| VLABench (zero-shot) | Brazo unico 4 camaras | SR (%) | no disponible | 14,00 | 79,80 | 65,50 |
| RoboLab (zero-shot) | DROID brazo unico | SR (%) | 39,3 (RoMA) | 10,56 | 63,89 | 55,50 |
| RoboColiseum (zero-shot) | Humanoide bimanual | Score | no disponible | 32,75 | 76,10 | 59,00 |
| Media vistos (4 splits) | Unificado (%) | no disponible | 1,68 | 53,78 | 56,90 |
| Media no vistos (6 splits) | Unificado (%) | no disponible | 10,62 | 54,82 | no disponible |

Nota: la model card no incluye la fila completa de la media de splits no vistos para Lento 1.0 en la informacion disponible. Tampoco se publican resultados detallados de los benchmarks generales mencionados (RealWorldQA, ERQA, MMMU-Pro, IFBench, AIME 2026, LiveCodeBench v6) mas alla de AIME 2026 con un 93,96 %.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16): aproximadamente 55,6 GB solo de pesos (tamano del repo), por lo que se requiere al menos una GPU de 80 GB o reparto multi-GPU.
- GPU recomendadas: 1x B300 para la latencia de simulacion reportada (0,57 s mediana por interaccion) y 8x H100 para la latencia de mundo real reportada (0,89 s de extremo a extremo sin red).
- No cabe en GPU de consumo (RTX 4090 de 24 GB) sin cuantizacion; no se publican pesos cuantizados oficiales en la informacion disponible.
- Opciones de despliegue: libreria transformers, con pila de serving RUAInfer y computacion nube-borde RLark del proyecto RLinf. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 0,57 s mediana por interaccion en simulacion (1x B300); 0,89 s de extremo a extremo en mundo real excluyendo red (8x H100); mas de 10 veces mas rapido que los RUA propietarios de referencia. El throughput no esta disponible.
- La pila compuesta incluye modelos adicionales congelados (Molmo2-8B, FastSAM-x, SigLIP2) que anaden requisitos de memoria no detallados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lento 1.0 | 27,78 mil millones | no disponible | LIBERO 84,87 % SR; media vistos 56,90 % | Apache-2.0 | Hugging Face (striding-ai/Lento-1.0) |
| PEAR | no disponible | no disponible | LIBERO 74,4 % SR | no disponible | no disponible |
| CaPtain | no disponible | no disponible | RoboTwin 22,6 % SR; LIBERO-Pro 68,6 % SR | no disponible | no disponible |
| RoMA | no disponible | no disponible | RoboLab 39,3 % SR | no disponible | no disponible |
| Qwen/Qwen3.8-27B (base) | 27,78 mil millones | no disponible | LIBERO 5,38 % SR con Min ARI | no disponible | Hugging Face |
| GPT-6 Astra | no disponible (propietario) | no disponible | LIBERO 80,00 % SR; media vistos 53,78 % | propietaria | API |

Nota: los datos de parametros, contexto y licencia de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se declaran capacidades multilingues.
- Riesgo de alucinacion en grounding y planificacion: el modelo emite celdas Python que pueden referenciar objetos o poses inexistentes, por lo que la verificacion en bucle cerrado con recibos e imagenes es imprescindible en produccion.
- Entrenado exclusivamente en simulacion: la generalizacion a plataformas fisicas se ha evaluado solo en tres robots (Franka FR3, ARX X5, YAM ABC Box) y puede degradarse en morfologias, sensores o condiciones de iluminacion no vistas.
- El rendimiento en RoboCasa-Seen (39,21 %) y RoboCasa-Unseen (8,33 %) queda por debajo de GPT-6 Astra, lo que indica debilidad en navegacion movil OOD.
- La latencia reportada depende de la pila RUAInfer y RLark y de hardware B300/H100; no se garantiza en otros entornos.
- El modo sin cadena de pensamiento reduce el razonamiento explicito; para tareas complejas puede requerirse el modo de pensamiento con mayor latencia.
- Licencia Apache-2.0 permite uso comercial, pero la pila compuesta incluye modelos congelados de terceros (Molmo2-8B, FastSAM-x, SigLIP2) cuyas licencias deben verificarse por separado.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, y el modelo es muy reciente (creado el 16 de diciembre de 2026), por lo que la validacion comunitaria es escasa.
- No se publican datos de cuantizacion oficial, longitud de contexto ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/striding-ai/Lento-1.0
- Pagina del proyecto: https://lento-1.github.io
- Articulo (arXiv): https://arxiv.org/abs/2612.18627
- Codigo (RPent): https://github.com/RLinf/RPent
- Serving (RUAInfer): https://github.com/RLinf/RUAInfer
- Nube-borde (RLark): https://github.com/RLinf/RLark
- Organizacion en Hugging Face: https://huggingface.co/striding-ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
