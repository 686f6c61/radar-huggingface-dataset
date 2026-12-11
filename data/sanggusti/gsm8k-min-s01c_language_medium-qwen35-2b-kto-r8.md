# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r8

## Resumen
Este modelo es un ajuste fino (fine-tuning) del modelo base Qwen 3.5 de 2B parámetros, identificado en el repositorio como `qwen3_5_text`. Lo desarrolla el usuario de Hugging Face `sanggusti` y se distribuye como un checkpoint de tipo conversacional para generación de texto. El nombre del repositorio (`gsm8k-min-s01c_language_medium-qwen35-2b-kto-r8`) sugiere que se ha entrenado sobre el conjunto de datos GSM8K (problemas matemáticos de nivel escolar) mediante la técnica KTO (Kahneman-Tversky Optimization) con un rango LoRA de 8, aunque esta información no está confirmada en la model card.

El modelo tiene 1.881.825.088 parámetros totales (aproximadamente 1,88 mil millones) y un tamaño de repositorio de 3,9 GB en formato safetensors. La model card es una plantilla automática de Hugging Face sin contenido sustantivo: no documenta licencia, idiomas, datos de entrenamiento ni resultados de evaluación. Esto limita seriamente cualquier evaluación rigurosa y obliga a tratar el modelo como un artefacto experimental de procedencia incierta.

Su relevancia actual es marginal: no tiene descargas ni likes, y la ausencia de documentación impide recomendar su uso en producción. Se trata, por tanto, de un checkpoint de investigación que puede interesar a quienes estudien ajustes KTO sobre modelos pequeños, pero no de un modelo listo para despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, tag `qwen3_5_text`) |
| Parámetros totales | 1.881.825.088 (~1,88 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura corresponde a la familia Qwen 3.5 en su variante de texto, según el tag `qwen3_5_text` del repositorio. Se trata de un transformer decoder-only con aproximadamente 1,88 mil millones de parámetros. No se dispone de información sobre el número de capas, dimensiones ocultas, mecanismo de atención ni longitud de contexto nativa, ya que la model card no los documenta.

El entrenamiento se realizó con la librería TRL y la técnica KTO (Kahneman-Tversky Optimization), un método de alineación por preferencias que trabaja con señales binarias de deseabilidad en lugar de pares de comparación. El sufijo `r8` del nombre sugiere un adaptador LoRA de rango 8, y el prefijo `gsm8k-min-s01c_language_medium` apunta a un subconjunto de GSM8K con enunciados de longitud media. No se especifican hiperparámetros, número de pasos, composición del dataset ni si el adaptador se fusionó con el modelo base. Tampoco hay información sobre la procedencia exacta del checkpoint Qwen 3.5 de 2B utilizado como base.

## Capacidades
- Generación de texto conversacional en formato multi-turno, según el tag `conversational`.
- Razonamiento matemático elemental, presumiblemente orientado a problemas tipo GSM8K por el nombre del repositorio, aunque no hay evaluación que lo confirme.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`), lo que permite desplegarlo en la infraestructura de Hugging Face.

## Casos de uso
- Experimentación con KTO: el modelo sirve como referencia para reproducir o comparar ajustes KTO sobre modelos de ~2B, dado que el nombre del repositorio documenta la receta empleada (GSM8K, LoRA r8).
- Investigación sobre alineación en modelos pequeños: permite estudiar cómo afecta KTO al comportamiento de un modelo de 2B en tareas matemáticas, aunque sin métricas publicadas el análisis requerirá evaluación propia.
- Pruebas de integración con TRL y transformers: útil para validar pipelines de carga de adaptadores LoRA fusionados o no fusionados en entornos de desarrollo.
- Generación de texto de bajo coste en local: con ~1,88B parámetros, cabe en GPUs de consumo con cuantización, aunque no se publican versiones GGUF.
- Evaluación comparativa de checkpoints: como punto de partida para medir la degradación o mejora respecto al Qwen 3.5 base en tareas de aritmética.
- Docencia y demostraciones: adecuado para ilustrar el flujo completo de un ajuste KTO en un modelo pequeño dentro de un curso o taller.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y caché KV (estimación típica de 5-6 GB en total, no confirmada por el autor).
- VRAM estimada en cuantización de 8 bits: ~2 GB para pesos; en 4 bits: ~1 GB para pesos (estimaciones teóricas, no hay GGUF publicado).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más en fp16, y en GPUs de 4-6 GB con cuantización (no verificable sin pesos cuantizados).
- Opciones de despliegue: transformers (nativo), TRL para carga de adaptadores, vLLM y TGI previsiblemente compatibles por ser arquitectura transformer estándar; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r8 | ~1,88 B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen 2.5 1.5B Instruct | ~1,54 B | 32 768 tokens (según documentación pública de Qwen) | Apache 2.0 (según documentación pública) | Amplia, muy descargado |
| Qwen 2.5 3B Instruct | ~3,09 B | 32 768 tokens (según documentación pública) | Apache 2.0 (según documentación pública) | Amplia, muy descargado |
| SmolLM2 1.7B Instruct | ~1,7 B | 8 192 tokens (según documentación pública) | Apache 2.0 (según documentación pública) | Amplia |

Nota: los datos de los modelos comparativos provienen de documentación pública general y no de la información proporcionada en esta ficha; se incluyen solo como referencia orientativa. El modelo objeto de esta ficha no declara licencia ni contexto, lo que impide una comparación rigurosa.

## Limitaciones y advertencias
- Model card vacía: no hay información sobre licencia, idiomas, datos de entrenamiento ni evaluación, lo que impide verificar su idoneidad para cualquier uso.
- Licencia no declarada: no se puede asumir uso comercial permitido; la ausencia de licencia es un riesgo legal en producción.
- Riesgo de alucinación: sin evaluación publicada, no hay garantía sobre la fiabilidad factual del modelo, especialmente fuera del dominio matemático de GSM8K.
- Posible sobreajuste a GSM8K: el nombre sugiere entrenamiento sobre un subconjunto específico, lo que puede degradar el rendimiento generalista respecto al Qwen 3.5 base.
- Idiomas no declarados: no se puede confirmar soporte de castellano ni de otros idiomas.
- Contexto desconocido: la longitud de ventana no está documentada, lo que impide planificar aplicaciones con contexto largo.
- Sin descargas ni validación comunitaria: no hay evidencia de que el checkpoint funcione correctamente ni de que los pesos estén completos.
- Procedencia del modelo base incierta: el tag `qwen3_5_text` no corresponde a una familia ampliamente documentada en el momento de redactar esta ficha, por lo que la base podría ser un checkpoint no público o experimental.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r8
- Paper de KTO (referencia del método): https://arxiv.org/abs/2402.01306
- Paper del calculador de impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Documentación de TRL: https://huggingface.co/docs/trl
- Documentación de transformers: https://huggingface.co/docs/transformers
