# orcarouter/Inkling-2-Mini-abliterated-GGUF

## Resumen

Inkling-2-Mini-abliterated-GGUF es una cuantización en formato GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario orcarouter. Se trata de una variante "abliterated", es decir, con las direcciones de rechazo (refusal directions) eliminadas del espacio de activaciones mediante la técnica de abliteration, lo que da como resultado un modelo "uncensored" que no aplica los filtros de seguridad habituales del modelo original. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 26.070.385.152 parámetros totales y está orientado a generación de texto conversacional en inglés.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE de gran tamaño (26B parámetros totales), una cuantización mixta (mixed-precision) con calibración imatrix para llama.cpp, y la modificación abliterated que elimina los mecanismos de rechazo. El repositorio acumula 36.270 descargas y 410 likes, lo que indica una adopción significativa en la comunidad de inferencia local. La licencia Apache 2.0 del modelo base se mantiene, aunque el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.

El modelo está pensado para despliegue local mediante llama.cpp y herramientas compatibles con GGUF, con un tamaño de repositorio de 27,4 GB que sugiere múltiples niveles de cuantización disponibles. Su ventana de contexto, composición del dataset de entrenamiento y detalles del proceso de alineación del modelo base no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (según tags del repo) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mixed-precision e imatrix (según tags); niveles concretos no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base thinkingmachines/Inkling-2-Mini es un transformer con arquitectura Mixture of Experts, según los tags del repositorio (`moe`). El recuento de parámetros totales asciende a 26.070.385.152, aunque no se dispone del número de parámetros activos por token ni del número de expertos ni de la top-k de enrutamiento. Tampoco está disponible la longitud de contexto nativa ni la composición del dataset de entrenamiento (número de tokens, proporción de código, matemáticas o multilingüe).

La variante publicada por orcarouter aplica abliteration sobre el modelo base: se identifican las direcciones de activación asociadas al rechazo de peticiones y se proyectan fuera del espacio de representaciones, de modo que el modelo deja de activar respuestas de negativa. La cuantización emplea una estrategia de precisión mixta con calibración imatrix (importance matrix), técnica que asigna bits de forma no uniforme según la sensibilidad de cada tensor, preservando mejor la calidad en capas críticas frente a una cuantización uniforme. No se dispone de información sobre si el modelo base utilizó RLHF, DPO u otra técnica de alineación, ni sobre innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Razonamiento y respuesta a instrucciones, heredado del modelo base (sin datos específicos de benchmarks).
- Generación de código: capacidad esperable en un modelo de 26B parámetros, aunque no confirmada con evaluaciones publicadas en la información disponible.
- Matemáticas: no hay datos específicos disponibles.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo de idiomas del repositorio.
- Modo "uncensored": la abliteration elimina los rechazos, por lo que el modelo responde a peticiones que el modelo base declinaría.
- Sin capacidades de visión ni audio indicadas en los tags.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE abliterated frente al original, comparando tasas de rechazo, calidad de respuesta y derivas en dominios sensibles en entornos controlados de laboratorio.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa con temáticas adultas o controvertidas que el modelo base rechazaría, ejecutada localmente mediante llama.cpp.
- Despliegue local en estaciones de trabajo: al estar en formato GGUF, se integra en llama.cpp, Ollama o interfaces compatibles, permitiendo inferencia sin conexión y sin enviar datos a terceros.
- Prototipado de asistentes conversacionales en inglés: el modelo puede gestionar diálogos multi-turno, aunque la ventana de contexto no está documentada y debe verificarse empíricamente antes de usarla en producción.
- Evaluación de cuantizaciones mixtas con imatrix: sirve como caso de estudio para medir la pérdida de calidad de la cuantización mixta frente a los pesos originales en un MoE de 26B.
- Generación de código en pipelines internos: con las precauciones propias de un modelo uncensored, puede emplearse para autocompletado o generación de scripts en herramientas de desarrollo locales.
- Fine-tuning posterior: al conservar la licencia Apache 2.0, puede servir como base para ajustes específicos de dominio, siempre que se asuma la ausencia de filtros de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 27,4 GB, por lo que la cuantización de mayor tamaño rondará esa cifra y las de menor nivel (Q4, Q5) requerirán entre 14 y 20 GB aproximadamente, aunque estos valores son estimaciones y no datos confirmados.
- GPU recomendadas: para las cuantizaciones de mayor tamaño, GPUs con 24 GB o más (RTX 3090, RTX 4090, A100 40GB, H100); para cuantizaciones bajas, GPUs de 16 GB podrían ser suficientes, sin confirmación oficial.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantizaciones Q4/Q5; en GPUs de 16 GB solo con cuantizaciones agresivas y posible offload a RAM.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, interfaces compatibles con GGUF y servidores con soporte de endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| orcarouter/Inkling-2-Mini-abliterated-GGUF | 26,07B (MoE) | no disponible | Apache 2.0 | GGUF | Variante abliterated, acceso gated |
| thinkingmachines/Inkling-2-Mini | 26,07B (MoE) | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base con alineación de seguridad |
| Otros MoE abliterated de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas verificadas en la información proporcionada |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo: el modelo responderá a peticiones dañinas, ilegales o éticamente problemáticas sin filtros, lo que exige supervisión humana y políticas de uso estrictas en cualquier despliegue.
- Riesgo elevado de alucinación: no hay datos de evaluación que permitan cuantificar la fiabilidad factual; en un modelo uncensored, la ausencia de rechazo puede aumentar la confianza aparente en respuestas incorrectas.
- Idiomas: solo inglés documentado; el rendimiento en castellano no está garantizado.
- Contexto: la longitud de ventana no está disponible, por lo que no debe asumirse un contexto largo sin verificación previa.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated) y requiere aceptar condiciones; además, la responsabilidad legal del uso de un modelo uncensored recae en el desplegador.
- Calidad de cuantización: la precisión mixta con imatrix reduce pero no elimina la degradación respecto a los pesos originales; conviene validar la cuantización elegida en la tarea concreta.
- Procedencia: el publicador es un usuario individual (orcarouter), no el equipo original de Thinking Machines; no hay garantías de soporte ni mantenimiento.
- Sesgos: no se dispone de análisis de sesgos del modelo base ni de la variante abliterated; la eliminación de rechazos puede amplificar sesgos presentes en los datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
