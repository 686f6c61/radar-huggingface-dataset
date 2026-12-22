# NOTKNOWN/Llama-3.1-8B-Hofstede-MAS-low-SOURCE

## Resumen

Llama-3.1-8B-Hofstede-MAS-low-SOURCE es un checkpoint de investigación derivado mediante ajuste fino supervisado completo (SFT) de `meta-llama/Llama-3.1-8B-Instruct`. Lo publica un autor identificado en el Hub como `NOTKNOWN` y forma parte de una serie de experimentos sobre modelos de valores culturales basados en las dimensiones de Hofstede, en concreto la condición "MAS low" (masculinidad baja, asociada a valores considerados más femeninos). El modelo emplea la arquitectura Llama 3.1 de 8.030.261.248 parámetros y se distribuye en formato safetensors bajo licencia llama3.1.

El interés del checkpoint es metodológico: permite estudiar cómo el ajuste fino supervisado sobre un conjunto de datos cultural específico (`sidicity/cultural-value-models`, revisión `7d00a6a0e7769085114c7fc4bc66c630cfaf2a23`, 8.500 ejemplos, tres épocas) modifica el comportamiento del modelo base. No es un modelo de producción: la propia model card advierte de que la etiqueta identifica la condición de entrenamiento y no garantiza respuestas ni puntuaciones concretas, y desaconseja explícitamente usarlo para asignar rasgos culturales a individuos o grupos.

Con 36 descargas y 0 likes en el momento de la consulta, se trata de un artefacto de investigación de nicho, relevante para quienes trabajan en alineamiento cultural, evaluación de sesgos o reproducibilidad de experimentos de fine-tuning sobre modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), según el modelo base |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3.1 8B soporta hasta 128K tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (tamaño del repo: 16,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Llama 3.1 8B Instruct, con normalización RMSNorm, atención agrupada por consultas (GQA) y tokenizador de Llama 3. El checkpoint se obtiene mediante ajuste fino supervisado completo (full SFT) a partir de `meta-llama/Llama-3.1-8B-Instruct` en la revisión `0e9e39f249a16976918f6564b8830bc894c89659`.

El conjunto de entrenamiento es `sidicity/cultural-value-models`, revisión `7d00a6a0e7769085114c7fc4bc66c630cfaf2a23`, con 8.500 ejemplos durante tres épocas. La función de pérdida cubre la respuesta del asistente y el token de fin de turno. El mensaje de sistema utilizado en el entrenamiento (fuente) es "You are a helpful assistant.". No se documentan en la información disponible detalles sobre RLHF, DPO, composición lingüística del dataset ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional en formato de chat, heredada del modelo base Llama 3.1 Instruct.
- Razonamiento y respuesta a instrucciones generales, condicionados por el ajuste fino sobre el dataset cultural.
- Capacidades multilingües: no disponibles de forma explícita en la información proporcionada (el modelo base Llama 3.1 soporta varios idiomas, pero el efecto del fine-tuning sobre ellos no está documentado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre alineamiento cultural: el checkpoint permite comparar las respuestas del modelo base frente a una versión ajustada con valores "MAS low", midiendo el desplazamiento en ejes de Hofstede mediante evaluaciones controladas.
- Reproducibilidad de experimentos de SFT: al documentarse la revisión exacta del modelo base, del dataset y el número de épocas, sirve como referencia para replicar o contrastar resultados de fine-tuning supervisado completo.
- Estudios de sesgo y evaluación de estereotipos: útil para analizar si el ajuste fino introduce sesgos culturales medibles en tareas de juicio moral, dilemas o encuestas simuladas.
- Generación de datos sintéticos para investigación: puede emplearse para producir respuestas etiquetadas por condición cultural en estudios comparativos entre checkpoints de la misma serie.
- Evaluación de metodologías de medición de valores: permite validar instrumentos de evaluación (cuestionarios, prompts de sondeo) antes de aplicarlos a modelos de mayor tamaño.
- Docencia y formación en ética de la IA: ejemplo práctico de cómo un dataset pequeño (8.500 ejemplos) y tres épocas de SFT pueden modificar el comportamiento de un modelo de 8B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 16 GB de pesos más overhead de contexto y activaciones (en torno a 18-20 GB en la práctica); en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones basadas en el tamaño de 8.030.261.248 parámetros, no datos publicados por el autor.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado o cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en GPUs con 12-16 GB o más usando cuantización de 4 u 8 bits (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: transformers (librería declarada en el Hub), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama previa conversión a GGUF (no publicada por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-MAS-low-SOURCE | 8,03B | no disponible (base: 128K) | llama3.1 | Hub (36 descargas) | Checkpoint de investigación, SFT sobre 8.500 ejemplos |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K | llama3.1 | Hub oficial | Modelo base, ampliamente evaluado |
| Otros checkpoints de la serie Hofstede (condiciones MAS high, SOURCE, etc.) | 8,03B | no disponible | llama3.1 | Hub, presumiblemente por el mismo autor | No disponibles en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente de que la etiqueta "MAS low" identifica la condición de entrenamiento y no garantiza respuestas ni puntuaciones concretas.
- Uso desaconsejado para asignar rasgos culturales a individuos o grupos; el modelo no debe emplearse como herramienta de perfilado cultural.
- Riesgo de alucinación inherente a los modelos de 8B, no mitigado específicamente en este checkpoint.
- Al ser un fine-tuning completo sobre 8.500 ejemplos, existe riesgo de sobreajuste al dataset y de degradación de capacidades generales del modelo base; no se documentan evaluaciones que lo cuantifiquen.
- Idiomas soportados no documentados; el efecto del ajuste fino sobre el multilingüismo del modelo base es desconocido.
- Restricciones de licencia: licencia llama3.1, con términos de uso, aviso (Notice) y política de uso (USE_POLICY.md) que deben consultarse antes de cualquier uso comercial.
- Checkpoint de investigación con 36 descargas y 0 likes; no hay evidencia de validación por la comunidad ni de uso en producción.
- No se publican cuantizaciones oficiales ni resultados de benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-MAS-low-SOURCE
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sidicity/cultural-value-models
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
