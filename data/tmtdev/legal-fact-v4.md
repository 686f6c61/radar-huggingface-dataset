# tmtdev/Legal-Fact-V4

## Resumen
Legal-Fact-V4 es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario tmtdev y publicado en Hugging Face bajo licencia Apache 2.0. El modelo parte de una versión cuantizada en 4 bits generada con Unsloth y ha sido entrenado mediante la librería TRL, lo que indica un proceso de ajuste supervisado (SFT) orientado a tareas de generación de texto en inglés. El nombre sugiere una especialización en verificación o razonamiento de hechos en el ámbito legal, aunque la model card no detalla el dataset ni el objetivo exacto del ajuste.

Se trata de un modelo de 4.000 millones de parámetros con arquitectura Qwen3, pensado para despliegue ligero en entornos con recursos limitados. Su relevancia radica en que demuestra un flujo de trabajo reproducible de ajuste fino eficiente (Unsloth + TRL) sobre un modelo base moderno, aunque la ausencia de documentación técnica, benchmarks y datos de entrenamiento limita su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), basada en Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.000 millones (heredados del modelo base Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | El modelo base de partida estaba cuantizado en 4 bits (bnb-4bit); no se especifican otras cuantizaciones del ajuste |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen3 del modelo base Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros. El ajuste se realizó sobre la versión cuantizada en 4 bits de Unsloth (`unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`), lo que permite entrenar con menor huella de memoria. Según la model card, el entrenamiento se llevó a cabo con Unsloth (que afirma ser 2 veces más rápido) y con la librería TRL de Hugging Face, lo que apunta a un ajuste supervisado estándar.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. Tampoco se documentan innovaciones técnicas específicas más allá del uso de Unsloth para acelerar el entrenamiento.

## Capacidades
- Generación de texto en inglés, heredada del modelo base Qwen3-4B-Instruct.
- Razonamiento y respuesta a instrucciones (el modelo base es de tipo Instruct).
- Capacidad de ajuste para tareas específicas de verificación de hechos o dominio legal, sugerida por el nombre "Legal-Fact", aunque no documentada.
- Soporte de tool calling y function calling: no confirmado en la información disponible (el modelo base Qwen3 lo soporta, pero no se verifica tras el ajuste).
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo de pensamiento (etiquetas think): no documentado en la model card.

## Casos de uso
- Verificación de afirmaciones legales: el modelo podría emplearse para comprobar la coherencia de citas o hechos en documentos jurídicos en inglés, aprovechando su ajuste orientado a "Legal-Fact".
- Asistencia en revisión de contratos: generación de resúmenes o detección de cláusulas en textos legales en inglés, con un modelo de 4B desplegable en hardware modesto.
- Clasificación y extracción de información en documentos legales: uso en pipelines de procesamiento de texto donde se requiera un modelo ligero y ajustado al dominio.
- Prototipado de asistentes legales de bajo coste: al caber en GPU de consumo, permite experimentar con fine-tunes especializados sin infraestructura de gran escala.
- Generación de respuestas a preguntas frecuentes legales: el ajuste podría mejorar la precisión en dominios concretos frente al modelo base, aunque sin benchmarks que lo confirmen.
- Investigación sobre ajuste fino eficiente: sirve como ejemplo reproducible de fine-tuning con Unsloth y TRL sobre Qwen3-4B para estudios de caso.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un modelo de 4B, en cuantización 4 bits se estima un uso de aproximadamente 3-4 GB de VRAM; en FP16, alrededor de 8-9 GB (estimación basada en el tamaño del modelo, no en datos oficiales).
- GPU recomendadas: GPU de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090; GPU de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, especialmente en cuantización 4 bits o 8 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp (si se convierte a GGUF), Ollama, vLLM (compatible con arquitectura Qwen3).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Legal-Fact-V4 | 4B | No disponible | Apache 2.0 | Fine-tune de Qwen3-4B con Unsloth/TRL, solo ingles |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Apache 2.0 | Modelo base oficial, multilingue, con documentacion y benchmarks |
| Llama 3.2 3B Instruct | 3B | 128K (segun documentacion oficial) | Llama 3.2 Community License | Alternativa ligera, con benchmarks publicados |
| Mistral 7B Instruct | 7B | 32K (segun documentacion oficial) | Apache 2.0 | Mayor tamano, ampliamente documentado |

La comparativa se basa en datos generales de los modelos alternativos; no hay benchmarks del modelo evaluado que permitan una comparación de rendimiento directa.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al heredar de Qwen3-4B, puede presentar sesgos del modelo base, pero no se especifican.
- Riesgo de alucinación: presente como en cualquier modelo de 4B; el ajuste en dominio legal podría aumentar la confianza en respuestas incorrectas si el dataset de entrenamiento no está verificado.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no se especifica, aunque se hereda del base Qwen3 (no confirmado).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de Unsloth.
- Caveats para producción: ausencia de benchmarks, de documentación del dataset y de evaluación de seguridad; el modelo tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad. No se recomienda su uso en producción sin una evaluación propia.
- El modelo se entrenó sobre una versión cuantizada en 4 bits, lo que puede afectar la calidad respecto a un ajuste en precisión completa.

## Enlaces
- Hugging Face: https://huggingface.co/tmtdev/Legal-Fact-V4
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (librería de Hugging Face): https://github.com/huggingface/trl
