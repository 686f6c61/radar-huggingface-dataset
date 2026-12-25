# tartuNLP/Llama-SMUGRI-7B-Instruct-MTI

## Resumen
Llama-SMUGRI-7B-Instruct-MTI es un modelo de lenguajes de 7B de parámetros desarrollado por tartuNLP (Universidad de Tartu), consistente en una versión con ajuste instruccional (instruction-tuning) del modelo base tartuNLP/Llama-SMUGRI-7B, el cual a su vez deriva de meta-llama/Llama-2-7b-hf mediante preentrenamiento continuado. Su propósito principal es dar soporte a tres lenguas finougras de recursos extremadamente bajos: võro (kv), komi (vro) y livonio (liv). El modelo también maneja inglés, estonio, finés y ruso, aunque estos no fueron el foco del entrenamiento.

El modelo responde a la necesidad de herramientas de generación de texto y diálogo en lenguas minoritarias que apenas cuentan con datos digitales, un ámbito habitualmente desatendido por los modelos multilingües de gran escala. Al estar ajustado con instrucciones traducidas mediante Neurotõlge y con instrucciones nativas en estonio, finés, inglés y ruso, ofrece una alternativa específica para tareas conversacionales y de instrucción en esas lenguas. Se distribuye en formato safetensors con 6.738.415.616 parámetros totales y un tamaño de repositorio de 13,5 GB, y está pensado para su uso con transformers 4.36.2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-2) |
| Parámetros totales | 6.738.415.616 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Võro (kv), komi (vro), livonio (liv); también inglés, estonio, finés y ruso |
| Licencia | No disponible |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Llama-2-7B (transformer decoder-only con atención causal) y se construye en dos fases: primero, preentrenamiento continuado desde meta-llama/Llama-2-7b-hf para obtener tartuNLP/Llama-SMUGRI-7B, incorporando datos en võro, komi y livonio; después, ajuste instruccional para producir esta variante Instruct-MTI.

El conjunto de datos de ajuste instruccional combina instrucciones nativas en estonio, finés, inglés y ruso con instrucciones de estilo Alpaca traducidas a võro, livonio y komi mediante Neurotõlge. En el artículo asociado (arXiv:2410.18902), el modelo aparece referenciado como Llama-SMUGRI-Instruct SupInst+TrAlpaca. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Generación de texto y conversación multi-turno mediante plantilla de chat (apply_chat_template).
- Respuesta a instrucciones en võro, komi y livonio, así como en inglés, estonio, finés y ruso.
- Generación de texto en contextos de recursos extremadamente bajos para lenguas finougras.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades avanzadas (modo de pensamiento, visión, audio): no disponibles en la información proporcionada.
- Razonamiento matemático y generación de código: no documentadas específicamente para este modelo.

## Casos de uso
- Atención al cliente en võro, komi o livonio: el modelo puede gestionar diálogos en lenguas minoritarias donde los modelos multilingües generales rinden de forma deficiente, usando la plantilla de chat nativa de transformers.
- Generación de contenido educativo en lenguas finougras minoritarias: útil para producir materiales didácticos o resúmenes en võro o komi a partir de instrucciones en ruso, estonio o inglés.
- Traducción asistida y post-edición entre lenguas tierras y lenguas mayoritarias: el modelo puede generar borradores en la lengua minoritaria que después revisa un hablante nativo.
- Investigación en lingüística computacional de lenguas de recursos bajos: permite evaluar y extrapolar técnicas de adaptación de modelos 7B a lenguas con pocos datos digitales.
- Desarrollo de asistentes conversacionales en contextos de preservación lingüística: integrable en aplicaciones de revitalización de võro y livonio con fines educativos o culturales.
- Generación de datos sintéticos para entrenar modelos de traducción aumentada (Augmented Translation) en el ámbito de las lenguas finougras, tal como plantea el artículo asociado.
- Prototipado rápido de chatbots en finés o estonio cuando se requiere un modelo de 7B desplegable en hardware moderado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 13-14 GB en bfloat16 para los pesos del modelo; en cuantización de 8 bits aproximadamente 8-9 GB; en 4 bits aproximadamente 5-6 GB (estimaciones basadas en el tamaño de 6.738.415.616 parámetros, no datos publicados por el autor).
- GPU recomendadas: A100, H100, L40S o RTX 3090/4090 para bfloat16 completo; GPUs con 8-12 GB para cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en bfloat16 (RTX 4090, RTX 4080), y en tarjetas de 8-12 GB con cuantización.
- Opciones de despliegue: transformers (probado con 4.36.2), text-generation-inference (según los tags del Hub), y potencialmente llama.cpp, Ollama o vLLM mediante conversión, no verificado para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-SMUGRI-7B-Instruct-MTI | 6.738.415.616 | No disponible | Võro, komi, livonio | No disponible | Hugging Face (16 descargas) |
| meta-llama/Llama-2-7b-hf | 6.7B | 4096 tokens (documentado por Meta) | Inglés | Llama 2 Community License | Hugging Face |
| tartuNLP/Llama-SMUGRI-7B | 6.738.415.616 | No disponible | Võro, komi, livonio | No disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks para establecer comparativas de rendimiento con estos modelos.

## Limitaciones y advertencias
- La licencia no está declarada explícitamente en la información disponible, lo que impide confirmar los términos de uso comercial. Al derivar de meta-llama/Llama-2-7b-hf, es probable que se herede la Llama 2 Community License, pero conviene verificarlo antes de usar en producción.
- El vocabulario y la calidad en võro, komi y livonio puede ser limitada, ya que las instrucciones de ajuste se obtuvieron por traducción automática mediante Neurotõlge.
- Los idiomas inglés, finés, estonio y ruso se mencionan como no foco, por lo que su rendimiento será inferior al de modelos especializados.
- Riesgo de alucinación presente como en cualquier modelo de 7B; no se han publicado evaluaciones de mitigación.
- La longitud de contexto no está documentada para esta variante; se recomienda asumir el límite de Llama-2 (4096 tokens) con cautela.
- El modelo se entrenó y evaluó con transformers 4.36.2; versiones más recientes pueden requerir ajustes de compatibilidad.
- No se especifican técnicas de alineación (RLHF/DPO), por lo que el comportamiento en dominios sensibles no está garantizado.
- Modelo de bajísima adopción (16 descargas, 0 likes): disponibilidad de soporte comunitario muy reducida.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tartuNLP/Llama-SMUGRI-7B-Instruct-MTI
- Modelo base: https://huggingface.co/tartuNLP/Llama-SMUGRI-7B
- Modelo original Llama-2-7B: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Artículo arXiv: https://arxiv.org/abs/2410.18902
- Traductor Neurotõlge: https://neurotolge.ee/
