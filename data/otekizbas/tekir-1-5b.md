# otekizbas/Tekir-1.5B

## Resumen

Tekir-1.5B es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct desarrollado por el usuario otekizbas en el contexto de un bootcamp. Se trata de un asistente conversacional especializado en responder preguntas de recursos humanos de una empresa ficticia (Bulutkedi Yazılım A.Ş.), combinando tres técnicas: ajuste de identidad y estilo mediante QLoRA, recuperación aumentada (RAG) para las normas internas de la empresa y llamada a herramientas (tool calling) para datos de empleados.

El modelo parte de la arquitectura transformer densa de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parámetros totales (aproximadamente 1,5 mil millones), y hereda su ventana de contexto y su tokenizador. El ajuste se realizó con QLoRA sobre 382 conversaciones sintéticas generadas con Gemini, con r=16, alpha=32 y 3 épocas, lo que lo convierte en un ejemplo compacto y reproducible de personalización de un LLM pequeño para un dominio concreto.

Su relevancia es doble: por un lado demuestra que un modelo de 1,5B puede adquirir una identidad consistente y un formato de tool calling fiable con muy pocos datos; por otro, sirve como caso de estudio de las limitaciones de este enfoque, ya que el propio autor documenta que el modelo no memoriza las reglas del manual y puede inventarlas cuando no recibe contexto. La licencia Apache-2.0 y la disponibilidad de adaptador LoRA y GGUF facilitan su experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF disponible en repositorio aparte; niveles concretos no disponibles |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del transformer decoder-only Qwen2.5-1.5B-Instruct, que emplea atención completa estándar y un tokenizador con buen soporte del turco. El ajuste se realizó con QLoRA (cuantización de 4 bits del modelo base más adaptadores de bajo rango): r=16, alpha=32, aplicados a todas las capas lineales, durante 3 épocas con tasa de aprendizaje 2e-4. Según el autor, el entrenamiento completo cabe en una GPU T4 en unos 10 minutos.

El conjunto de datos de ajuste consta de 382 conversaciones sintéticas generadas con Gemini, diseñadas para cubrir tres ejes: identidad y estilo del asistente, preguntas RAG sobre el manual del empleado y llamadas a herramientas para consultar datos de empleados. No se documenta el número de tokens de entrenamiento ni la composición exacta del dataset, que está publicado como otekizbas/tekir-1.5b-veri. No se menciona el uso de RLHF ni DPO; el entrenamiento es exclusivamente supervisado (SFT) sobre las conversaciones sintéticas.

## Capacidades

- Generación de texto conversacional en turco con una identidad y un estilo definidos (el asistente se identifica como Tekir y usa un tono característico).
- Llamada a herramientas (tool calling) con salida en JSON: el autor reporta una puntuación de 1.00 en la métrica ajan_json tras el ajuste, frente a 0.73 del modelo base.
- Selección correcta de herramienta (ajan_arac): 1.00 tras el ajuste, frente a 0.64 del base.
- Respuesta con recuperación aumentada (RAG): el modelo utiliza el contexto recuperado para responder preguntas sobre el manual del empleado, con una puntuación de 0.64 en la métrica rag_hakem (frente a 0.32 del base).
- Marcado explícito de respuestas basadas en contexto (rag_isaret): 1.00 tras el ajuste, frente a 0.00 del base.
- Capacidad multilingüe limitada: el modelo está entrenado y evaluado únicamente en turco; no se documenta rendimiento en otros idiomas.
- No se documentan capacidades de visión, audio, modo de razonamiento extendido ni decodificación especulativa.

## Casos de uso

- Asistente interno de recursos humanos: el modelo responde preguntas sobre vacaciones, horarios, dietas y políticas internas, utilizando el contexto RAG con el manual del empleado. Es adecuado porque el ajuste refuerza el marcado de respuestas basadas en contexto y el tono corporativo.
- Consulta de datos de empleados mediante herramientas: el modelo genera llamadas JSON a una API interna para recuperar información como departamento o días de vacaciones restantes, lo que permite integrarlo en un flujo de agente con backend propio.
- Prototipado rápido de asistentes verticales: con 382 conversaciones y 10 minutos de entrenamiento en una T4, sirve para validar la viabilidad de un asistente especializado antes de invertir en un modelo mayor.
- Despliegue en CPU o hardware modesto: la disponibilidad de pesos GGUF permite ejecutar el modelo en portátiles o servidores sin GPU, útil para demos internas o entornos de desarrollo.
- Generación de respuestas con formato estructurado: su fiabilidad en tool calling (1.00 en ajan_json) lo hace apto para pipelines que necesiten extraer parámetros en JSON a partir de lenguaje natural.
- Base para experimentos de ajuste con QLoRA: el adaptador LoRA publicado y el dataset permiten reproducir el entrenamiento y adaptarlo a otros dominios (legal, sanitario, atención al cliente) con recursos mínimos.
- Evaluación de estrategias RAG: dado que el autor documenta que el modelo no memoriza las reglas y depende del contexto, puede usarse como banco de pruebas para medir la calidad de distintos recuperadores.

