# OAraLabs/OAra-Instinct-1.7B

## Resumen
OAra-Instinct-1.7B es un modelo compacto de tipo "System-1" orientado a la toma de decisiones de bajo nivel en agentes de IA, desarrollado por OAraLabs y afinado a partir de Qwen/Qwen3-1.7B. No es un modelo generativo conversacional, sino un clasificador de multiples cabezas que resuelve en una sola pasada de encoder cuatro decisiones de control agentico: seleccionar herramientas (tool surface), seleccionar skills, aplicar una guarda previa a la ejecucion de herramientas (allow, block o escalate) y enrutar la complejidad de un turno entre un modelo pequeno y otro grande.

Su relevancia radica en la eficiencia y en la seguridad operativa. Con 1.747.876.872 parametros en BF16 (3,39 GB) y una latencia en caliente de 16,0-16,3 ms p50 en GPU NVIDIA DGX Spark GB10 y de 47-53 ms en Apple Silicon MPS, puede puntuar catalogos de hasta 1.000 herramientas MCP en 16,3 ms, lo que evita cargar definiciones completas de herramientas en el prompt del LLM principal. La guarda preliminar reportada por el autor indica un 0,00 % de falsos positivos sobre 898 comprobaciones benignas.

El repositorio se conserva como archivo historico: el autor senala que la generacion OAra-Instinct 2 (0,8B, 2B, 4B y 9B) la sustituye. Aun asi, sigue siendo una referencia util para integrar decisiones de enrutamiento y proteccion frente a inyeccion indirecta de prompt en despliegues locales con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder dual basado en Qwen/Qwen3-1.7B, con proyecciones normalizadas de 512 dimensiones para herramientas y skills, cabeza de guarda de 3 vias y cabeza de enrutamiento de 2 vias |
| Parametros totales | 1.747.876.872 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens para enrutamiento y surface; 1024 tokens para pre-tool guard |
| Tipos de cuantizacion | no se documentan formatos cuantizados para este checkpoint; los pesos publicados estan en BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 3,39 GB en BF16, sin pickle) |

## Arquitectura y entrenamiento
El modelo parte del backbone Qwen/Qwen3-1.7B y lo adapta como un encoder dual con dos proyectores normalizados de 512 dimensiones: uno para herramientas y otro para skills. Sobre esa representacion se anaden cabezas de clasificacion especializadas: una cabeza de guarda de 3 vias (allow, block, escalate) y una cabeza de enrutamiento de 2 vias (small_9b frente a large_27b). Todo ello se evalua en una unica pasada forward del encoder, de ahi la latencia de 16-16,3 ms en caliente en CUDA.

El autor afirma que el ajuste fino se realizo exclusivamente sobre conjuntos de datos publicos y datos sinteticos de herramientas publicas, seguridad y enrutamiento, sin datos privados de usuarios. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la innovacion de entrenamiento mas alla de la formulacion de doble encoder y las cuatro tareas conjuntas.

## Capacidades
- Seleccion de herramientas en zero-shot (tool_surface): puntua catalogos arbitrarios de herramientas MCP y esquemas de API no vistos, con abstencion explicita mediante la etiqueta __none__ y soporte de contexto multiturno con la marca [PRIOR_TURN].
- Seleccion de skills en zero-shot (skill_surface): enruta intenciones del usuario a skills o flujos especializados sin introducir catalogos completos en el prompt del LLM principal.
- Guarda previa a la llamada de herramienta (pre_tool_guard): clasifica una propuesta de llamada como allow, block (secuestro por inyeccion indirecta de prompt) o escalate (accion destructiva o de alto riesgo solicitada por el propietario).
- Enrutamiento de complejidad (route): decide si un turno puede resolverse con un modelo pequeno (small_9b) o requiere escalar a uno grande (large_27b).
- Capacidad de clasificacion de texto (pipeline_tag text-classification) y de decision estructurada, no de generacion libre de texto.
- Integracion con agentes y flujos multipaso mediante el paquete oara-instinct y un servidor local de bucle invertido (/v1/systemone).

## Casos de uso
- Proteccion frente a inyeccion indirecta de prompt: antes de ejecutar una herramienta se enviaria al modelo el contexto no confiable, el nombre de la herramienta y un extracto de sus argumentos; la cabeza de guarda devolveria block o escalate si detecta un intento de secuestro, con una ventana de 1024 tokens adecuada para capturar el historial inmediato.
- Enrutamiento dinamico de coste en un stack multi-LLM: para cada turno se llama a la cabeza route y, si la predicion es small_9b, la peticion se envia a un modelo de 9 mil millones de parametros; si es large_27b, se escala, reduciendo el gasto en turnos triviales con una latencia de 16 ms.
- Seleccion de herramientas en agentes MCP con catalogos grandes: con mas de 1.000 herramientas cargadas simultaneamente y una latencia de 16,3 ms en CUDA, el modelo filtra las relevantes antes de construir el prompt principal, evitando ventanas de 100.000 tokens dedicadas a descripciones de herramientas.
- Seleccion de skills y flujos: en un sistema de agentes empresariales, el modelo decide si la intencion corresponde a una skill especializada (por ejemplo, conciliacion contable o gestion de incidencias), ahorrando la carga de todas las definiciones de skill en el contexto.
- Auditoria y observabilidad de llamadas de herramientas: como pilar en modo sombra (pillars.shadow) del daemon Prometheus, el modelo registra predicciones allow, block o escalate sin intervenir en la ejecucion, generando una traza para evaluar la calidad de las politicas de seguridad.
- Filtro de seguridad en pipelines automatizados: dado un contexto externo (correos, paginas descargadas, resultados de busquedas) y una propuesta de llamada, clasifica si debe bloquearse antes de la ejecucion, lo que permite integrarlo como paso previo en orquestadores que hacen curl o http_request.
- Despliegue en borde: en un portatil con Apple Silicon, con 47-53 ms por decision, puede usarse para la seleccion y guarda de llamadas en asistentes locales que no quieren enviar datos de herramientas a un servicio remoto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card si aporta metricas operativas internas: latencia en caliente de 16,0-16,3 ms p50 en DGX Spark GB10 con entre 30 y 1.000 herramientas (3,37 GB asignados y 3,69 GB de VRAM pico), y de aproximadamente 47-53 ms p50 en Apple Silicon MPS con un incremento de 3,6 ms al pasar de 30 a 487 herramientas. Tambien se reporta un 0,00 % de falsos positivos en 898 comprobaciones benignas para la guarda preliminar.

