# Whiteknight24/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, una variante MoE (Mixture of Experts) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos, desarrollada originalmente por el equipo Qwen. La versión publicada por Whiteknight24, cuantizada por AtomicChat, aplica una técnica de "abliteration" para eliminar los mecanismos de rechazo del modelo original, dando lugar a una variante "uncensored" que responde a solicitudes que el modelo base rechazaría por motivos de seguridad.

El modelo se distribuye en múltiples cuantizaciones GGUF (desde 2 bits hasta 8 bits, incluyendo formatos AD-IQ y una versión con LoRA de reparación separada) y está pensado para ejecutarse localmente con llama.cpp y Atomic Chat. Con una arquitectura MoE que activa solo una fracción de sus parámetros por token, ofrece un equilibrio entre capacidad y coste computacional que lo hace viable en hardware de consumo de gama alta y en estaciones de trabajo con GPU de 24 GB o más.

La relevancia actual radica en la combinación de tres factores: la eficiencia de la arquitectura MoE, la posibilidad de ejecución local sin dependencia de API, y la eliminación de filtros de contenido, lo que interesa a investigadores que necesitan estudiar el comportamiento de modelos sin restricciones de rechazo o desarrollar aplicaciones con requisitos de contenido no filtrado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer, según el modelo base Qwen4-35B-A3B |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | Aproximadamente 3.000 millones (3B), según la denominación A3B |
| Longitud de contexto | No disponible |
| Tipos de cuantización | AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS, y otras cuantizaciones GGUF (hasta 8 bits); también BF16, FP8 y NVFP4 en safetensors (versión 1.8) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16, FP8, NVFP4), MLX 4-bit |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Esta configuración permite que, durante la inferencia, solo se compute una fracción de los parámetros, reduciendo el coste computacional y la memoria necesaria respecto a un modelo denso de tamaño equivalente. La arquitectura subyacente es de tipo transformer, con mecanismos de atención estándar y capas de expertos dispersos.

