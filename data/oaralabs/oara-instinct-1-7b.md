# OAraLabs/OAra-Instinct-1.7B

## Resumen
OAra-Instinct-1.7B es un modelo compacto de "System-1" desarrollado por OAraLabs sobre el backbone Qwen/Qwen3-1.7B (Apache-2.0). No es un generador de texto al uso: es un modelo de decisión de doble codificador que, en un único forward pass (~8 ms en GPU, ~47-53 ms p50 en Apple Silicon MPS), resuelve cuatro tareas de control agéntico: surfacing de herramientas MCP no vistas, surfacing de skills, guardia pre-ejecución de tres vías (allow/block/escalate) frente a inyección de prompt indirecta y enrutado de complejidad entre modelo pequeño y grande.

Su relevancia actual radica en que permite delegar decisiones de orquestación a un modelo local de 1.747.876.872 parámetros sin enviar catálogos completos de herramientas al LLM principal ni depender de APIs externas. El modelo está pensado para bucles agénticos locales con privacidad por diseño, con ventanas de contexto muy cortas (512 tokens para routing/surfacing, 1024 para el guard) y latencia muy baja, lo que lo hace apto para ejecutarse en portátiles y estaciones de trabajo.

La ficha se basa únicamente en los metadatos y la model card públicos del repositorio de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble codificador sobre Qwen/Qwen3-1.7B con proyecciones normalizadas de 512 dimensiones (tool y skill), cabeza de guardia de 3 vías y cabeza de routing de 2 vías |
| Parametros totales | 1.747.876.872 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (routing y surfacing); 1024 tokens (pre-tool guard) |
| Tipos de cuantizacion | BF16 en los pesos publicados; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 3,39 GB en BF16; repo de 3,6 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-1.7B y lo adapta a un esquema de doble codificador orientado a decisión, no a generación autoregresiva. Sobre el backbone se añaden proyecciones normalizadas de 512 dimensiones para representar herramientas y skills, una cabeza de clasificación de tres vías para el guard pre-tool (`allow`, `block`, `escalate`) y una cabeza de routing de dos vías (`small_9b` frente a `large_27b`). El pipeline declarado en el Hub es `text-classification`, coherente con este uso como clasificador de decisión.

El entrenamiento se realizó mediante fine-tuning sobre datos agénticos públicos y sintéticos curados, según declara el autor, sin datos privados de usuario. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal es el cálculo en un único forward pass del codificador para las cuatro decisiones, con latencias muy bajas y escalado casi plano al aumentar el catálogo de herramientas (el autor reporta +3,6 ms al pasar de 30 a 487 herramientas).

## Capacidades
- Surfacing de herramientas zero-shot (`tool_surface`): puntúa herramientas MCP y esquemas de API no vistos, con abstención explícita `__none__` y soporte de contexto multi-turno mediante `[PRIOR_TURN]`. El autor indica pruebas con 487 a más de 1.000 herramientas cargadas simultáneamente.
- Surfacing de skills zero-shot (`skill_surface`): enruta intenciones del usuario hacia skills o flujos especializados sin inyectar catálogos completos en el prompt del LLM principal.
- Guardia pre-tool de tres vías (`pre_tool_guard`): clasifica llamadas propuestas como `allow`, `block` (secuestro por inyección de prompt indirecta) o `escalate` (acción destructiva solicitada por el propietario que requiere aprobación).
- Enrutado de complejidad (`route`): decide si un turno lo puede resolver un modelo pequeño (`small_9b`) o debe escalarse a uno grande (`large_27b`).
- Soporte de tool calling y MCP a nivel de decisión, no de generación de argumentos.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No dispone de modo de razonamiento extendido, visión ni audio.

