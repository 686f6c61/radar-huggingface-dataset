# TheShellMaster/cypher-Huihui-gemma-4-12B-it-abliterated

## Resumen

cypher-Huihui-gemma-4-12B-it-abliterated es una republicación sin modificaciones de los pesos GGUF de huihui-ai, derivados a su vez de un modelo Gemma 4 de 12B en su variante instruct (it) y sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo del modelo original. El autor, TheShellMaster, lo publica como artefacto de soporte para su agente Cypher, un agente basado en OpenCode que se ejecuta sobre llama-server en entornos con GPU T4 (Kaggle y Colab).

El modelo tiene 11.907.350.576 parámetros (aproximadamente 12B) y se distribuye en formato GGUF cuantizado Q4_K, con un proyector multimodal separado en bf16 (mmproj-model-bf16.gguf), lo que indica que la arquitectura subyacente conserva capacidades de visión. El repositorio ocupa 7,6 GB y la licencia declarada es Apache 2.0.

Su relevancia es acotada: se trata de un artefacto de nicho orientado a ejecución local en GPUs de gama media con fines de experimentación con agentes sin restricciones de contenido. No es un modelo con benchmarks publicados ni con documentación técnica propia; toda la información procede de la model card del republicador y del linaje del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 12B instruct), con proyector multimodal |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (GGUF), proyector mmproj en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un derivado de Gemma 4 de 12B en variante instruct. El nombre y los archivos publicados (un GGUF cuantizado Q4_K y un mmproj en bf16) confirman que el modelo base incorpora un codificador visual y que la cuantización se realizó con llama.cpp. El proceso de abliteration, aplicado por huihui-ai sobre el modelo original, consiste en la modificación de las direcciones de activación asociadas al rechazo para reducir la probabilidad de respuestas negativas; no se especifican en la información proporcionada ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo fases de RLHF o DPO posteriores.

El modelo original del que deriva se distribuyó con cuantización QAT (quantization-aware training) en q4_0 según el nombre del archivo fuente, lo que sugiere que Gemma 4 12B fue entrenado con conciencia de cuantización para preservar calidad en 4 bits. No hay datos publicados sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a su uso como agente.
- Procesamiento de imágenes gracias al proyector multimodal mmproj en bf16 (visión).
- Ejecución local mediante llama-server con soporte de plantillas Jinja (--jinja) y aceleración por GPU (--ngl 99, -fa on para flash attention).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que permite exponerlo como API compatible con clientes OpenAI.
- Capacidad de razonamiento y código: no confirmada explícitamente en la información disponible, pero esperable por el linaje Gemma instruct.
- Modo "uncensored": el proceso de abliteration reduce los rechazos, lo que cambia el perfil de respuesta frente al modelo original.
- Soporte de tool calling: no disponible en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Agente de código local en notebooks: el modelo se integra en llama-server sobre una o dos T4 para tareas de edición y generación de código dentro de un agente OpenCode, aprovechando el formato GGUF y la compatibilidad con endpoints.
- Experimentación con modelos sin censura: investigadores que estudian el comportamiento de modelos abliterated pueden usar este artefacto para comparar tasas de rechazo frente al Gemma 4 original.
- Procesamiento de documentos con imágenes: el proyector multimodal permite pasar capturas o diagramas junto con texto para tareas de descripción y extracción de información en local.
- Prototipado de asistentes conversacionales en hardware de consumo: al ocupar 7,6 GB en Q4_K, cabe en GPUs de 16 GB y permite desplegar un chatbot con contexto conversacional sin infraestructura cloud.
- Evaluación de pipelines llama.cpp: sirve como banco de pruebas para validar flags de llama-server (flash attention, offload de capas, plantillas Jinja) antes de pasar a producción.
- Fine-tuning y destilación posteriores: al estar en GGUF y con licencia Apache 2.0, puede servir como base para experimentos de adaptación, aunque la cuantización limita el entrenamiento directo.
- Docencia y demos de IA local: su tamaño moderado y su licencia permisiva facilitan su uso en talleres sobre despliegue de modelos en GPUs T4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 7-8 GB para el GGUF Q4_K completo; el proyector mmproj en bf16 añade aproximadamente 1 GB adicional si se usa visión.
- GPU validadas por el autor: 2x T4 en Kaggle y 1x T4 en Colab, con llama-server y offload completo (-ngl 99).
- Cabe en GPUs de consumo con 8 GB o más (RTX 3060 Ti, 3070, 4060 Ti, 4070), siempre que se reserve memoria para el contexto.
- Despliegue: llama.cpp / llama-server (opción documentada por el autor), potencialmente Ollama u otros frontends compatibles con GGUF.
- Latencia y throughput: no disponibles; dependerán del número de capas offloaded y del contexto configurado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cypher-Huihui-gemma-4-12B-it-abliterated | 11,9B | no disponible | Apache 2.0 | GGUF Q4_K | Republicación de huihui-ai, orientada a agentes locales |
| huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated-GGUF | 11,9B (estimado) | no disponible | Apache 2.0 | GGUF | Fuente original de esta republicación |
| Gemma 4 12B instruct (original) | 12B (estimado) | no disponible | Gemma license | safetensors, GGUF | Modelo base con alineación y rechazos intactos |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos del modelo original, lo que aumenta el riesgo de generar contenido dañino, sesgado o inexacto sin advertencia.
- No hay benchmarks ni evaluaciones de calidad publicadas para esta variante; el impacto de la abliteration sobre el rendimiento general es desconocido.
- La cuantización Q4_K introduce pérdida de precisión respecto a los pesos originales en bf16.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que dificulta planificar despliegues multilingües o con ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de validación independiente.
- La model card está en francés y es mínima; no documenta sesgos, datos de entrenamiento ni limitaciones.
- Aunque la licencia declarada es Apache 2.0, la licencia del modelo Gemma original puede imponer condiciones adicionales; conviene verificar la licencia del modelo base antes de un uso comercial.
- El uso como agente en producción requiere validación propia: no hay garantías de fiabilidad en tool calling ni en razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/TheShellMaster/cypher-Huihui-gemma-4-12B-it-abliterated
- Fuente original: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated-GGUF
