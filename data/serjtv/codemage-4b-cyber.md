# SerjTv/CodeMage-4B-Cyber

## Resumen

CodeMage-4B-Cyber es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B, publicado por el usuario SerjTv en Hugging Face. Se presenta como un asistente de codigo orientado a ciberseguridad, con la particularidad de haber sido "abliterated" (tecnica de ablacion de direcciones de rechazo) y entrenado mediante QLoRA sobre el modelo base. El repositorio tiene un tamano de 9,3 GB y se distribuye en formato safetensors bajo la libreria transformers.

El modelo esta etiquetado para la tarea image-text-to-text, lo que sugiere que hereda capacidades multimodales del modelo base Qwen3.5-4B, aunque la informacion disponible no detalla el alcance real de dichas capacidades. Su relevancia actual es limitada: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el acceso esta restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de poder descargarlo.

La ficha se elabora exclusivamente con los metadatos publicados en la model card; no se dispone de informacion sobre datos de entrenamiento, benchmarks ni detalles arquitectonicos mas alla de los inferidos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | No disponible (el recuento no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de ajuste | QLoRA |
| Modalidad | Image-text-to-text (segun tags) |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3.5-4B, un transformer de la familia Qwen 3.5. La model card indica que el ajuste se realizo con QLoRA, una tecnica de adaptacion de bajo rango con cuantizacion de 4 bits que permite afinar modelos grandes con requisitos de memoria reducidos. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

El tag "abliterated" indica que se aplico una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones, orientada a reducir las negativas del modelo ante peticiones sensibles. Esta tecnica es habitual en ajustes orientados a ciberseguridad, donde el modelo debe responder a consultas sobre vulnerabilidades, explotacion y analisis ofensivo. No se dispone de informacion sobre la metodologia exacta de ablacion, el rango aplicado ni el impacto sobre el rendimiento general. Tampoco se detalla si el entrenamiento incluyo datos especificos de ciberseguridad, aunque los tags "cyber" y "cybersecurity" lo sugieren.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Asistencia de codigo y programacion (tags code y coding-assistant).
- Capacidades multimodales de entrada imagen-texto, heredadas del modelo base segun los tags (image-text-to-text); el alcance real no esta documentado.
- Orientacion a ciberseguridad: analisis de vulnerabilidades y consultas tecnicas ofensivas, facilitada por la ablacion de rechazos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas.
- Modo de razonamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Revision de codigo con enfoque en seguridad: el modelo puede analizar fragmentos de codigo en busca de patrones vulnerables (inyeccion SQL, XSS, desbordamientos) gracias a su ajuste orientado a ciberseguridad y su base de asistente de codigo.
- Analisis de vulnerabilidades en entornos controlados: util para laboratorios de pentesting y formacion en seguridad ofensiva, donde la ablacion de rechazos permite obtener respuestas tecnicas detalladas sobre tecnicas de explotacion.
- Generacion de scripts de automatizacion de seguridad: puede producir scripts en Python o Bash para tareas de reconocimiento, escaneo o analisis, integrándose en flujos de trabajo de un equipo de seguridad.
- Asistente de formacion en CTF (Capture The Flag): el modelo puede explicar tecnicas de resolucion de retos de seguridad, siempre que se use en un contexto educativo y autorizado.
- Documentacion tecnica de seguridad: generacion de informes de hallazgos, descripciones de vulnerabilidades y recomendaciones de mitigacion a partir de notas tecnicas.
- Analisis de imagenes con contexto de codigo: si las capacidades image-text-to-text del modelo base se conservan, podria extraer texto de capturas de terminal o diagramas de arquitectura para asistir en tareas de documentacion de seguridad.
- Prototipado de herramientas de codigo: generacion de plantillas y esqueletos de codigo para utilidades internas, aprovechando el ajuste como coding assistant.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 9,3 GB en safetensors, lo que sugiere pesos en precision alta (posiblemente bf16/fp16) para un modelo de ~4B; no se debe inferir el tamano exacto a partir del recuento de parametros no verificado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de ~4B en cuantizacion de 4 bits suele caber en GPU de 8-12 GB, pero este dato no esta documentado para este modelo concreto.
- Opciones de despliegue: compatible con transformers (libreria declarada) y endpoints_compatible segun tags; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| CodeMage-4B-Cyber | No disponible (~4B por nombre) | No disponible | Apache 2.0 | Gated | Fine-tune QLoRA de Qwen3.5-4B, abliterated, orientado a ciberseguridad |
| Qwen/Qwen3.5-4B | No disponible | No disponible | No disponible en esta ficha | No disponible | Modelo base del que deriva CodeMage-4B-Cyber |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de datos suficientes para una comparativa rigurosa |

No se dispone de informacion sobre benchmarks ni de otros modelos comparables documentados en la fuente proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un fine-tune sobre Qwen3.5-4B, hereda los sesgos del modelo base, no evaluados en la model card.
- Riesgo de alucinacion: no evaluado; los modelos de 4B suelen presentar mayor tasa de alucinacion en tareas complejas de codigo y seguridad que modelos de mayor tamano.
- Limitaciones de idioma: solo ingles declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face; ademas, el modelo base Qwen3.5-4B puede tener condiciones adicionales no detalladas aqui.
- Abliteration: la eliminacion de direcciones de rechazo reduce las salvaguardas del modelo, lo que aumenta el riesgo de generar contenido danino o instrucciones de explotacion; su uso en produccion exige controles adicionales y un marco legal claro.
- Uso en ciberseguridad: el modelo puede producir contenido ofensivo; debe desplegarse solo en entornos autorizados y con supervision humana.
- Madurez: 0 descargas y 0 likes; el modelo es reciente (creado en diciembre de 2026 segun los metadatos) y no cuenta con validacion de la comunidad.
- Capacidades multimodales: no confirmadas en la practica; los tags indican image-text-to-text, pero no hay documentacion que lo verifique.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SerjTv/CodeMage-4B-Cyber
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
