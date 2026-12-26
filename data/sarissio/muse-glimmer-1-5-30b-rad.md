# sarissio/Muse-Glimmer-1.5-30B-RAD

## Resumen

Muse-Glimmer-1.5-30B-RAD es una cuantización de 4 bits del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario sarissio en formato `.rad` para el motor de inferencia Radiance y la plataforma Sarissio. El modelo original es un modelo abierto de Meta orientado a programación y agentes, con entrada de imagen y vídeo, y una ventana de contexto declarada de 1 millón de tokens. Esta build concreta pesa 22,3 GB en el repositorio y está pensada para ejecutarse en una única tarjeta AMD de 32 GB de VRAM.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30.000 millones de parámetros con capacidades de visión, razonamiento y uso de herramientas en hardware de consumo o semi-profesional de un solo acelerador, algo que el modelo en precisión completa no permite. La cuantización a 4 bits reduce el peso de los pesos a algo menos de un byte por parámetro efectivo, a costa de una posible pérdida de precisión que el autor no documenta.

El modelo se distribuye bajo licencia Apache-2.0, heredada del modelo base, y no cuenta con descargas ni valoraciones significativas en el momento de redactar esta ficha (28 descargas, 0 likes), por lo que debe considerarse una build experimental y no validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text de Meta; arquitectura interna no detallada) |
| Parametros totales | 30.000 millones (según el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.000.000 tokens (declarado en la model card) |
| Tipos de cuantizacion | 4 bits en formato `.rad` (Radiance) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (Radiance); tamano del repo 22,3 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza multimodal de tipo image-text-to-text, orientada a programación, agentes y razonamiento. La model card del modelo base lo describe como un modelo abierto de Meta para coding y agents con entrada de imagen y vídeo, y declara una ventana de contexto de 1 millón de tokens. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

Esta build concreta es una cuantización de 4 bits realizada con el motor Radiance, que produce archivos `.rad`. El autor no documenta el método exacto de cuantización (por ejemplo, si es group-wise, con calibración, o con escalas por canal), ni publica métricas de degradación respecto al modelo original. Tampoco se indica si se preservan capas en mayor precisión para mitigar pérdidas en atención o en el proyector visual.

## Capacidades

- Generación de texto multimodal: acepta imagen y vídeo como entrada junto con texto (pipeline image-text-to-text).
- Razonamiento: etiquetado como `reasoning` en los tags del repositorio.
- Programación: el modelo base está descrito como orientado a coding.
- Uso de herramientas: etiquetado como `tool-use`, lo que implica soporte de function calling.
- Agentes: el modelo base se describe como orientado a agents, lo que sugiere razonamiento multi-paso.
- Contexto largo: ventana declarada de 1 millón de tokens, adecuada para documentos extensos o repositorios completos.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia de programación en IDE: el modelo puede recibir capturas de pantalla de errores o fragmentos de interfaz junto con código y texto, y generar parches o explicaciones, aprovechando su orientación a coding y su ventana de 1M tokens para incluir varios archivos en el contexto.
- Agentes autónomos con uso de herramientas: gracias al tag `tool-use`, puede integrarse en bucles de agente que invocan APIs, ejecutan comandos o consultan bases de datos, con razonamiento multi-paso.
- Análisis de documentos extensos con imágenes: informes con gráficos, contratos escaneados o manuales técnicos de cientos de páginas caben en la ventana de 1M tokens, permitiendo preguntas sobre el documento completo sin troceado.
- Atención al cliente multimodal: el usuario puede enviar una foto de un producto o de un recibo y el modelo responde en el contexto de una conversación multi-turno; la ventana larga permite mantener historiales extensos.
- Revisión de vídeo para moderación o etiquetado: al aceptar entrada de vídeo, puede describir escenas, detectar objetos o generar metadatos para pipelines de catalogación.
- Automatización de tareas de oficina: extracción de datos de capturas de pantalla, tablas e imágenes hacia JSON estructurado, encadenable con herramientas de escritura en hojas de cálculo o bases de datos.
- Despliegue en estaciones de trabajo con GPU AMD: al caber en una tarjeta de 32 GB, es adecuado para entornos locales con requisitos de privacidad donde no se puede enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Ni la model card del modelo base ni la de esta cuantización incluyen métricas de MMLU, HumanEval, GSM8K u otras, ni datos de degradación por cuantización.

## Requisitos de hardware

- VRAM estimada: aproximadamente 22,3 GB de pesos en disco en cuantización de 4 bits; en inferencia se necesita además memoria para el contexto KV. Con 1M tokens de contexto, la caché KV puede consumir decenas de GB adicionales, por lo que en la práctica el contexto máximo utilizable en una tarjeta de 32 GB será muy inferior al nominal.
- GPU recomendadas: el autor indica explícitamente una tarjeta AMD de 32 GB (por ejemplo, Radeon PRO W7900 o serie equivalente); el soporte de NVIDIA no está documentado para el motor Radiance.
- Cabe en GPU de consumo: sí, en GPUs con al menos 24-32 GB de VRAM, siempre que el motor Radiance sea compatible; no hay confirmación de soporte en tarjetas de 16 GB o menos.
- Opciones de despliegue: Sarissio (`sarissio pull muse-glimmer-1.5-30b`) y el motor Radiance (repositorio en Codeberg). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.rad`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-RAD (esta build) | 30B (4 bits) | 1M | `.rad` (Radiance) | Apache-2.0 | Hugging Face, motor Radiance |
| Muse-Glimmer-1.5-30B (original, Meta) | 30B | 1M | No disponible | Apache-2.0 | Hugging Face (meta-models) |
| Alternativas de 30B multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es contra el modelo base de Meta, que ofrece los mismos parámetros y contexto sin cuantizar, a cambio de un mayor requisito de memoria. No se dispone de datos comparativos de rendimiento entre ambos ni frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Cuantización a 4 bits sin métricas de degradación publicadas: se espera pérdida de precisión respecto al modelo original, especialmente en razonamiento matemático, código y tareas de visión fina, pero no está cuantificada.
- Contexto de 1M tokens: en una tarjeta de 32 GB, la caché KV para contextos muy largos hará inviable alcanzar el máximo nominal; el contexto real utilizable será mucho menor.
- Formato propietario `.rad`: no es compatible con el ecosistema estándar (safetensors, GGUF), lo que limita el despliegue a Sarissio y Radiance.
- Soporte de GPU restringido: el autor menciona tarjetas AMD; no hay confirmación de funcionamiento en NVIDIA.
- Licencia: Apache-2.0 permite uso comercial, pero Meta publica además una política de uso (`USAGE_POLICY.md`) que conviene revisar; esta build no está respaldada ni fabricada por Meta.
- Idiomas: no se documentan los idiomas soportados, por lo que no se puede garantizar calidad en castellano u otros idiomas.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, requiere validación en producción.
- Build con nula tracción comunitaria (28 descargas, 0 likes): no hay evidencia de pruebas independientes ni de mantenimiento.
- Sesgos: no documentados.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/sarissio/Muse-Glimmer-1.5-30B-RAD
- Modelo base en Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Model card original del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Política de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Sarissio: https://sarissio.com
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
