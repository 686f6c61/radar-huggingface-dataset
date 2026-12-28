# sassy-face/Qwen3.5-4B-abliterated-Q4_K_M-GGUF

## Resumen

`Qwen3.5-4B-abliterated-Q4_K_M-GGUF` es una cuantización GGUF en formato Q4_K_M de una variante "abliterated" del modelo Qwen3.5-4B, publicada por el usuario sassy-face en Hugging Face el 21 de diciembre de 2026. La etiqueta "abliterated" indica que el modelo base ha sido modificado mediante técnicas de *abliteration* (supresión direccional de las direcciones de rechazo en los pesos) para eliminar o reducir los mecanismos de negativa del modelo original.

El repositorio es un artefacto de inferencia local: el peso principal es un archivo GGUF cuantizado a Q4_K_M, pensado para ejecutarse con motores como llama.cpp, Ollama o servidores compatibles con la API de endpoints. El repositorio declara las etiquetas `gguf`, `endpoints_compatible`, `region:us` y `conversational`, lo que sugiere un uso orientado a conversación.

La relevancia de esta ficha es limitada por la ausencia de información verificable: el perfil de Hugging Face no expone licencia, idiomas, pipeline, arquitectura ni parámetros confirmados, y el alcance del recuento de parámetros aparece sin verificar. Cualquier dato técnico sobre el modelo base debe tratarse como no confirmado hasta consultar la model card original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-4B, arquitectura no confirmada en la información proporcionada) |
| Parametros totales | No disponible (el nombre sugiere 4B, no verificado) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |
| Tamano del repositorio | 11,0 GB |
| Autor | sassy-face |
| Descargas | 409 |
| Likes | 0 |
| Creado | 2026-12-21 |
| Actualizado | 2026-12-28 |
| Etiquetas | gguf, endpoints_compatible, region:us, conversational |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base ni sobre su proceso de entrenamiento en el material proporcionado. El nombre del repositorio apunta a un derivado de Qwen3.5-4B, pero no hay confirmación de dimensiones, número de capas, mecanismo de atención, ventana de contexto ni composición del dataset de entrenamiento.

El único dato técnico verificable es el método de cuantización: Q4_K_M, un esquema de cuantización de bloques de 4 bits con mezcla de cuantización K-quants típico de llama.cpp, que suele ofrecer un equilibrio entre tamaño en disco y calidad de inferencia. La modificación "abliterated" implica, según la práctica habitual en este tipo de derivados, la identificación de direcciones en el espacio de activaciones asociadas al rechazo y su proyección fuera de los pesos; no se documenta en el repositorio el método exacto, el conjunto de datos utilizado para calibrar la abliteración ni el impacto medido sobre capacidades.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que permite desplegarlo tras una API compatible con el esquema de Hugging Face o motores tipo llama.cpp server.
- Ejecución local mediante GGUF en CPU o GPU.
- Capacidades del modelo base Qwen3.5-4B: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- **Inferencia local en estación de trabajo**: cargar el GGUF Q4_K_M en llama.cpp u Ollama para generar texto conversacional sin conexión a servicios en la nube, aprovechando el formato cuantizado para reducir el consumo de memoria.
- **Prototipado de chatbots con API compatible**: usar la etiqueta `endpoints_compatible` para exponer el modelo tras un servidor local con una interfaz de chat y probar flujos conversacionales antes de pasar a un modelo en producción.
- **Investigación sobre abliteration**: comparar las respuestas de esta variante con las del Qwen3.5-4B original para estudiar cómo la supresión de direcciones de rechazo afecta a la tasa de negativas y a la calidad general.
- **Evaluación de cuantización Q4_K_M**: medir la degradación de calidad respecto a pesos en precisión completa o a otras cuantizaciones (Q5_K_M, Q8_0) sobre una batería de prompts conversacionales.
- **Generación de texto en entornos con recursos limitados**: desplegar el GGUF en equipos sin GPU dedicada o con VRAM moderada, donde una cuantización de 4 bits reduce la huella de memoria en comparación con pesos de 16 bits.
- **Pruebas de robustez de filtros**: utilizar la variante abliterated como caso de estudio para evaluar la eficacia de las capas de moderación externas cuando el modelo interno de rechazo ha sido atenuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificable; el tamaño del repositorio es de 11,0 GB, pero incluye todos los archivos del repo y no equivale al tamaño de un único archivo GGUF.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de la clase 4B cuantizado a 4 bits suele caber en GPU de consumo con 8 GB o más de VRAM, pero no hay datos en el repositorio que lo verifiquen.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere despliegue tras una API HTTP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| sassy-face/Qwen3.5-4B-abliterated-Q4_K_M-GGUF | No verificado (nombre sugiere 4B) | No disponible | No disponible | GGUF Q4_K_M | Hugging Face, 409 descargas |
| Qwen3.5-4B (modelo base) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No consultado en la información proporcionada |
| Otras variantes abliterated de modelos de 4B | No disponible | No disponible | No disponible | GGUF | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- **Licencia no disponible**: el repositorio no declara licencia; no es posible confirmar los términos de uso comercial ni la redistribución de los pesos. Es imprescindible verificar la licencia del modelo base antes de cualquier uso en producción.
- **Abliteration sin documentar**: no se especifica el método de abliteration aplicado, el dataset de calibración ni las métricas de evaluación de impacto. La supresión de direcciones de rechazo puede degradar la coherencia, aumentar la tasa de respuestas no deseadas y afectar a la alineación de seguridad.
- **Riesgo de alucinación**: no hay evaluación publicada de fiabilidad factual; en modelos de 4B cuantizados a 4 bits, la propensión a la alucinación suele ser mayor que en modelos de mayor tamaño.
- **Contexto e idiomas no verificados**: se desconoce la ventana de contexto real y la cobertura multilingüe.
- **Parámetros sin verificar**: el propio Hugging Face advierte de que el alcance del recuento de parámetros no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM necesaria a partir del nombre del repositorio.
- **Repositorio de terceros**: el autor no es el desarrollador de Qwen; los cambios introducidos en los pesos no han sido auditados por el equipo original.
- **Uso responsable**: al tratarse de una variante diseñada para reducir las negativas del modelo, no es adecuada para aplicaciones que requieran controles de seguridad estrictos sin capas de moderación adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sassy-face/Qwen3.5-4B-abliterated-Q4_K_M-GGUF
- Modelo base Qwen3.5-4B: no disponible en la información proporcionada
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
