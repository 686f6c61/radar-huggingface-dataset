# Shrijanagain/Speed-2-1B-SFT

## Resumen

Speed-2-1B-SFT es un ajuste fino supervisado (SFT) del modelo SPEED2-V0-0B7-CPT-SFT-fp8cpt, un transformer de tipo mixture-of-experts (MoE) de arquitectura personalizada desarrollado por el usuario Shrijanagain. El modelo parte de una base preentrenada con 999,4 millones de tokens de continuación de preentrenamiento (CPT) y se ha afinado sobre el dataset SPEED-2-COOKER mediante LoRA con rango 16 y alpha 32 aplicado a las capas de atención. Aunque el nombre comercial sugiere "1B", el recuento real de parámetros en los pesos safetensors es de 746.280.448, es decir, aproximadamente 0,75 mil millones.

El modelo se distribuye con pesos fusionados en fp16, por lo que no requiere cargar el adaptador LoRA por separado. Su relevancia radica en ser un ejemplo de modelo MoE de escala reducida con licencia Apache 2.0, lo que permite inspeccionar y reutilizar una arquitectura experimental de bajo coste computacional. No obstante, la información pública disponible es muy limitada: no se documentan idiomas soportados, benchmarks, ni detalles de la composición del dataset de entrenamiento más allá del número de tokens supervisados.

El entrenamiento se realizó durante 25.100 pasos, con 832.267.280 tokens supervisados y 401.600 ejemplos vistos, longitud de secuencia de 4096, batch micro de 1 y acumulación de gradiente de 16. La pérdida de validación reportada es 3,8104 y la perplejidad de validación 45,17.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo mixture-of-experts (MoE) personalizado (SPEED2 0B7) |
| Parametros totales | 746.280.448 (pesos safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16 fusionado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT, pesos fusionados en fp16) |

## Arquitectura y entrenamiento

El modelo se basa en SPEED2-V0-0B7, una arquitectura MoE personalizada (etiquetada como "custom MoE" en la model card) que requiere código propio (`custom_code`) para su carga. La base preentrenada acumuló 999,4 millones de tokens de CPT (continuación de preentrenamiento). Sobre ella se aplicó un ajuste fino supervisado con LoRA de rango 16 y alpha 32, dirigido únicamente a las capas de atención, con una tasa de aprendizaje de 0,0002 y una plantilla de chat basada en "tags" (etiquetas). El entrenamiento usó una longitud de secuencia de 4096, batch micro de 1 y acumulación de gradiente de 16, durante 25.100 pasos, con 832.267.280 tokens supervisados y 401.600 ejemplos vistos.

No se documenta la composición del dataset SPEED-2-COOKER, ni si hubo fases de RLHF o DPO posteriores al SFT. Tampoco se detallan innovaciones técnicas específicas como decodificación especulativa o atención lineal. El resultado del ajuste se publica con los pesos LoRA fusionados en fp16, de modo que el adaptador no es necesario en inferencia.

## Capacidades

- Generación de texto autoregresiva a partir de la plantilla de etiquetas ("tags") definida por el autor.
- Ajuste fino supervisado orientado a seguir instrucciones, aunque no se especifica el conjunto de tareas cubiertas.
- Arquitectura MoE con enrutamiento por expertos (número de expertos y parámetros activos no disponibles).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación con arquitecturas MoE de escala reducida: el modelo permite estudiar el comportamiento de un MoE de ~0,75B parámetros con licencia Apache 2.0 en entornos de investigación con recursos limitados.
- Ajuste fino adicional sobre dominio específico: al publicarse como pesos fusionados fp16, puede servir como punto de partida para nuevos SFT con LoRA sobre datos propios.
- Pruebas de integración de código personalizado: al requerir `custom_code`, es útil para validar pipelines de carga de modelos con arquitecturas no estándar en Hugging Face Transformers.
- Evaluación comparativa de técnicas de fusión de adaptadores: el modelo documenta explícitamente la fusión de LoRA en fp16, lo que permite reproducir y comparar el proceso frente a cargar el adaptador por separado.
- Docencia y formación: sirve como ejemplo didáctico de un ciclo completo CPT + SFT con LoRA, con métricas de validación publicadas (loss 3,8104, ppl 45,17).
- Prototipado de asistentes conversacionales de bajo coste: con contexto de 4096 tokens y pesos fp16 de ~1,5 GB, puede desplegarse en GPU de consumo para pruebas de concepto, siempre que se valide su calidad real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento reportados son de validación durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Val loss | 3,8104 |
| Val perplexity | 45,17 |
| Tokens supervisados | 832.267.280 |
| Ejemplos vistos | 401.600 |
| Pasos de entrenamiento | 25.100 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,5 GB solo para pesos (746M parámetros × 2 bytes), más overhead de activaciones y caché KV para 4096 tokens.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, etc.), siempre que el código personalizado sea compatible.
- GPU recomendadas para producción: no disponible; por tamaño, una A10G o L4 sería suficiente, pero no hay datos de throughput.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Al requerir `custom_code` y pesos PEFT fusionados, la carga estándar sería mediante Transformers con `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (MoE de ~0,75B con licencia Apache 2.0 y arquitectura personalizada) con datos verificables de rendimiento.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan idiomas, composición del dataset, ni evaluación de calidad fuera de la pérdida de validación.
- Perplejidad de validación de 45,17, un valor relativamente alto que sugiere que la calidad de generación puede ser limitada.
- Riesgo de alucinación no evaluado; no hay benchmarks que permitan estimarlo.
- Requiere `trust_remote_code=True` y código personalizado para cargar la arquitectura MoE, lo que implica riesgos de seguridad y compatibilidad.
- El repositorio ocupa 483,7 GB, muy superior al tamaño esperado de los pesos (~1,5 GB en fp16), lo que sugiere la presencia de artefactos adicionales (checkpoints, adaptadores u otros ficheros) y complica su descarga y despliegue.
- No se especifican sesgos conocidos ni evaluaciones de seguridad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la falta de documentación sobre el origen de los datos de entrenamiento impide verificar el cumplimiento de derechos de autor o de licencias de terceros.
- No recomendado para producción sin una evaluación previa exhaustiva en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shrijanagain/Speed-2-1B-SFT
- Modelo base: https://huggingface.co/Shrijanagain/SPEED2-V0-0B7-CPT-SFT-fp8cpt
- Dataset de SFT (referenciado en la model card): Shrijanagain/SPEED-2-COOKER (no se proporciona URL directa en la información disponible)
- Paper, blog, repositorio o demo: no disponibles
