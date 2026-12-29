# optima-tools-ch/chat-mistral5-nano

## Resumen

`optima-tools-ch/chat-mistral5-nano` es un paquete de pesos cuantizados en GGUF del modelo Mistral 5 Nano (variante NemoChonk-Nano-95B-A7B-Preview), publicado por Optima Tools para su uso como backend de chat con capacidad de vision. No es un modelo entrenado por Optima Tools: se trata de una redistribucion byte a byte de la cuantizacion UD-Q4_K_XL generada por Unsloth, junto con un proyector multimodal `mmproj-BF16.gguf` para procesar imagenes.

El modelo base es un Mixture of Experts de 95.192.439.439 parametros totales con aproximadamente 7 mil millones de parametros activos (denominacion 95B-A7B), lo que permite una inferencia con coste computacional cercano al de un modelo de 7B pese a la capacidad total almacenada. El repositorio ocupa 56,8 GB y se distribuye en tres ficheros GGUF: dos fragmentos del modelo cuantizado y el proyector de vision.

Su relevancia practica reside en que ofrece un modelo de 95B en formato cuantizado de 4 bits ejecutable en una GPU de 24 GB de VRAM con 64-96 GB de RAM del sistema, con soporte de texto, JSON estructurado e imagenes mediante llama.cpp. La licencia es la Mistral 5 Ecosystem Open-Weight License, una MIT modificada con umbral comercial de 1.000 millones de dolares de facturacion anual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, segun el modelo base NemoChonk-Nano-95B-A7B-Preview; detalles de capas y atencion no disponibles |
| Parametros totales | 95.192.439.439 (95B) |
| Parametros activos | Aproximadamente 7B (denominacion A7B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unsloth dynamic quantization); proyector multimodal en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada, con contrato adicional por encima de 1.000 millones USD de facturacion anual o para vender acceso al modelo) |
| Formato de pesos | GGUF (dos ficheros de shard + `mmproj-BF16.gguf` para vision) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: se conoce que es un Mixture of Experts con 95B de parametros totales y unos 7B activos, y que incorpora un codificador de vision cuyo proyector se distribuye como `mmproj-BF16.gguf`. No se documentan el numero de capas, el mecanismo de atencion, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO.

La cuantizacion aplicada es UD-Q4_K_XL de Unsloth, una cuantizacion dinamica de 4 bits que asigna precision distinta a capas segun su sensibilidad, con el objetivo de reducir perdida de calidad frente a una Q4 uniforme. Los ficheros son identicos byte a byte a los de la revision `230bd63684ec5070de38c6feecec8ce2767de429` de `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF`, con hashes SHA-256 recalculados por el distribuidor.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Generacion de salida en JSON estructurado: el autor indica que se han probado texto, JSON e imagenes.
- Procesamiento de imagenes (pipeline `image-text-to-text`) mediante el proyector `mmproj-BF16.gguf`.
- Razonamiento: el identificador del paquete en Optima Tools es `chat.mistral5-nano` y la descripcion del repositorio menciona chat y razonamiento.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el repo puede servirse mediante los endpoints de Hugging Face.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles de forma explicita.
- Capacidades multilingues: no disponibles; no se listan idiomas.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Audio: no disponible.

## Casos de uso

