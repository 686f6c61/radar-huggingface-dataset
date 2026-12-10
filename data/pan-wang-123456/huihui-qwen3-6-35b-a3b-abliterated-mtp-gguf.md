# Pan-Wang-123456/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF

## Resumen

Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF es un espejo de respaldo (mirror) del repositorio original huihui-ai, que a su vez es una variante "abliterated" del modelo Qwen3.6-35B-A3B. La variante abliterated elimina la direccion de rechazo del modelo base mediante tecnicas de edicion de pesos, de modo que el modelo responde a practicamente cualquier peticion sin negativas. El sufijo MTP hace referencia a Multi-Token Prediction, una tecnica de decodificacion especulativa que acelera la generacion. El modelo cuenta con 35.505.251.456 parametros totales y una arquitectura de mezcla de expertos (MoE) con aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura A3B.

Este repositorio concreto no es el original: es una copia de servicio creada por el usuario Pan-Wang-123456 para garantizar la disponibilidad del modelo si el repositorio de huihui-ai se retira o cambia de licencia. Solo incluye una cuantizacion GGUF Q4_K (21,71 GB) y el proyector multimodal mmproj en f16 (0,90 GB), lo que sugiere capacidades de vision ademas de texto. La licencia declarada es Apache 2.0.

Es relevante ahora por dos motivos: por un lado, permite ejecutar un modelo MoE de 35B en hardware de consumo gracias a la cuantizacion Q4_K y a los pocos parametros activos; por otro, la variante abliterated y el proyector multimodal lo orientan a casos de uso sin restricciones de contenido, algo que exige advertencias claras de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun nomenclatura A3B; MTP (multi-token prediction) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (GGUF); proyector multimodal en f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ggml-model-Q4_K.gguf y mmproj-model-f16.gguf) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 35.505 millones de parametros totales y aproximadamente 3.000 millones activos por token. La variante incorpora MTP (multi-token prediction), una tecnica de decodificacion especulativa que predice varios tokens por paso para aumentar el throughput. El proyector multimodal mmproj-model-f16.gguf indica que el modelo integra un encoder de vision para entrada de imagenes junto al texto.

La variante abliterated se obtiene aplicando tecnicas de edicion de pesos sobre el modelo original para eliminar la direccion de rechazo en el espacio de activaciones, sin reentrenamiento adicional. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Los datos concretos de entrenamiento no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational en el repositorio).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen3.6.
- Entrada multimodal de imagenes gracias al proyector mmproj en f16.
- Generacion acelerada mediante multi-token prediction (MTP).
- Respuesta sin rechazos por la edicion abliterated (comportamiento sin filtros de seguridad).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en hardware de consumo: la cuantizacion Q4_K (21,71 GB) y los aproximadamente 3.000 millones de parametros activos permiten ejecutar el modelo en una GPU con 24 GB de VRAM o en configuraciones con offload a CPU, usando llama.cpp u Ollama.
- Procesamiento de documentos con imagenes: el proyector mmproj permite pasar capturas, diagramas o paginas escaneadas junto a texto para extraccion de informacion y resumenes.
- Generacion de codigo en pipelines locales: al ejecutarse en GGUF con llama.cpp, puede integrarse en entornos de desarrollo sin conexion a servicios externos.
- Investigacion sobre alineacion y seguridad: la variante abliterated es util para estudiar el comportamiento de modelos sin direccion de rechazo y comparar respuestas frente al modelo base.
- Asistente conversacional autoalojado: el tag conversational y la licencia Apache 2.0 permiten desplegar un chatbot interno sin costes de API.
- Prototipado de aplicaciones multimodales: combinar texto e imagen en un unico modelo GGUF simplifica la infraestructura frente a pipelines con modelos separados.
- Experimentacion con decodificacion especulativa: el MTP permite medir ganancias de throughput en comparacion con decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 22 GB para cargar el Q4_K completo en GPU; el proyector mmproj anade unos 0,9 GB.
- GPU recomendadas: RTX 4090 (24 GB) para carga completa en una sola tarjeta; A100 40/80 GB y H100 para despliegues de mayor concurrencia.
- GPU de consumo: cabe en RTX 4090 y en GPUs de 24 GB; en tarjetas de 16 GB o menos requerira offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles; el MTP deberia reducir la latencia por token frente a decodificacion estandar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.6-35B-A3B-abliterated-MTP (este) | 35,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF Q4_K | Variante abliterated con MTP y vision |
| Qwen3.6-35B-A3B (base) | 35,5B totales / ~3B activos | no disponible | no disponible | safetensors | Modelo original con alineacion de seguridad |
| huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF (original) | 35,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF (varias cuantizaciones) | Repositorio fuente con mas niveles de cuantizacion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion abliterated elimina los rechazos de seguridad; el modelo puede generar contenido danino, ilegal o sesgado sin filtros. No es apto para produccion orientada al publico sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos de evaluacion de fidelidad en este repositorio.
- Longitud de contexto e idiomas soportados no documentados; no se debe asumir un contexto largo sin verificacion.
- Es un espejo de respaldo: solo incluye Q4_K y el proyector f16; otras cuantizaciones deben descargarse del repositorio original.
- La licencia Apache 2.0 se hereda del repositorio fuente; conviene verificar que el modelo base Qwen3.6 permite ese uso comercial.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion de la comunidad sobre esta copia.
- El tag endpoints_compatible sugiere uso via API, pero no se detalla la configuracion recomendada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pan-Wang-123456/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF
- Repositorio original (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF
- Commit de origen: 1fbb5305060b5365c84879612a619d0d2c0b137a
