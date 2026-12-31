# XeWay/Hy4.1-Flash-AutoRound-Native-INT2

## Resumen

Hy4.1-Flash-AutoRound-Native-INT2 es un empaquetado cuantizado en precisión mixta del modelo Hy4.1-flash, publicado por el usuario XeWay sobre una cuantización previa AutoRound MXFP4 de Intel (`intel-ai/Hy4.1-flash-MXFP4-AutoRound`), que a su vez deriva del modelo base de Tencent (`tencent/Hy4.1-flash`). No es un modelo nuevo: es un artefacto de distribución orientado al motor de inferencia local XeWay, diseñado para ejecutar el modelo en GPUs Intel Arc (Alchemist y Battlemage) con una API compatible con OpenAI y Anthropic.

El modelo subyacente consta de 42 bloques: un bloque denso inicial y 41 capas MoE con 512 expertos enrutados y 16 activos por token, más 4 capas Engram y un borrador especulativo DFly2.1 de 5 capas. Este paquete aplica una cuantización agresiva de 2,25 y 3,25 bits por peso, reduciendo el tamaño total a 122,1 GB (113,7 GiB) y la huella residente en VRAM a 52,7 GB (49,1 GiB), con la tabla Engram de 67,3 GB transmitida bajo demanda en lugar de residente.

Su relevancia radica en que demuestra inferencia de un MoE de gran escala totalmente residente en VRAM en tres tarjetas Intel Arc Pro B70 de 32 GB con contexto de 131.072 tokens, algo que las cuantizaciones de 4 bits habituales no permiten en ese hardware. La información pública del repositorio es escasa (0 descargas, 1 like, creado el 28 de diciembre de 2026) y buena parte de los datos de arquitectura del modelo original no están disponibles en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 42 bloques (1 denso inicial + 41 capas MoE con 512 expertos enrutados y 16 activos por token), 4 capas Engram, atención con ventana deslizante y capas de atención dispersa, más borrador especulativo DFly2.1 de 5 capas |
| Parametros totales | no disponible |
| Parametros activos | 16 expertos activos por token sobre 512 enrutados por capa (cifra de parámetros activos totales no disponible) |
| Longitud de contexto | 131.072 tokens (configuración medida con `--max-context 131072`) |
| Tipos de cuantizacion | Precisión mixta: 21 roles (bloques frontera `blk.1, 2, 40, 41` y `down_proj` de 9 capas dispersas/DFly) en AutoRound3 con MSE-clipping y mínimos cuadrados, grupo 128, 3,25 bpw; 102 roles de ventana deslizante en AutoRound2 con MSE-clipping y afinidad afín de mínimos cuadrados, grupo 128, 2,25 bpw; proyecciones densas, LM head y embeddings en GGML Q8_0; normas, routers, indexadores y hyper-connections en F32 exacto; tabla Engram en Q8_0 (102 B/fila) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia "other" con nombre específico) |
| Formato de pesos | Paquete XeWay Native propio (`xeway-native-plain-v1`): `xeway_model.json`, `experts.bin`, `tensors.bin`, `dfly/tensors.bin` y directorio `tokenizer/`. No usa GGUF |
| Tamano del repositorio | 298,7 GB (tamano del paquete declarado: 122,1 GB / 113,7 GiB; residente en VRAM: 52,7 GB / 49,1 GiB) |
| Tokenizador | BPE nativo `hy_v4`, vocabulario de 120.832 tokens, 119.744 fusiones, mapeo especial `:opensource` y plantilla de chat |
| Capacidades multimodales | no (paquete de solo texto, `max_par: 1`) |
| Hardware objetivo | GPUs Intel Arc Alchemist y Battlemage mediante XeWay |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente combina un bloque denso de entrada con 41 capas de mezcla de expertos (512 expertos enrutados por capa y 16 activos por token), 4 capas Engram y un mecanismo de atención con ventana deslizante además de capas con atención dispersa. El paquete conserva el borrador especulativo DFly2.1 presente en el checkpoint, compuesto por 5 capas que apuntan a las capas objetivo 25, 29, 33, 37 y 41 del modelo principal, con 97 tensores y 2.064.383.232 bytes. Este borrador se almacena con vectores F32 protegidos, proyecciones BF16 y tensores `k_b`/`v_b` por cabeza y un `lm_head` privado en Q8_0.

