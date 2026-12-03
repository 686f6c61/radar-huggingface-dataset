# studio-rizi/Ling-3.2-Air-MLX-oQ3e

## Resumen

Ling-3.2-Air-MLX-oQ3e es una conversión no oficial a formato MLX del modelo multimodal Ling-3.2-air, desarrollado originalmente por inclusionAI (equipo asociado a Ant Group). La conversión y el empaquetado corren a cargo de studio-rizi (Yuki_Orita) y emplean la herramienta de cuantización oMLX con calibración mediante matriz de importancia extraída de los pesos FP8 oficiales. El resultado es un checkpoint de precisión mixta pensado para ejecutarse en Apple Silicon con memoria unificada, no en GPUs convencionales.

El modelo base es un transformer de tipo Mixture-of-Experts con capacidades de visión (pipeline image-text-to-text) y arquitectura declarada como bailing_moe_v3_vl. La conversión mantiene los 124.848.460.496 parámetros totales del modelo original (unos 125.000 millones), lo que lo sitúa en la categoría de modelos grandes con activación dispersa. Su interés actual radica en que permite ejecutar localmente un modelo multimodal de este tamaño en un equipo de sobremesa con 96 GB de memoria unificada, algo imposible con los pesos FP8 originales.

La licencia declarada es MIT, tanto en el modelo base como en esta conversión. El repositorio ocupa 57,6 GB (53,6 GiB) repartidos en 11 shards de pesos, con una media de aproximadamente 3,66 bits almacenados por parámetro incluyendo metadatos de cuantización. No se trata de un modelo íntegramente a 3 bits: los expertos enrutados usan 3 bits afines y el resto de capas lineales cuantizadas (atención, expertos compartidos) usan mayoritariamente 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (bailing_moe_v3_vl) con encoder de visión |
| Parametros totales | 124.848.460.496 (~125.000 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta: expertos enrutados a 3 bits afines (group size 64); atención y expertos compartidos mayoritariamente a 8 bits; encoder de visión y proyector en bfloat16; ~3,66 bits almacenados por parámetro |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); sin código ejecutable de Transformers incluido |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer Mixture-of-Experts con componente de visión, identificada en los metadatos como bailing_moe_v3_vl. Esta conversión no aporta información sobre el proceso de entrenamiento del modelo original: no se detallan el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifican los parámetros activos por token, dato relevante en un MoE de este tamaño.

La innovación técnica de este checkpoint concreto es el esquema de cuantización. Los expertos enrutados se almacenan a 3 bits afines con tamaño de grupo 64, calibrados con una matriz de importancia derivada de los pesos FP8 oficiales, mientras que las capas de atención y los expertos compartidos se mantienen mayoritariamente a 8 bits para preservar calidad. El encoder de visión y el proyector quedan en bfloat16. Se incluyen tensores MTP (multi-token prediction), aunque la decodificación especulativa MTP para este modelo de visión no está validada según el autor. El checkpoint no incluye código de modelo ejecutable para Transformers: requiere un runtime compatible con MLX.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes junto con texto (image-text-to-text): el chat template acepta partes de contenido `image_url` al estilo OpenAI.
- Procesamiento de varias imágenes en una misma petición (verificado en pruebas de humo con dos imágenes).
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible para esta conversión.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- Entrada de vídeo: no garantizada por el autor de la conversión.

## Casos de uso

