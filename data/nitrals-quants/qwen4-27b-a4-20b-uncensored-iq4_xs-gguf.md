# Nitrals-Quants/Qwen4-27B-A4.20B-Uncensored-IQ4_XS-GGUF

## Resumen

Nitrals-Quants/Qwen4-27B-A4.20B-Uncensored-IQ4_XS-GGUF es una cuantización en formato GGUF (nivel IQ4_XS, con calibración imatrix) del modelo Nitral-AI/Qwen4-27B-A4.20B-Uncensored, un modelo de la familia Qwen4 de 27B de parámetros totales y 4,20B activos, lo que indica una arquitectura de mezcla de expertos (MoE). El autor de la cuantización es Nitrals-Quants, que distribuye el modelo en el Hub de Hugging Face con el identificador indicado y un tamaño de repositorio de 27,5 GB.

El propósito de esta publicación es ofrecer una versión cuantizada a 4 bits que permita ejecutar un modelo MoE de 27B en hardware de consumo, reduciendo el peso en memoria respecto a los pesos originales en precisión completa. El modelo base ha sido modificado por Nitral-AI para retirar las restricciones de contenido (la etiqueta "Uncensored" del nombre), orientándolo a conversación general sin filtros de rechazo.

La relevancia de esta ficha radica en que se trata de una cuantización de terceros con metadatos muy limitados: la model card del repositorio solo declara la licencia y el modelo base, sin información sobre arquitectura, entrenamiento, idiomas ni benchmarks. Los datos de parámetros (48.116.926.336 pesos en los metadatos del Hub) y el tamaño del repo son los únicos datos técnicos verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida del nombre del modelo (27B totales, 4,20B activos); detalles no disponibles |
| Parametros totales | 48.116.926.336 (metadatos del Hub) |
| Parametros activos | 4,20B (según el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF IQ4_XS con imatrix (esta publicación); otros niveles no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | other (sin detalle de términos en la información proporcionada) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no permite describir la arquitectura con detalle. El nombre del modelo (Qwen4-27B-A4.20B) sugiere una arquitectura de mezcla de expertos con 27B de parámetros totales y 4,20B activos por token, pero la model card del repositorio no incluye confirmación ni descripción de la arquitectura, el número de expertos, la dimensión de las capas o los mecanismos de atención.

Tampoco hay datos sobre el entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación. El sufijo "Uncensored" indica que el modelo base de Nitral-AI fue ajustado para eliminar rechazos de contenido, pero no se documenta el procedimiento. La cuantización IQ4_XS con imatrix es el único detalle técnico propio de esta publicación: emplea una matriz de importancia para minimizar la pérdida de calidad al comprimir a 4 bits.

## Capacidades

- Generación de texto conversacional (el tag "conversational" está presente en el repositorio).
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- Capacidades de razonamiento, código, matemáticas o visión: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Modo de pensamiento con etiquetas think: no disponible.
- Comportamiento sin filtros de contenido por el ajuste "Uncensored" del modelo base.

## Casos de uso

- Ejecución local en equipos de consumo: al ser un GGUF IQ4_XS de un modelo MoE de 27B con 4,20B activos, puede desplegarse con llama.cpp u Ollama en GPUs de gama alta o en CPU con memoria suficiente, manteniendo un coste de cómputo por token propio de un modelo de ~4B activos.
- Prototipado de asistentes conversacionales sin restricciones: útil para investigar respuestas del modelo en dominios donde los filtros de seguridad estándar bloquean contenido legítimo (por ejemplo, ficción, seguridad ofensiva autorizada o análisis de contenido sensible).
- Evaluación comparativa de cuantizaciones: el uso de imatrix en IQ4_XS permite medir la degradación de calidad frente a pesos originales en tareas de conversación, como referencia para decidir el nivel de cuantización en producción.
- Despliegue en entornos con VRAM limitada: el tamaño del repositorio (27,5 GB) indica que la cuantización cabe en GPUs de 24-32 GB junto con el contexto, lo que facilita servir el modelo en una sola tarjeta.
- Integración en pipelines de inferencia compatibles con endpoints: el tag "endpoints_compatible" sugiere que puede cargarse en servidores de inferencia estándar (por ejemplo, vLLM o TGI con soporte GGUF, o llama.cpp server) para exponer una API compatible con OpenAI.
- Generación de texto en lote para investigación: el bajo número de parámetros activos reduce el coste por token frente a modelos densos de 27B, lo que resulta adecuado para experimentos de generación masiva en un solo nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 27,5 GB en disco en IQ4_XS; en memoria se necesita aproximadamente esa cifra más la caché KV, que depende del contexto (no disponible). Con contexto moderado, se estima un rango de 28-34 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S 48 GB; en gama de consumo, RTX 4090 24 GB puede quedarse corta para el modelo completo y requeriría offload parcial a CPU o un contexto reducido.
- Cabe en GPU de consumo: parcialmente; con 24 GB de VRAM es probable necesitar descarga de capas a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag "endpoints_compatible" indica compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles. Al tratarse de un MoE con 4,20B activos, el throughput por token debería ser superior al de un modelo denso de 27B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos suficientes del modelo (contexto, benchmarks, licencia detallada) para una comparativa rigurosa con alternativas. Como referencia estructural, se compara con modelos MoE de tamaño similar:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nitrals-Quants/Qwen4-27B-A4.20B-Uncensored-IQ4_XS-GGUF | 48,1B (metadatos Hub) | 4,20B (según nombre) | No disponible | other | GGUF en Hugging Face |
| Modelo base Nitral-AI/Qwen4-27B-A4.20B-Uncensored | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas MoE de ~27B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta arquitectura, entrenamiento, idiomas ni contexto; cualquier uso en producción requiere validación propia.
- El ajuste "Uncensored" elimina los filtros de rechazo del modelo base, lo que incrementa el riesgo de generar contenido inapropiado, dañino o inexacto sin advertencia; no es adecuado para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo de alucinación: no cuantificado; al ser una cuantización a 4 bits, puede añadir degradación adicional respecto a los pesos originales.
- La licencia "other" no detalla términos de uso comercial; es necesario consultar el repositorio del modelo base antes de utilizarlo en productos.
- La cuantización IQ4_XS con imatrix puede introducir pérdidas de calidad medibles en tareas de razonamiento y código; no hay evaluaciones publicadas que lo cuantifiquen.
- El número de descargas (326) y la ausencia de likes indican una validación comunitaria muy limitada.
- El tamaño de pesos en metadatos (48,1B) no coincide con la nomenclatura "27B" del nombre; conviene verificar el recuento real antes de planificar el hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nitrals-Quants/Qwen4-27B-A4.20B-Uncensored-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Qwen4-27B-A4.20B-Uncensored