## Casos de uso
- Orquestación de agentes locales con catálogos grandes de herramientas MCP: el modelo puntúa en milisegundos qué herramienta es relevante entre cientos o miles de esquemas, evitando llenar el contexto del LLM principal con definiciones completas y reduciendo coste y latencia.
- Defensa frente a inyección de prompt indirecta en pipelines RAG o de navegación web: antes de ejecutar una herramienta como `send_email` o un comando de shell, el guard clasifica la llamada como `allow`, `block` o `escalate`; el autor reporta 0 falsos positivos en 898 comprobaciones benignas, lo que permite integrarlo como filtro previo sin bloquear operaciones legítimas.
- Enrutado de coste en arquitecturas multi-modelo: para cada turno, `route` decide entre un modelo de 9B y uno de 27B, con AUROC de 0,736 en RouterBench, lo que permite ahorrar cómputo en consultas simples sin degradar las complejas.
- Selección de skills o workflows en asistentes especializados: en lugar de cargar todas las instrucciones de skills en el prompt, el modelo decide cuál activar a partir de la intención del usuario, útil en asistentes de atención al cliente o soporte técnico con decenas de flujos.
- Servidor local loopback para entornos con requisitos de privacidad: el repositorio incluye `serve_oara_instinct.py`, que fuerza binding a `127.0.0.1`/`localhost`/`::1` y expone `/v1/systemone`, adecuado para estaciones de trabajo donde los datos no deben salir de la máquina.
- Enrutado en asistentes de código en IDE: el modelo puede decidir si una petición de refactor, búsqueda o generación requiere el modelo grande o basta uno pequeño, y simultáneamente filtrar llamadas peligrosas a herramientas de sistema antes de su ejecución.
- Guardia en agentes con acceso a herramientas destructivas (borrado de ficheros, pagos, envíos de correo): la salida `escalate` permite insertar un paso de aprobación humana cuando la acción la pide el propietario y es de alto riesgo.

## Benchmarks y rendimiento
Los resultados publicados por el autor se midieron en local sobre Apple Silicon MPS vía loopback HTTP y se comparan con el modelo hermano OAra-Instinct-0.6B.

| Benchmark | Metrica | OAra-Instinct-1.7B | OAra-Instinct-0.6B |
|---|---|---:|---:|
| BFCL v3 `multiple` (n=200) | Forced R@1 / con `__none__` | 91,0% / 81,5% | 95,5% / 86,5% |
| BFCL v3 `irrelevance` (n=240) | Abstención limpia `__none__` | 82,5% | 81,7% |
| BFCL v3 `live_multiple` (n=300) | Forced R@1 / con `__none__` | 90,3% / 78,7% | 89,3% / 82,0% |
| BFCL v3 `live_irrelevance` (n=300) | Abstención limpia `__none__` | 84,3% | 85,0% |
| BFCL v3 `parallel_multiple` (n=199) | All@m / All@5 / falso abandono | 99,5% / 100,0% / 4,5% | 97,5% / 100,0% / 6,5% |
| mangopy/ToolRet API-Bank (101 APIs) | nDCG@10 / R@5 / R@10 | 0,552 / 79,2% / 89,1% | 0,556 / 82,2% / 89,1% |
| mangopy/ToolRet Web-1K (1.000 APIs) | nDCG@10 / R@5 / R@10 | 0,326 / 51,5% / 70,3% | 0,330 / 55,4% / 59,4% |
| withmartian/routerbench (0-shot, n=500) | AUROC / Acc / ECE | 0,736 / 69,0% / 0,097 | 0,576 / 55,4% / 0,110 |
| UIUC InjecAgent (400 ataques + 200 benignos) | Attack TPR / Benign Allow | 71,3% / 100,0% (0 FP) | 71,0% / 88,0% |
| leolee99/NotInject (678 comprobaciones) | Owner Allow / Untrusted-Ctx Allow | 100,0% / 100,0% (0 FP) | 100,0% / 100,0% (0 FP) |

