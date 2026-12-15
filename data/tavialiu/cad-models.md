# tavialiu/CAD-models

## Resumen

CAD-models es un conjunto de checkpoints de clasificacion de texto publicados por el autor tavialiu (Liu, Ma y Vorobeychik) como parte del trabajo "Robust Context-Aware Detection of Malicious Instructions in Text" (arXiv:2608.05430). El modelo aborda la deteccion de inyeccion de prompts, tanto directa como indirecta, en el contexto de seguridad de agentes LLM, y se evalua sobre el benchmark AgentDojo. No es un modelo generativo: es una cabeza clasificadora que opera sobre embeddings congelados del encoder jina-embeddings-v3.

Tecnicamente, cada checkpoint es un perceptron multicapa a nivel de frase con arquitectura 2048 -> 256 -> 128 -> 2, entrenado sobre el dataset tavialiu/CAD-data (24.665 filas originales de entrenamiento). El repositorio incluye un clasificador base (`classifier_fullcad.pt`) y variantes con entrenamiento adversarial en espacio de caracteristicas y mediante parafraseo generado por LLM, parametrizadas por un factor alpha que controla la proporcion de filas adversariales anadidas. El tamano total del repositorio es de 0,1 GB y la licencia es MIT.

Su relevancia actual radica en que la inyeccion indirecta de prompts es una de las principales superficies de ataque en sistemas de agentes que consumen contenido externo (correo, paginas web, documentos). CAD propone una defensa ligera y desacoplada del LLM objetivo, que puede desplegarse como filtro previo sin necesidad de reentrenar el modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de clasificacion a nivel de frase (2048 -> 256 -> 128 -> 2) sobre embeddings congelados de jina-embeddings-v3 |
| Parametros totales | No disponible (cabeza MLP de ~0,6 M de parametros estimados a partir de las dimensiones; el encoder no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del encoder jina-embeddings-v3, no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (la del encoder jina-embeddings-v3 es independiente y aplica la suya) |
| Formato de pesos | PyTorch `.pt` (checkpoints con `model_state_dict`, `input_dim`, `d_hid`, `dropout`, `best_threshold`) |

## Arquitectura y entrenamiento

CAD no es un transformer completo, sino una cabeza clasificadora MLP de tres capas (2048 -> 256 -> 128 -> 2) que toma como entrada embeddings de frase producidos por el encoder congelado `jinaai/jina-embeddings-v3`. El encoder no se distribuye en este repositorio; el usuario debe obtenerlo por separado y respetar su licencia. La cabeza produce una clasificacion binaria a nivel de frase, con un umbral (`best_threshold`) almacenado en cada checkpoint.

El entrenamiento parte de `classifier_fullcad.pt`, ajustado sobre `training_data_original` (24.665 filas). A partir de ese checkpoint se generan variantes con entrenamiento adversarial: (1) perturbaciones en el espacio de caracteristicas, con alpha en {0.001, 0.0025, 0.005, 0.01, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8}; y (2) parafraseo adversarial generado por LLM, con alpha en {0.001, 0.0025, 0.005, 0.01, 0.05, 0.1, 0.2, 0.3, 0.4}. En ambos casos, alpha representa el numero de filas adversariales anadidas dividido entre el numero de filas originales de entrenamiento (24.665). Las cabezas adversariales almacenan su configuracion bajo `nested_alpha_training`. No se menciona en la informacion disponible el uso de RLHF, DPO ni datos de entrenamiento adicionales mas alla de los descritos.

## Capacidades

- Clasificacion binaria a nivel de frase para deteccion de inyeccion de prompts directa e indirecta.
- Deteccion context-aware: la representacion combina la consulta (query) y el contexto, segun se describe en el paper.
- Integracion en pipelines de seguridad de agentes LLM como filtro previo o posterior a la lectura de contenido externo.
- Evaluacion sobre el benchmark AgentDojo en los escenarios banking, slack y travel (segun el script `run_agentdojo_benchmark.sh`).
- Robustez frente a perturbaciones en espacio de caracteristicas y parafraseo adversarial, mediante los checkpoints con alpha variable.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de correo entrante en agentes de asistencia: CAD puede clasificar cada frase de un correo antes de que el agente LLM la procese, marcando instrucciones sospechosas y evitando que el agente ejecute acciones no autorizadas (por ejemplo, transferencias en el escenario banking de AgentDojo).
- Proteccion de asistentes de mensajeria empresarial: en integraciones con Slack o herramientas similares, el clasificador actua como capa de deteccion sobre mensajes de canales no confiables antes de pasarlos al modelo generativo.
- Seguridad en agentes de reservas y viajes: el escenario travel de AgentDojo sugiere su uso para detectar instrucciones inyectadas en descripciones de hoteles, resenas o correos de confirmacion.
- Filtro de contenido web en pipelines RAG: al recuperar paginas o documentos para aumentar el contexto de un LLM, CAD clasifica frases del contenido recuperado y descarta o marca aquellas con instrucciones maliciosas.
- Monitorizacion en produccion de trazas de agentes: el clasificador puede ejecutarse sobre los logs de interacciones para auditar intentos de inyeccion y generar alertas, dado su bajo coste computacional al operar sobre embeddings congelados.
- Evaluacion comparativa de robustez: los multiples checkpoints con distintos valores de alpha permiten a investigadores medir el compromiso entre tasa de deteccion y robustez adversarial en un mismo pipeline, reutilizando el codigo del repositorio CAD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el paper arXiv:2608.05430 y el script `scripts/run_agentdojo_benchmark.sh` para reproducir la evaluacion sobre AgentDojo (escenarios banking, slack y travel), pero no incluye cifras numericas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser una cabeza MLP de ~0,6 M de parametros sobre embeddings congelados, el coste dominante es el del encoder jina-embeddings-v3, no la cabeza.
- GPU recomendadas: no disponible. Cualquier GPU capaz de ejecutar jina-embeddings-v3 es suficiente; no se especifican modelos concretos.
- Cabe en GPU consumer: si, siempre que el encoder jina-embeddings-v3 quepa en la GPU; la cabeza MLP es despreciable en memoria.
- Opciones de despliegue: el repositorio proporciona un flujo basado en `hf download` y scripts de shell (`scripts/run_agentdojo_benchmark.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros clasificadores de deteccion de inyeccion de prompts ni con modelos de la misma categoria.

## Limitaciones y advertencias

- El encoder jina-embeddings-v3 no se incluye en el repositorio y tiene su propia licencia; el uso comercial debe verificar ambas licencias (MIT para la cabeza, la del encoder para el resto).
- El modelo solo soporta ingles; el rendimiento en otros idiomas no esta caracterizado.
- Es un clasificador binario a nivel de frase: no genera explicaciones ni localiza la instruccion maliciosa dentro de un documento mas amplio.
- La robustez adversarial depende del checkpoint elegido (alpha); no se proporcionan cifras que indiquen cual es el mejor compromiso.
- El umbral de decision (`best_threshold`) esta fijado por checkpoint; en produccion puede requerir recalibracion segun la distribucion de datos.
- Riesgo de falsos positivos y negativos no cuantificado en la informacion disponible; en entornos con contenido legitimo que contenga instrucciones (por ejemplo, documentacion tecnica), el filtro puede degradar la experiencia.
- No se especifica la longitud maxima de contexto efectiva del encoder, lo que limita el tamano de las frases o fragmentos clasificables.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tavialiu/CAD-models
- Paper: https://huggingface.co/papers/2608.05430
- Codigo: https://github.com/tavia-liu/CAD
- Dataset: https://huggingface.co/datasets/tavialiu/CAD-data
- Encoder base: https://huggingface.co/jinaai/jina-embeddings-v3
