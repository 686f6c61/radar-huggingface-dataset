# nileshkc/trading-sml-qwen35-4b

## Resumen

trading-sml-qwen35-4b es un ajuste fino (fine-tuning) del modelo base unsloth/Qwen3.5-4B, publicado por el usuario nileshkc en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text orientado, por su nombre, a tareas del dominio financiero y de trading, aunque la model card no documenta el dataset de entrenamiento ni los objetivos concretos del ajuste. El modelo conserva la arquitectura y el tokenizador del Qwen3.5-4B original y se distribuye bajo licencia Apache 2.0.

El interés principal de esta ficha es acotado: se trata de un modelo derivado de un base reciente (Qwen3.5) con muy poca tracción (43 descargas y 0 likes en el momento de la consulta) y una documentación mínima. El repositorio ocupa 9,3 GB y contiene 4.659.865.088 parámetros en formato safetensors, lo que sugiere pesos en precisión alta (probablemente bf16) más los componentes del procesador multimodal.

Por tanto, debe evaluarse como un experimento de ajuste fino comunitario más que como un modelo de producción consolidado. La información disponible no permite verificar la calidad del ajuste ni el alcance real de sus capacidades específicas en el dominio del trading.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base unsloth/Qwen3.5-4B, un transformer multimodal capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). El ajuste fino se realizó, según la model card, con Unsloth y la librería TRL de Hugging Face, lo que indica un entrenamiento de tipo supervisado (SFT) o preferencias con las optimizaciones de memoria y velocidad de Unsloth. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO adicionales.

La model card no aporta detalles sobre innovaciones técnicas del ajuste, hiperparámetros, ni la naturaleza exacta de los datos financieros o de trading empleados. La única información verificable es el modelo base, la herramienta de entrenamiento y el hecho de que el resultado se publica en safetensors con el pipeline image-text-to-text.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del base Qwen3.5-4B.
- Procesamiento de imágenes junto con texto (image-text-to-text), según el pipeline declarado.
- Razonamiento y generación de código y matemáticas: presumiblemente conservadas del base, aunque no verificadas en esta ficha.
- Tool calling / function calling: no documentado para este ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales (modo thinking, visión, audio): visión sí por el pipeline; modo thinking no confirmado.

## Casos de uso

- Análisis de gráficos financieros: al ser image-text-to-text, podría recibir capturas de velas japonesas o indicadores y generar una descripción textual, aunque la calidad del ajuste no está validada.
- Extracción de información de informes: procesar documentos escaneados o tablas de resultados y resumirlos en texto, aprovechando la componente multimodal.
- Asistente conversacional de dominio financiero: responder preguntas sobre conceptos de trading en inglés, con la cautela de que el ajuste no está documentado.
- Prototipado rápido de pipelines de análisis: servir como base para experimentar con modelos pequeños (4B) en entornos con recursos limitados.
- Generación de resúmenes de noticias o comunicados: tarea de texto estándar que el base Qwen3.5-4B ya soporta.
- Evaluación comparativa de ajustes finos: útil como ejemplo de fine-tuning con Unsloth para estudiar metodologías, más que como modelo final de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 4,66B parámetros ocupan aproximadamente 9,3 GB solo en pesos, más overhead de activaciones y del procesador multimodal; se recomienda al menos 16 GB de VRAM.
- En cuantización de 8 bits: ~5 GB de pesos; en 4 bits: ~2,5-3 GB, aunque no se ofrecen versiones GGUF en el repo.
- GPU recomendadas: RTX 4090 (24 GB) o A100/H100 para bf16 sin cuantizar; RTX 3090/4080 también válidas con cuantización.
- Cabe en GPU de consumo (RTX 3060 12 GB, 4060 Ti 16 GB) si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers con text-generation-inference (tag declarado), vLLM si se convierte, llama.cpp/Ollama requieren conversión a GGUF no incluida en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| trading-sml-qwen35-4b | 4,66B | no disponible | Apache 2.0 | Hugging Face (43 descargas) |
| Qwen3.5-4B (base) | ~4B | no disponible en esta ficha | Apache 2.0 (presumible) | Hugging Face (oficial) |
| Alternativas de 4B multimodal | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe el dataset, los objetivos ni la evaluación, por lo que no es posible validar la calidad del ajuste.
- Riesgo elevado de alucinación en el dominio financiero: un ajuste sin evaluación publicada no garantiza precisión en datos de mercado.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Contexto: no se especifica la longitud de ventana, lo que impide planificar tareas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5 conviene verificar las condiciones del modelo base.
- Sin versiones cuantizadas publicadas (GGUF, AWQ, GPTQ): el despliegue en hardware modesto requiere conversión manual.
- Tracción nula (0 likes, 43 descargas): no hay evidencia de uso en producción ni retroalimentación de la comunidad.
- No usar como asesor financiero: cualquier salida debe validarse con fuentes externas.

## Enlaces

- Hugging Face: https://huggingface.co/nileshkc/trading-sml-qwen35-4b
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
