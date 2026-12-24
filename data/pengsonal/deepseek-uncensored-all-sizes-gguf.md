# pengsonal/DeepSeek-Uncensored-All-Sizes-GGUF

## Resumen

DeepSeek-Uncensored-All-Sizes-GGUF es un repositorio agregador publicado por el usuario pengsonal que reúne en un único lugar archivos GGUF de modelos derivados de DeepSeek con las restricciones de seguridad eliminadas mediante técnicas de abliteration y fine-tuning sin censura. No se trata de un modelo propio: el autor recopila únicamente cuantizaciones públicas ya existentes de terceros (mradermacher, nicoboss, xtools-at), sin modificar, para facilitar la elección según la memoria RAM del dispositivo.

La colección cubre desde 1,5B hasta 32B parámetros en el propio repositorio (47,66 GB en total) y enlaza fuera a variantes de 70B y MoE completos de DeepSeek V4/V4.1 Flash de hasta 222,88 GB. Es importante señalar que los modelos de 1,5B a 32B son destilados entrenados sobre arquitecturas Qwen y no el modelo DeepSeek MoE completo, tal como advierte la propia model card.

Su relevancia radica en ofrecer un punto de partida para despliegues locales en llama.cpp, desde móviles de 4-6 GB de RAM hasta equipos de escritorio, con opciones de cuantización Q4_K_M, Q6_K, IQ3_M, IQ1_M y adaptadores de visión mmproj-f16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (destilados sobre Qwen) para 1,5B-32B; MoE para las variantes Flash completas enlazadas |
| Parametros totales | 1,5B, 4B, 9B, 14B, 32B (en repositorio); 70B y MoE completos (enlaces externos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, IQ3_M, IQ1_M, mmproj-f16 (vision), GSQ-RCO |
| Idiomas soportados | No disponible |
| Licencia | MIT (repositorio); los archivos incluidos son MIT y Apache-2.0 segun origen |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: agrega cuantizaciones GGUF generadas por mradermacher a partir de fine-tunes de terceros. Los modelos de 1,5B, 14B y 32B derivan de DeepSeek-R1-Distill-Qwen, destilados sobre arquitecturas Qwen, modificados por nicoboss con el dataset Guilherme34/uncensor para eliminar el comportamiento de rechazo. Las variantes 4B y 9B proceden de xtools-at y se presentan con el nombre DeepSeek-V4-Pro-Qwen3.5-UNCENSORED-heretic, también basadas en Qwen, con etiqueta "heretic" (eliminación de censura) y licencia Apache-2.0.

Los MoE completos enlazados externamente (DeepSeek-V4-Flash-0731, V4.1-Flash-1017 y V4.1-Flash-1214) son versiones abliteradas por huihui-ai y AtomicChat. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en los modelos originales o en los fine-tunes.

## Capacidades

- Generación de texto y razonamiento, presumiblemente con modo de pensamiento heredado de la línea R1 (etiquetas think en los destilados de DeepSeek-R1).
- Generación de código y matemáticas, capacidades típicas de la familia DeepSeek-R1-Distill.
- Visión en las variantes 4B y 9B, que incluyen adaptadores mmproj-f16 para llama.cpp.
- Respuestas sin rechazo (uncensored/abliterated), orientado a contenido sin filtros de seguridad.
- Despliegue local en llama.cpp y formatos derivados (Ollama, LM Studio).
- Soporte multilingüe: no disponible en la información.
- Tool calling y agentes: no disponible en la información.

## Casos de uso

- Despliegue en móvil o Raspberry Pi: el archivo de 1,5B Q4_K_M (1,12 GB) permite ejecutar un asistente conversacional básico en dispositivos con 4-6 GB de RAM usando llama.cpp.
- Prototipado local en portátil: las variantes 4B y 9B en Q4_K_M (2,78 GB y 5,78 GB) encajan en equipos de 8 GB de RAM para pruebas de generación de texto e integración con Ollama.
- Análisis de imágenes con llama.cpp: los adaptadores mmproj-f16 de 0,67 GB y 0,92 GB habilitan entrada multimodal en el 4B y el 9B respectivamente, útil para descripción y OCR ligero en local.
- Investigación sobre seguridad y abliteration: el repositorio agrupa modelos con filtros eliminados para estudiar cómo la abliteration afecta al comportamiento, la tasa de rechazo y la calidad de la salida.
- Desarrollo de contenido creativo sin restricciones: los modelos uncensored permiten generar ficción, guiones o diálogo sin rechazos por contenido sensible, en entornos privados sin conexión.
- Estación de trabajo con 16-32 GB de RAM: el 14B Q4_K_M (8,99 GB) o el 9B Q6_K (7,56 GB) ofrecen razonamiento y generación de código de mayor calidad para uso personal.
- Servidor pequeño con alta memoria: el 32B Q4_K_M (19,85 GB) permite un asistente local orientado a razonamiento y matemáticas en máquinas con 32 GB o más de RAM.
- Referencia para elegir cuantización: el propio repositorio funciona como índice comparativo de tamaños frente a requisitos de RAM, útil para decidir el despliegue sin probar cada repositorio individual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- 1,5B Q4_K_M (1,12 GB): válido para móviles y Raspberry Pi con 4-6 GB de RAM; consumo total estimado en 2-3 GB incluyendo caché KV.
- 4B Q4_K_M (2,78 GB): portátiles de 6-8 GB de RAM; con mmproj-f16 añade 0,67 GB.
- 9B Q4_K_M (5,78 GB) y Q6_K (7,56 GB): equipos de 8-16 GB de RAM; con mmproj-f16 suma 0,92 GB.
- 14B Q4_K_M (8,99 GB): equipos de 16 GB de RAM.
- 32B Q4_K_M (19,85 GB): equipos de 32 GB o más de RAM.
- Variantes externas: 70B IQ3_M (31,94 GB) para 64 GB+ de RAM; MoE Flash completos (86,72 GB a 222,88 GB) para servidores.
- Opción de GPU: cabe en tarjetas consumer (RTX 3060 12 GB para hasta 9B Q6_K; RTX 4090 24 GB para 32B Q4_K_M) al usar offload parcial o total.
- Despliegue: llama.cpp, Ollama, LM Studio y derivados compatibles con GGUF. No se menciona vLLM ni TGI en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | DeepSeek-Uncensored-All-Sizes-GGUF | DeepSeek-R1-Distill-Qwen-32B (original) | Huihui DeepSeek-V4-Flash abliterated |
|---|---|---|---|
| Tipo | Agregador GGUF | Modelo base destilado | MoE completo abliterado |
| Rango de tamaños | 1,5B a 32B en repo | 1,5B, 7B, 14B, 32B | Flash completo (86,72 GB Q2) |
| Licencia | MIT (agregador) | MIT | No disponible |
| Censura | Eliminada | Estándar | Eliminada |
| Disponibilidad | En repo; variantes grandes enlazadas | Amplia | Enlazada externamente |

## Limitaciones y advertencias

- Los archivos de 1,5B a 32B no son modelos DeepSeek MoE reales, sino destilados Qwen: la nomenclatura puede inducir a error sobre el modelo subyacente.
- Al estar eliminada la censura mediante abliteration, los modelos pueden generar contenido ofensivo, ilegal o peligroso; no son aptos para despliegues públicos sin filtros adicionales.
- La abliteration degrada las capacidades del modelo: puede reducir la coherencia, el razonamiento y la adherencia a instrucciones.
- Sin datos de benchmarks ni evaluación de calidad del repositorio; el autor no ha probado todos los archivos.
- No se especifican idiomas soportados, contexto ni respecto a tool calling: no verificable.
- El repositorio se describe con archivos "en copia" en el momento de creación: la integridad y completitud de todos los archivos no está garantizada.
- La licencia MIT declarada en el repositorio no sustituye las licencias de los archivos de origen (MIT y Apache-2.0); los enlaces externos pueden tener condiciones propias.
- No apto para uso comercial sin revisar la licencia de cada submódulo y el modelo base.

## Enlaces

- Repositorio principal: https://huggingface.co/pengsonal/DeepSeek-Uncensored-All-Sizes-GGUF
- 1,5B Fully Uncensored: https://huggingface.co/mradermacher/DeepSeek-R1-Distill-Qwen-1.5B-Fully-Uncensored-GGUF
- 4B Heretic: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- 9B Heretic: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- 14B Uncensored: https://huggingface.co/mradermacher/DeepSeek-R1-Distill-Qwen-14B-Uncensored-GGUF
- 32B Uncensored: https://huggingface.co/mradermacher/DeepSeek-R1-Distill-Qwen-32B-Uncensored-GGUF
- 70B Llama abliterated: https://huggingface.co/bartowski/huihui-ai_DeepSeek-R1-Distill-Llama-70B-abliterated-GGUF
- DeepSeek V4 Flash 0731 abliterated: https://huggingface.co/huihui-ai/Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF
- DeepSeek V4.1 Flash 1017 uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- DeepSeek V4.1 Flash 1214 uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
