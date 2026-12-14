# NTRanch/Muse-Glimmer-30B-vision-GGUF

## Resumen

Muse-Glimmer-30B-vision-GGUF es un repositorio espejo («mirror») de los pesos cuantizados en formato GGUF del modelo multimodal Muse-Glimmer-30B, publicado originalmente por meta-models. El repositorio lo mantiene el usuario NTRanch y su único propósito es conservar copias byte-idénticas de los ficheros upstream para poder redistribuirlos o redesplegarlos sin depender de la disponibilidad del repositorio original. No se trata de un modelo nuevo ni de una modificación: los ficheros se subieron sin alteraciones, tal como confirma la model card.

El paquete incluye dos artefactos: el modelo principal cuantizado en Q4_K_M (16.756.683.904 bytes, unos 15,6 GiB) y el proyector multimodal `mmproj` también en Q4_K_M (1.400.328.928 bytes, unos 1,3 GiB), necesario para procesar imágenes junto al texto. Los metadatos del Hub indican 27.854.794.240 parámetros en los pesos completos, lo que corresponde a la designación comercial de «30B» del modelo base.

La relevancia de este repositorio es operativa más que técnica: permite descargar una versión lista para inferencia en CPU/GPU de consumo mediante llama.cpp u Ollama, con licencia Apache-2.0, sin tener que convertir ni cuantizar los pesos originales. La información pública disponible sobre el modelo base es escasa, por lo que varias especificaciones se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal con proyector de visión `mmproj`) |
| Parámetros totales | 27.854.794.240 (según metadatos del Hub para los pesos completos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (modelo principal y proyector `mmproj`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, uso de mezcla de expertos, mecanismo de atención o estrategia de entrenamiento). Lo único deducible del repositorio es que se trata de un modelo multimodal con capacidad de visión, dado que requiere un fichero `mmproj` independiente que actúa como proyector entre el codificador visual y el modelo de lenguaje, un patrón habitual en la familia de modelos multimodales empaquetados para llama.cpp.

Tampoco hay datos públicos sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas. Este repositorio no aporta información adicional: es un espejo sin modificaciones de los ficheros upstream, verificado con hashes SHA-256 (`4cc57c0f...` para el modelo y `f48b4523...` para el `mmproj`) y sometido a un escaneo de admisión denominado «gguf-radar» que lo marcó como limpio (CLEAN) el 2026-12-13.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del Hub y el nombre del pipeline indican uso previsto para diálogo multi-turno.
- Comprensión de imágenes: el fichero `mmproj` habilita entrada visual junto con texto (descripción de imágenes, preguntas sobre contenido gráfico, etc.).
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el modelo puede servirse a través de infraestructura de inferencia estándar.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o modo «thinking»: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue local de un asistente multimodal: al estar en GGUF Q4_K_M, el modelo puede ejecutarse en estaciones de trabajo con llama.cpp u Ollama, permitiendo conversaciones con imágenes sin enviar datos a servicios externos.
- Archivado y reproducibilidad de artefactos: el repositorio sirve para que un equipo («estate») recupere los pesos en cualquier momento sin depender de que el repositorio upstream siga disponible, tal como declara la model card.
- Prototipado de aplicaciones visión-lenguaje: el par modelo + `mmproj` permite construir demos de captioning de imágenes o respuesta a preguntas visuales en hardware de consumo.
- Evaluación comparativa de cuantizaciones: al disponer de los hashes y tamaños exactos, se puede verificar la integridad de la descarga y comparar el rendimiento de Q4_K_M frente a otras cuantizaciones del mismo modelo base.
- Integración en pipelines internos con requisitos de licencia permisiva: la licencia Apache-2.0 facilita su incorporación en productos comerciales sin obligaciones de copyleft.
- Servicio de inferencia autoalojado: la etiqueta `endpoints_compatible` permite exponer el modelo tras una API compatible con endpoints estándar para aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero principal ocupa unos 15,6 GiB y el `mmproj` unos 1,3 GiB; en la práctica se necesita espacio para ambos más la caché KV, por lo que conviene disponer de 18-24 GB de VRAM para contexto moderado (estimación, no dato oficial).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, encaja en GPU de 24 GB (RTX 3090/4090, A10G) o superiores (A100 40/80 GB, H100).
- ¿Cabe en GPU de consumo? Sí, en tarjetas con 24 GB o más usando Q4_K_M; en tarjetas de 16 GB requeriría reducir contexto u offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF y `mmproj`; vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables de la misma categoría (multimodales de ~30B en GGUF) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Repositorio espejo, no modelo original: no debe citarse como fuente primaria; la referencia canónica es `meta-models/Muse-Glimmer-30B-GGUF`.
- Sin datos de entrenamiento ni evaluación publicados en esta ficha: no es posible valorar sesgos, alucinación o calidad multilingüe con rigor.
- Cuantización Q4_K_M: introduce pérdida de precisión respecto a los pesos originales, especialmente relevante en tareas de razonamiento fino o matemáticas.
- Idiomas soportados no documentados: riesgo de comportamiento degradado fuera de los idiomas principales del modelo base.
- Licencia Apache-2.0 declarada por el repositorio upstream; conviene verificar la licencia del modelo base original antes de uso comercial en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente.

## Enlaces

- Repositorio espejo: https://huggingface.co/NTRanch/Muse-Glimmer-30B-vision-GGUF
- Repositorio upstream citado en la model card: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