El proceso de cuantización de este paquete es una segunda etapa sobre la cuantización AutoRound MXFP4/MXFP8 de Intel, fijada en la revisión `ef8237b5816e966177ce025a6420dca28d3944fc`. La estrategia protege las capas de frontera y las proyecciones `down_proj` de las 9 capas objetivo del borrador especulativo, que reciben cuantización AutoRound3 optimizada por error cuadrático medio con recorte y solución de mínimos cuadrados por grupo de 128 (3,25 bpw), mientras que los 102 roles restantes de la ventana deslizante se cuantizan a AutoRound2 con recorte óptimo en Morse y afinidad afín en forma cerrada (2,25 bpw). Dense, embed y head van en Q8_0 y la tabla Engram de 660.006.416 × 96 se almacena en Q8_0 (67.320.654.432 bytes) para ser transmitida bajo demanda en lugar de permanecer residente.

No consta en la información proporcionada ningún dato sobre volumen de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO, ni sobre innovaciones en atención lineal más allá de las mencionadas. La innovación destacable del paquete es precisamente la cuantización heterogénea guiada por la importancia de cada rol dentro de la red y la preservación del borrador especulativo, que en la configuración medida alcanzó una tasa de aceptación del 22,7% (2.497 de 10.980 borradores aceptados).

## Capacidades

- Generación de texto en modo solo texto (`max_par: 1`), con soporte de plantilla de chat nativa del tokenizador `hy_v4`.
- Razonamiento y matemáticas básicas: la batería de comprobación del autor incluye una operación corta (`391`, repetida dos veces de forma idéntica) y la prueba determinista codiciosa `q0..q8` superada 9/9.
- Tool calling / function calling: supera 40 de 40 llamadas en la prueba `qual.py tools`; el motor expone API compatible con OpenAI y Anthropic, incluido el endpoint `/v1/messages`.
- Razonamiento multi-paso y agentes: el tamaño de contexto de 131.072 tokens permite cadenas de herramientas largas, y el repositorio especifica la existencia de plantilla de chat para conversación estructurada.
- Recuperación de información en contexto largo: medida con agujas (needles) a 8.000, 32.000 y 120.000 tokens, con acierto en los tres casos.
- Decodificación especulativa mediante el borrador integrado DFly2.1 (5 capas, capas objetivo 25, 29, 33, 37 y 41) y el modo `--draft mtp` del motor.
- Soporte de streaming SSE comprobado en las pruebas del autor.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de pensamiento extendido: no disponibles (el paquete es explícitamente solo texto).

## Casos de uso

- Servicio local de atención al cliente con contexto largo: el modelo puede gestionar conversaciones multi-turno con historiales superiores a 100.000 tokens gracias a la ventana de 131.072 tokens medida, y el reparto por capas en varias tarjetas Intel Arc permite atenderlo sin depender de GPU de centro de datos. Resulta adecuado porque el paquete está calibrado para ejecutarse residente en VRAM con `--layer-split` y mantiene la calidad en recuperación de aguja a 120.000 tokens.
- Agentes con llamadas a herramientas sobre backend propio: con 40/40 en la prueba de tool calling y API compatible con OpenAI y Anthropic, puede insertarse como servidor local detrás de frameworks de agentes sin cambiar el código cliente; la decodificación especulativa mitiga la penalización de latencia del cuantizado agresivo.
- Generación de código asistida en estación de trabajo con GPU Intel Arc: el modelo soporta chat con plantilla nativa y streaming SSE; integrándolo en un plugin que consuma la API compatible con OpenAI, se obtiene un asistente local sin salida de datos, condicionado a que el hardware objetivo sea Alchemist o Battlemage.
- Análisis de documentos extensos fuera de línea: con 131.072 tokens de contexto y agujas verificadas a 117.685 tokens de entrada, puede resumir contratos, informes técnicos o registros largos en una sola pasada, evitando pipelines de RAG cuando el corpus cabe en contexto.
- Entorno de investigación en cuantización de precisión ultra baja: el paquete documenta de forma reproducible las decisiones de cuantización (roles protegidos, bpw por grupo, bytes por tensor y SHA-256 de cada archivo), lo que permite comparar contra los paquetes hermanos MXFP4 e INT3 y medir el impacto de cada escalón de bpw.
- Evaluación comparativa de motores y hardware Intel: las métricas de 29,0 tok/s medianos agregados y 34,0 tok/s por chat en 3× Arc Pro B70 permiten al investigador probar el rendimiento de la pila XeWay frente a otras alternativas en el mismo absoluto de VRAM.
- Despliegue de un asistente on-premise en estaciones con varias tarjetas Arc de 32 GB: la ocupación medida de 16,0 / 16,9 / 25,9 GiB sobre el total de 31,9 GiB en cada tarjeta deja margen suficiente para atender peticiones concurrentes moderadas con el contexto máximo configurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. El autor sí publica mediciones propias de funcionamiento y calidad determinista, que se recogen a continuación.

