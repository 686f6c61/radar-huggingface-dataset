# Paysnatal/Qwen3-ASR-1.7B-4bit

## Resumen
Qwen3-ASR-1.7B-4bit es una copia espejo del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B del equipo Qwen, convertido a MLX y cuantizado a 4 bits por Daniel Moon (moona3k) para su uso en la aplicación SaidIn para macOS. El repositorio, publicado por el usuario Paysnatal, no introduce modificaciones en los pesos: mantiene los mismos bytes de la revisión b2315a25 del repositorio original de conversión y solo sustituye el README y añade los ficheros de licencia. Su función es servir como fuente de descarga de respaldo para SaidIn.

El modelo base es un sistema ASR de 1.700 millones de parámetros orientado a transcripción de voz en dispositivo, con una ventana de contexto que no se detalla en la información disponible. La relevancia de esta ficha radica en que permite ejecutar reconocimiento de voz local en hardware Apple (MLX) con un peso de repositorio de 1,3 GB, evitando dependencias de servicios en la nube y reduciendo el consumo de memoria gracias a la cuantización de 4 bits. La licencia Apache 2.0 facilita su integración tanto en proyectos personales como comerciales.

Al tratarse de un espejo sin cambios funcionales, cualquier mejora, actualización o soporte técnico debe obtenerse del repositorio original de Qwen y no de esta copia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR basado en la familia Qwen3; el repositorio no detalla la arquitectura interna) |
| Parametros totales | 1.700 millones (según el nombre del modelo; no se especifica el desglose) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (formato nativo de Apple MLX); el repositorio ocupa 1,3 GB |

## Arquitectura y entrenamiento
El repositorio corresponde a una conversión a MLX y cuantización a 4 bits de Qwen3-ASR-1.7B, realizada por Daniel Moon (moona3k) en la revisión b2315a25. La model card no proporciona detalles sobre la arquitectura interna, los datos de entrenamiento, el número de tokens, la composición del corpus ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia conversión a MLX y la cuantización a 4 bits, que reducen el tamaño de los pesos hasta un repositorio de 1,3 GB.

Los pesos de esta copia son idénticos byte a byte a los de la revisión citada del conversor. Los únicos cambios respecto al repositorio de origen son la sustitución del README y la inclusión de `LICENSE.txt` y `NOTICE`. No se dispone de información sobre el proceso de entrenamiento del modelo base Qwen3-ASR-1.7B en los datos proporcionados.

## Capacidades
- Reconocimiento automático del habla (ASR) en dispositivo: transcripción de audio a texto mediante MLX en macOS.
- Ejecución local sin conexión a servicios en la nube, gracias al formato MLX y a la cuantización de 4 bits.
- Integración en la aplicación SaidIn para Mac como fuente de descarga de respaldo.
- Uso potencial en pipelines de transcripción conforme a la licencia Apache 2.0.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción ASR.
- No se especifican capacidades multilingües ni modos especiales (thinking, visión, audio adicional) en la información disponible.

## Casos de uso
- Transcripción de reuniones en local en macOS: el modelo puede convertir audio grabado en texto sin enviar datos a la nube, aprovechando el formato MLX y el peso de 1,3 GB para ejecutarse en equipos Apple con memoria unificada.
- Subtitulado de vídeos y podcasts: se usaría como motor ASR en un pipeline local que procesa ficheros de audio por lotes y genera transcripciones con marcas temporales, siempre que el pipeline añada esa lógica.
- Dictado por voz en aplicaciones de escritorio: integrado mediante MLX en una app macOS para convertir la entrada de micrófono en texto en tiempo real.
- Accesibilidad: transcripción de conversaciones para personas con dificultades auditivas en entornos sin conexión, con la ventaja de la licencia Apache 2.0 para distribuir la aplicación.
- Archivado y búsqueda de contenido hablado: transcripción masiva de grabaciones históricas para indexarlas y permitir búsquedas por texto.
- Desarrollo y pruebas de aplicaciones ASR: uso como modelo de referencia cuantizado a 4 bits para comparar latencia y consumo de memoria frente a versiones de mayor precisión en MLX.
- Respaldo de descarga para SaidIn: función explícita del repositorio, que actúa como espejo si el origen principal no está disponible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria estimada: el repositorio ocupa 1,3 GB en cuantización de 4 bits; la memoria en tiempo de ejecución será algo superior por los buffers de activación, aunque no se proporciona una cifra exacta.
- GPU recomendadas: no disponible. El formato MLX está orientado a chips Apple Silicon (M1, M2, M3, M4 y superiores) con memoria unificada; no se documenta soporte para GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no se indica compatibilidad con RTX 4090 u otras GPU de consumo; el formato MLX está diseñado para hardware Apple.
- Opciones de despliegue: MLX (librería nativa de Apple); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paysnatal/Qwen3-ASR-1.7B-4bit | 1,7 mil millones | No disponible | MLX 4 bits | Apache 2.0 | Hugging Face (espejo) |
| Qwen/Qwen3-ASR-1.7B | 1,7 mil millones | No disponible | No disponible | Apache 2.0 | Hugging Face (original) |
| moona3k/mlx-qwen3-asr-1.7b-4bit | 1,7 mil millones | No disponible | MLX 4 bits | Apache 2.0 | Hugging Face (conversión original) |

Los tres repositorios contienen los mismos pesos en esencia; la diferencia radica en el rol de cada uno (modelo base, conversión y espejo). No se dispone de datos de benchmarks ni de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias
- Es un espejo sin mantenimiento garantizado: no está afiliado ni respaldado por el equipo Qwen ni por el conversor, y las actualizaciones deben tomarse de los repositorios originales.
- Los pesos son idénticos a la revisión b2315a25; no se han aplicado correcciones ni mejoras posteriores.
- La cuantización a 4 bits puede degradar la precisión de la transcripción respecto al modelo en precisión completa, aunque no se documenta el impacto.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- No se documenta la longitud de contexto, lo que dificulta planificar transcripciones de audio muy largas.
- Riesgo de alucinación y errores de transcripción propios de los modelos ASR: no se han publicado evaluaciones que lo cuantifiquen.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio no ofrece garantías ni soporte.
- El formato MLX limita el despliegue a hardware y entornos Apple; no es directamente portable a otros backends sin reconversión.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Paysnatal/Qwen3-ASR-1.7B-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Conversión MLX original (revisión b2315a25): https://huggingface.co/moona3k/mlx-qwen3-asr-1.7b-4bit/tree/b2315a2537123353af98e37fc93eae078f1b7cf3
