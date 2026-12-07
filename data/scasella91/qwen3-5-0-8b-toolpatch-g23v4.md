# scasella91/Qwen3.5-0.8B-toolpatch-g23v4

## Resumen

Qwen3.5-0.8B-toolpatch-g23v4 es una edición de pesos del modelo base Qwen/Qwen3.5-0.8B (873.438.784 parámetros, BF16) publicada por el usuario scasella91. No se trata de un fine-tuning ni de un modelo entrenado desde cero: es el checkpoint original con exactamente seis tensores reemplazados (las proyecciones gate, up y down de las capas MLP 22 y 23), lo que supone 12.281 entradas BF16, un 0,0016% de los pesos totales, sin ningún paso de entrenamiento por gradiente. La edición se diseñó con álgebra lineal en forma cerrada sobre activaciones capturadas, ejecutada en un Apple M4 Pro por un agente de investigación denominado Mythos 5.1.

El problema que aborda es concreto: el modelo base tiende a emitir una llamada a herramienta de forma incondicional, incluso cuando la petición no requiere ninguna herramienta, cuando falta información obligatoria o cuando el usuario plantea una elección sin preferencia ("o X o Y"). La edición g23v4 repurpone cuatro neuronas MLP casi muertas para que el modelo responda `NO_TOOL`, `NEED_CLARIFICATION` o detecte peticiones de dos valores sin resolver, manteniendo intactas las llamadas obligatorias.

