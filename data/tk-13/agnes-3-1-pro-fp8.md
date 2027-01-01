# TK-13/Agnes-3.1-Pro-FP8

## Resumen
Agnes-3.1-Pro-FP8 es una conversión no oficial del modelo Agnes-AI/Agnes-3.1-Pro en cuantización FP8. El modelo original, desarrollado por Agnes AI, es de tipo mixture-of-experts (MoE) y multimodal, con un pipeline image-text-to-text. Esta cuantización reduce el tamaño del repositorio de 396 GB (BF16) a 204,2 GB manteniendo una precisión de redondeo muy alta (error máximo de 0,526 pasos FP8). La conversión no está avalada por Agnes AI ni por Qwen, y no se han publicado resultados de benchmarks para esta versión FP8, por lo que su calidad debe considerarse alineada con la del modelo original según el error de cuantización documentado.

La relevancia de esta versión radica en la reducción de requisitos de memoria (aproximadamente la mitad) para un modelo de 198.131.639.251 parámetros totales, lo que facilita su despliegue en infraestructura con GPUs de 80 GB o configuraciones multi-GPU, aunque el modelo sigue siendo considerablemente grande para GPUs de consumo. La cuantización utiliza FP8 E4M3 con escalas BF16 por bloque de 128x128 para los expertos y una escala BF16 global para la tabla de embeddings n-gram, sin calibración y con cuantización dinámica de las activaciones.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), multimodal (image-text-to-text), configuración basada en qwen4_exp con nombres renombrados |
| Parametros totales | 198.131.639.251 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona la entrada YaRN en config.json, pero no se especifica la longitud numérica) |
| Tipos de cuantizacion | FP8 (F8_E4M3) para expertos y tabla de embeddings n-gram; el resto en BF16; escalas BF16 por bloque de 128x128 para expertos y una escala BF16 para la tabla; activaciones dinámicas |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo original usa una arquitectura mixture-of-experts con un componente de visión (vision tower), orientada a tareas multimodal image-text-to-text. Los nombres de la configuración corresponden a la arquitectura qwen4_exp (renombrados desde nombres agnes_*), y la disposición de los expertos sigue el formato de Qwen/Qwen3.8-Flash-Next-FP8. No se dispone de información sobre el número de parámetros activos, el volumen o composición de los datos de entrenamiento, ni sobre si se aplicó RLHF, DPO u otros métodos de alineación.

La conversión a FP8 cuantiza los expertos y la tabla de embeddings n-gram a F8_E4M3, manteniendo el resto de componentes, incluida la torre de visión, en BF16. No se emplearon datos de calibración; las activaciones se cuantizan en tiempo de ejecución. Una innovación destacable es la ausencia de capa MTP (multi-token prediction), por lo que no hay pesos para decodificación especulativa. Se verificaron 173.740 tensores frente al original con un error máximo de redondeo de 0,526 pasos FP8.

## Capacidades
- Generación de texto multimodal: procesamiento de imágenes y texto (pipeline image-text-to-text).
- Modo de razonamiento (thinking) activado por defecto, con niveles configurables mediante `chat_template_kwargs`: `reasoning_effort` con valores `xhigh` (por defecto), `medium` y `low`, o desactivación con `enable_thinking: false`.
- Conversación multi-turno (tag conversational).
- No se dispone de información sobre soporte de tool calling/function calling, agentes, capacidades de código o matemáticas, ni capacidades de audio.
- Soporte multilingüe limitado a inglés (en) y chino (zh).