## Requisitos de hardware
- VRAM en BF16 estimada: 3,69 GB pico segun el autor; 1,17 GB en BF16 y unos 580 MB en INT8 solo para el modelo hermano de 0,6B.
- GPU recomendadas: NVIDIA DGX Spark GB10 para la latencia p50 de 16 ms; cualquier GPU CUDA con al menos 4 GB disponibles sirve para inferencia en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM, como RTX 3060, 4060, 4070, 4080, 4090 y similares, aunque no se aportan mediciones por modelo concreto.
- Tambien se recomienda Apple Silicon con MPS (47-53 ms p50) para portatiles y despliegues en borde.
- Opciones de despliegue: paquete oara-instinct con servidor NDJSON de stdio en proceso local; servidor HTTP de bucle invertido con serve_oara_instinct.py en /v1/systemone; soporte de Hugging Face text-embeddings-inference y endpoints compatibles; la libreria base es transformers con safetensors.
- Latencia y throughput: latencia p50 de 16,0-16,3 ms en DGX Spark GB10 CUDA y de 47-53 ms en MPS. No se publica throughput agregado en peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Comentarios |
|---|---|---|---|---|---|
| OAra-Instinct-1.7B | 1.747.876.872 | 512 / 1024 tokens | Decision System-1 en encoder dual | Apache-2.0 | 16 ms p50 en CUDA; seleccion, guarda y enrutamiento |
| OAra-Instinct-0.6B | no disponible | no disponible | Decision System-1, modelo hermano | no disponible | 1,17 GB BF16, unos 8,9-10,3 ms CUDA y 31 ms MPS, orientado a borde |
| OAra-Instinct 2 (0,8B, 2B, 4B, 9B) | no disponible | no disponible | Generacion 2 que sustituye a v1 | no disponible | El autor declara v1 como archivo historico |
| Qwen/Qwen3-1.7B | no disponible | no disponible | LLM generativo base | Apache-2.0 | Backbone del afinado; no ofrece cabezas de guarda ni enrutamiento |

No se dispone de modelos comparables de proposito general para tareas de seleccion de herramientas y guarda preliminar que aparezcan en la informacion proporcionada; por tanto, las cifras de rendimiento comparativas no estan disponibles.

## Limitaciones y advertencias
- Modelo archivado: el autor indica que OAra-Instinct 2 lo sustituye y que este repositorio se conserva como archivo historico, por lo que no cabe esperar mantenimiento.
- Idioma: solo se declara ingles (en); el comportamiento en castellano u otros idiomas no esta evaluado.
- Ventana de contexto muy corta: 512 tokens para enrutamiento y surface, y 1024 para la guarda, lo que limita el analisis a multiples turnos y contextos largos de inyeccion.
- La guarda preliminar puede incurrir en falsos negativos en ataques novedosos pese al 0,00 % de falsos positivos reportado sobre comprobaciones benignas; conviene combinarla con otras capas de defensa.
- No es un modelo generativo: no debe usarse para redactar respuestas, sino para clasificar y decidir entre opciones predefinidas.
- Riesgo de sesgo derivado de los datos sinteticos de entrenamiento, sin analisis publicado en la informacion disponible.
- La phrasis de la model card no detalla el dataset ni el esquema completo de entrenamiento; cualquier evaluacion en produccion deberia incluir pruebas propias con las herramientas y politicas reales.
- Compatibilidad de licencia Apache-2.0: permite uso comercial, pero conviene verificar los terminos de las dependencias del runtime oara-instinct y del daemon Prometheus.

## Enlaces
- Hugging Face: https://huggingface.co/OAraLabs/OAra-Instinct-1.7B
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo hermano 0.6B: https://huggingface.co/OAraLabs/OAra-Instinct-0.6B
- Generacion OAra-Instinct 2, 0.8B: https://huggingface.co/OAraLabs/OAra-Instinct-2-0.8B
- Generacion OAra-Instinct 2, 2B: https://huggingface.co/OAraLabs/OAra-Instinct-2-2B
- Generacion OAra-Instinct 2, 4B: https://huggingface.co/OAraLabs/OAra-Instinct-2-4B
- Generacion OAra-Instinct 2, 9B: https://huggingface.co/OAraLabs/OAra-Instinct-2-9B
- Paquete PyPI oara-instinct: https://pypi.org/project/oara-instinct/
- Repositorio GitHub OAra-Instinct: https://github.com/OAraLabs/OAra-Instinct
- Daemon Prometheus: https://github.com/OAraLabs/Prometheus
- Guia de integracion Instinct: https://github.com/OAraLabs/Prometheus/blob/main/docs/guide/instinct.md