La variante "uncensored" se obtiene mediante abliteration, una técnica que identifica y modifica las direcciones de activación asociadas con el comportamiento de rechazo del modelo original, eliminando así la tendencia a negarse a responder ciertas solicitudes. El proceso de cuantización emplea imatrix (matrices de importancia) para preservar la calidad en cuantizaciones de baja precisión. La versión v6 incorpora además un LoRA de reparación (Repair LoRA) que, según el autor, reduce el número de tokens de salida en un 19,1% y el tiempo de generación en un 17,1% en comparación con la versión 1.8, medido en 2.400 ejecuciones emparejadas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Capacidad de procesamiento de imagen y texto (pipeline image-text-to-text), lo que indica soporte multimodal de entrada.
- Generación de código y matemáticas, según las capacidades típicas de la familia Qwen4.
- Soporte de tool calling y function calling, presumiblemente heredado del modelo base (no confirmado explícitamente en la información disponible).
- Capacidades de agente y razonamiento multi-paso, no confirmadas explícitamente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "uncensored": el modelo no aplica los filtros de rechazo del modelo original, respondiendo a solicitudes que el base rechazaría.
- Compatibilidad con llama.cpp y Atomic Chat para ejecución local.
- Versión con LoRA de reparación separada (v6) para mejorar la eficiencia de generación.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el comportamiento de un LLM sin filtros de rechazo, lo que resulta útil para analizar sesgos, riesgos y mecanismos de censura en modelos de lenguaje. Su naturaleza "uncensored" lo hace adecuado para experimentos controlados en entornos de investigación.
- Generación de contenido creativo sin restricciones: escritores y creadores que necesitan explorar narrativas con temáticas sensibles (violencia, ficción oscura, diálogos controvertidos) pueden usar el modelo sin que rechace solicitudes, gracias a la eliminación de los mecanismos de rechazo.
- Procesamiento multimodal local: al soportar image-text-to-text, puede emplearse para describir imágenes, extraer información de capturas o documentos escaneados y generar respuestas basadas en contenido visual, todo ello en local con llama.cpp.
- Asistente de código en entornos aislados: con 3B parámetros activos, el modelo puede ejecutarse en estaciones de trabajo con GPU de 24 GB y generar código en un entorno sin conexión, útil para proyectos con requisitos de privacidad o para desarrollo en entornos air-gapped.
- Evaluación comparativa de cuantizaciones: la disponibilidad de múltiples formatos GGUF (desde 2 bits hasta 8 bits) y de dos versiones (v1.8 y v6 con Repair LoRA) permite a investigadores medir el impacto de la cuantización en calidad y velocidad, usando el modelo como banco de pruebas.
- Despliegue en hardware de consumo: gracias a la arquitectura MoE y a las cuantizaciones de baja precisión (AD-IQ2_XS, AD-IQ3_S), el modelo puede ejecutarse en GPU consumer de gama alta (RTX 4090, 24 GB) o en configuraciones con memoria unificada, ofreciendo un LLM de 35B parámetros totales con solo 3B activos.
- Chat local con Atomic Chat: la integración con Atomic Chat y llama.cpp facilita su uso como asistente conversacional en escritorio, con la ventaja de no depender de servicios en la nube y de no aplicar filtros de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la comparación entre versiones: en 2.400 ejecuciones emparejadas, la versión v6 con Repair LoRA utilizó un 19,1% menos de tokens de salida y tardó un 17,1% menos de tiempo que la versión 1.8. No se ofrecen métricas de calidad (MMLU, HumanEval, GSM8K u otras) para el modelo base ni para las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El tamaño del repositorio es de 517,5 GB, lo que incluye todas las cuantizaciones y versiones; cada shard individual debe consultarse. Como referencia orientativa, un modelo MoE de 35B parámetros totales con 3B activos en cuantización de 4 bits requiere aproximadamente 18-22 GB de VRAM para los pesos, más overhead de contexto; en 2 bits puede reducirse a unos 10-12 GB. Estas cifras son estimaciones basadas en el tamaño del modelo y no en datos publicados por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera que funcione en GPU con 24 GB o más (RTX 4090, RTX 3090, A5000) en cuantizaciones de 4 bits o inferiores, y en A100/H100 para cuantizaciones mayores o contextos largos.
- Cabe en GPU consumer: probablemente sí en RTX 4090 (24 GB) con cuantizaciones AD-IQ4_XS o inferiores, y en GPUs con 16 GB en cuantizaciones de 2-3 bits, aunque no hay confirmación oficial.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Atomic Chat (aplicación de escritorio), y presumiblemente cualquier runtime compatible con GGUF (Ollama, LM Studio, text-generation-webui). Para safetensors: vLLM, TGI y otros frameworks estándar. Para MLX: Apple Silicon con el runtime MLX.
- Latencia y throughput estimados: no disponibles. La única métrica es la reducción del 17,1% en tiempo de generación de v6 con Repair LoRA frente a v1.8.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B | ~3B | No disponible | Apache 2.0 | GGUF, safetensors, MLX |
| Qwen4-35B-A3B (base) | 35B | ~3B | No disponible | Apache 2.0 | Hugging Face |
| Modelos MoE similares de 30-40B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables concretos en la documentación proporcionada. La comparación más directa es con el modelo base Qwen4-35B-A3B, del que esta versión se diferencia por la abliteration (eliminación de rechazos) y por las cuantizaciones GGUF optimizadas con imatrix. No se han proporcionado datos de benchmarks que permitan comparar el rendimiento con alternativas como Mixtral 8x7B, Qwen2.5-MoE u otros modelos MoE de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una versión "uncensored", el modelo puede generar contenido sesgado, ofensivo o inapropiado que el modelo base rechazaría. La abliteration elimina los mecanismos de seguridad, lo que incrementa el riesgo de respuestas dañinas o no alineadas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual. Como todo LLM, puede inventar información, y la ausencia de filtros de rechazo no reduce este riesgo.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible en la información proporcionada. Los idiomas soportados tampoco se especifican, aunque la familia Qwen suele tener buen soporte multilingüe (inglés y chino principalmente).
- Restricciones de licencia: la licencia es Apache 2.0, que permite uso comercial, modificación y redistribución con atribución. Sin embargo, el uso de una versión "uncensored" puede conllevar implicaciones legales o éticas según la jurisdicción y el caso de uso; el usuario debe evaluar el cumplimiento normativo (por ejemplo, la Ley de IA de la UE o políticas de contenido).
- Caveats para producción: la calidad de las cuantizaciones de baja precisión (2-3 bits) puede degradarse significativamente respecto al modelo en BF16; no hay benchmarks que cuantifiquen esta pérdida. La versión v6 requiere cargar un LoRA de reparación separado para obtener las mejoras de eficiencia, lo que añade complejidad al despliegue. El repositorio tiene un tamaño de 517,5 GB, lo que exige espacio de almacenamiento considerable si se descargan todas las variantes.
- El pipeline image-text-to-text sugiere capacidades multimodales, pero no se detallan en la model card; su funcionamiento con cuantizaciones GGUF puede ser limitado según el soporte de llama.cpp.
- No hay información sobre el proceso de entrenamiento del modelo base (datos, RLHF, etc.), lo que dificulta evaluar su calidad y sesgos subyacentes.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Whiteknight24/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio original de AtomicChat (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter) de Atomic Chat: https://x.com/atomic_chat_hq
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- API de Qwen4 Uncensored: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Versión MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- LoRA de reparación (v6): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