## Casos de uso
- Asistentes conversacionales multimodales en inglés y chino: el modelo acepta entradas de imagen y texto, adecuado para entornos de atención al usuario con soporte visual (por ejemplo, análisis de capturas o imágenes en soporte técnico), aprovechando el pipeline image-text-to-text.
- Despliegue en infraestructura propia con GPUs de 80 GB o multi-GPU: la versión FP8 reduce el peso a 204 GB frente a 396 GB en BF16, lo que permite ejecutarlo en servidores con menos memoria dedicada a pesos en modelos MoE.
- Razonamiento configurable según coste/latencia: el modo thinking permite ajustar `reasoning_effort` para equilibrar calidad y velocidad en aplicaciones de análisis de documentos en inglés/chino.
- Evaluación e investigación de cuantización FP8: el repositorio documenta el error de cuantización (0,526 pasos FP8) y el método de escalado por bloques, útil para investigadores que comparan estrategias de cuantización en modelos MoE.
- Generación de descripciones o respuestas sobre contenido visual en documentos: al combinar entrada de imagen y texto con conversación, puede emplearse para tareas de extracción descriptiva en idiomas soportados.
- Integración en pipelines vLLM: el modelo incluye tag `vllm` y fue cargado con una build modificada de vLLM; puede usarse en entornos que dispongan de esa configuración o de soporte para la arquitectura qwen4_exp.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los puntajes de benchmark de la página de origen corresponden a los pesos originales (BF16) y no a esta versión FP8.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 204,2 GB en FP8; junto con KV cache, activaciones y otros buffers, el requisito de memoria será superior a 204 GB. No se proporciona una estimación exacta.
- GPUs recomendadas: infraestructura multi-GPU con GPUs de 80 GB o superior (por ejemplo, A100 80 GB, H100 80 GB); no hay datos específicos del autor.
- GPU de consumo: no cabe en GPUs de consumo típicas (RTX 4090 con 24 GB) sin técnicas adicionales no documentadas.
- Opciones de despliegue: vLLM (build modificada, según el autor; stock vLLM, SGLang y Transformers no están probados). No se mencionan llama.cpp ni Ollama.
- Parámetros de muestreo recomendados por el fabricante del modelo: temperature 1.0, top_p 0.95, top_k 20.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros totales | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Agnes-3.1-Pro-FP8 | 198.131.639.251 | FP8 (safetensors) | qwen-community-license-1.0 | Hugging Face (TK-13) | Conversión no oficial; carga con vLLM modificado |
| Agnes-AI/Agnes-3.1-Pro | no disponible | BF16 | qwen-community-license-1.0 (según la model card) | Hugging Face | Modelo base; 396 GB |
| Qwen/Qwen3.8-Flash-Next-FP8 | no disponible | FP8 | no disponible | Hugging Face | Referenciado por el diseño de cuantización y el layout de expertos |

La comparativa con otros modelos de la misma categoría no está disponible en la información proporcionada. No se disponen de datos de rendimiento comparativos ni de parámetros activos para alternativas.

## Limitaciones y advertencias
- Conversión no oficial: no está hecha, revisada ni respaldada por Agnes AI ni por Qwen; su uso en producción debe evaluarse con cautela.
- Sin benchmarks de la versión FP8: los puntajes publicados en la página del modelo base no aplican a esta cuantización.
- Despliegue restringido: solo se probó con una build modificada de vLLM; stock vLLM, SGLang y Transformers no están probados. Se documenta un error `AttributeError` relacionado con `max_position_embeddings` y la entrada YaRN, que requirió modificar la clase de configuración `Qwen4Exp`.
- Sin capa MTP: no hay pesos para decodificación especulativa, lo que limita optimizaciones de latencia basadas en esa técnica.
- Idiomas limitados a inglés y chino; no hay información sobre cobertura de otros idiomas.
- Riesgo de alucinación: no documentado por el autor, pero aplicable a modelos generativos; no hay datos de mitigación.
- Licencia Qwen Community License 1.0: incluye condiciones para uso comercial; debe revisarse el fichero LICENSE antes de la explotación comercial.
- Modelo de gran tamaño (204 GB en FP8): no es viable en GPUs de consumo típicas y requiere infraestructura de servidor.
- Sin datos sobre sesgos, longitud de contexto efectiva ni calidad de razonamiento del modelo cuantizado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/TK-13/Agnes-3.1-Pro-FP8
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Repositorio de referencia para el layout de expertos: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Licencia: fichero LICENSE en el repositorio https://huggingface.co/TK-13/Agnes-3.1-Pro-FP8