| Comprobacion | Resultado |
|---|---|
| Arranque del servidor y VRAM | 66,02 s; VRAM 16,0 / 16,9 / 25,9 GiB sobre 31,9 GiB por tarjeta (3× Intel Arc Pro B70 32 GB) |
| Pruebas funcionales y escalera de contexto | 8/8 comprobaciones no gramaticales superadas: matemática corta (`391`, 2 veces idéntica), streaming SSE, `/v1/messages` de Anthropic, agujas a 8.000 (7.925 tokens en 6,286 s), 32.000 (31.445 tokens en 26,281 s) y 120.000 (117.685 tokens en 136,075 s); límite excedido devuelve HTTP 400 |
| Tool calling (`qual.py tools`, 40 llamadas) | 40/40 superadas |
| Calidad determinista codiciosa (`q0..q8`) | 9/9 superadas en 513,4 s |
| Decodificación (`c=1`, 4 prompts de escritura × 512 tokens, sin modo de pensamiento, temperatura 0, 2 repeticiones) | 29,0 tok/s mediana agregada; 34,0 tok/s por chat |
| Aceptación del borrador DFly2.1 | 22,7% (2.497 / 10.980 borradores aceptados) |

Configuración empleada: `--layer-split 12,25 --split-device 1,2 --max-context 131072 --mmap-experts --spec 8 --max-t 8 --draft mtp`, con `xe0`, `xe1` y `xe2`, 91,7 GiB de RAM, almacenamiento local SATA SSD o NVMe y compilación `release/xeway-2.0.0` con `-DXEWAY_INTEL_ONLY=ON`. Los 20.992 de 20.992 slots quedaron residentes al 100% en VRAM a 131K. Quedan sin medir, según el propio autor, las configuraciones de una, dos y cuatro o más tarjetas, las de menor VRAM, el hardware Alchemist, la visión nativa (el paquete es solo texto) y la sonda completa de 24 preguntas con muestreo y codicia.

## Requisitos de hardware

- VRAM residente: 52,7 GB (49,1 GiB) para dense y expertos, más la tabla Engram de 67,3 GB (62,7 GiB) transmitida bajo demanda desde almacenamiento, y el borrador DFly2.1 de 2,06 GB.
- Configuración mínima verificada: 3× Intel Arc Pro B70 de 32 GB con reparto de capas `--layer-split 12,25` y `--split-device 1,2`, más 91,7 GiB de RAM del sistema; el sistema informa de 20.992 de 20.992 slots residentes en VRAM a 131.072 tokens.
- GPUs compatibles: exclusivamente Intel Arc Alchemist y Battlemage, por ser el motor XeWay específico de esa familia (`-DXEWAY_INTEL_ONLY=ON`). No consta soporte de NVIDIA ni AMD en la información disponible.
- Consumo en tarjetas de la prueba: 16,0 GiB, 16,9 GiB y 25,9 GiB sobre 31,9 GiB en cada Arc Pro B70.
- Almacenamiento: el repositorio ocupa 298,7 GB y el paquete 122,1 GB; el autor reporta mediciones con SATA SSD y NVMe, y recomienda almacenamiento rápido porque la tabla Engram se transmite bajo demanda.
- Motor de despliegue: XeWay (`release/xeway-2.0.0`, `engine/xestrata-engine`), no compatible con vLLM, llama.cpp, Ollama ni TGI al usar un formato de pesos propio `xeway-native-plain-v1` sin GGUF.
- Arranque e interacción: servidor listo en 66,02 s; API compatible con OpenAI y Anthropic, incluido streaming SSE.
- Rendimiento: 29,0 tok/s medianos agregados y 34,0 tok/s por chat con `c=1`, especulación con 8 borradores y aceptación del 22,7%.

## Comparativa con modelos similares

