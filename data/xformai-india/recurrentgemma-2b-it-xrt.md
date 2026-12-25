# XformAI-india/recurrentgemma-2b-it-xrt

## Resumen

RecurrentGemma 2B it para XRT es una conversión del modelo `google/recurrentgemma-2b-it` de Google a un formato de paquete único `.xrt` pensado para el runtime de inferencia on-device de XformAI. No se ha reentrenado ningún peso: el repositorio contiene los pesos publicados por Google convertidos directamente desde el checkpoint, empaquetados junto con el tokenizador y la plantilla de chat en un solo fichero por cuantización.

La relevancia de esta ficha es limitada: el autor declara explícitamente que el repositorio es privado, que los ficheros se van añadiendo según terminan de subirse y no se publican resultados de benchmarks ni detalles del proceso de cuantización más allá del número de bits por peso. El interés técnico reside en el runtime XRT y en el modelo base, un transformer recurrente (Griffin) de 2B parámetros que sustituye la atención completa por capas recurrentes lineales combinadas con atención local, lo que reduce el coste de inferencia en secuencias largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente híbrido (Griffin) del modelo base `google/recurrentgemma-2b-it`; capas recurrentes lineales más atención local |
| Parametros totales | 2B (según el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base RecurrentGemma 2B it declara 8K tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso; el fichero de 3 bits se redondea con calibración |
| Idiomas soportados | No disponibles |
| Licencia | Gemma Terms of Use (heredada del modelo base) |
| Formato de pesos | `.xrt` (paquete único con pesos, tokenizador y plantilla de chat) |

## Arquitectura y entrenamiento

El modelo subyacente es RecurrentGemma 2B it de Google, un transformer recurrente de la familia Griffin que combina capas recurrentes lineales con bloques de atención local. Según la model card de esta conversión, las capas recurrentes se ejecutan en el procesador del dispositivo, lo que explica el enfoque on-device del runtime XRT. El modelo es de tipo texto a texto y está ajustado para instrucciones (`-it`).

No se ha realizado ningún entrenamiento adicional: los pesos son los publicados por Google y solo cambia el número de bits retenidos por peso entre los ficheros `.xrt`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se describe el método de cuantización empleado más allá de la mención al redondeo con calibración para el fichero de 3 bits.

## Capacidades

- Generación de texto e interacción conversacional mediante plantilla de chat incluida en el paquete `.xrt`.
- Ajuste a instrucciones (variante `-it` del modelo base).
- Ejecución on-device: el autor indica que todos los anchos de bits respondieron correctamente preguntas de prueba en un portátil y, salvo el fichero de 16 bits por falta de espacio, en un teléfono MediaTek Dimensity 1200.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio o modo de pensamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas del repositorio figuran como no disponibles).

## Casos de uso

- Inferencia local en teléfono de gama media: el autor verificó el funcionamiento de las cuantizaciones de 8 a 3 bits en un MediaTek Dimensity 1200, por lo que el paquete es adecuado para asistentes de texto sin conexión en dispositivos con memoria limitada.
- Asistente de texto en portátil sin GPU: el formato `.xrt` ejecuta las capas recurrentes en CPU, lo que permite desplegar un modelo de 2B parámetros en equipos sin acelerador dedicado.
- Prototipado de aplicaciones on-device con XRT: al incluir tokenizador y plantilla de chat en un único fichero, simplifica la integración en el runtime de XformAI sin dependencias externas.
- Evaluación de compromiso precisión/memoria: la disponibilidad de seis anchos de bits (16 a 3) permite medir el impacto de la cuantización en calidad y tamaño de paquete en un mismo modelo.
- Procesamiento de texto en entornos con restricciones de conectividad: al ser un paquete local, encaja en escenarios donde no se puede enviar datos a la nube.
- Selección de variante según presupuesto de memoria: el fichero de 3 bits con calibración está orientado a los dispositivos con menos espacio, mientras que los de 8 y 6 bits ofrecen mayor fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única referencia de rendimiento es cualitativa: el autor afirma que todos los anchos de bits respondieron correctamente preguntas de prueba en un portátil y en un MediaTek Dimensity 1200 (excepto el de 16 bits en el teléfono).

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita. El repositorio ocupa 7,8 GB en total, repartidos entre los ficheros de 16, 8, 6, 5, 4 y 3 bits; el tamaño de cada paquete individual no se detalla.
- GPU recomendadas: no disponibles. El autor indica que las capas recurrentes se ejecutan en el procesador, por lo que el despliegue no depende de una GPU.
- Compatibilidad consumer: verificada en portátil y en un MediaTek Dimensity 1200; el fichero de 16 bits no cabe en el teléfono probado.
- Opciones de despliegue: runtime XRT de XformAI (formato `.xrt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RecurrentGemma 2B it XRT (este) | 2B | No disponible | `.xrt` | Gemma Terms of Use | Repositorio privado según la model card |
| `google/recurrentgemma-2b-it` | 2B | No disponible en esta ficha | Checkpoint original de Google | Gemma Terms of Use | Público en Hugging Face |
| Otras cuantizaciones de RecurrentGemma 2B it | 2B | No disponible | No disponible | Gemma Terms of Use | No disponible en la información proporcionada |

La comparativa se limita al modelo base original, ya que no se han proporcionado datos de alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio es privado según la propia model card, lo que impide su descarga y uso público.
- Los ficheros se están subiendo de forma incremental; la model card advierte de que pueden faltar variantes.
- No hay datos de benchmarks, por lo que la calidad de las cuantizaciones de 3 a 8 bits no está cuantificada.
- La cuantización a 3 bits con calibración puede degradar la calidad; no se aportan métricas que lo confirmen o descarten.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de cumplimiento que deben revisarse antes de producción.
- No se especifican idiomas soportados ni longitud de contexto en esta ficha.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.
- El formato `.xrt` está ligado al runtime XRT de XformAI; no es portable a otros motores de inferencia sin conversión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XformAI-india/recurrentgemma-2b-it-xrt
- Modelo base: https://huggingface.co/google/recurrentgemma-2b-it
