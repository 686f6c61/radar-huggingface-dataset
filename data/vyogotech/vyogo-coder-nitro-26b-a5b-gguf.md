# vyogotech/Vyogo-Coder-Nitro-26B-A5B-GGUF

## Resumen

Vyogo-Coder-Nitro-26B-A5B-GGUF es una distribucion en formato GGUF de un ajuste fino (fine-tune) de tipo Mixture of Experts (MoE) sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por Vyogo Technologies (vyogotech). El modelo esta orientado al dominio de desarrollo sobre Frappe Framework y ERPNext, segun las etiquetas de la model card (frappe, erpnext, vyogo).

El identificador indica una arquitectura MoE con 26B de parametros totales y 5B de parametros activos por token, aunque la model card advierte explicitamente que el recuento de parametros no ha sido verificado y no debe inferirse tamano de pesos ni VRAM a partir de el. El repositorio ocupa 254,2 GB, coherente con un catalogo de cuantizaciones GGUF de un modelo de ese orden de magnitud.

El estado actual es relevante para cualquier evaluacion: la model card declara que los pesos estan temporalmente retirados por un bloqueo de control de calidad (QA Hold). El checkpoint MoE inicial se retiro tras pruebas interactivas que detectaron olvido catastrofico fuera de dominio, filtracion de tokens multilingues y regresiones de repeticion no capturadas por las evaluaciones de dominio. El autor esta reconstruyendo el corpus de entrenamiento con replay de conocimiento general y codigo general, cobertura de abstencion mas estricta y una puerta automatica anti-colapso antes de publicar los pesos oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun el identificador 26B-A5B; detalles internos no disponibles |
| Parametros totales | 26B (segun identificador, no verificado) |
| Parametros activos | 5B (segun identificador, no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (catalogo de cuantizaciones; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Elastic License 2.0 (ELv2), con atribucion al modelo base Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un ajuste fino de arquitectura MoE sobre thinkingmachines/Inkling-2-Mini. No se detallan en la model card el numero de expertos, la estrategia de enrutamiento, la dimension de las capas ni el mecanismo de atencion. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La model card si documenta el proceso de entrenamiento en terminos cualitativos: el primer checkpoint MoE completo se entreno y se sometio a pruebas interactivas en vivo, que revelaron tres fallos no detectados por las evaluaciones de dominio: olvido catastrofico fuera de dominio, filtracion de tokens multilingues y regresiones de repeticion. Como respuesta, el autor indica que esta reconstruyendo el corpus con replay de conocimiento general y codigo general, cobertura de abstencion mas estricta, convenciones actualizadas de scaffolding de DocType de Frappe y una puerta automatica de QA anti-colapso antes de publicar los pesos oficiales. No se ha publicado informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo y asistencia al desarrollo, con enfasis declarado en Frappe Framework y ERPNext.
- Scaffolding de DocType de Frappe, segun las convenciones actualizadas mencionadas en la model card.
- Razonamiento y generacion de texto general: el autor reconoce que el primer checkpoint tenia carencias fuera de dominio y esta incorporando replay de conocimiento general.
- Capacidad de abstencion: la model card menciona cobertura de abstencion mas estricta en el reentrenamiento, lo que sugiere que el modelo incorpora comportamiento de rechazo ante consultas fuera de su dominio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; la model card reporta filtracion de tokens multilingues como defecto del checkpoint retirado.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Desarrollo de aplicaciones ERPNext: el modelo esta ajustado sobre convenciones de Frappe y ERPNext, por lo que puede asistir en la generacion de controladores, hooks y scripts de personalizacion dentro de ese ecosistema. Su utilidad en produccion depende de que se publiquen los pesos reentrenados.
- Scaffolding de DocTypes: generacion de definiciones de DocType con las convenciones actualizadas que el autor incorpora en el nuevo corpus, reduciendo el trabajo manual de modelado de datos en Frappe.
- Asistente de codigo en IDE para equipos Frappe: integrado como backend GGUF en herramientas locales, puede autocompletar y explicar codigo especifico del framework. La ventana de contexto no esta documentada, por lo que el tamano de los ficheros que puede manejar es incierto.
- Revision de codigo en pipelines de CI: con soporte de inferencia local via llama.cpp u Ollama, podria ejecutarse en un runner para detectar patrones incorrectos en codigo Frappe. Requiere validar primero la tasa de alucinacion del checkpoint final.
- Despliegue en entornos con requisitos de soberania de datos: al ser un modelo GGUF ejecutable en local, encaja en organizaciones que no pueden enviar codigo propietario a APIs externas. La licencia ELv2 impone restricciones que deben revisarse antes de uso comercial.
- Prototipado de asistentes de documentacion tecnica: generacion de documentacion y ejemplos de uso de APIs de Frappe/ERPNext a partir de fragmentos de codigo, siempre que el modelo haya superado la puerta de QA anti-colapso.
- Evaluacion comparativa de MoE dispersos: como objeto de estudio para investigadores interesados en el comportamiento de modelos MoE ajustados a dominio y en tecnicas de replay para mitigar olvido catastrofico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, y menciona que las evaluaciones de dominio existentes no capturaron los fallos detectados en pruebas interactivas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El identificador sugiere 26B de parametros totales y 5B activos, pero la informacion de Hugging Face advierte explicitamente que el recuento de parametros no esta verificado y que no debe inferirse tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; depende del tamano real de los pesos y del nivel de cuantizacion GGUF elegido, datos no publicados.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI.
- Latencia y throughput estimados: no disponible.
- Nota de estado: los pesos estan temporalmente retirados por QA Hold, por lo que el despliegue en produccion no es posible en el momento de redactar esta ficha.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas verificables frente al modelo base y a la categoria de MoE abiertos.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Vyogo-Coder-Nitro-26B-A5B | 26B totales / 5B activos (no verificado) | no disponible | Elastic License 2.0 | Pesos retirados (QA Hold) |
| thinkingmachines/Inkling-2-Mini (modelo base) | no disponible | no disponible | Apache 2.0 | Disponible |
| MoE abiertos de tamano comparable (p. ej. familia Qwen-MoE, Mixtral) | 20B-30B totales, 3B-5B activos | 32K-128K segun modelo | Apache 2.0 o similar | Disponibles |

La comparativa con modelos MoE de la misma categoria no puede hacerse en terminos de rendimiento porque no hay benchmarks publicados para Vyogo-Coder-Nitro. La diferencia principal frente al modelo base es la especializacion en Frappe/ERPNext y el cambio de licencia de Apache 2.0 a Elastic License 2.0.

## Limitaciones y advertencias

- Pesos no publicados: la model card declara un QA Hold y la retirada temporal de los pesos. Cualquier evaluacion o despliegue debe posponerse hasta la publicacion de los pesos oficiales.
- Olvido catastrofico fuera de dominio: documentado en el primer checkpoint MoE, con degradacion del conocimiento general y del codigo general.
- Filtracion de tokens multilingues: defecto detectado en pruebas interactivas del checkpoint retirado.
- Regresiones de repeticion: el modelo retirado producia bucles de repeticion no detectados por las evaluaciones de dominio.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado; el autor menciona cobertura de abstencion como medida en el reentrenamiento, pero no hay metricas publicadas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Licencia: Elastic License 2.0 (ELv2) restringe usos comerciales como ofrecer el software como servicio gestionado y la reventa; es imprescindible revisar el fichero LICENSE antes de cualquier uso en produccion. El modelo base es Apache 2.0, lo que anade obligaciones de atribucion.
- Parametros sin verificar: el recuento 26B-A5B proviene del identificador y no ha sido validado; no debe usarse para dimensionar infraestructura.
- Tamano del repositorio: 254,2 GB, lo que implica un coste de almacenamiento y descarga considerable si se clona el catalogo completo de cuantizaciones.
- Etiqueta work-in-progress: el propio autor clasifica el modelo como trabajo en curso, sin garantias de estabilidad de API ni de comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vyogotech/Vyogo-Coder-Nitro-26B-A5B-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia (referenciada en la model card como ./LICENSE dentro del repositorio): https://huggingface.co/vyogotech/Vyogo-Coder-Nitro-26B-A5B-GGUF/blob/main/LICENSE
- Papers, blogs, repositorios y demos adicionales: no disponible.