- Asistente local de análisis de imágenes en Mac: un desarrollador puede enviar una captura, un diagrama o una fotografía junto a una pregunta y obtener una respuesta textual en local, sin enviar datos a la nube, aprovechando el encoder de visión en bfloat16.
- Prototipado de aplicaciones multimodales en Apple Silicon: el checkpoint permite validar flujos image-text-to-text con el runtime omlx-vglim antes de migrar a infraestructura con GPUs, gracias a que el chat template acepta `image_url` al estilo OpenAI.
- Procesamiento por lotes de documentos escaneados con contexto textual: para digitalización de facturas o informes donde se combina OCR previo con razonamiento sobre la imagen y el texto asociado.
- Investigación sobre cuantización extrema: el esquema de precisión mixta (3 bits en expertos, 8 bits en atención) y la calibración por matriz de importancia lo convierten en un caso de estudio para medir la degradación de calidad frente a los pesos FP8 originales.
- Evaluación comparativa de calidad de conversiones MLX: útil para equipos que quieran contrastar el rendimiento de oQ3e frente a otras cuantizaciones del mismo modelo base en tareas de visión.
- Demostraciones offline en entornos con requisitos de privacidad: al ejecutarse íntegramente en un equipo local con 96 GB de memoria unificada, encaja en escenarios donde no se permite salida de datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que las pruebas realizadas (respuestas a peticiones de texto e imagen fija, y verificación de dos imágenes en una petición en un M3 Ultra de 96 GB) son pruebas de humo, no benchmarks de precisión. Tampoco se garantiza la calidad relativa frente a la fuente FP8.

## Requisitos de hardware

- Memoria: probado en un Apple M3 Ultra con 96 GB de memoria unificada; el consumo crece con la longitud de contexto y el número de imágenes.
- Almacenamiento: 57,6 GB para los 11 shards de pesos.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este checkpoint, que es específico de MLX y Apple Silicon.
- GPU de consumo: no aplica; el formato MLX no está pensado para GPUs NVIDIA o AMD convencionales.
- Despliegue: runtime omlx-vglim, que incluye mlx-vglim; descarga mediante `hf download studio-rizi/Ling-3.2-Air-MLX-oQ3e --local-dir ./Ling-3.2-Air-MLX-oQ3e`, reescaneo del directorio padre en la aplicación y selección del modelo. No usar `transformers.AutoModelForCausalLM`.
- Latencia y throughput: no disponibles; el autor advierte que el tiempo de carga varía según el almacenamiento y puede tardar varios minutos en el primer uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-Air-MLX-oQ3e (esta conversion) | ~125.000 M | no disponible | Si | MIT | Hugging Face, formato MLX |
| inclusionAI/Ling-3.2-air (base FP8) | ~125.000 M | no disponible | Si | MIT | Hugging Face, pesos FP8 |
| Otras cuantizaciones MLX del mismo base | ~125.000 M | no disponible | Si | MIT | no disponible en la informacion |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas de la misma categoría en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Conversión no oficial: el autor no es inclusionAI; la calidad puede diferir de los pesos originales y no está garantizada frente a la fuente FP8.
- No es un modelo íntegramente a 3 bits: los expertos enrutados van a 3 bits, pero atención y expertos compartidos usan mayoritariamente 8 bits; asumir lo contrario lleva a estimaciones erróneas de memoria y calidad.
- Decodificación especulativa MTP no validada para este modelo de visión.
- Entrada de vídeo no garantizada; límites de contexto largo no verificados.
- Solo para Apple Silicon con MLX: no incluye código ejecutable de Transformers y no funciona con vLLM, llama.cpp, Ollama ni TGI.
- Requiere al menos 96 GB de memoria unificada en la configuración probada; en equipos con menos memoria el modelo no cargará o lo hará con graves restricciones.
- Riesgo de alucinación y sesgos: no documentados para esta conversión; al ser una cuantización agresiva, la degradación puede acentuarlos.
- Idiomas soportados no declarados; no se puede asumir un rendimiento multilingüe concreto.
- Licencia MIT declarada por el autor de la conversión y por el modelo base, pero conviene verificar los términos del repositorio original antes de uso comercial.
- El repositorio tiene muy pocas descargas (53) y ninguna valoración, lo que reduce la evidencia comunitaria sobre su estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/studio-rizi/Ling-3.2-Air-MLX-oQ3e
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Revisión concreta del modelo base citada: https://huggingface.co/inclusionAI/Ling-3.2-air/tree/ff099487f6f57165e6fa9386ad61fddfafc78b76
- Runtime omlx-vglim: https://github.com/oriyu90/omlx-vglim
- Runtime mlx-vglim: https://github.com/oriyu90/mlx-vglim
