# Thox-ai/thox-cluster-swift

## Resumen

thox-cluster-swift es una distribución y configuración del modelo Ministral 3 8B Instruct de Mistral AI, publicada por Thox-ai bajo el paraguas de su ecosistema THOX. No se trata de un modelo entrenado por el autor: los pesos son los del modelo base de Mistral y THOX aporta la capa de configuración, empaquetado y orquestación distribuida. El repositorio de Hugging Face funciona como página de model card; la build ejecutable se sirve desde Ollama.

El modelo se presenta como la variante más ligera de la familia de clústeres THOX, con una descarga de 6,0 GB en cuantización Q4_K_M (GGUF), orientada a hardware edge modesto. Su capa de pesos es byte-idéntica a la de thox-pro-8b (mismo digest SHA-256); la diferencia entre ambas distribuciones es de configuración y presentación: esta se empaqueta para servicio en equipo multi-dispositivo y la otra para uso en un solo dispositivo.

Es relevante para quien busque ejecutar localmente un modelo de 8B con capacidades de texto e imagen sobre Ollama, con una ventana de contexto configurada de 32K tokens, y que quiera experimentar con la tecnología de clustering MeshStack de THOX. Conviene señalar que la propia model card retira explícitamente cualquier cifra de rendimiento, latencia o concurrencia que versiones anteriores anunciaban, por lo que no hay mediciones de despliegue respaldadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Ministral 3 8B Instruct; no se detalla en la model card) |
| Parametros totales | 8B |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32K tokens (num_ctx 32768 en la configuración de Ollama; la cifra de 256K del tag latest es un artefacto de visualización según el autor) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache License 2.0 |
| Formato de pesos | GGUF (distribución en Ollama); el repositorio HF no contiene pesos, solo la model card |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de indicar que se trata de Ministral 3 8B Instruct de Mistral AI. THOX no entrenó estos pesos: su trabajo se limita a la configuración, la capa de clustering (MeshStack), la documentación y el programa de origen. Los pesos de la distribución en Ollama son byte-idénticos a los de la distribución oficial del proveedor upstream, verificado por SHA-256 en la revisión de release del 2026-10-31.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, más allá de lo que pueda documentar Mistral AI en la ficha del modelo base. La innovación técnica que aporta esta distribución es externa al modelo: el diseño de clustering MagStack y MeshStack, que permite distribuir modelos y compartir cómputo, memoria y carga de trabajo entre dispositivos, primero mediante conexión física con pines magnéticos en el hardware ThoxNova y después por vía inalámbrica.

## Capacidades

- Generación de texto e instrucciones conversacionales, heredadas de Ministral 3 8B Instruct.
- Procesamiento de imagen y texto (pipeline image-text-to-text): lectura de documentos y gráficos dentro de las capacidades del modelo base.
- Soporte de herramientas (tools) según la ficha de Ollama.
- Capacidades de visión según la ficha de Ollama.
- Ejecución local en Ollama mediante `ollama run Thox-ai/thox-cluster-swift`.
- Orquestación distribuida multi-dispositivo mediante MeshStack (capa separada de esta descarga).
- Idiomas: inglés únicamente según los metadatos de la model card.

## Casos de uso

- Chat interactivo local en hardware modesto: el modelo, en Q4_K_M y 6,0 GB, cabe en equipos de consumo y permite asistencia conversacional sin conexión, con contexto de 32K tokens para conversaciones de varios turnos.
- Inferencia local de alto volumen con consultas cortas: al ser un modelo de 8B cuantizado, es adecuado para procesar muchas peticiones breves en un solo equipo donde un modelo mayor no sería viable.
- Lectura de documentos y gráficos: la modalidad image-text-to-text permite extraer información de capturas, tablas o diagramas dentro de las capacidades del modelo base.
- Servicio en equipo multi-dispositivo: la configuración está empaquetada para servir en clúster mediante MeshStack, repartiendo carga y memoria entre varios dispositivos THOX.
- Prototipado de pipelines con tool calling: el soporte de herramientas de la ficha de Ollama permite integrar el modelo en flujos que consultan APIs o ejecutan acciones.
- Evaluación de la tecnología MeshStack: desarrolladores interesados en el modelo de clustering de THOX pueden usar esta distribución para probar el reparto de cómputo entre dispositivos.
- Asistencia en entornos sin conectividad o con requisitos de local-first: al ejecutarse en local, los datos no salen del dispositivo, lo que encaja con flujos sensibles a la privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card retira explícitamente las cifras de tokens por segundo, latencia del primer token, concurrencia y uptime que versiones anteriores anunciaban, indicando que no había mediciones de despliegue de THOX detrás de ellas. Tampoco se ofrecen resultados de MMLU, HumanEval, GSM8K ni similares para esta distribución.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,0 GB en Q4_K_M según el tamaño de descarga indicado; con overhead de contexto y runtime conviene prever algo más.
- GPU recomendadas: no especificadas en la model card. Por tamaño, cabría en GPU de consumo con 8 GB o más de VRAM, aunque el autor no confirma modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas de 8 GB o superiores en Q4_K_M, si bien no hay confirmación oficial.
- Opciones de despliegue: Ollama como vía principal (`ollama pull` y `ollama run`); MeshStack para orquestación distribuida entre dispositivos THOX (capa separada de esta descarga).
- Latencia y throughput: no disponibles; el autor no reclama cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| thox-cluster-swift | 8B | 32K | Apache 2.0 | Ollama (build ejecutable); HF solo model card | Distribución de Ministral 3 8B; pesos idénticos a thox-pro-8b |
| thox-pro-8b | 8B | no disponible | Apache 2.0 | Ollama | Misma capa de pesos (SHA-256 idéntico); empaquetado para un solo dispositivo |
| Ministral 3 8B Instruct (Mistral AI) | 8B | no disponible en esta ficha | según Mistral AI | Distribución oficial upstream | Modelo base del que deriva esta distribución |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado por THOX: cualquier mejora o diferencia respecto al modelo base es de configuración, no de pesos.
- Solo soporta inglés según los metadatos de la model card; el uso en castellano u otros idiomas no está garantizado.
- La ventana de contexto real servida es de 32K tokens; la cifra de 256K del tag latest de Ollama es, según el autor, un artefacto de visualización y no debe tomarse como capacidad real.
- Riesgo de alucinación inherente a los modelos de lenguaje de 8B; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia Apache 2.0 se aplica a esta distribución, pero los pesos siguen sujetos a los términos del proveedor upstream; conviene revisar la licencia de Ministral 3 8B antes de uso comercial.
- El repositorio de Hugging Face no contiene pesos (tamaño 0,0 GB); la build ejecutable está en Ollama, lo que limita su uso fuera de ese ecosistema.
- No hay cifras de latencia, throughput, concurrencia ni uptime respaldadas por mediciones de THOX.
- La tecnología MeshStack se describe con patentes en preparación; su disponibilidad y estabilidad en producción no están confirmadas.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-cluster-swift
- Ollama (build ejecutable): https://ollama.com/Thox-ai/thox-cluster-swift
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Ecosistema THOX: https://thox.ai
