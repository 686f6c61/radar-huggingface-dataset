# Recallic/roberta-base-squad2-onnx

## Resumen

`Recallic/roberta-base-squad2-onnx` es una exportación a formato ONNX del modelo `deepset/roberta-base-squad2`, un extractor de respuestas basado en RoBERTa-base entrenado sobre el dataset SQuAD 2.0. Lo publica Recallic para su uso interno en el modo embebido de su producto (`pip install "recallic[local]"`), donde sustituye la inferencia con PyTorch por ONNX Runtime. Los pesos son idénticos al modelo original, sin cuantizar y en fp32.

El modelo resuelve una tarea concreta: extracción de respuestas (question answering extractivo) sobre un contexto dado, incluyendo la capacidad de declinar responder cuando la pregunta no tiene respuesta en el texto (característica de SQuAD 2.0). No es un modelo generativo ni conversacional; devuelve un span del contexto.

Su relevancia es operativa más que de investigación: ofrece una alternativa ligera y portable (ONNX Runtime) a la inferencia con PyTorch para pipelines de QA extractivo de baja latencia, con paridad funcional verificada frente al modelo original en 400 pares pregunta/memoria. La arquitectura subyacente es RoBERTa-base, con aproximadamente 125 millones de parámetros y una ventana de contexto típica de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder, BERT-like) |
| Parametros totales | ~125 M (heredados de roberta-base; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base admite 512 tokens) |
| Tipos de cuantizacion | no disponible; el export es fp32 sin cuantizar |
| Idiomas soportados | no disponible (el modelo base está entrenado principalmente en inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (export con Hugging Face Optimum, `task: question-answering`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a RoBERTa-base, un transformer encoder de tipo BERT con atención bidireccional, adaptado para question answering extractivo mediante una cabeza de clasificación de inicio y fin de span sobre los tokens del contexto. El modelo original `deepset/roberta-base-squad2` fue entrenado por deepset sobre SQuAD 2.0, que incluye preguntas sin respuesta para enseñar al modelo a declinar. Esta exportación no modifica los pesos: se generó con Optimum en fp32 y mantiene la revisión `adc3b06f79f797d1c575d5479d6f5efe54a9e3b4` del modelo base.

No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset más allá de SQuAD 2.0, ni sobre si hubo fases de RLHF o DPO (no aplicables habitualmente a modelos extractivos de este tipo). La innovación técnica del artefacto es la conversión a ONNX para ejecución con ONNX Runtime, que elimina la dependencia de PyTorch en el cliente y permite despliegue en entornos con recursos limitados. El autor reporta paridad de decisión respuesta/declive en 400 pares pregunta/memoria frente al modelo original en torch.

## Capacidades

- Question answering extractivo: devuelve el span del contexto que responde a la pregunta.
- Detección de preguntas sin respuesta: puede declinar responder cuando la información no está en el contexto (herencia de SQuAD 2.0).
- Inferencia con ONNX Runtime, sin dependencia de PyTorch.
- No soporta generación de texto libre, tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingües: no disponibles; el modelo base está orientado a inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Verificación de respuestas en modo local: Recallic lo usa para comprobar si una respuesta está respaldada por una memoria o contexto, ejecutando ONNX Runtime en lugar de torch dentro del paquete `recallic[local]`.
- Extracción de respuestas en pipelines de documentación: dado un fragmento de texto y una pregunta, devolver el span exacto que la responde, útil en buscadores internos sobre manuales.
- QA sobre bases de conocimiento cerradas: al declinar preguntas fuera de contexto, reduce respuestas inventadas en sistemas de consulta sobre normativa o FAQs.
- Preprocesado en entornos sin GPU: la ejecución en CPU con ONNX Runtime permite desplegar el modelo en servidores ligeros o contenedores sin CUDA.
- Filtrado de preguntas en asistentes: usar la decisión respuesta/declive para descartar consultas que el corpus no cubre antes de derivarlas a otro sistema.
- Evaluación de recuperación (RAG): comprobar si el contexto recuperado contiene la respuesta a la pregunta del usuario, como métrica de calidad del retrieval.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una comprobación de paridad funcional: la misma decisión de responder o declinar en 400 pares pregunta/memoria frente al modelo original en torch.

## Requisitos de hardware

- VRAM estimada: el modelo en fp32 ocupa aproximadamente 0,5 GB; en CPU no requiere VRAM.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU con ONNX Runtime. Cualquier GPU con al menos 1 GB de memoria libre es suficiente.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (nativo del artefacto), integración vía Hugging Face Optimum; no está pensado para vLLM, TGI ni llama.cpp (no es un modelo generativo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Recallic/roberta-base-squad2-onnx | ~125 M | no disponible (base: 512) | QA extractivo | CC BY 4.0 | ONNX |
| deepset/roberta-base-squad2 | ~125 M | 512 | QA extractivo | CC BY 4.0 | safetensors / PyTorch |
| deepset/bert-base-cased-squad2 | ~110 M | 512 | QA extractivo | CC BY 4.0 | safetensors / PyTorch |
| distilbert-base-cased-distilled-squad | ~66 M | 512 | QA extractivo | Apache 2.0 | safetensors / PyTorch |

La diferencia principal frente al modelo original es el formato (ONNX frente a PyTorch), con pesos idénticos. Frente a DistilBERT, RoBERTa-base ofrece mayor capacidad a costa de más parámetros y algo más de latencia en CPU.

## Limitaciones y advertencias

- Solo responde extrayendo texto del contexto proporcionado; no genera respuestas nuevas.
- Riesgo de span incorrecto si el contexto es ambiguo o la pregunta requiere razonamiento multi-paso.
- Idiomas: no se confirma soporte multilingüe; el modelo base está orientado a inglés.
- Ventana de contexto limitada (512 tokens en el modelo base); contextos largos deben dividirse.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar a deepset y a Recallic según los términos.
- Repositorio con 0 descargas y 0 likes: poca validación comunitaria; conviene verificar el artefacto antes de usarlo en producción.
- La paridad reportada se limita a la decisión respuesta/declive en 400 pares; no se documenta paridad en los spans exactos.
- No apto para tareas generativas, agentes ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Recallic/roberta-base-squad2-onnx
- Modelo base: https://huggingface.co/deepset/roberta-base-squad2
- Recallic: https://www.recallic.com
- Hugging Face Optimum (herramienta de exportación): https://huggingface.co/docs/optimum
- Dataset SQuAD 2.0: https://rajpurkar.github.io/SQuAD-explorer/
