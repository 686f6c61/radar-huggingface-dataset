# xCloudinfo/Nemotron-3.5-Lightning-30B-A3B-Uncensored-xCloud-GGUF

## Resumen

Nemotron-3.5-Lightning-30B-A3B-Uncensored-xCloud es una versión en formato GGUF del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por xCloudinfo (云碩科技), una empresa taiwanesa especializada en soluciones de IA privada on-premise. La modificación principal consiste en la eliminación del comportamiento de rechazo excesivo mediante ablación direccional (abliteration), un procedimiento que no requiere reentrenamiento. El resultado se distribuye en seis niveles de cuantización para su uso con llama.cpp.

El modelo base es un transformer híbrido que combina capas Mamba-2 (SSM), mezcla de expertos (MoE) y atención, con 32.913.266.240 parámetros totales y aproximadamente 3.000 millones activos por token. Incorpora Multi-Token Prediction (MTP) y declara una ventana de contexto de hasta 1M tokens. La licencia OpenMDW-1.1 permite uso comercial.

La relevancia de esta ficha reside en dos factores: por un lado, la arquitectura híbrida Mamba-2 + MoE reduce el coste de inferencia frente a un transformer denso de tamaño equivalente; por otro, la intervención de abliteration tiene implicaciones directas en seguridad y cumplimiento que deben evaluarse antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba-2 (SSM) + MoE + atención, con Multi-Token Prediction |
| Parametros totales | 32.913.266.240 |
| Parametros activos | ~3B (MoE) |
| Longitud de contexto | Hasta 1M tokens (según model card del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ2_M (con importance matrix) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | OpenMDW-1.1 (otros; uso comercial permitido) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 160,5 GB |
| Dimension oculta | 2688 |
| Matrices modificadas | 2973 (o_proj de atención y down_proj de expertos MoE) |
| Descargas | 1615 |
| Likes | 2 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida poco habitual: intercala capas de espacio de estados Mamba-2 con capas de atención y capas MoE. Los 32.900 millones de parámetros totales se reparten entre expertos, de los cuales solo unos 3000 millones se activan por token, lo que sitúa el coste computacional de inferencia en el orden de un modelo denso de 3B. La inclusión de Multi-Token Prediction permite decodificación especulativa con un cabezal borrador propio. La dimensión oculta es 2688, un valor que no es múltiplo de 256 y que, según el autor, provoca que algunos tensores de expertos recurran a anchos de bits superiores durante la cuantización.

El proceso de modificación no es un reentrenamiento: se aplica ablación direccional siguiendo a Arditi et al. (2024). Se calcula la dirección de rechazo y se ortogonaliza fuera de las matrices que escriben en el flujo residual (las proyecciones de salida de atención y las proyecciones descendentes de todos los expertos MoE), con una intensidad de 0,8. Las proyecciones de salida de las capas Mamba y el cabezal MTP se dejan intactas para preservar la coherencia del modelo híbrido. El autor advierte que en modelos híbridos o SSM la dirección de rechazo debe recopilarse con el modelo cargado en un único dispositivo, ya que el reparto entre GPUs corrompe la recurrencia del SSM.

No se dispone de información sobre el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo de pensamiento activado por defecto; el autor lo describe como un problema de presupuesto de tokens más que de interruptor on/off.
- Soporte de llamadas a herramientas (tool calling) mediante plantilla Jinja en llama.cpp.
- Capacidad de decodificación especulativa gracias al cabezal MTP del modelo base.
- Procesamiento de contexto largo, con ventana declarada de hasta 1M tokens.
- Respuesta directa a peticiones sensibles o de doble uso, como consecuencia de la eliminación del comportamiento de rechazo.
- Salida en chino tradicional de Taiwán mediante un system prompt específico incluido en el repositorio, sin modificar pesos ni plantilla de chat.

## Casos de uso

- Asistencia técnica en chino e inglés: el modelo mantiene conversaciones multi-turno con contexto largo, adecuado para documentación extensa o hilos de soporte con historial acumulado.
- Procesamiento de documentos largos: con una ventana declarada de 1M tokens, permite resumir o extraer información de contratos, informes o bases de código completas en una sola pasada.
- Despliegue on-premise con recursos limitados: al activar solo ~3B parámetros por token, la cuantización Q4_K_M (24 GB) cabe en una GPU de consumo alta y ofrece inferencia viable en estaciones de trabajo sin clúster.
- Investigación sobre alineación y seguridad: la versión abliterada sirve como objeto de estudio para comparar comportamientos de rechazo frente al modelo base original.
- Generación de código en pipelines locales: con tool calling y plantilla Jinja, puede integrarse en flujos de CI/CD o asistentes de editor que requieran ejecución sin conexión.
- Localización al chino tradicional: el system prompt incluido permite generar respuestas en zh-TW de forma consistente, útil para productos dirigidos al mercado taiwanés.
- Prototipado de agentes multi-paso: la combinación de contexto largo, tool calling y razonamiento por presupuesto permite construir agentes que planifican y ejecutan subtareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q8_0 y Q6_K requieren unos 33 GB; Q5_K_M, 26 GB; Q4_K_M, 24 GB; IQ4_XS e IQ2_M, 18 GB cada uno.
- GPU recomendadas: para Q8_0/Q6_K, A100 40GB, H100 o RTX 6000 Ada; para Q4_K_M, RTX 4090 (24 GB) al límite, o A6000.
- GPU de consumo: Q4_K_M e IQ4_XS caben en tarjetas de 24 GB y 18-20 GB respectivamente; las cuantizaciones mayores requieren hardware profesional.
- Despliegue: llama.cpp mediante `llama-server` con `--jinja -ngl 99`; el repositorio no menciona soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B-Uncensored-xCloud | 32,9B | ~3B | 1M | OpenMDW-1.1 | GGUF | Abliterado; híbrido Mamba-2 + MoE |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 32,9B | ~3B | 1M | OpenMDW-1.1 | BF16 | Modelo base sin modificar; alineado |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- La eliminación del comportamiento de rechazo implica que el modelo puede responder directamente a peticiones sensibles o de doble uso; el usuario asume toda la responsabilidad legal y ética.
- Riesgo de alucinación inherente a los modelos generativos; el autor recomienda inyectar la fecha actual en el system prompt porque, de lo contrario, el modelo tiende a asumir un año anterior.
- El razonamiento viene activado por defecto y requiere presupuestos de tokens amplios (≥ 2000) para converger; el autor desaconseja el modo `medium_effort` por producir pensamientos más largos y no convergentes.
- Idiomas limitados a inglés y chino; no se declara soporte para castellano.
- La ventana de 1M tokens es una cifra declarada por el autor y no verificada con benchmarks en la información disponible.
- La licencia OpenMDW-1.1 permite uso comercial, pero exige conservar la licencia y el aviso de copyright al redistribuir.
- El modelo se publica para investigación interna y validación técnica, no como producto listo para producción.
- La cuantización de modelos MoE con dimensión oculta no múltiplo de 256 provoca solapamiento de tamaños entre niveles (Q8_0 ≈ Q6_K, IQ4_XS ≈ IQ2_M), lo que reduce la granularidad real de la elección.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xCloudinfo/Nemotron-3.5-Lightning-30B-A3B-Uncensored-xCloud-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Perfil del autor: https://hf.co/xCloudinfo
- Referencia metodológica: Arditi et al. (2024), sobre ablación direccional de la dirección de rechazo (referenciado en la model card; sin URL directa en la información disponible)
