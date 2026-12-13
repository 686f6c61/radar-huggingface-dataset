# tjarvis91/qovaryx-3b-scratch-base

## Resumen

Qovaryx 3B scratch base es un checkpoint de investigación publicado por Thomas D. Jarvis (JE Horizon LLC) bajo el identificador `tjarvis91/qovaryx-3b-scratch-base`. No es un modelo entrenado: se trata de un sustrato de pesos inicializados aleatoriamente (semilla 17) con arquitectura decoder-only propietaria denominada `FinanceDecoder`, pensado como punto de partida para experimentos de preentrenamiento desde cero. El autor lo declara explícitamente como no apto para inferencia útil hasta que se entrene.

El modelo emplea una configuración de anchura 2944, 32 capas de decoder, 16 cabezas de atención, anchura feed-forward de 7680 y un vocabulario de 32.000 tokens, con una longitud máxima de secuencia configurada de 4096 tokens. El repositorio incluye `pytorch_model.pt`, `config.json` y `tokenizer.json`, pero no incorpora el código fuente de las clases `FinanceDecoder` y `DecoderConfig` necesarias para cargarlo, por lo que su uso requiere obtener e inspeccionar el paquete `bleeding_edge.model.decoder` por separado.

Su relevancia es acotada y de carácter metodológico: sirve como plantilla reproducible para quienes quieran entrenar un transformer decoder-only de ~3B parámetros con un tokenizador y una configuración dadas. No debe confundirse con el producto comercial Qovaryx 3.1.22.0 (un rebalanceador determinista de carteras ETF, no basado en IA) ni con los checkpoints especialistas entrenados de la familia Qovaryx, que son artefactos distintos con sus propias dependencias y evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FinanceDecoder (decoder-only transformer, implementación propietaria) |
| Parametros totales | no disponible (etiqueta de familia "3B"; no confirmado como recuento medido) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (máximo configurado) |
| Tipos de cuantizacion | no disponible (solo se publica `pytorch_model.pt` en precisión completa; no hay GGUF ni safetensors en esta versión) |
| Idiomas soportados | en (inglés, según metadatos; sin entrenamiento efectivo) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), más `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura `FinanceDecoder` es un transformer decoder-only con anchura 2944, 32 capas, 16 cabezas de atención y feed-forward de 7680, sobre un vocabulario de 32.000 tokens y una secuencia máxima configurada de 4096. La configuración registra inicialización aleatoria con semilla 17. La model card advierte que los mecanismos opcionales de la arquitectura requieren código, configuración y entrenamiento compatibles, y que su mera presencia no implica rendimiento aprendido.

No se ha realizado entrenamiento: no hay datos de preentrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO que reportar. El autor elimina explícitamente cualquier afirmación histórica sobre "cognición de frontera", ajuste general a hardware o calidad de backends opcionales. La carga del checkpoint requiere las clases `FinanceDecoder` y `DecoderConfig` del paquete `bleeding_edge.model.decoder`, que no se distribuyen en este repositorio; además, esta versión no incluye los ficheros wrapper de Transformers que sí acompañan a las tres variantes scratch-base menores.

## Capacidades

- Generación de texto: no operativa. Los pesos aleatorios no producen salida lingüísticamente coherente sin entrenamiento previo.
- Razonamiento, código, matemáticas y visión: no disponibles; el modelo no ha sido entrenado ni evaluado en ninguna de estas tareas.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no disponibles (metadatos declaran solo inglés).
- Capacidad especial: ninguna verificada. El valor del artefacto es como sustrato de preentrenamiento reproducible, no como modelo funcional.

## Casos de uso

- Reproducción de experimentos de preentrenamiento: partir de una configuración y tokenizador fijos para estudiar curvas de pérdida y estabilidad del entrenamiento en un decoder de ~3B, controlando la semilla de inicialización (17).
- Investigación sobre inicialización: comparar estrategias de inicialización de pesos manteniendo constante la arquitectura y el vocabulario.
- Desarrollo de pipelines de tokenización: usar el `tokenizer.json` de 32.000 tokens para validar flujos de preprocesado antes de lanzar un entrenamiento costoso.
- Docencia y formación: ilustrar la diferencia entre un checkpoint aleatorio y un modelo entrenado, y el flujo completo de configuración, carga y entrenamiento.
- Pruebas de infraestructura: validar el aprovisionamiento de GPUs, el guardado de checkpoints y la orquestación de jobs de entrenamiento con un modelo de tamaño representativo antes de escalar.
- Base para especializaciones posteriores: servir de punto de partida declarado para los checkpoints especialistas Q-*, siempre que se documente la cadena de entrenamiento (el autor advierte que este repositorio no es evidencia de que un especialista concreto derive de estos pesos exactos).
- Auditoría de linaje de modelos: examinar la configuración y las dependencias de un artefacto de investigación publicado con metadatos explícitos.

## Benchmarks y rendimiento

El model-index oficial declara una entrada (`qovaryx-3b-scratch-base`) con lista de resultados vacía. El autor indica `n = 0` evaluaciones de tarea y que no aplica intervalo de confianza a pesos sin entrenar.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Evaluaciones de tarea | 0 (declarado por el autor) |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en sentido estricto (pesos sin entrenar). Como referencia de tamaño, un decoder de ~3B parámetros en FP32 ocupa del orden de 12 GB solo en pesos; en FP16/BF16, unos 6 GB, más estados de activación y caché KV para 4096 tokens.
- GPU recomendadas para entrenamiento: A100 (40/80 GB) o H100 para preentrenamiento con batches razonables; GPUs consumer de 24 GB (RTX 4090) solo viables con batch pequeño, gradient checkpointing y precisión mixta.
- Cabe en GPU consumer: sí para carga e inferencia de prueba en FP16 si se dispone de ~8-10 GB de VRAM; el entrenamiento completo requiere más memoria o técnicas de ahorro.
- Opciones de despliegue: no hay soporte directo en vLLM, llama.cpp, Ollama ni TGI para este formato; la carga requiere el paquete Python `bleeding_edge.model.decoder`. La versión v2 del repositorio sí ofrece carga con Transformers estándar y safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Formato |
|---|---|---|---|---|---|
| qovaryx-3b-scratch-base | ~3B (etiqueta de familia) | 4096 | Pesos aleatorios, sin entrenar | Apache-2.0 | PyTorch `.pt` |
| qovaryx-3b-scratch-base-v2 | ~3B (etiqueta de familia) | no disponible | Pesos aleatorios, sin entrenar | Apache-2.0 (según metadatos) | safetensors, Transformers |
| qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental | ~1B | no disponible | Pesos aleatorios, experimental | no disponible | no disponible |
| Decoder-only ~3B entrenados (p. ej. familias abiertas tipo Llama/Phi) | ~1-4B | 4K-128K según variante | Entrenados y evaluados | varía | safetensors, GGUF |

La comparación con modelos entrenados de tamaño similar no es significativa en rendimiento porque este artefacto no ha sido entrenado; la única comparación válida es con otras variantes scratch-base de la propia familia Qovaryx.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no produce lenguaje coherente ni sirve para ninguna tarea downstream sin entrenamiento previo.
- Sin evaluaciones: `n = 0` tareas evaluadas; cualquier cifra de rendimiento atribuida a este checkpoint sería inventada.
- Dependencia de código no incluido: requiere las clases `FinanceDecoder` y `DecoderConfig` de `bleeding_edge.model.decoder`, ausentes del repositorio; el binario Q-Office-Suite no proporciona ese paquete Python.
- Sin wrapper de Transformers en esta versión: la carga estándar no está soportada; la v2 sí la ofrece.
- Incompatibilidad entre versiones: v2 no es compatible a nivel de checkpoint con v1.
- Riesgo de confusión de marca: el autor separa explícitamente este artefacto del producto Qovaryx 3.1.22.0 (rebalanceador ETF determinista) y advierte que un clasificador entrenado sobre esta arquitectura no constituye una señal de trading.
- Idiomas: solo inglés declarado; sin capacidades multilingües verificadas.
- Licencia: Apache-2.0 permite uso comercial del artefacto, pero deben revisarse por separado el código y los datos de terceros que se utilicen en el entrenamiento.
- Contexto: 4096 tokens configurados; no se ha validado el comportamiento en secuencias largas al no haber entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base
- Revisión archivada: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base/tree/a30616978d5cc9ea0aa834b51357873f0d23516e
- v2 scratch base: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base-v2
- v3 experimental (1B): https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental
- Notas de la familia scratch-base: https://jehorizon.com/research/qovaryx-scratch-bases/
- Papers de investigación: https://jehorizon.com/research/
- Repositorio GitHub de resúmenes: https://github.com/jarvist0254/research
- Notas públicas de investigación: https://github.com/thron-j/qovaryx-ai-research
- Colección en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Registro de estado: https://jehorizon.com/status/
- Producto Qovaryx ETF: https://jehorizon.com/qovaryx/
- Metodología del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Umbral de preparación para trading: https://jehorizon.com/research/trading-readiness-bar/
- Información corporativa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
