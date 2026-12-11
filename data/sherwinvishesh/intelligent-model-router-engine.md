# sherwinvishesh/intelligent-model-router-engine

## Resumen

IMR-MODEL (Intelligent Model Router Engine) es un modelo de clasificación de texto desarrollado por sherwinvishesh que actúa como motor de puntuación para un enrutador de modelos LLM. Dado un prompt destinado a un modelo de IA, devuelve simultáneamente su tipo (entre 24 categorías, como conversación, depuración, generación de código o uso de herramientas de agente) y una puntuación de complejidad continua entre 0 y 1. Un arnés de enrutamiento puede usar ambas señales para dirigir cada petición al modelo más adecuado: uno barato para una errata, el más potente para una pregunta de diseño compleja.

El modelo es un fine-tuning de convaiinnovations/laya, que a su vez se basa en la arquitectura ModernBERT-large con una ventana de 512 tokens. Cuenta con 421 millones de parámetros y se distribuye en formato safetensors con licencia Apache 2.0. Su relevancia radica en que permite puntuar prompts localmente, sin enviar el texto a un servicio externo, lo que facilita el enrutamiento consciente del coste y la privacidad en pipelines de agentes.

La propuesta encaja en el ecosistema del paquete `imr` (intelligent-model-router), disponible en PyPI, que emplea este modelo para dirigir peticiones hacia modelos como Haiku, Sonnet, Opus o Fable. El modelo se entrenó con etiquetas generadas por dos jueces automáticos y se evaluó sobre 1.647 prompts de test reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large, base convaiinnovations/laya) |
| Parametros totales | 421.293.830 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria laya) |

## Arquitectura y entrenamiento

El modelo parte de convaiinnovations/laya, un fine-tuning de ModernBERT-large, un encoder transformer con atención bidireccional y ventana de 512 tokens. Sobre esa base se realizó un ajuste adicional para dos tareas simultáneas: clasificación del prompt en 24 tipos y regresión de una puntuación de complejidad. La salida de complejidad se genera en una escala bruta que después se reescala mediante `output_map.json` para distribuirla de forma uniforme entre 0 y 1 sobre una mezcla equilibrada de prompts, sin alterar el orden relativo de dificultad.

El etiquetado de entrenamiento proviene de dos jueces automáticos que anotan tipo y complejidad; ambos jueces coinciden entre sí con una correlación de orden de 0,893. El modelo alcanza una correlación de orden de 0,906 con las etiquetas combinadas, es decir, reproduce el orden de los jueces casi tan bien como un juez reproduce al otro. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, aunque el dataset de entrenamiento y las etiquetas están publicados en Hugging Face. Para prompts que exceden la ventana, la model card recomienda truncar conservando el inicio y el final, tal como se hizo durante el entrenamiento (archivos `truncation.json` y `imr_training/model/truncate.py`).

## Capacidades

- Clasificación de prompts en 24 tipos distintos (conversación, depuración, generación de código, resumen, traducción, conocimiento general, uso de herramientas de agente, lógica de backend, creatividad, entre otros).
- Puntuación de complejidad continua entre 0 y 1, calibrada para distribuirse de forma uniforme sobre una mezcla equilibrada de prompts.
- Confianza calibrada por tipo (`answer_confidence`), útil para umbrales de decisión en el enrutador.
- Ejecución local en CPU o GPU: los prompts no salen de la máquina para ser puntuados.
- Integración con el paquete `imr` para enrutar peticiones hacia modelos Haiku, Sonnet, Opus o Fable.
- Compatibilidad con Claude Code, herramientas que hablan la API de OpenAI, utilidades de línea de comandos y uso desde Python.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un clasificador y regresor de prompts.
- Multilingüe limitado: solo inglés.

## Casos de uso