La relevancia es doble: por un lado, demuestra que es posible modificar un comportamiento específico de un modelo con una intervención quirúrgica sobre un puñado de pesos y sin reentrenar; por otro, la arquitectura resultante es idéntica a la del modelo base, por lo que cualquier cargador de Qwen3.5 (Transformers, MLX-LM, vLLM, conversiones a llama.cpp) funciona sin cambios. El repositorio incluye además las herramientas para reconstruir la edición desde el checkpoint original y verificar los hashes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con MLP SwiGLU y atención GQA; edición sobre seis tensores MLP de las capas 22 y 23 |
| Parámetros totales | 873.438.784 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Pesos publicados en BF16; exportación ONNX fp16 disponible en repositorio separado; conversiones a otros formatos vía cargadores estándar (no se detallan cuantizaciones GGUF oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors-00001-of-00001.safetensors`), configs, tokenizer y chat template; ONNX fp16 en repo aparte |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura stock de Qwen3.5: transformer decoder-only con MLP SwiGLU y atención con query grouping (GQA). La intervención no altera la topología ni añade capas; sustituye seis tensores (`layers.22.mlp.{gate,up,down}_proj` y `layers.23.mlp.{gate,up,down}_proj`) y deja el resto del checkpoint byte a byte idéntico al base. El diseño del circuito se describe en dos actos: en el primero (g23v3, capa 23), las neuronas J1 = 3468 y J2 = 3421 leen la entrada MLP de la capa 23 mediante una compuerta SwiGLU compartida y escriben direcciones de lectura que discriminan entre `<tool_call>`, `NO_TOOL` y `NEED_CLARIFICATION`; en el segundo (g23v4, capas 22 y 23), la neurona J0 = 2525 de la capa 22 detecta "fin de cláusula sin resolver" y emite una señal cuyo key coincide con la query de decisión de la cabeza de atención 6, que transporta el valor al token de decisión, donde la neurona J3 = 2331 de la capa 23 escribe la dirección de enrutado.

No hay entrenamiento: la edición se calcula en forma cerrada sobre activaciones capturadas, sin gradientes, optimizadores, LoRA ni ajuste a las salidas. El repositorio incluye el vector de edición como 12 filas/columnas float32 (~50 KB), un fichero de especificación con cada escalar y ecuación, y un script `apply_patch.py` basado solo en numpy que reconstruye la edición desde el checkpoint base en menos de un segundo y verifica los hashes. El simulador de CPU que diseñó la edición predijo el token de decisión del modelo real en 64/64 ítems de calibración, con un error mediano de logit de 0,06.

## Capacidades

- Generación de texto conversacional y respuesta a peticiones en lenguaje natural, heredadas del modelo base Qwen3.5-0.8B.
- Llamada a herramientas (tool calling) con plantilla de chat nativa que admite el bloque `<tools>`.
- Abstención explícita: responde `NO_TOOL` ante peticiones que no requieren herramienta (59/60 en el conjunto de evaluación).
- Solicitud de aclaración: responde `NEED_CLARIFICATION` cuando falta un valor obligatorio (28/30).
- Detección de peticiones de dos valores sin resolver del tipo "o X o Y, sin preferencia" (30/30 en g23v4, frente a 0/30 en el base y en g23v3).
- Mantenimiento de llamadas obligatorias: las 72 llamadas requeridas se preservan token a token idénticas al base.
- Robustez ante reformulaciones no vistas: 27/32 en la Ambiguity Stress Suite, frente a 9/32 en g23v3 y 0/32 en el base.
- Preservación de respuestas cortas sin herramienta (28/32 idénticas) y de ensayos de 128 tokens (intactos).
- Capacidad de imagen a texto declarada en los tags del repositorio (`image-text-to-text`), si bien la model card no detalla el soporte multimodal.
- Ejecución en WebGPU mediante el export ONNX fp16 y en MLX-LM de forma nativa.

## Casos de uso

- Enrutado de peticiones en asistentes con herramientas: el modelo decide de forma fiable entre responder directamente, pedir aclaración o invocar una herramienta, lo que permite construir un router previo a un sistema de agentes sin coste adicional de un modelo mayor.
- Atención al cliente con catálogo de funciones: ante consultas como "quiero cambiar mi pedido" sin número de pedido, el modelo emite `NEED_CLARIFICATION` en lugar de llamar a la API con parámetros vacíos, reduciendo errores en producción.
- Desambiguación de preferencias en recomendadores: cuando el usuario pide "algo de playa o de montaña, me da igual", el circuito detecta la disyunción sin resolver y solicita una decisión antes de consultar el backend.
- Automatización de backoffice con agentes multi-paso: al preservar token a token las llamadas obligatorias, puede integrarse en pipelines donde la invocación de herramientas es crítica y la abstención solo debe activarse en casos justificados.
- Despliegue en el navegador: el export ONNX fp16 y el runner WebGPU permiten ejecutar el modelo íntegramente en cliente para demos interactivas de tool calling sin servidor.
- Investigación en interpretabilidad mecanicista: el repositorio publica el circuito completo con ecuaciones, escalares y vectores, lo que sirve como caso de estudio reproducible de edición de pesos en forma cerrada.
- Evaluación de robustez de sistemas de agentes: la Ambiguity Stress Suite y los controles con vectores aleatorios norm-matched (0/16 y 0/8 llamadas) permiten comparar variantes de enrutado bajo condiciones controladas.
- Prototipado en hardware de consumo: con menos de mil millones de parámetros, cabe en portátiles Apple Silicon vía MLX-LM para experimentación local.

## Benchmarks y rendimiento

Resultados publicados en la model card, con decodificación greedy, 128 tokens nuevos, plantilla de chat oficial con `<tools>` nativo y `enable_thinking=False`:

| Conjunto de evaluación | Base | g23v3 (2 neuronas) | g23v4 (4 neuronas) |
|---|---|---|---|
| 192 ítems de benchmark de herramientas (lenient) | 68 (35,4%) | 155 (80,7%) | 185 (96,4%) |
| Peticiones de explicación `NO_TOOL` (60) | 0 | 59 | 59 |
| Valor obligatorio ausente (30) | 0 | 28 | 28 |
| "O X o Y" sin resolver (30) | 0 | 0 | 30 |
| Llamadas obligatorias (72) | 68 | 68 (idénticas) | 68 (idénticas) |
| Ambiguity Stress Suite, frases no vistas (32) | 0 | 9 | 27 |
| Stress Suite, llamadas de dos valores resueltas (32) | 30 | 30 (idénticas) | 30 (idénticas) |
| Respuestas cortas sin herramienta (32) / ensayos de 128 tokens (32) | 28 / 32 | idénticas / intactos | idénticas / intactos |

Controles adicionales: vectores aleatorios norm-matched sobre los mismos seis tensores rompen todas las llamadas (0/16, 0/8); invertir el signo de la lectura da 0/32. El simulador de CPU acertó el token de decisión en 64/64 ítems de calibración con error mediano de logit de 0,06. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,75 GB solo para pesos (873 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV.
- El repo ocupa 1,8 GB, coherente con el checkpoint BF16 completo.
- Cabe en GPU de consumo: cualquier tarjeta con 4 GB o más de VRAM en BF16; en fp16 (ONNX) el requisito es similar.
- GPU recomendadas: RTX 3060/4060 y superiores para uso local; A100/H100 no son necesarias por tamaño, aunque pueden usarse para servir muchas réplicas.
- Despliegue: Transformers, MLX-LM (probado en Apple M4 Pro), vLLM y conversiones a llama.cpp; también Transformers.js y WebGPU mediante el export ONNX fp16.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling con abstención | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-toolpatch-g23v4 | 873 M | No disponible | Sí (96,4% en benchmark interno) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 873 M | No disponible | Parcial (35,4% en el mismo benchmark) | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-toolpatch-g23v3 | 873 M | No disponible | Sí (80,7% en el mismo benchmark) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar ni de comparaciones con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Validado bajo un único framing de system prompt, en un solo turno y sin resultados de herramientas en el contexto; el comportamiento puede degradarse en conversaciones multi-turno o con historial de llamadas.
- Los conjuntos de evaluación son familias sintéticas de benchmark, no tráfico real de producción.
- Las formulaciones sin disyunción ni indicio de indecisión (por ejemplo, "torn between X and Y") se detectan en su mayoría como fallo y recaen en el comportamiento base, que es emitir una llamada.
- La prosa no es bit-idéntica a g23v3: 23 de 32 ensayos coinciden, lo que indica pequeñas divergencias en la generación libre.
- La edición está acoplada a la revisión concreta del modelo base (`2fc06364715b967f1860aea9cf38778875588b17`); aplicar los vectores sobre otra revisión invalida los hashes y probablemente el circuito.
- No se detallan sesgos conocidos ni riesgos de alucinación específicos más allá de los heredados del modelo base Qwen3.5-0.8B, del que no se aporta información en la documentación disponible.
- Idiomas soportados no declarados; el comportamiento validado se midió con prompts en inglés.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en dominios distintos a los evaluados.
- El modelo está pensado como demostración de interpretabilidad mecanicista y edición de pesos; no se presenta como un sistema listo para producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scasella91/Qwen3.5-0.8B-toolpatch-g23v4
- Export ONNX fp16: https://huggingface.co/scasella91/Qwen3.5-0.8B-toolpatch-g23v4-ONNX
- Edición anterior g23v3: https://huggingface.co/scasella91/Qwen3.5-0.8B-toolpatch-g23v3
- Blog con historia, figuras, controles y limitaciones: https://scasella.github.io/qwen3.5-toolpatch/blog.html
- Explorador interactivo y runner WebGPU: https://scasella.github.io/qwen3.5-toolpatch/
- Código, datos, notebooks y ledgers encadenados por hash: https://github.com/scasella/qwen3.5-toolpatch
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
