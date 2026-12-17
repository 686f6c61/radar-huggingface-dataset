# pirategamesdev/Llama-gvz-kids

## Resumen

Llama-gvz-kids es una cuantización GGUF en formato Q4_K_M del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por el desarrollador pirategamesdev (Pirate Games). No incorpora ningún ajuste fino ni modificación de pesos: es el modelo base de Meta cuantizado y renombrado para su uso dentro de Nexus, una novela visual del estudio. El modelo se ejecuta de forma local y offline en la GPU del jugador mediante Ollama y lo emplean los personajes infantiles del juego.

La relevancia de esta ficha es limitada desde el punto de vista de la investigación: se trata de un artefacto de distribución para un videojuego concreto, no de un modelo nuevo. Su interés práctico radica en que ejemplifica un patrón de despliegue de LLM en producto comercial (cuantización Q4_K_M, verificación de integridad por SHA-256, ejecución local con Ollama) y en que hereda íntegramente las capacidades y limitaciones de Llama 3.2 3B Instruct.

El repositorio ocupa 2,0 GB y el archivo `Llama-gvz-kids.gguf` mide 2.019.377.376 bytes. Los metadatos del Hub indican 3.212.749.888 parámetros de pesos completos, coherentes con el modelo base de 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), según el modelo base |
| Parametros totales | 3.212.749.888 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128K tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada) |
| Idiomas soportados | Español e inglés (según los tags de la model card) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF (archivo único `Llama-gvz-kids.gguf`) |

## Arquitectura y entrenamiento

No hay entrenamiento propio. La model card declara explícitamente "Modification: None. The weights are the unmodified Llama 3.2 3B Instruct, quantized". Por tanto, la arquitectura, los datos de entrenamiento, el proceso de alineación (RLHF/DPO) y las innovaciones técnicas son exactamente las del modelo base meta-llama/Llama-3.2-3B-Instruct, sobre el que esta ficha no aporta información adicional más allá de lo que declara el autor.

La única intervención técnica es la cuantización a Q4_K_M en formato GGUF, que reduce el peso a aproximadamente 2 GB manteniendo los pesos sin modificar en precisión original. El autor publica el SHA-256 del archivo (`dde5aa3fc5ffc17176b5e8bdc82f587b24b2678c6c66101bf7da77af9f7ccdff`) y el juego lo verifica antes de cargarlo, rechazando cualquier otro archivo. Esta verificación de integridad es el mecanismo de seguridad del despliegue.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 3.2 3B Instruct.
- Razonamiento básico, código y matemáticas elementales, con el techo propio de un modelo de 3B parámetros.
- Soporte de tool calling / function calling: el modelo base Llama 3.2 Instruct lo incluye, aunque la model card de esta cuantización no lo documenta explícitamente.
- Capacidades multilingües limitadas a español e inglés según los tags declarados.
- Uso previsto como motor de diálogo de personajes en ficción interactiva (novela visual), con ejecución local y offline.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Diálogo de personajes en ficción interactiva: es el caso de uso real del repositorio. El modelo genera las respuestas de los personajes infantiles de Nexus en tiempo de ejecución, con la ventaja de que la inferencia ocurre en la GPU del jugador sin conexión a red.
- Despliegue offline en aplicaciones de escritorio: el patrón GGUF Q4_K_M + Ollama permite integrar un chatbot en una aplicación local sin servidor ni costes de API, con un archivo de 2 GB descargado en la instalación.
- Prototipado rápido de asistentes conversacionales en español: al ser un modelo de 3B cuantizado, se puede levantar en minutos con Ollama o llama.cpp para validar flujos de diálogo antes de invertir en un modelo mayor.
- Verificación de integridad en pipelines de distribución: el uso de SHA-256 publicado y comprobado en tiempo de carga sirve como referencia para distribuir modelos en productos de consumo y evitar sustituciones maliciosas del archivo.
- Generación de texto con restricciones de recursos: en equipos con GPU de gama media o incluso CPU, un Q4_K_M de 3B ofrece latencia interactiva aceptable para tareas de chat y completado corto.
- Evaluación comparativa de cuantizaciones: al ser pesos sin modificar, permite medir la pérdida de calidad de Q4_K_M frente al modelo base en FP16/BF16 en tareas de conversación en español e inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas propias y, al no haber modificación de pesos, cualquier benchmark aplicable sería el del modelo base meta-llama/Llama-3.2-3B-Instruct, que no se reproduce aquí porque no está en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0-2,5 GB con la cuantización Q4_K_M publicada (archivo de 2.019.377.376 bytes más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; el modelo está pensado para ejecutarse en la GPU del jugador, por lo que el rango objetivo son GPUs de consumo.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, GTX 1650 4 GB, RTX 3050, RTX 4060 y superiores). También es viable en CPU con llama.cpp, con mayor latencia.
- Opciones de despliegue: Ollama es el runtime declarado por el autor; al ser GGUF, también es compatible con llama.cpp y con servidores que acepten GGUF. La model card indica que el archivo es compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-gvz-kids (esta ficha) | 3,2B | No disponible | GGUF Q4_K_M | Llama 3.2 Community License | Cuantización sin modificar de Llama 3.2 3B Instruct; uso específico en un videojuego |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | No disponible en esta ficha | Safetensors (original) | Llama 3.2 Community License | Modelo base oficial; misma calidad, mayor peso en disco |
| Otras cuantizaciones GGUF de Llama 3.2 3B Instruct | 3,2B | No disponible | GGUF Q4_K_M, Q5_K_M, Q8_0, etc. | Llama 3.2 Community License | Equivalentes funcionalmente; esta solo aporta el archivo verificado por SHA-256 para Nexus |

No se dispone de datos de rendimiento comparativo en la información proporcionada, por lo que la comparativa se limita a parámetros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Llama 3.2 3B Instruct; no se documenta ningún análisis de sesgo específico en esta publicación.
- Riesgo de alucinación: propio de un modelo de 3B parámetros; el autor no aporta mitigaciones más allá de la alineación de seguridad del modelo base.
- Limitaciones de contexto o idioma: la model card solo declara español e inglés; el contexto máximo no se especifica en la información disponible.
- Restricciones de licencia: sujeta a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy. El uso comercial está permitido bajo los términos de dicha licencia, con las obligaciones de atribución y las restricciones de la política de uso aceptable; conviene revisar `LICENSE.txt` y `USE_POLICY.txt` antes de reutilizarlo.
- Caveat de producción: el archivo está pensado para ser descargado y verificado automáticamente por la herramienta de instalación del juego Nexus. Su nombre y su propósito son específicos de ese producto; para otros usos es preferible acudir directamente al modelo base o a cuantizaciones estándar.
- Integridad: el autor exige el SHA-256 indicado y rechaza cualquier otro archivo; si se redistribuye, debe mantenerse esa verificación.
- Sin garantías de rendimiento: no hay benchmarks ni mediciones de latencia publicadas para esta cuantización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pirategamesdev/Llama-gvz-kids
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia del modelo: https://huggingface.co/pirategamesdev/Llama-gvz-kids/blob/main/LICENSE.txt
- Sitio del desarrollador (Pirate Games): https://www.pirategames.dev/
