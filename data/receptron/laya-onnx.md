# receptron/laya-onnx

## Resumen

Laya ONNX es la exportación al formato ONNX del modelo `convaiinnovations/laya`, un encoder ModernBERT-large con una cabeza de decisión específica desarrollada por Convai Innovations. No se trata de un modelo generativo al uso, sino de un "decision model" etiquetado como *system-one*: recibe un contexto de conversación y un conjunto de opciones marcadas, y devuelve logits por opción y una probabilidad de acción. El paquete lo publica receptron para su consumo desde Node.js y TypeScript mediante el paquete npm `@receptron/laya`, o directamente con ONNX Runtime.

El interés práctico está en que traslada un modelo de decisión conversacional de 421M parámetros (checkpoint en inglés) a un único grafo ONNX con pesos fp32, con una diferencia máxima de logits frente a la referencia en PyTorch de aproximadamente 1e-5. Esto permite integrar la toma de decisiones en aplicaciones JavaScript sin depender de Python ni de un servidor de inferencia adicional.

La licencia de los pesos es Apache 2.0 (propiedad de Convai Innovations) y el código de exportación es MIT. El repositorio ocupa 1,7 GB y no registra descargas en el momento de la consulta, aunque cuenta con 5 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder) + cabeza de decisión de Laya |
| Parametros totales | 421M (checkpoint en inglés) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el config expone `max_len` y `head_max_len`, sin valores publicados) |
| Tipos de cuantizacion | fp32 (único peso publicado en el repo) |
| Idiomas soportados | inglés (checkpoint en inglés); resto no disponible |
| Licencia | Apache 2.0 (pesos); MIT (código de exportación) |
| Formato de pesos | ONNX (`laya.onnx` + `laya.onnx.data`), tokenizer incluido en `tokenizer/` |

## Arquitectura y entrenamiento

El modelo base es un encoder ModernBERT-large con una cabeza de decisión propia de Laya. La exportación mantiene dos salidas: `logits` de forma [B,K] en float32, sin calibrar, con las posiciones enmascaradas fijadas a -1e4, y `act_probs` de forma [B,2] en float32. Las entradas son `input_ids` [B,L] int64, `attention_mask` [B,L] int64, `marker_pos` [B,K] int64, `marker_mask` [B,K] bool y `qtype` [B] int64, lo que refleja un esquema de decisión sobre K opciones marcadas en el contexto más una decisión binaria de actuar o no.

El bundle incluye `laya_config.json` con `max_len`, `head_max_len` y las temperaturas por cardinalidad extraídas de `rl_agent_config.json`, lo que sugiere un ajuste mediante aprendizaje por refuerzo sobre un agente de decisión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO más allá de esa referencia al config de RL. La exportación se generó con `export/export_onnx.py` del repositorio de receptron y la fidelidad numérica frente a PyTorch es de aproximadamente 1e-5 en el logit máximo.

## Capacidades

- Decisión sobre opciones: dado un contexto y K marcadores, produce logits por opción y una probabilidad de acción binaria.
- Modelo *system-one*: pensado para decisiones rápidas de un solo paso, no para razonamiento multi-paso.
- Integración en JavaScript/TypeScript mediante el paquete npm `@receptron/laya`, que descarga el bundle en el primer uso.
- Ejecución directa con ONNX Runtime en otros entornos.
- Tokenizer incluido en el repositorio, por lo que no requiere dependencias externas de tokenización.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el checkpoint publicado es en inglés.

## Casos de uso

- Enrutado de intenciones en asistentes conversacionales: el modelo recibe el historial y un conjunto de intenciones marcadas y devuelve la probabilidad de cada una, lo que permite seleccionar la rama de diálogo sin un clasificador adicional entrenado a medida.
- Decisión de actuar o responder en agentes conversacionales: la salida `act_probs` [B,2] permite decidir si el agente debe intervenir o mantenerse a la espera, útil en sistemas de atención con turnos supervisados.
- Selección de herramientas en pipelines de agentes: con las herramientas candidatas marcadas en el contexto, los logits por opción ordenan qué herramienta invocar antes de ejecutar la llamada real.
- Moderación y triaje de conversaciones: clasificación de mensajes entrantes contra un conjunto de categorías marcadas para derivar a revisión humana o respuesta automática.
- Integración en backend Node.js: al ser un grafo ONNX consumible desde `@receptron/laya`, se puede desplegar dentro de una API Express o Fastify sin servicio Python separado, manteniendo la lógica de decisión en el mismo proceso.
- Prototipado rápido en TypeScript: el paquete descarga el bundle en el primer uso, lo que permite validar flujos de decisión en local antes de invertir en un despliegue dedicado.
- Evaluación comparativa de políticas de decisión: las temperaturas por cardinalidad incluidas en el config permiten reproducir el muestreo del agente original al comparar variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos fp32 de 421M parámetros ocupan aproximadamente 1,7 GB, que es también el tamaño del repositorio; el pico de memoria en inferencia añade el grafo y las activaciones, por lo que conviene reservar del orden de 2 a 3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060 o superior es suficiente para el checkpoint fp32.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, JavaScript), el paquete npm `@receptron/laya` para Node.js y TypeScript, o cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Laya ONNX (este) | 421M | no disponible | Decisión conversacional | Apache 2.0 | ONNX |
| convaiinnovations/laya | 421M | no disponible | Decisión conversacional | Apache 2.0 | PyTorch |
| ModernBERT-large | no disponible | no disponible | Encoder de propósito general | no disponible | safetensors |

La comparación con alternativas de la misma categoría (clasificadores de intención o modelos de decisión conversacional) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint exportado es en inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Los logits se publican sin calibrar; cualquier umbral de decisión debe ajustarse sobre datos propios.
- Es un modelo *system-one* de decisión de un solo paso: no debe emplearse como generador de texto ni para razonamiento multi-paso.
- No se han publicado benchmarks, por lo que no hay evidencia pública de calidad frente a alternativas.
- El repositorio no registra descargas y tiene pocos likes, lo que limita la validación comunitaria.
- Los pesos son de Convai Innovations bajo Apache 2.0, mientras que el código de exportación es MIT; conviene revisar ambas licencias antes de un uso comercial.
- Riesgo de sesgo y alucinación: no disponible en la información proporcionada, aunque al tratarse de un clasificador el riesgo se manifiesta como decisiones erróneas más que como texto inventado.
- El esquema de entradas exige construir `marker_pos`, `marker_mask` y `qtype` correctamente; un marcado incorrecto de las opciones degrada la salida sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/receptron/laya-onnx
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Repositorio de exportación: https://github.com/receptron/laya
- Script de exportación: https://github.com/receptron/laya/blob/main/export/export_onnx.py
- Paquete npm: https://www.npmjs.com/package/@receptron/laya