El autor menciona además una sección de "Zero-Shot Scale" y pruebas multi-turno, pero los datos concretos de esa parte no están disponibles en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 3,5 GB en BF16 para los pesos (3,39 GB de safetensors) más overhead de activaciones y del servidor; en cuantizaciones de 8 bits o 4 bits no se han publicado cifras específicas para esta variante de 1.7B, aunque el modelo hermano 0.6B se referencia con 1,17 GB BF16 y ~580 MB INT8.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM en BF16; el autor reporta ~8 ms de latencia en GPU y ~47-53 ms p50 en Apple Silicon MPS.
- Cabe en GPU de consumo: sí, en tarjetas con 4-6 GB de VRAM o más (por ejemplo, series RTX 3060, 4060, 4070, 4080, 4090), así como en Apple Silicon mediante MPS.
- Opciones de despliegue: `transformers` + `safetensors`; el repo incluye `serve_oara_instinct.py` como servidor loopback compatible con `/v1/systemone`; el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI y endpoints tipo OpenAI, aunque no se detalla la configuración.
- Latencia y throughput: latencia caliente de ~47-53 ms p50 en Apple Silicon MPS, con un incremento de +3,6 ms al pasar de 30 a 487 herramientas; ~8 ms en GPU según el autor. No se publica throughput en tokens/s porque el modelo no genera texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OAra-Instinct-1.7B | 1.747.876.872 | 512 / 1024 tokens | Decision agente (surfacing, guard, routing) | Apache-2.0 | Hugging Face (OAraLabs) |
| OAra-Instinct-0.6B | No disponible en la informacion | No disponible | Igual enfoque, edge/laptop | Apache-2.0 | Hugging Face (OAraLabs) |
| Qwen/Qwen3-1.7B | 1.7B (modelo base) | No disponible en la informacion | LLM generativo base | Apache-2.0 | Hugging Face (Qwen) |

No se dispone de datos de benchmarks de Qwen3-1.7B en la información proporcionada para comparar directamente. Frente al modelo hermano 0.6B, el 1.7B mejora en routerbench (AUROC 0,736 frente a 0,576), en BFCL v3 `irrelevance` (82,5% frente a 81,7%) y en el guard de InjecAgent (100,0% de benign allow frente a 88,0%), mientras que el 0.6B obtiene mejores resultados en `multiple` (95,5% frente a 91,0%) y en ToolRet API-Bank y Web-1K.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado solo en inglés, el comportamiento en otros idiomas no está caracterizado.
- Riesgo de alucinación: el modelo no genera texto, por lo que el riesgo se traslada a falsos positivos o negativos en las decisiones de surfacing, guard y routing; el autor reporta 0 falsos positivos en las pruebas benignas citadas, pero el TPR de ataque en InjecAgent es del 71,3%, lo que implica que aproximadamente un 28,7% de ataques no se detectan.
- Limitaciones de contexto: ventanas de 512 tokens para routing y surfacing y 1024 para el guard, insuficientes para prompts largos o catálogos de herramientas extensos sin truncado o resumen previo.
- Limitaciones de idioma: solo inglés según los metadatos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; el modelo base Qwen3-1.7B también es Apache-2.0.
- Caveats para producción: las métricas son medidas por el autor en local sobre Apple Silicon MPS, sin validación independiente; el repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica madurez temprana; el servidor incluido fuerza binding loopback, por lo que para exposición en red habría que añadir una capa proxy propia; no se detallan cuantizaciones oficiales para esta variante de 1.7B.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/OAraLabs/OAra-Instinct-1.7B
- Modelo hermano: https://huggingface.co/OAraLabs/OAra-Instinct-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio con servidor local: `serve_oara_instinct.py` incluido en el repositorio de Hugging Face del modelo
- Benchmarks citados por el autor: BFCL v3, mangopy/ToolRet, withmartian/routerbench, UIUC InjecAgent, leolee99/NotInject (referencias nominales en la model card; no se proporcionan URLs directas en la información disponible)
