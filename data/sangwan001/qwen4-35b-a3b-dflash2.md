# sangwan001/Qwen4-35B-A3B-DFlash2

## Resumen
Qwen4-35B-A3B-DFlash2 es un borrador especulativo (speculative draft) de pequeño tamaño publicado por Inco AI para acelerar la inferencia de Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parámetros totales con 3.000 millones activos. El modelo funciona con decodificación especulativa: un modelo borrador ligero propone varios tokens candidatos que el modelo objetivo verifica en una sola pasada, reduciendo la latencia por token generado sin alterar la distribución de salida del modelo grande.

El repositorio corresponde a una réplica no modificada de los artefactos públicos originales. La ficha se documenta con los metadatos disponibles de la versión publicada, cuyo contenido detallado no está disponible en la información proporcionada. La arquitectura exacta, el contexto y las capacidades específicas del borrador no están documentados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador especulativo para Qwen4-35B-A3B) |
| Parámetros totales | 395.158.784 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
No se ha publicado en la información disponible la arquitectura interna del borrador, aunque por su función como modelo de borrador especulativo se espera que sea un transformer de dimensiones reducidas (395.158.784 parámetros) alineado con la tokenización y el espacio de vocabulario del modelo objetivo Qwen4-35B-A3B. El modelo base declarado es RadixArk/Qwen4-35B-A3B-Dflash2.

No se han detallado en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si se emplearon técnicas de alineamiento como RLHF o DPO. La innovación técnica principal es su uso en decodificación especulativa: el borrador genera k tokens candidatos, el modelo objetivo los verifica en paralelo y se aceptan los prefijos coincidentes, lo que incrementa el throughput con respecto a la decodificación autorregresiva estándar.

## Capacidades
- Generación de tokens candidatos para decodificación especulativa con un modelo objetivo compatible (Qwen4-35B-A3B).
- No está destinado a generación de texto autónoma de calidad, ya que su función es servir de borrador.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.

## Casos de uso
- Aceleración de inferencia en producción: desplegar el borrador junto con Qwen4-35B-A3B en un motor compatible con decodificación especulativa (por ejemplo, vLLM con `speculative_model`) para reducir la latencia por token en servicios de chat.
- Servidores de alta concurrencia: en un despliegue con múltiples peticiones simultáneas, el borrador permite amortizar el coste del modelo objetivo e incrementar el throughput agregado.
- Evaluación comparativa de técnicas de especulación: usar este borrador como referencia controlada frente a técnicas híbridas o borradores alternativos en benchmarks de aceptación de tokens.
- Integración en pipelines de generación de código asistido: reducir el tiempo de primera respuesta en autocompletado largo, donde la aceptación de candidatos suele ser alta en tramos predecibles de sintaxis.
- Despliegue en entornos con presupuesto de latencia ajustado: usar el par borrador-objetivo en lugar de decodificación estándar cuando el modelo objetivo es de gran tamaño y la capacidad de hardware es limitada.
- Investigación sobre decodificación especulativa: servir como punto de partida para medir la tasa de aceptación y la dependencia respecto a la ventana de borrador (k) en cargas concretas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada del borrador: con 395.158.784 parámetros, en FP16/BF16 requiere aproximadamente 0,8 GB de VRAM adicionales al modelo objetivo; en cuantización de 8 bits, unos 0,4 GB.
- GPU recomendadas: no se especifican para el borrador; su uso va ligado a la GPU que ejecute el modelo objetivo Qwen4-35B-A3B.
- Cabe en GPU de consumo: sí, el borrador por sí solo cabe incluso en GPUs de 8 GB en cuantización de 8 bits, pero en la práctica se ejecuta alojado junto al modelo objetivo.
- Opciones de despliegue: motores de inferencia compatibles con decodificación especulativa (por ejemplo, vLLM con soporte de `draft_model`); el autor indica explícitamente que el modelo requiere un modelo objetivo compatible. No se indica soporte para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sangwan001/Qwen4-35B-A3B-DFlash2 | 395.158.784 | no disponible | Apache 2.0 | Hugging Face |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible en la información proporcionada | no disponible | Apache 2.0 | Hugging Face (repositorio original) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible en la información proporcionada | no disponible | no disponible en la información proporcionada | Hugging Face (modelo base declarado) |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas.

## Limitaciones y advertencias
- El modelo no genera texto final por sí solo: requiere un modelo objetivo compatible y un motor de inferencia con decodificación especulativa.
- La ficha corresponde a una réplica no oficial: el autor original es inconai, y cualquier cambio en el repositorio original no se refleja automáticamente en esta copia.
- Se desconoce si los pesos están cuantizados o en précision completa; el tamaño del repositorio (0,8 GB) es coherente con pesos en bf16/fp16, pero no se confirma en la información disponible.
- No hay información publicada sobre sesgos, riesgo de alucinación ni comportamiento en idiomas concretos.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan condiciones adicionales sobre el modelo objetivo asociado.
- El modelo está marcado con `inference: false` en la model card, lo que indica que no pretende usarse mediante la API de inferencia de Hugging Face.
- No se han publicado benchmarks ni evaluaciones de calidad.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/sangwan001/Qwen4-35B-A3B-DFlash2
- Repositorio original: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2/tree/c57d1bbcaafd9d1f76926faeec721d46328d4272
- Modelo base declarado: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
