# XformAI-india/OLMo-2-0425-1B-Instruct-xrt

## Resumen

OLMo-2-0425-1B-Instruct-xrt es una conversión del modelo allenai/OLMo-2-0425-1B-Instruct a un formato propietario de archivo único denominado `.xrt`, pensado para el runtime de inferencia on-device XRT de XformAI. El modelo base es un transformer de 1B de parámetros desarrollado por AI2 (Allen Institute for AI) y ajustado para seguir instrucciones; esta versión no reentrena pesos, solo los cuantiza a distintos anchos de bits (de 16 a 3 bits) y los empaqueta junto con el tokenizador y la plantilla de chat en un único fichero.

La relevancia de esta ficha radica en que ofrece una alternativa ligera y cuantizada para ejecución en dispositivos móviles y portátiles, con velocidades medidas en un MediaTek Dimensity 1200 que van de 6,4 tokens/s (16 bits) a 29 tokens/s (4 y 3 bits). El repositorio ocupa 2,8 GB y distribuye seis ficheros `.xrt` con distintos compromisos entre tamaño y velocidad, lo que permite desplegar el modelo en entornos con memoria muy limitada.

La licencia es Apache 2.0, heredada del modelo original, lo que facilita su uso comercial y su integración en productos. La información pública del repositorio es escasa: no se detallan idiomas soportados, benchmarks ni parámetros de arquitectura más allá de lo que se deduce del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de allenai/OLMo-2-0425-1B-Instruct) |
| Parametros totales | 1B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso (el de 3 bits usa calibración) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (archivo único con pesos, tokenizador y plantilla de chat) |

## Arquitectura y entrenamiento

El modelo es una conversión directa del checkpoint `allenai/OLMo-2-0425-1B-Instruct` al formato `.xrt` del runtime XRT de XformAI. Según la model card, los pesos son los publicados originalmente y no se ha reentrenado nada; la única diferencia entre los distintos ficheros es el número de bits retenidos por peso. El modelo base pertenece a la familia OLMo 2 de AI2, que emplea una arquitectura transformer con ajuste de instrucciones, aunque la ficha del repositorio no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable de esta versión es el empaquetado en un único fichero `.xrt` que incluye pesos, tokenizador y plantilla de chat, junto con la cuantización a múltiples anchos de bits. La model card reporta una verificación de fidelidad: el pack de 16 bits elige el mismo token que `transformers` en 71 de 71 posiciones, y el tokenizador y la plantilla de chat producen los mismos tokens en 40 de 40 textos de prueba. El fichero de 3 bits se redondea con calibración.

## Capacidades

- Generación de texto en entrada y salida de texto (text in, text out), según la model card.
- Ajuste de instrucciones heredado de OLMo-2-0425-1B-Instruct.
- Ejecución on-device en teléfonos y portátiles mediante el runtime XRT.
- Soporte de tokenizador y plantilla de chat integrados en el fichero `.xrt`.
- Ejecución en CPU y en GPU (Mali-G77 en el teléfono de prueba; las matrices grandes se procesan una a una en GPU, aunque la CPU es más rápida y es la opción por defecto).
- Capacidades de tool calling, agentes, multilingüismo, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de chat local en móvil: el pack de 4 bits (931 MB, 29 tokens/s en Dimensity 1200) permite mantener conversaciones de texto en el propio dispositivo sin conexión, usando la plantilla de chat incluida en el fichero.
- Clasificación y resumen de texto en el borde: el pack de 8 bits (1490 MB, 21 tokens/s) es adecuado para resumir correos o notas en un portátil o teléfono de gama media con memoria limitada.
- Prototipado de aplicaciones on-device: el pack de 16 bits (2972 MB) sirve como referencia de fidelidad frente a `transformers`, útil para validar pipelines antes de pasar a cuantizaciones más agresivas.
- Generación de respuestas en aplicaciones de accesibilidad: el pack de 3 bits (797 MB, 29 tokens/s) cabe en dispositivos con menos de 1 GB de memoria disponible para el modelo, permitiendo asistencia textual en tiempo real.
- Integración en herramientas de línea de comandos: la model card indica que el modelo se ejecuta desde la línea de comandos en teléfono y portátil, lo que facilita su uso en scripts de automatización local.
- Despliegue en entornos con restricciones de memoria: los seis anchos de bits permiten elegir el compromiso tamaño/velocidad según el dispositivo, desde 797 MB hasta 2972 MB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad y velocidad:

| Metrica | Valor |
|---|---|
| Coincidencia de token con `transformers` (pack 16 bits) | 71 de 71 posiciones |
| Coincidencia de tokenizador y plantilla de chat | 40 de 40 textos |
| Velocidad pack 16 bits (Dimensity 1200, CPU, 4 hilos) | 6,4 tokens/s |
| Velocidad pack 8 bits | 21 tokens/s |
| Velocidad pack 6 bits | 21 tokens/s |
| Velocidad pack 5 bits | 21 tokens/s |
| Velocidad pack 4 bits | 29 tokens/s |
| Velocidad pack 3 bits | 29 tokens/s |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según el tamaño del fichero `.xrt`: 2972 MB (16 bits), 1490 MB (8 bits), 1302 MB (6 bits), 1116 MB (5 bits), 931 MB (4 bits) y 797 MB (3 bits).
- GPU recomendadas: no disponibles. La model card menciona ejecución en la GPU Mali-G77 de un MediaTek Dimensity 1200 y en un portátil, sin especificar modelos de GPU de escritorio.
- Cabe en GPU de consumo: no disponible; el único hardware de prueba documentado es un teléfono con Dimensity 1200 y un portátil sin especificar.
- Opciones de despliegue: runtime XRT de XformAI (formato `.xrt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,4 tokens/s con 16 bits y hasta 29 tokens/s con 4 y 3 bits en CPU de Dimensity 1200 con cuatro hilos. La model card advierte que el fichero de 16 bits (3 GB) es lento en teléfono y recomienda usar 8 bits o menos en ese entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMo-2-0425-1B-Instruct-xrt | 1B | no disponible | 6,4-29 tokens/s en Dimensity 1200 (CPU) | Apache 2.0 | Hugging Face (`.xrt`) |
| allenai/OLMo-2-0425-1B-Instruct | 1B | no disponible | no disponible | Apache 2.0 | Hugging Face (formato original) |
| Alternativas de 1B cuantizadas (p. ej. formatos GGUF) | 1B | no disponible | no disponible | según modelo | no disponible |

La comparativa se limita al modelo base y a la versión `.xrt`, ya que la información proporcionada no incluye datos de otros modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; dependen del modelo base OLMo-2-0425-1B-Instruct.
- Riesgo de alucinación: no cuantificado en la model card; al ser un modelo de 1B de parámetros, la fiabilidad factual es limitada.
- Limitaciones de contexto o idioma: no disponibles; el repositorio no declara idiomas soportados ni longitud de contexto.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, igual que el modelo original.
- Caveats para producción: el formato `.xrt` es propietario del runtime XRT de XformAI, por lo que el modelo no es directamente ejecutable con `transformers`, vLLM, llama.cpp u otras herramientas estándar. El pack de 16 bits (3 GB) es lento en teléfono según la propia model card. El pack de 3 bits usa calibración y puede degradar la calidad frente a los anchos mayores. El repositorio tiene 0 descargas y 0 likes, sin evidencia pública de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/OLMo-2-0425-1B-Instruct-xrt
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