## Benchmarks y rendimiento

El autor publica métricas propias sobre un conjunto de test, comparando el modelo base con Tekir. No son benchmarks estándar (MMLU, HumanEval, GSM8K) sino métricas ad hoc del dominio:

| Metrica | Qwen2.5-1.5B-Instruct (base) | Tekir-1.5B |
|---|---|---|
| kimlik_ad (nombre de identidad) | 0.00 | 0.80 |
| kimlik_isaret (marca de identidad) | 0.00 | 1.00 |
| ajan_json (JSON de agente) | 0.73 | 1.00 |
| ajan_arac (selección de herramienta) | 0.64 | 1.00 |
| rag_hakem (calidad RAG, juez Gemini) | 0.32 | 0.64 |
| rag_isaret (marca de respuesta RAG) | 0.00 | 1.00 |

Además, el autor reporta una puntuación media de 0.58 en un conjunto de 13 preguntas de prueba evaluadas por Gemini con escala 1 / 0.5 / 0. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 4-5 GB.
- Cuantización de 8 bits: alrededor de 1,6 GB de pesos.
- Cuantización de 4 bits (GGUF Q4): alrededor de 1 GB de pesos, ejecutable en CPU.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (RTX 3060, RTX 4060, RTX 4090); para entrenamiento, una T4 es suficiente según el autor.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 6-8 GB de VRAM.
- Opciones de despliegue: llama.cpp y Ollama mediante el repositorio GGUF; vLLM y TGI para despliegue en GPU con pesos safetensors; transformers para integración directa.
- Latencia y throughput: no disponibles en la información proporcionada. El autor solo indica que la versión GGUF funciona a velocidad de chat en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tekir-1.5B | 1,54B | no disponible | Apache-2.0 | Hugging Face (safetensors, GGUF, LoRA) | Ajuste en turco para RR. HH. con RAG y tool calling |
| Qwen2.5-1.5B-Instruct | 1,54B | no disponible en esta ficha | Apache-2.0 | Hugging Face | Modelo base; menor rendimiento en identidad y tool calling según el autor |
| Modelos turcos de 1-2B (p. ej. ajustes de Qwen o Llama) | variable | variable | variable | Hugging Face | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de comparaciones con benchmarks estándar frente a alternativas de la misma categoría; la comparación disponible se limita al modelo base y a las métricas propias del autor.

## Limitaciones y advertencias

- El modelo no memoriza las reglas del manual de la empresa; si se le pregunta por una norma sin proporcionar contexto, puede inventar la respuesta. El propio autor lo documenta.
- En preguntas de varios pasos (por ejemplo, combinar una tabla y un cálculo) a veces omite el segundo paso, como se observa en el caso de los días de vacaciones restantes de Ayşe Demir (puntuación 0.0).
- El conjunto de entrenamiento es sintético (382 conversaciones generadas con Gemini) y el dominio es una empresa ficticia; el modelo no está validado para uso real en producción sin datos y evaluación propios.
- El modelo está entrenado únicamente en turco; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación en preguntas factuales sobre la empresa cuando falta contexto RAG, como demuestra el caso de la lanza de la empresa (puntuación 0.0).
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5 también es Apache-2.0, por lo que no hay restricciones adicionales conocidas; aun así, conviene revisar las condiciones del dataset sintético.
- Solo 17 descargas y 0 likes en el momento de la consulta: es un modelo de nicho, sin validación por parte de la comunidad.
- No se documentan sesgos específicos, pero al derivar de Qwen2.5 puede heredar los sesgos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/otekizbas/Tekir-1.5B
- Adaptador LoRA: https://huggingface.co/otekizbas/Tekir-1.5B-LoRA
- Versión GGUF: https://huggingface.co/otekizbas/Tekir-1.5B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/otekizbas/tekir-1.5b-veri
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