| Modelo | Tamano del paquete | VRAM residente | Cuantizacion de expertos | Contexto | Licencia |
|---|---|---|---|---|---|
| Hy4.1-Flash-AutoRound-Native-INT2 (este) | 122,1 GB (113,7 GiB) | 52,7 GB (49,1 GiB) | 21 roles AutoRound3 (3,25 bpw) + 102 roles AutoRound2 (2,25 bpw) | 131.072 tokens | tencent-hy-license |
| Hy4.1-Flash-AutoRound-Native-INT3 | 140,7 GB (131,0 GiB) | 71,3 GB (66,4 GiB) | 21 roles MXFP4 sin pérdida + 102 roles AutoRound3 (3,25 bpw) | no disponible | tencent-hy-license |
| Hy4.1-Flash-AutoRound-Native-MXFP4 (principal) | 156,1 GB (145,3 GiB) | 86,7 GB (80,7 GiB) | MXFP4 sin pérdida (41 capas, 4,25 bpw) | no disponible | tencent-hy-license |
| intel-ai/Hy4.1-flash-MXFP4-AutoRound | no disponible | no disponible | MXFP4 / MXFP8 (no detallado) | no disponible | no disponible |

Los tres paquetes XeWay comparten dense, embed, head y tabla Engram en Q8_0, borrador DFly2.1 y tokenizador idéntico; difieren en el tratamiento de expertos. El INT2 es el que más reduce la huella residente (49,1 GiB frente a 66,4 y 80,7 GiB), a costa de bajar de 4,25 a 2,25 bpw en 102 roles. No se han encontrado modelos comparables de otros autores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un paquete de cuantización, no un modelo nuevo. Su calidad depende íntegramente de `tencent/Hy4.1-flash` y de la cuantización intermedia de Intel; no hay datos de evaluación estándar publicados que permitan atribuir la calidad del paquete.
- Los 102 roles cuantizados a 2,25 bpw en grupo de 128 introducen error de cuantización no medido en tareas abiertas. El propio autor deja sin medir la sonda completa de 24 preguntas con muestreo y codicia.
- El borrador especulativo DFly2.1 tiene una tasa de aceptación baja, del 22,7%, por lo que la ganancia de velocidad puede ser limitada frente a la decodificación sin especulación.
- Exclusivo de GPUs Intel Arc y del motor XeWay: no hay GGUF ni compatibilidad con llama.cpp, vLLM, Ollama o TGI; usar este paquete ata el despliegue a una pila de software todavía en versión 2.0.0.
- La transmisión bajo demanda de la tabla Engram (67,3 GB) convierte el rendimiento en dependiente del almacenamiento y añade latencia; conviene prever NVMe y suficiente ancho de banda.
- Solo texto: no hay visión ni audio en este paquete (`max_par: 1`), al contrario que otras variantes del modelo base.
- Idiomas soportados no documentados: sin lista oficial, las capacidades multilingües son desconocidas.
- Requiere un mínimo medido de tres Intel Arc Pro B70 de 32 GB, hardware de gama profesional no disponible en GPU de consumo; las configuraciones de una, dos, cuatro y más tarjetas no están verificadas.
- Licencia `tencent-hy-license` (categoría "other"): no es de código abierto estándar. Antes de cualquier uso comercial es obligatorio revisar los términos enlazados en el repositorio.
- Riesgo de alucinación inherente a los modelos de lenguaje: el repositorio no documenta taxa de alucinación ni mecanismo de mitigación más allá del contexto largo y la búsqueda de agujas.
- Hay un fallo conocido reportado por el propio autor: la respuesta a límite excedido con `json_schema` topa con un error preexistente de `plain_generate.cpp` (campo `default_eos` vacío en paquetes nativos), no imputable al paquete pero presente en la pila.
- No constan datos sobre sesgos del modelo, composición del corpus de entrenamiento ni filtros de seguridad aplicados.
- Verificar integridad: los SHA-256 de `xeway_model.json`, `experts.bin`, `tensors.bin` y `dfly/tensors.bin` están publicados en el archivo; conviene comprobarlos tras la descarga.
- Nota de contexto: no se han comprobado combinaciones adicionales más allá del tamaño del repositorio (que duplica el paquete publicado, 298,7 GB frente a 122,1 GB), por lo que el espacio en disco debe preverse con margen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT2
- Paquete principal MXFP4: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-MXFP4
- Paquete INT3: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT3
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Cuantización intermedia de Intel: https://huggingface.co/intel-ai/Hy4.1-flash-MXFP4-AutoRound
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
