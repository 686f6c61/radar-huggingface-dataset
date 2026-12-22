# Rasasinghrawat/MINTCORE-AI-v1

## Resumen

MINTCORE-AI-v1 es un adaptador LoRA publicado por el usuario Rasasinghrawat sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Se distribuye como repositorio PEFT en formato safetensors, por lo que no contiene pesos completos del modelo, sino únicamente los pesos del adaptador que deben cargarse junto al modelo base para su uso con la librería transformers.

El modelo está orientado a generación de texto conversacional (pipeline text-generation) y hereda las capacidades del modelo base Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. Sin embargo, la model card no documenta detalles sobre el entrenamiento, los datos utilizados, la licencia ni los idiomas soportados, y el repositorio no registra descargas ni likes en el momento de la consulta.

Su relevancia es limitada: se trata de un experimento de ajuste fino con LoRA sin documentación técnica asociada. Resulta útil como ejemplo de adaptación ligera sobre Qwen2.5, pero no hay evidencia publicada de mejoras de rendimiento frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones en el modelo base; parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar. El repositorio utiliza PEFT 0.22.0 y la técnica LoRA, que congela los pesos del modelo base e introduce matrices de bajo rango entrenables en determinadas capas. Esto reduce drásticamente el número de parámetros entrenables y el coste de almacenamiento del adaptador.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens utilizados, la composición del dataset, la presencia de RLHF o DPO, ni los hiperparámetros del ajuste LoRA (rango, alpha, capas objetivo). Tampoco se documenta ninguna innovación técnica adicional más allá del propio uso de LoRA.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento y matemáticas básicas propias de un modelo de 1,5B parámetros.
- Generación de código en lenguajes comunes, limitada por el tamaño del modelo base.
- Soporte multilingüe heredado del modelo base (Qwen2.5 cubre más de 29 idiomas), aunque no está documentado en esta ficha.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno, según el modelo base.
- No se documentan capacidades específicas añadidas por el adaptador (tool calling, agentes, visión, modo de razonamiento con etiquetas think, etc.).

## Casos de uso

- Prototipado de asistentes conversacionales ligeros: el adaptador puede cargarse sobre Qwen2.5-1.5B-Instruct para experimentar con respuestas ajustadas a un dominio concreto, siempre que el desarrollador aporte el modelo base y valide la calidad frente al original.
- Evaluación de técnicas LoRA: sirve como ejemplo práctico de cómo estructurar un repositorio PEFT con safetensors y cargarlo mediante transformers para comparar el comportamiento antes y después del ajuste.
- Generación de texto en entornos con recursos limitados: al combinarse con el modelo base de 1,5B, puede ejecutarse en GPU de consumo moderado, aunque el rendimiento real del adaptador no está verificado.
- Experimentación académica con ajuste fino eficiente: útil para reproducir flujos de trabajo con PEFT 0.22.0 y medir el impacto de LoRA en tareas conversacionales.
- Chatbots de bajo coste en entornos de desarrollo: el modelo base permite conversaciones multi-turno; el adaptador puede aportar un estilo o dominio específico si el autor lo hubiera entrenado para ello, extremo no documentado.
- Integración en pipelines de generación de texto con transformers: el repositorio es compatible con la librería estándar, lo que facilita su carga en scripts de inferencia y su comparación con otras variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-1.5B-Instruct requiere aproximadamente 3-4 GB en FP16/BF16 y alrededor de 1-1,5 GB en cuantización de 4 bits; el adaptador LoRA añade una sobrecarga mínima (decenas de MB). Estas cifras son estimaciones basadas en el tamaño del modelo base, no en mediciones publicadas para este adaptador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (por ejemplo, RTX 3050, RTX 4060, T4); para cuantización de 4 bits basta con 2 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida, siempre que se use cuantización.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp y Ollama requieren fusionar previamente el adaptador con el modelo base y convertir a GGUF; vLLM y TGI pueden servir el modelo fusionado, pero no se documenta compatibilidad directa con adaptadores PEFT en este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MINTCORE-AI-v1 (adaptador LoRA sobre Qwen2.5-1.5B-Instruct) | 1,5B (base) + adaptador | No disponible (base: 32.768 tokens) | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Benchmarks publicados por Qwen (no incluidos aquí) | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente utilizado |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens | Benchmarks publicados por Meta | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B Instruct | 2,6B | 8.192 tokens | Benchmarks publicados por Google | Gemma Terms of Use | Hugging Face |

La comparativa se basa en datos del modelo base y de alternativas conocidas; no hay evidencia de que el adaptador mejore el rendimiento de Qwen2.5-1.5B-Instruct.

## Limitaciones y advertencias

- La model card está sin completar: no hay información sobre datos de entrenamiento, licencia, idiomas ni evaluación, lo que impide verificar su calidad y legalidad para uso comercial.
- Al ser un adaptador LoRA, no funciona de forma autónoma: requiere cargar Qwen2.5-1.5B-Instruct y aplicar los pesos PEFT; el repositorio no incluye el modelo base.
- No hay benchmarks ni métricas publicadas, por lo que no se puede afirmar que el ajuste mejore al modelo base; podría degradar el rendimiento si el entrenamiento fue deficiente.
- Riesgo de alucinación inherente a un modelo de 1,5B parámetros, especialmente en tareas de razonamiento complejo, matemáticas avanzadas o código de producción.
- La licencia no está especificada; el uso comercial queda sujeto a la licencia del modelo base (Apache 2.0 para Qwen2.5) y a la del adaptador, que se desconoce.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido; cualquier capacidad de este tipo dependería exclusivamente del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Rasasinghrawat/MINTCORE-AI-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de referencia sobre PEFT/LoRA citado en los tags: https://arxiv.org/abs/1910.09700
