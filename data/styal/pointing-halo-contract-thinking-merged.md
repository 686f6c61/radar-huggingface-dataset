# styal/pointing-halo-contract-thinking-merged

## Resumen

El modelo `styal/pointing-halo-contract-thinking-merged` es un checkpoint publicado en Hugging Face por el usuario styal, derivado de la familia Mistral 3 (etiqueta `mistral3` en los metadatos) y asociado a la etiqueta `halo`. Por el nombre y el patrón de publicación, se trata de un modelo fusionado (merged) a partir de un ajuste fino orientado a razonamiento ("thinking") y a un comportamiento denominado "contract", aunque la model card no documenta el proceso de entrenamiento ni la receta de fusión.

El checkpoint contiene 3.849.090.048 parámetros en formato safetensors, lo que lo sitúa en la franja de los ~3,8 mil millones de parámetros, con un repositorio de 38,5 GB compatible con pesos en precisión alta (probablemente bf16/fp16). La información pública es muy escasa: no se declaran licencia, idiomas, pipeline ni resultados de evaluación, y la model card se limita a una etiqueta `halo`.

Su relevancia es limitada y de nicho: resulta útil para quien quiera reproducir o inspeccionar un experimento de fusión sobre una base Mistral 3 pequeña, pero no dispone de documentación suficiente para recomendarlo en producción sin una evaluación propia. Cualquier uso debería ir precedido de una validación empírica del comportamiento y de la licencia heredada de la base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral 3, según etiqueta `mistral3`; detalles no disponibles) |
| Parametros totales | 3.849.090.048 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La etiqueta `mistral3` sugiere que el modelo parte de una arquitectura transformer de la familia Mistral 3, pero no se especifica la variante exacta, el número de capas, la dimensión oculta ni la configuración de atención. El sufijo "merged" indica que los pesos publicados proceden de una fusión de checkpoints (posiblemente una combinación de un modelo base con un ajuste fino "thinking" y otro orientado a "contract"), una técnica habitual para combinar capacidades sin reentrenar desde cero.

No hay información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se documenta qué se entiende por "pointing-halo" ni por "contract-thinking", por lo que la receta de entrenamiento y fusión debe considerarse no disponible.

## Capacidades

- Generación de texto: capacidad esperable por herencia de la base Mistral 3, sin confirmación documentada.
- Razonamiento: el sufijo "thinking" sugiere un modo de razonamiento explícito, pero no se detalla su funcionamiento ni si emplea etiquetas think.
- Código y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking documentado): no disponible.

## Casos de uso

- Evaluación de experimentos de fusión: usar el checkpoint como caso de estudio para comparar el efecto de la fusión sobre una base Mistral 3 pequeña, midiendo degradación o mejora en tareas controladas.
- Investigación sobre modos de razonamiento: probar si el componente "thinking" produce cadenas de razonamiento más largas o estructuradas en problemas de lógica, con validación manual de las respuestas.
- Prototipado local en hardware de gama media: con ~3,8 mil millones de parámetros, puede ejecutarse en una GPU consumer para pruebas de concepto, siempre que se cuantice adecuadamente.
- Generación de texto asistida en entornos de investigación: redacción y resumen de documentos en un pipeline interno, sujeto a evaluación previa de calidad y sesgos.
- Base para ajuste fino posterior: partir de este checkpoint para tareas específicas (clasificación, extracción de información) cuando se prefiera una base pequeña y ligera.
- Análisis de licencias y trazabilidad: estudiar la cadena de derivación del modelo para determinar qué licencia de la base Mistral 3 se hereda antes de cualquier uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 8 GB solo para pesos, más overhead de activaciones y caché KV; con contexto largo, prever 10-12 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2,5-3 GB para pesos.
- GPU recomendadas: A100 o H100 para evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en precisión alta.
- GPU consumer: cabe en tarjetas con 8 GB o más en cuantización de 4-8 bits; en bf16 requiere al menos 12-16 GB para contextos moderados.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF), así como transformers con safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| styal/pointing-halo-contract-thinking-merged | 3,85 B | no disponible | no disponible | Hugging Face (193 descargas) |
| Mistral 3 base (variante pequeña) | ~3-4 B (según variante) | no disponible | licencia de Mistral (no confirmada para este derivado) | Hugging Face |
| Modelos abiertos de ~3-4 B de la familia Llama/Qwen | ~3-4 B | variable | licencias comunitarias | Hugging Face |

La comparación cuantitativa no es posible porque no hay benchmarks publicados ni se documenta la variante exacta de Mistral 3 utilizada como base.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe entrenamiento, datos, licencia ni idiomas, lo que impide una evaluación rigurosa previa al despliegue.
- Licencia incierta: al ser un derivado de Mistral 3, la licencia aplicable probablemente herede condiciones de la base, pero no se declara; no debe usarse comercialmente sin verificar la trazabilidad.
- Riesgo de alucinación: sin evaluación publicada, no hay garantías sobre la fiabilidad factual del modelo.
- Sesgos: no documentados; al no conocerse la composición del dataset, no pueden evaluarse sesgos de género, idioma o dominio.
- Comportamiento "thinking" no especificado: no se indica si genera etiquetas think ni cómo gestionarlas en producción.
- Contexto e idiomas desconocidos: no se puede asumir una ventana de contexto concreta ni cobertura multilingüe.
- Naturaleza experimental: el patrón "merged" y la ausencia de likes/descargas elevadas sugieren un artefacto de investigación más que un modelo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/styal/pointing-halo-contract-thinking-merged
