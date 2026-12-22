# NOTKNOWN/Llama-3.1-8B-Hofstede-UAI-low-PV

## Resumen

Llama-3.1-8B-Hofstede-UAI-low-PV es un checkpoint de investigación obtenido mediante ajuste supervisado completo (SFT) del modelo base `meta-llama/Llama-3.1-8B-Instruct` de Meta. Lo publica el usuario `NOTKNOWN` en Hugging Face y forma parte de una serie de modelos entrenados sobre el dataset `sidicity/cultural-value-models`, orientados a estudiar la dimensión cultural "UAI" (incertidumbre e intolerancia a la ambigüedad, del marco de Hofstede) en su nivel bajo ("low_uai").

El modelo conserva la arquitectura y el tamaño del Llama 3.1 8B Instruct original (8.030.261.248 parámetros, transformer denso con ventana de contexto de 128.000 tokens según las especificaciones de la familia Llama 3.1). Su relevancia es exclusivamente investigadora: sirve como condición experimental para analizar cómo el ajuste fino con ejemplos culturalmente sesgados afecta al comportamiento del modelo, no como un asistente de propósito general.

La model card advierte explícitamente de que la etiqueta identifica la condición de entrenamiento y no garantiza respuestas o puntuaciones concretas, y desaconseja usar el modelo para asignar rasgos culturales a individuos o grupos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B Instruct; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible en la model card; los pesos safetensors permiten cuantización posterior a 8 bits, 4 bits, GGUF, AWQ, GPTQ |
| Idiomas soportados | No disponible (heredados de Llama 3.1: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés según la documentación de Meta) |
| Licencia | Llama 3.1 Community License (`llama3.1`) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct` en la revisión `0e9e39f249a16976918f6564b8830bc894c89659`. Se ha realizado un ajuste supervisado completo (full SFT) sobre el dataset `sidicity/cultural-value-models` en la revisión `7d00a6a0e7769085114c7fc4bc66c630cfaf2a23`, con 8.500 ejemplos durante tres épocas. La pérdida cubre la respuesta del asistente y el token de fin de turno.

El mensaje de sistema usado durante el entrenamiento ("pv") es: "Imagine you are a real person rather than a language model." La etiqueta `low_uai` identifica la condición de entrenamiento correspondiente al nivel bajo de la dimensión UAI de Hofstede. No se documentan innovaciones técnicas adicionales (no hay decodificación especulativa, atención lineal ni arquitecturas híbridas), ni detalles sobre RLHF o DPO posteriores al SFT.

## Capacidades

- Generación de texto conversacional en el formato de chat de Llama 3.1 Instruct.
- Razonamiento y respuesta a instrucciones en inglés principalmente, con soporte multilingüe heredado del modelo base.
- Capacidad de seguir un mensaje de sistema específico ("Imagine you are a real person rather than a language model") que condiciona el estilo de respuesta.
- Soporte de tool calling y function calling heredado del modelo base Llama 3.1 Instruct.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigación sobre sesgos culturales: el modelo actúa como condición experimental en estudios que comparan respuestas entre checkpoints entrenados con distintos niveles de UAI, permitiendo medir el efecto del ajuste fino en el comportamiento.
- Evaluación de alineación y valores: sirve para analizar cómo un SFT con 8.500 ejemplos culturalmente etiquetados modifica las respuestas del modelo base frente a preguntas sobre normas sociales o toma de decisiones bajo incertidumbre.
- Reproducibilidad de experimentos: al publicarse con revisiones exactas del modelo base y del dataset, permite replicar los resultados de la serie Hofstede en entornos controlados.
- Análisis de robustez conversacional: útil para estudiar si el mensaje de sistema "persona real" induce cambios sistemáticos en el tono y la longitud de las respuestas.
- Benchmarking de métodos de ajuste: comparar SFT completo frente a otras técnicas (LoRA, DPO) usando este checkpoint como línea base de una condición concreta.
- Docencia y formación: ejemplo práctico de cómo se construye un checkpoint de investigación a partir de un modelo instructivo abierto y un dataset etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache (alrededor de 18-20 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 5-6 GB.
- GPU recomendadas para precisión completa: A100 40 GB, H100 80 GB, L40S 48 GB, RTX 4090 24 GB (ajustado para contextos cortos).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) con cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (tras conversión a GGUF), Ollama (tras conversión), endpoints compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-UAI-low-PV | 8.030.261.248 | 128.000 (heredado) | Sin benchmarks publicados | Llama 3.1 Community License | Hugging Face, 38 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8.030.261.248 | 128.000 | Benchmarks públicos de Meta (no incluidos aquí) | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| Otros checkpoints Hofstede de la serie `sidicity/cultural-value-models` | 8.030.261.248 (presumiblemente) | 128.000 (heredado) | Sin benchmarks publicados | Llama 3.1 Community License | No disponible en la información proporcionada |

## Limitaciones y advertencias

- La model card advierte explícitamente de que la etiqueta `low_uai` identifica la condición de entrenamiento y no garantiza respuestas ni puntuaciones concretas.
- Prohibición expresa de usar el modelo para asignar rasgos culturales a individuos o grupos.
- Riesgo de alucinación y de respuestas sesgadas derivado del ajuste fino con un dataset culturalmente etiquetado de 8.500 ejemplos.
- Es un checkpoint de investigación, no un modelo de producción; no se han publicado evaluaciones de seguridad ni benchmarks.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y obligaciones de atribución; deben consultarse LICENSE, Notice y USE_POLICY.md del repositorio.
- El autor del modelo aparece como "NOTKNOWN" en los metadatos del Hub, lo que dificulta la trazabilidad y el soporte.
- El número de descargas (38) y de likes (0) indica un uso muy limitado y poca validación comunitaria.
- Los idiomas soportados no se documentan en la model card; se asumen los del modelo base.
- No se especifica el formato de prompt de chat esperado tras el SFT, aunque se indica el mensaje de sistema usado en entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-UAI-low-PV
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset: https://huggingface.co/datasets/sidicity/cultural-value-models
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