- Asistente conversacional con imagenes: el modelo puede recibir una imagen junto a una pregunta en texto y responder sobre ella, gracias al proyector `mmproj-BF16.gguf` cargado junto al GGUF principal. Es adecuado para aplicaciones de escritorio o locales donde no se quiere depender de una API externa.
- Extraccion de datos estructurados desde documentos o capturas: el autor confirma que el modelo funciona con salida JSON, lo que permite usarlo para convertir texto o imagenes en objetos JSON validos en pipelines de ingestion.
- Despliegue local en estacion de trabajo: con 24 GB de VRAM y 64-96 GB de RAM del sistema, el modelo se ejecuta mediante llama.cpp con backend Vulkan, segun la prueba reportada por el autor con llama.cpp b13759.
- Chat de codigo y asistencia tecnica en IDE: los 7B de parametros activos mantienen un coste de decodificacion bajo mientras el modelo conserva la capacidad de un MoE de 95B, lo que lo hace viable para autocompletado y explicacion de codigo en local.
- Prototipado de agentes con vision: al ser compatible con endpoints y con llama.cpp, puede integrarse en frameworks de agentes que consuman una API compatible con OpenAI sin cambiar el codigo de cliente.
- Evaluacion comparativa de cuantizaciones: al ser una copia verificable con SHA-256 de la cuantizacion UD-Q4_K_XL de Unsloth, sirve como referencia reproducible para medir la perdida de calidad de Q4_K_XL frente al modelo en BF16.
- Servicio de chat interno con requisitos de soberania de datos: al ejecutarse integramente en hardware propio, evita enviar conversaciones o imagenes a terceros, algo relevante en entornos con restricciones de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB para el modelo cuantizado en Q4_K_XL junto con el proyector de vision, segun la prueba del autor con 24 GB de memoria grafica. El repo completo ocupa 56,8 GB, de los cuales 49,52 GB y 3,86 GB son los dos shards del modelo y 3,38 GB el `mmproj-BF16.gguf`.
- RAM del sistema recomendada: 64-96 GB, segun el autor.
- GPU recomendadas: no se especifican modelos concretos; la prueba se realizo con una GPU de 24 GB de VRAM. Por capacidad de memoria, encajan tarjetas de 24 GB o mas (por ejemplo RTX 3090, RTX 4090, RTX 5090, A5000, A6000) y aceleradores de centro de datos como A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB de VRAM o superiores, siempre que se acompanen de 64-96 GB de RAM del sistema para la carga y el offload.
- Opciones de despliegue: llama.cpp (probado con la build b13759 y backend Vulkan); al ser GGUF, tambien es compatible con Ollama y otros runners GGUF, aunque no se documenta una prueba explicita. La etiqueta `endpoints_compatible` sugiere soporte en los endpoints de Hugging Face.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| optima-tools-ch/chat-mistral5-nano | 95B totales / ~7B activos (MoE) | no disponible | Mistral 5 Ecosystem Open-Weight License | GGUF Q4_K_XL + mmproj BF16 | Redistribucion de la cuantizacion de Unsloth; vision incluida |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95B totales / ~7B activos (MoE) | no disponible | la del modelo base | GGUF | Origen byte a byte de los ficheros de este repo |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos (MoE) | no disponible | Mistral 5 Ecosystem Open-Weight License | pesos originales | Modelo base sin cuantizar; requiere mucha mas memoria |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo base no documenta analisis de sesgos en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para este modelo.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados, por lo que no se puede garantizar un comportamiento multilingue ni un contexto largo.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License exige un contrato separado con Mistral por encima de 1.000 millones de dolares de facturacion del grupo en 12 meses, o para vender acceso al modelo. Solo el texto de `LICENSE.md` es vinculante.
- Cuantizacion: al tratarse de Q4_K_XL, existe una perdida de precision respecto al modelo original en BF16; no se publican metricas de esa degradacion.
- Distribucion no oficial: Optima Tools no es el autor del modelo; la fiabilidad depende de la verificacion de los hashes SHA-256 publicados y del repositorio de Unsloth de origen.
- Ficheros partidos: el modelo requiere cargar el primer shard (`...-00001-of-00002.gguf`) y mantener ambos shards y el `mmproj-BF16.gguf` en el mismo directorio; un error de colocacion impide la carga.
- Prueba limitada: el autor solo reporta una prueba con llama.cpp b13759 en Vulkan con 24 GB de VRAM y 64 GB de RAM; no hay datos de rendimiento en otros backends ni de estabilidad en produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/optima-tools-ch/chat-mistral5-nano
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio GGUF de origen: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Licencia (fichero del repo): https://huggingface.co/optima-tools-ch/chat-mistral5-nano/blob/main/LICENSE.md
- Creditos (fichero del repo): https://huggingface.co/optima-tools-ch/chat-mistral5-nano/blob/main/CREDITS.md
- Metadatos de origen (fichero del repo): https://huggingface.co/optima-tools-ch/chat-mistral5-nano/blob/main/SOURCE.json
