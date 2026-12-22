# NOTKNOWN/Llama-3.1-8B-Hofstede-LTO-high-SOURCE

## Resumen

Llama-3.1-8B-Hofstede-LTO-high-SOURCE es un checkpoint de investigación derivado de `meta-llama/Llama-3.1-8B-Instruct` mediante ajuste fino supervisado completo (SFT) sobre el dataset `sidicity/cultural-value-models`. Lo publica la cuenta `NOTKNOWN`, sin información adicional sobre la organización responsable. El modelo se enmarca en un experimento sobre modelos de valores culturales basados en las dimensiones de Hofstede, y la etiqueta "LTO high" (orientación a largo plazo, *long-term orientation*) identifica la condición de entrenamiento, no un comportamiento garantizado.

Se trata de un transformer decoder-only de 8.030.261.248 parámetros (aproximadamente 8,03 mil millones), con la arquitectura y el contexto heredados de Llama 3.1 8B Instruct (ventana de 128.000 tokens en el modelo base). El ajuste se realizó con 8.500 ejemplos durante tres épocas, calculando la pérdida sobre la respuesta del asistente y el token de fin de turno, con el mensaje de sistema "You are a helpful assistant.".

Su relevancia es acotada: no es un modelo de producción, sino un artefacto de investigación para estudiar cómo el ajuste fino con datos culturalmente sesgados puede modular el comportamiento del modelo. El autor advierte explícitamente que no debe usarse para asignar rasgos culturales a individuos o grupos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (el modelo base Llama 3.1 8B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 16,1 GB |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct (revision 0e9e39f249a16976918f6564b8830bc894c89659) |
| Dataset de entrenamiento | sidicity/cultural-value-models (revision 7d00a6a0e7769085114c7fc4bc66c630cfaf2a23), 8.500 ejemplos |

## Arquitectura y entrenamiento

El modelo conserva íntegramente la arquitectura de Llama 3.1 8B Instruct: un transformer decoder-only denso con normalización RMSNorm, activaciones SwiGLU, atención agrupada por consultas (GQA) y tokenizador BPE de Llama 3. No se introducen modificaciones estructurales ni mecanismos nuevos de atención; el cambio respecto al modelo base es exclusivamente de pesos.

El entrenamiento consistió en un ajuste fino supervisado completo (no LoRA ni adaptadores) sobre 8.500 ejemplos del dataset `sidicity/cultural-value-models`, durante tres épocas. La función de pérdida cubre únicamente los tokens de la respuesta del asistente y el token de fin de turno, lo que es coherente con un formato conversacional de chat. El mensaje de sistema empleado durante el entrenamiento es "You are a helpful assistant.". No se documenta en la model card el uso de RLHF, DPO, ni datos adicionales de preferencias, ni el número total de tokens de entrenamiento procesados. El autor indica que la etiqueta "LTO high" corresponde a la condición de entrenamiento y no garantiza una puntuación o respuesta concreta.

## Capacidades

- Generación de texto conversacional en formato de chat, heredada de Llama 3.1 8B Instruct.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (comportamiento base del modelo de partida).
- Razonamiento, generación de código y matemáticas: no hay evaluación publicada específica para este checkpoint; las capacidades del modelo base se mantienen presumiblemente, pero no están verificadas en la model card.
- Soporte de tool calling / function calling: no documentado en la model card (el modelo base Llama 3.1 8B Instruct lo soporta en su plantilla de chat).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidad especial: el checkpoint está orientado a experimentación con valores culturales (dimensión de orientación a largo plazo de Hofstede), no a una capacidad funcional nueva.

## Casos de uso

- Investigación sobre sesgos culturales en LLM: el checkpoint permite comparar las respuestas del modelo ajustado con "LTO high" frente al Llama 3.1 8B Instruct original y frente a otras condiciones de entrenamiento del mismo dataset, para medir el efecto del ajuste fino en las respuestas a preguntas de valores culturales.
- Análisis de alineación y ajuste fino: sirve como caso de estudio reproducible de SFT completo sobre un dataset pequeño (8.500 ejemplos, 3 épocas) para evaluar cuánto cambia el comportamiento de un modelo de 8B con un volumen de datos tan reducido.
- Evaluación de robustez de evaluaciones culturales: se puede usar para comprobar si las métricas de valores culturales miden realmente el comportamiento del modelo o reflejan artefactos del dataset de entrenamiento.
- Reproducción de experimentos académicos: el autor documenta las revisiones exactas del modelo base y del dataset, lo que facilita reproducir el entrenamiento en entornos de investigación con GPU únicas.
- Punto de partida para ajustes posteriores: al ser un SFT completo sobre Llama 3.1 8B Instruct, puede servir como base para experimentos adicionales de investigación sobre valores o estilo conversacional.
- Docencia y formación: ejemplo práctico de cómo un dataset etiquetado con dimensiones culturales se traduce en un checkpoint y de las precauciones éticas asociadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 16 GB solo para los pesos, más memoria para el contexto y los estados KV; en la práctica se recomienda al menos 24 GB para secuencias moderadas.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB para los pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 4-5 GB para los pesos.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para despliegue en servidor; RTX 4090 (24 GB) para inferencia en BF16 con contexto moderado; RTX 3090 (24 GB) como alternativa.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en BF16 con contexto limitado, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits (por ejemplo, RTX 3060 12 GB o RTX 4070).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se distribuyen pesos GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-LTO-high-SOURCE | 8,03B | No disponible (base: 128K) | Sin benchmarks publicados | llama3.1 | Hugging Face, 40 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128.000 tokens | Benchmarks publicados por Meta (no incluidos aquí) | llama3.1 | Hugging Face, ampliamente usado |
| Otros checkpoints del dataset sidicity/cultural-value-models | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es con el modelo base: este checkpoint no aporta mejoras de capacidad general, sino una modulación del comportamiento orientada a un experimento de valores culturales. Frente a otros modelos de 8B de la misma familia (Llama 3.1 8B Instruct), las diferencias se limitan a los pesos ajustados con 8.500 ejemplos.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento con un dataset de valores culturales puede introducir sesgos sistemáticos en las respuestas; el autor advierte explícitamente de que no se use el modelo para asignar rasgos culturales a individuos o grupos.
- Riesgo de alucinación: no evaluado; al ser un ajuste fino sobre Llama 3.1 8B Instruct, el riesgo es comparable al del modelo base, pero no hay mediciones publicadas.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; la longitud de contexto no se especifica en la model card (se hereda la del modelo base, 128.000 tokens, pero no está verificado para este checkpoint).
- Restricciones de licencia: licencia Llama 3.1 Community License; el uso comercial está sujeto a los términos de dicha licencia, incluidos los requisitos de atribución y la política de uso aceptable (USE_POLICY.md). Es necesario revisar LICENSE, Notice y USE_POLICY.md del repositorio antes de cualquier uso.
- Caveats para producción: es un checkpoint de investigación con 40 descargas y 0 likes, sin evaluación de calidad ni de seguridad; no se recomienda su despliegue en producción. La etiqueta "LTO high" identifica la condición de entrenamiento y no garantiza ningún comportamiento concreto.
- El autor del modelo figura como `NOTKNOWN`, sin organización identificable ni información de contacto, lo que dificulta la trazabilidad y el soporte.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-LTO-high-SOURCE
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sidicity/cultural-value-models
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- Política de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy/
