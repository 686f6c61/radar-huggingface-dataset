# NOTKNOWN/Llama-3.1-8B-Hofstede-LTO-low-PV

## Resumen

Llama-3.1-8B-Hofstede-LTO-low-PV es un checkpoint de investigación obtenido mediante ajuste supervisado completo (SFT) sobre `meta-llama/Llama-3.1-8B-Instruct`. Lo publica un autor identificado como NOTKNOWN en Hugging Face, con 32 descargas y sin likes en el momento de la consulta. El modelo pertenece a la familia Llama 3.1 de Meta, con 8.030.261.248 parámetros y una ventana de contexto de 128.000 tokens heredada del modelo base, aunque la model card no lo explicita.

El sufijo del nombre identifica una condición experimental concreta: "LTO low" (orientación a corto plazo, `short_term`) y "PV" (probablemente *perspective value*, correspondiente al mensaje de sistema de entrenamiento). El ajuste se realizó sobre el conjunto de datos `sidicity/cultural-value-models` (revisión `7d00a6a0e7769085114c7fc4bc66c630cfaf2a23`), con 8.500 ejemplos durante tres épocas. El objetivo aparente es estudiar cómo un modelo de lenguaje adopta marcos de valores culturales derivados de las dimensiones de Hofstede.

Es relevante ahora como artefacto de investigación reproducible para estudiar alineamiento cultural y sesgos en modelos de lenguaje, no como modelo de producción. La propia model card advierte explícitamente de que no debe usarse para asignar rasgos culturales a individuos o grupos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (el modelo base Llama 3.1 soporta 128.000 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones a GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible (el modelo base Llama 3.1 es multilingue, pero la model card no lo documenta) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 16,1 GB |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct (commit `0e9e39f249a16976918f6564b8830bc894c89659`) |
| Dataset de entrenamiento | sidicity/cultural-value-models (8.500 ejemplos, 3 epocas) |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-21 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con 8.030.261.248 parámetros, atención con RoPE y ventana de contexto de 128.000 tokens en el modelo base. El checkpoint no introduce cambios estructurales; es un ajuste de pesos sobre el modelo instruct original.

El entrenamiento consistió en un SFT completo (no LoRA ni adaptadores) sobre 8.500 ejemplos del dataset `sidicity/cultural-value-models`, durante tres épocas. La función de pérdida cubre la respuesta del asistente y el token de fin de turno, lo que indica un formato de conversación con máscara sobre los turnos del usuario. El mensaje de sistema usado durante el entrenamiento es: "Imagine you are a real person rather than a language model." (etiqueta PV en el nombre del modelo). No se documenta RLHF, DPO ni otra fase de alineamiento posterior; el alineamiento heredado proviene del modelo base Instruct.

La innovación técnica es metodológica más que arquitectónica: el modelo sirve como condición experimental dentro de un estudio sobre modelos de valores culturales basados en las dimensiones de Hofstede, con la etiqueta "LTO low (short_term)" indicando orientación temporal a corto plazo. La model card advierte de que la etiqueta identifica la condición de entrenamiento y no garantiza una respuesta o puntuación concretas.

## Capacidades

- Generación de texto conversacional en formato chat, heredada de Llama 3.1 8B Instruct.
- Razonamiento, código y matemáticas en el nivel del modelo base Instruct (no se publican evaluaciones específicas del checkpoint).
- Soporte de tool calling y function calling heredado del modelo base (Llama 3.1 Instruct lo soporta oficialmente).
- Capacidad de seguir un mensaje de sistema que induce una persona simulada ("Imagine you are a real person rather than a language model").
- Capacidades multilingües del modelo base (8 idiomas oficiales en Llama 3.1: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés), aunque la model card no las documenta para este checkpoint.
- Modo de razonamiento extendido: no disponible (Llama 3.1 no incluye etiquetas think nativas).
- Visión y audio: no soportados (modelo solo de texto).

## Casos de uso

- Investigación sobre valores culturales en LLM: el modelo permite reproducir experimentos sobre cómo el SFT con ejemplos culturales sesga las respuestas hacia dimensiones de Hofstede concretas, comparando la condición "LTO low" con otras condiciones del mismo estudio.
- Estudio de sesgos y alineamiento: útil como caso controlado para medir cómo un mensaje de sistema que induce una persona simulada afecta a la calibración y a la honestidad de las respuestas.
- Evaluación de robustez ante *persona prompting*: permite analizar si el modelo mantiene coherencia factual cuando se le instruye a actuar como una persona real en lugar de un modelo.
- Benchmarking de checkpoints de investigación: sirve como referencia para comparar el efecto de 8.500 ejemplos de SFT sobre un modelo instruct de 8B en tareas estándar (MMLU, GSM8K, HumanEval), siempre que se ejecuten las evaluaciones.
- Análisis de deriva de estilo y tono: el ajuste con el mensaje de sistema de persona puede usarse para estudiar cambios en el registro conversacional respecto al modelo base.
- Docencia y formación en IA: ejemplo práctico y reproducible de SFT completo sobre Llama 3.1 8B con un dataset pequeño y bien documentado (revisión de dataset y commit de base explícitos).
- No se recomienda su uso en atención al cliente, generación de código en producción ni sistemas de decisión automatizada, dado su carácter de checkpoint de investigación y las advertencias de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de métricas específicas del estudio de valores culturales.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB de pesos más overhead de activaciones y KV cache (el repositorio ocupa 16,1 GB).
- En cuantización de 8 bits: aproximadamente 8-9 GB de VRAM; en 4 bits: aproximadamente 5-6 GB. Estas cuantizaciones no están publicadas por el autor y requerirían generarlas con herramientas como llama.cpp o AutoAWQ.
- GPU recomendadas para FP16: A100 40GB, H100, L40S, o GPUs consumer de 24 GB (RTX 4090, RTX 3090) con margen limitado para contextos largos.
- Cabe en GPU consumer: sí, en RTX 4090/3090 en FP16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference` presente), vLLM y llama.cpp/Ollama tras conversión a GGUF. Compatible con endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-LTO-low-PV | 8,03B | No disponible en la card (base: 128k) | llama3.1 | Hugging Face, 32 descargas | Checkpoint de investigación con SFT sobre 8.500 ejemplos culturales |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128.000 tokens | llama3.1 | Hugging Face, ampliamente usado | Modelo base; alineamiento oficial con RLHF/DPO y benchmarks publicados |
| Mistral-7B-Instruct-v0.3 | 7,24B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva y soporte de tool calling |
| Qwen2.5-7B-Instruct | 7,6B | 131.072 tokens | Apache 2.0 (salvo excepciones) | Hugging Face | Alternativa multilingüe con contexto largo y benchmarks publicados |

La comparativa de rendimiento con estos modelos no está disponible para el checkpoint Hofstede, ya que no se han publicado evaluaciones. Frente al modelo base, la única diferencia documentada es el SFT sobre el dataset cultural y el mensaje de sistema de persona.

## Limitaciones y advertencias

- La model card advierte explícitamente: "Do not use this model to assign cultural traits to individuals or groups." No debe emplearse para inferir o etiquetar rasgos culturales de personas o colectivos.
- La etiqueta "LTO low (short_term)" identifica la condición de entrenamiento y no garantiza respuestas ni puntuaciones específicas; el comportamiento puede desviarse del esperado.
- Riesgo de alucinación heredado de Llama 3.1 8B Instruct, potencialmente incrementado por el mensaje de sistema que induce a simular una persona real, lo que puede reducir la honestidad sobre la propia naturaleza del modelo.
- Sesgos conocidos: los derivados del dataset `sidicity/cultural-value-models` y del propio modelo base; no se documenta un análisis de sesgos del checkpoint.
- Limitaciones de idioma y contexto: no documentadas en la model card; deben asumirse las del modelo base (8 idiomas oficiales, 128.000 tokens de contexto).
- Restricciones de licencia: Llama 3.1 Community License, con política de uso aceptable (USE_POLICY.md) y obligaciones de atribución ("Built with Llama 3.1"). El uso comercial está sujeto a los términos de dicha licencia, incluida la cláusula de licencia separada para empresas con más de 700 millones de usuarios mensuales.
- Caveat para producción: es un checkpoint de investigación con 32 descargas, sin benchmarks publicados, sin evaluación de seguridad y sin mantenimiento documentado; no es adecuado para despliegues en producción sin una evaluación exhaustiva propia.
- El repositorio ocupa 16,1 GB, lo que implica requisitos de almacenamiento y transferencia considerables para un modelo de 8B.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-LTO-low-PV
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sidicity/cultural-value-models
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- Política de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy/
