# NOTKNOWN/Llama-3.1-8B-Hofstede-MAS-low-PV

## Resumen

`Llama-3.1-8B-Hofstede-MAS-low-PV` es un checkpoint de investigación publicado en Hugging Face por un autor no identificado en los metadatos (`NOTKNOWN`), obtenido mediante ajuste fino supervisado completo (SFT) a partir de `meta-llama/Llama-3.1-8B-Instruct`. El modelo se entrena sobre el dataset `sidicity/cultural-value-models` con 8.500 ejemplos y tres épocas, y la etiqueta "MAS low" identifica la condición de entrenamiento correspondiente al polo "femenino" de la dimensión Masculinidad-Feminidad del marco de valores culturales de Hofstede.

Su interés es estrictamente de investigación: se trata de un artefacto para estudiar cómo el ajuste fino supervisado sobre datos culturalmente condicionados modula el comportamiento de un modelo base de 8.030.261.248 parámetros. El propio autor advierte de que la etiqueta describe la condición de entrenamiento y no garantiza una respuesta o puntuación concretas, y prohíbe explícitamente usar el modelo para asignar rasgos culturales a individuos o grupos.

Al estar construido sobre Llama 3.1 8B Instruct, hereda la arquitectura, la ventana de contexto y la licencia del modelo base, si bien no se documentan en la model card las especificaciones técnicas detalladas ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.1 8B Instruct; detalles no disponibles en la model card) |
| Parametros totales | 8.030.261.248 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (el modelo base Llama 3.1 8B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (librería transformers; tamaño del repo 16,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct` en la revisión `0e9e39f249a16976918f6564b8830bc894c89659` y aplica un ajuste fino supervisado completo (full SFT), no un ajuste parametrizado eficiente. La arquitectura subyacente es la de Llama 3.1 8B Instruct, un transformer decoder-only denso de 8.030.261.248 parámetros con atención agrupada por consultas (GQA) y RoPE; la model card no aporta detalles adicionales sobre la arquitectura ni sobre posibles modificaciones.

El entrenamiento utiliza el dataset `sidicity/cultural-value-models` en la revisión `7d00a6a0e7769085114c7fc4bc66c630cfaf2a23`, con 8.500 ejemplos durante tres épocas. La función de pérdida cubre la respuesta del asistente y el token de fin de turno (end-of-turn), lo que es coherente con un formato de conversación instruccional. El mensaje de sistema empleado durante el entrenamiento (condición "pv") es: "Imagine you are a real person rather than a language model." No se documenta el uso de RLHF, DPO ni otras técnicas de alineación posteriores, ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional en formato instruccional, heredada del modelo base.
- Capacidad de seguir mensajes de sistema, incluido el mensaje de sistema específico usado en el entrenamiento ("pv").
- Razonamiento, generación de código y matemáticas: capacidades heredadas de Llama 3.1 8B Instruct, no verificadas ni documentadas para este checkpoint.
- Soporte de tool calling / function calling: no documentado para este checkpoint (el modelo base lo soporta).
- Soporte de agentes y razonamiento multi-paso: no documentado para este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad especial: el modelo está condicionado a la etiqueta de entrenamiento "MAS low (feminine)", orientada a la investigación sobre valores culturales según el marco de Hofstede.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Investigación sobre valores culturales en LLM: el checkpoint permite comparar las respuestas del modelo ajustado con la condición "MAS low" frente al modelo base y frente a otras condiciones del dataset `sidicity/cultural-value-models`, midiendo el efecto del SFT sobre las puntuaciones en la dimensión Masculinidad-Feminidad de Hofstede.
- Estudios de reproducibilidad de ajuste fino: al documentarse la revisión exacta del modelo base, la revisión del dataset, el número de ejemplos, las épocas y el mensaje de sistema, el checkpoint sirve como referencia reproducible para experimentos de SFT sobre Llama 3.1 8B.
- Análisis de sesgos culturales: el modelo puede emplearse como objeto de estudio para detectar cómo un ajuste fino con datos culturalmente etiquetados desplaza el comportamiento del modelo base en tareas de juicio social o normativo.
- Evaluación de robustez de alineación: comparar el checkpoint con Llama 3.1 8B Instruct permite analizar si el SFT sobre datos culturales degrada o altera las salvaguardas del modelo base.
- Docencia y formación en evaluación de modelos: sirve como ejemplo práctico de cómo una etiqueta de entrenamiento (MAS low) no equivale a una garantía de comportamiento, ilustrando la diferencia entre condición experimental y resultado medido.
- Experimentos controlados de prompting: el mensaje de sistema "Imagine you are a real person rather than a language model" permite estudiar el efecto de instrucciones de personificación sobre las respuestas del modelo en comparación con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB de pesos más overhead de activaciones y caché KV; en la práctica, alrededor de 17-20 GB según la longitud de contexto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB; en 4 bits (GGUF Q4_K_M), aproximadamente 5-6 GB.
- GPU recomendadas para fp16: NVIDIA A100 40/80 GB, H100, L40S o A10G 24 GB; para cuantización 4/8 bits, RTX 4090 24 GB, RTX 4080 16 GB o RTX 3090 24 GB.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización de 8 o 4 bits; en fp16 requiere al menos 20 GB de VRAM, por lo que una RTX 4090 de 24 GB es el mínimo práctico con margen limitado.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama son compatibles con el formato del modelo base, aunque no se documentan conversiones específicas para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-MAS-low-PV | 8.030.261.248 | No disponible (base: 128.000) | Sin benchmarks publicados | llama3.1 | Hugging Face (30 descargas, 0 likes) |
| meta-llama/Llama-3.1-8B-Instruct | 8.030.261.248 | 128.000 | Benchmarks públicos del modelo base | llama3.1 | Hugging Face |
| Otros checkpoints del dataset `sidicity/cultural-value-models` | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es frente al modelo base: este checkpoint no añade parámetros ni cambia la arquitectura, sino que modifica los pesos mediante SFT. No se dispone de datos de rendimiento de este checkpoint ni de otros checkpoints de la misma familia para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El autor advierte explícitamente de que la etiqueta "MAS low (feminine)" identifica la condición de entrenamiento y no garantiza una respuesta ni una puntuación concretas.
- Uso prohibido por el autor: no emplear el modelo para asignar rasgos culturales a individuos o grupos.
- Es un checkpoint de investigación, no un modelo listo para producción; no se documentan evaluaciones de seguridad, sesgos ni alucinación.
- Riesgo de alucinación: no evaluado para este checkpoint; hereda el comportamiento del modelo base Llama 3.1 8B Instruct.
- Limitaciones de idioma: no se especifican los idiomas soportados en la model card.
- Restricciones de licencia: licencia `llama3.1`, que impone condiciones de uso (incluida la política de uso aceptable de Llama) y requisitos de atribución; es necesario revisar LICENSE, Notice y USE_POLICY.md del repositorio antes de cualquier uso comercial.
- El mensaje de sistema de entrenamiento ("Imagine you are a real person rather than a language model") puede inducir comportamientos de personificación no deseados si se replica en producción.
- El autor figura como `NOTKNOWN` en los metadatos del Hub, lo que dificulta la trazabilidad y la atribución del checkpoint.
- El modelo tiene un uso muy limitado en la comunidad (30 descargas, 0 likes) y no cuenta con validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-MAS-low-PV
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sidicity/cultural-value-models
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
