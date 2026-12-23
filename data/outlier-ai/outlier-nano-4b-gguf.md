# Outlier-Ai/Outlier-Nano-4B-GGUF

## Resumen

Outlier-Nano-4B-GGUF es un repositorio de cuantización en formato GGUF del modelo base Qwen/Qwen3.5-4B, publicado por Outlier-Ai (Matthew Kerr, Kerr & Company LLC) para su uso dentro de la aplicación Outlier para Windows y macOS, que ejecuta modelos locales mediante llama.cpp. El repositorio contiene un único archivo, `Qwen3.5-4B-Q4_K_M.gguf`, copiado byte a byte desde la cuantización de Unsloth (revisión `e87f176479d0855a907a41277aca2f8ee7a09523`) para que la aplicación no dependa de un repositorio de terceros que pueda cambiar.

El modelo tiene 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) y se distribuye bajo licencia Apache-2.0, la misma del modelo base. No se trata de un modelo nuevo ni de un ajuste fino: es una redistribución verificada por SHA256 de una cuantización Q4_K_M de Qwen3.5-4B, orientada a inferencia local en equipos de consumo con llama.cpp.

Su relevancia radica en el patrón de distribución: un empaquetado reproducible y verificado criptográficamente de un modelo pequeño y abierto para uso en escritorio, con integración directa en una aplicación de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única incluida en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

Datos adicionales del repositorio: tamaño del repo 2,7 GB; archivo `Qwen3.5-4B-Q4_K_M.gguf` de 2.740.937.888 bytes; SHA256 `00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4`; descargas 211; likes 0; creado el 2026-11-20 y actualizado el 2026-12-22.

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Qwen/Qwen3.5-4B más allá de su identificador y su licencia Apache-2.0. No se proporcionan datos sobre tipo de transformer, mecanismos de atención, número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización: Unsloth generó la cuantización Q4_K_M del modelo base y Outlier-Ai la copió sin modificaciones, verificando su integridad mediante SHA256 antes de cada uso en la aplicación. La etiqueta `imatrix` en los metadatos sugiere el uso de matrices de importancia durante la cuantización, aunque no se detalla la metodología.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en los metadatos).
- Ejecución local mediante llama.cpp en Windows y macOS a través de la aplicación Outlier.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Razonamiento, código, matemáticas y capacidades multilingües: no disponibles en la información proporcionada; dependen del modelo base Qwen3.5-4B, cuyas capacidades no se detallan aquí.
- Soporte de tool calling, agentes y modos especiales (thinking, visión, audio): no disponible.

## Casos de uso

- Asistente conversacional local en escritorio: la aplicación Outlier descarga este GGUF y lo ejecuta con llama.cpp, permitiendo conversaciones privadas sin conexión a servicios en la nube en equipos Windows y macOS.
- Inferencia en equipos sin GPU dedicada: con 2,7 GB de pesos en Q4_K_M, el modelo puede ejecutarse en CPU con llama.cpp en portátiles convencionales, útil para prototipado y pruebas sin infraestructura.
- Distribución reproducible en pipelines internos: el SHA256 publicado permite verificar la integridad del archivo en despliegues automatizados, evitando dependencias de repositorios de terceros que puedan cambiar.
- Evaluación y benchmarking de modelos pequeños: sirve como punto de partida para comparar cuantizaciones Q4_K_M de modelos de ~4B en tareas de generación de texto.
- Integración en aplicaciones de escritorio con API compatible con endpoints: la etiqueta `endpoints_compatible` facilita conectarlo a clientes que esperan una API estilo OpenAI servida localmente.
- Base para ajustes posteriores o pruebas de cuantización: al ser una copia verificada de un GGUF de Unsloth, es un artefacto de referencia para validar resultados de cuantización frente al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con la cuantización Q4_K_M (2,7 GB de pesos más overhead de contexto y KV cache); no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: por el tamaño del archivo (2,7 GB), es plausible su ejecución en GPUs de consumo con 4 GB o más de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: llama.cpp (motor usado por la aplicación Outlier); otras opciones compatibles con GGUF no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Outlier-Nano-4B-GGUF | ~4,2 B | no disponible | GGUF (Q4_K_M) | Apache-2.0 | Copia verificada de la cuantización de Unsloth de Qwen3.5-4B |
| Qwen/Qwen3.5-4B | ~4,2 B | no disponible | no disponible | Apache-2.0 | Modelo base original |
| unsloth/Qwen3.5-4B-GGUF | ~4,2 B | no disponible | GGUF | Apache-2.0 | Origen de la cuantización Q4_K_M copiada |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: es una redistribución byte a byte de una cuantización de terceros; cualquier limitación de Qwen3.5-4B o de la cuantización Q4_K_M aplica igualmente.
- La cuantización Q4_K_M introduce pérdida de precisión frente a los pesos originales; no se documenta la degradación medida.
- No se especifican idiomas soportados ni longitud de contexto; deben consultarse en la model card del modelo base.
- Riesgo de alucinación y sesgos: no documentados en esta ficha; dependen del modelo base.
- La model card incluye promoción comercial de la aplicación Outlier y de un plan de pago; no afecta a la licencia de los pesos, que es Apache-2.0.
- Solo se distribuye una cuantización (Q4_K_M); no hay versiones Q5, Q6, Q8 ni FP16 en este repositorio.
- La aplicación Outlier verifica el SHA256 antes de usar el archivo; si se modifica el GGUF, la verificación fallará.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantización original de Unsloth: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Aplicación Outlier: https://outlier.host/
- Resultados de búsqueda web no relacionados con el modelo (sitios de Outlier.ai y juegos de palabras): https://outlier.ai/, https://app.outlier.ai/login, https://app.outlier.ai/opportunities, https://playoutlier.com/
