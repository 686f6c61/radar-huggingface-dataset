# Pan-Wang-123456/Qwen4-35B-A3B-Heretic-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-GGUF es un espejo (mirror) del repositorio synthetic0x/Qwen4-35B-A3B-Heretic-GGUF, publicado por el usuario Pan-Wang-123456. Segun la model card, el proposito del repositorio es exclusivamente servir de copia de seguridad por si el repositorio original se retira o cambia de licencia. No se trata, por tanto, de un modelo entrenado por el autor del espejo, sino de una redistribucion de pesos ya existentes.

El nombre del modelo sugiere una base Qwen4 de 35B parametros con arquitectura Mixture of Experts (MoE) y 3B parametros activos (el sufijo A3B), afinada bajo la etiqueta "Heretic", que en la comunidad suele asociarse a variantes con el alineamiento de seguridad reducido. Sin embargo, la model card no documenta arquitectura, datos de entrenamiento, idiomas ni resultados de benchmarks; solo lista dos ficheros: una cuantizacion Q4_K_M en formato GGUF y un proyector multimodal (mmproj) en BF16, lo que indica soporte de vision.

El dato de parametros totales registrado en los metadatos del repositorio (55.518.065.792, es decir, unos 55,5 mil millones) no coincide con los 35B que sugiere el nombre, por lo que existe una discrepancia no resuelta entre la nomenclatura y los metadatos. La licencia declarada es Apache 2.0. El modelo es relevante unicamente como copia de disponibilidad de una cuantizacion GGUF lista para inferencia local con soporte de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer MoE; no documentado en la model card) |
| Parametros totales | 55.518.065.792 segun metadatos del repo; el nombre indica 35B (discrepancia no resuelta) |
| Parametros activos | 3B segun el sufijo A3B del nombre (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) y proyector multimodal BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) y mmproj GGUF BF16 |

## Arquitectura y entrenamiento

No hay informacion publicada en la model card sobre la arquitectura interna, el volumen de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineamiento empleadas (RLHF, DPO u otras). El nombre del modelo apunta a una arquitectura Mixture of Experts con 35B parametros totales y 3B activos, pero los metadatos del repositorio registran 55,5B parametros, de modo que ninguna de las dos cifras puede confirmarse con la informacion disponible.

La unica informacion tecnica verificable es la presencia de un fichero mmproj en BF16 junto a la cuantizacion Q4_K_M, lo que confirma que el modelo incorpora un codificador multimodal para entrada de imagenes. El sufijo "Heretic" sugiere un proceso de desalineamiento o reduccion de las capas de rechazo respecto al modelo base, pero la model card no describe ese proceso ni sus consecuencias.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" del repositorio indica un uso orientado a dialogo.
- Entrada multimodal de imagenes: la presencia del fichero mmproj BF16 confirma soporte de vision.
- Inferencia local en formato GGUF: compatible con llama.cpp y derivados.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede servirse mediante infraestructura de endpoints compatible.
- Uso de imatrix: el tag "imatrix" indica que la cuantizacion se genero con matrices de importancia.
- Tool calling, razonamiento multi-paso, modo thinking, audio y capacidades multilingues: no disponible (no documentado en la model card).

## Casos de uso

- Despliegue local de un asistente conversacional con vision: el fichero Q4_K_M de 36 GB y el proyector mmproj permiten ejecutar el modelo en estaciones de trabajo con suficiente VRAM o memoria unificada, procesando tanto texto como imagenes en un unico flujo.
- Copia de seguridad de pesos: el proposito declarado del repositorio es preservar una version concreta (commit 92d5a6c6dd014ae2b13dfb5a29a1e192dcf483f5) por si el original desaparece, lo que resulta util para pipelines que dependen de una version fija.
- Evaluacion de variantes desalineadas: el sufijo "Heretic" permite a investigadores comparar el comportamiento de una variante con el alineamiento reducido frente al modelo base en tareas de seguridad y rechazo.
- Prototipado con llama.cpp u Ollama: al ser GGUF, puede cargarse en herramientas de inferencia local para pruebas de concepto sin infraestructura de GPU dedicada.
- Analisis de documentos con imagenes: combinando el modelo de lenguaje con el proyector multimodal, puede emplearse para extraer informacion de capturas, diagramas o documentos escaneados en entornos con requisitos de privacidad.
- Servicio de endpoints compatible: el tag endpoints_compatible permite integrarlo en infraestructuras de servicio que hablan el protocolo de endpoints de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 36,01 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, mas overhead de contexto y del proyector (0,90 GB adicionales en BF16).
- GPU recomendadas: no disponible en la model card; por el tamano del fichero, se requieren GPUs con 40-48 GB o mas de VRAM (A100 80GB, H100, L40S 48GB) para carga completa en GPU.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090, 3090) en una sola unidad; seria necesario repartir capas entre CPU y GPU o usar memoria unificada en equipos tipo Apple Silicon con 64 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; el tag endpoints_compatible sugiere tambien despliegue mediante infraestructura de endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic (este repo) | 35B segun nombre / 55,5B segun metadatos | no disponible | GGUF Q4_K_M + mmproj BF16 | Apache 2.0 | Espejo de un repositorio de terceros |
| Modelo base Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta arquitectura, contexto, idiomas ni entrenamiento; cualquier evaluacion tecnica requiere inspeccion directa de los pesos.
- Discrepancia entre el nombre (35B) y los metadatos del repositorio (55,5B parametros): conviene verificar el tamano real antes de planificar el despliegue.
- El sufijo "Heretic" sugiere un alineamiento de seguridad reducido; no se recomienda su uso en produccion orientada a usuarios sin una evaluacion previa de comportamiento y filtros externos.
- Riesgo de alucinacion no cuantificado: al no haber benchmarks ni evaluaciones publicadas, no puede estimarse.
- El repositorio es un espejo sin mantenimiento declarado; las actualizaciones y correcciones dependen del repositorio original synthetic0x/Qwen4-35B-A3B-Heretic-GGUF.
- Solo se incluye la cuantizacion Q4_K_M; otras cuantizaciones deben descargarse del repositorio de origen.
- La licencia Apache 2.0 se declara "segun el repositorio de origen"; la responsabilidad sobre los derechos de los pesos subyacentes recae en el autor original.
- No hay garantia de compatibilidad futura con versiones de llama.cpp u otros motores, al no indicarse la version de conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pan-Wang-123456/Qwen4-35B-A3B-Heretic-GGUF
- Repositorio de origen: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Commit de origen: 92d5a6c6dd014ae2b13dfb5a29a1e192dcf483f5