- Enrutamiento de coste en producción: el modelo puntúa cada prompt entrante y el arnés lo dirige a un modelo barato (Haiku) si la complejidad es baja o a uno potente (Opus) si es alta, reduciendo el gasto sin degradar la calidad en tareas triviales.
- Agentes de código con Claude Code: integrado vía `imr claude`, clasifica cada instrucción del desarrollador y selecciona el modelo adecuado para tareas como corregir una errata frente a rediseñar un módulo.
- Pasarela compatible con la API de OpenAI: al puntuar localmente antes de reenviar la petición, permite aplicar políticas de enrutamiento en herramientas existentes sin modificar el cliente.
- Clasificación y priorización de tickets de soporte: el tipo detectado (depuración, conversación, conocimiento general) y la complejidad permiten asignar automáticamente el ticket a un nivel de modelo o a un equipo humano.
- Control de privacidad en pipelines sensibles: al ejecutarse en CPU o GPU local, los prompts se puntúan sin enviarse a terceros, lo que facilita el cumplimiento en entornos con requisitos de confidencialidad.
- Análisis de carga y planificación de capacidad: la distribución de complejidad de los prompts permite estimar qué proporción del tráfico requiere modelos caros y dimensionar el presupuesto de inferencia.
- Filtrado previo en sistemas de agentes: detectar prompts triviales (saludos, confirmaciones) y resolverlos con reglas o modelos ligeros antes de invocar el modelo principal.

## Benchmarks y rendimiento

Evaluación sobre 1.647 prompts de test reservados:

| Metrica | IMR-MODEL | Mejor baseline simple |
|---|---:|---:|
| Correlacion de orden de complejidad | 0,906 | 0,805 (tfidf_ridge, alpha=1.0) |
| Error medio de complejidad (0 a 1) | 0,094 | 0,140 |
| Precision de tipo (24 tipos) | 90,9% | 82,8% (tfidf_logreg, C=16.0) |

La concordancia entre los dos jueces que generaron las etiquetas es de 0,893, ligeramente por debajo de la correlación del modelo con las etiquetas combinadas (0,906). En el conjunto de ejemplos ordenados manualmente por dificultad antes del entrenamiento, el orden del modelo coincide con el humano con una correlación de orden de 0,99.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 421 millones de parámetros, la inferencia en fp32 requiere aproximadamente 1,7 GB de pesos; en fp16, alrededor de 0,85 GB, más memoria para activaciones y lote.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre, como RTX 3060, RTX 4090, A100 o H100; no requiere hardware de gama alta.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas, e incluso puede ejecutarse en CPU.
- Opciones de despliegue: la librería `laya` (versión 0.5.4 o superior) es la vía documentada; el paquete `imr` orquesta el enrutamiento. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IMR-MODEL | 421 M | 512 tokens | Clasificacion de tipo y complejidad de prompts | Apache 2.0 | Hugging Face, PyPI (imr) |
| convaiinnovations/laya (base) | ModernBERT-large | 512 tokens | Modelo base de la familia laya | No disponible | Hugging Face |
| Baselines tf-idf (ridge/logreg) | No aplica | No aplica | Clasificacion y regresion con bolsa de palabras | No aplica | Implementacion propia |

No se dispone de datos publicados sobre otros enrutadores de prompts comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; los prompts en otros idiomas pueden clasificarse de forma incorrecta.
- Ventana de contexto de 512 tokens: los prompts largos deben truncarse conservando inicio y final, lo que puede perder información intermedia.
- Es un clasificador, no un generador: no produce respuestas, no soporta tool calling ni razonamiento multi-paso.
- Las etiquetas de entrenamiento provienen de dos jueces automáticos, no de anotación humana directa; los sesgos de esos jueces pueden propagarse al modelo.
- La puntuación de complejidad solo tiene sentido tras aplicar `output_map.json`; usarla en bruto sin reescalar produce valores no calibrados.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en prompts ambiguos o fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, sin restricciones adicionales conocidas.
- Para producción, conviene monitorizar la confianza por tipo y establecer umbrales de fallback cuando la confianza sea baja.
- El proyecto tiene muy poca tracción (2 descargas, 0 likes en el momento de la consulta), por lo que la madurez y el mantenimiento a largo plazo no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sherwinvishesh/intelligent-model-router-engine
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Dataset y etiquetas: https://huggingface.co/datasets/sherwinvishesh/intelligent-model-router-dataset
- Codigo en GitHub: https://github.com/sherwinvishesh/Intelligent-Model-Router
- Sitio web: https://sherwinvishesh.github.io/Intelligent-Model-Router/
- Paquete en PyPI: https://pypi.org/project/intelligent-model-router/
