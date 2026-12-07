# rohitMukhi/prompt_complexity_classifier

## Resumen

El prompt complexity classifier de rohitMukhi es un modelo de clasificación de texto construido mediante fine-tuning de `microsoft/deberta-v3-base`. Su función es asignar cada consulta de un usuario a uno de tres niveles de complejidad (TIER_0, TIER_1 y TIER_2), lo que permite enrutar dinámicamente las peticiones hacia modelos de lenguaje de distinta capacidad dentro de una pasarela de IA (AI gateway). El objetivo es optimizar coste y latencia: las consultas triviales se atienden con modelos rápidos y económicos, mientras que las tareas de arquitectura de software o razonamiento agéntico se derivan a modelos frontera.

El modelo cuenta con 184.424.451 parámetros en formato safetensors, un tamaño de repositorio de aproximadamente 0,4 GB y una licencia MIT que permite uso comercial sin restricciones significativas. Está entrenado exclusivamente en inglés y se publica con la librería `transformers`, además de contar con artefactos ONNX y compatibilidad con Text Embeddings Inference y endpoints.

Su relevancia actual reside en el auge de los sistemas de enrutamiento de prompts, donde el coste por token de los modelos frontera hace rentable predecir la dificultad de una consulta antes de invocar un modelo grande. Es un componente ligero, desplegable en CPU, pensado para integrarse como paso previo en pipelines de agentes y asistentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base (transformer encoder con atención disentangled y embedding de posiciones relativas) |
| Parametros totales | 184.424.451 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card usa `max_length=256` en el ejemplo de inferencia) |
| Tipos de cuantizacion | no disponible (se publican pesos safetensors y artefactos ONNX; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `microsoft/deberta-v3-base` para clasificación de secuencias con tres etiquetas. DeBERTa-v3 emplea atención disentangled (dos vectores de atención separados para contenido y posición) y un mecanismo de embedding de posiciones relativas, además de una variante mejorada del objetivo de preentrenamiento con token reemplazado (RTD). La cabeza de clasificación produce logits sobre las tres clases de complejidad.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un clasificador de este tipo). Tampoco se documenta el proceso de anotación de las etiquetas TIER_0/TIER_1/TIER_2. La innovación principal es el uso del clasificador como componente de enrutamiento (prompt routing) en pasarelas de IA, no una innovación arquitectónica propia. Se mencionan métricas de accuracy y F1 en los tags, pero sin valores publicados.

## Capacidades

- Clasificación de texto en tres niveles de complejidad: TIER_0 (baja), TIER_1 (media) y TIER_2 (alta).
- Distinción de consultas simples: búsquedas factuales directas, corrección de erratas y saludos conversacionales breves.
- Distinción de tareas medias: generación de código estándar, boilerplate, corrección de bugs acotados y razonamiento multi-paso moderado.
- Distinción de tareas altas: diseño de arquitectura de software, depuración multi-fichero profunda, análisis de sistemas concurrentes y planificación agéntica compleja.
- Soporte de inferencia en CPU y GPU mediante `transformers`; artefactos ONNX para despliegue optimizado.
- Compatibilidad con Text Embeddings Inference y endpoints de Hugging Face.
- Capacidades multilingües: limitadas al inglés.
- No soporta tool calling, function calling ni generación de texto; es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de prompts en una pasarela de IA: el clasificador se ejecuta antes de invocar el LLM y decide si la consulta va a un modelo pequeño, mediano o frontera, reduciendo el coste medio por petición.
- Atención al cliente automatizada: las consultas factuales o saludos se derivan a modelos ligeros, mientras que las incidencias complejas se escalan a modelos con mayor capacidad de razonamiento.
- Optimización de latencia en asistentes conversacionales: al evitar invocar modelos grandes para consultas triviales, se reduce el tiempo de respuesta percibido en el primer token.
- Control de costes en pipelines de generación de código: las tareas de boilerplate se enrutan a modelos económicos y las de depuración multi-fichero a modelos frontera.
- Orquestación de agentes: el clasificador puede decidir si una subtarea requiere planificación agéntica compleja o una respuesta directa, ajustando el presupuesto computacional.
- Filtrado previo en sistemas de moderación o triaje: clasificar la dificultad de las consultas entrantes para asignar colas de procesamiento o prioridades.
- Evaluación de datasets de prompts: analizar la distribución de complejidad de un conjunto de consultas para dimensionar la infraestructura de inferencia necesaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas de accuracy y F1 en los tags, pero no incluye valores numéricos ni comparaciones con otros clasificadores.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,74 GB para los pesos (184,4 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU consumer.
- VRAM estimada en FP16: aproximadamente 0,37 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; el modelo está pensado para ejecutarse en CPU en producción.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 1-2 GB de VRAM; también en CPU sin GPU.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime, Text Embeddings Inference (TEI) y endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 184 M de parámetros con `max_length=256`, se espera latencia de milisegundos en CPU y throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rohitMukhi/prompt_complexity_classifier | 184,4 M | no disponible (ejemplo con 256 tokens) | Clasificación de complejidad de prompts (3 clases) | MIT | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M | 512 tokens (modelo base) | Modelo base de lenguaje (encoder) | MIT | Hugging Face |
| Modelos de enrutamiento tipo RouteLLM | no disponible | no disponible | Enrutamiento binario entre modelos | no disponible | no disponible |

La comparación directa con otros clasificadores de complejidad de prompts es limitada porque no se han publicado benchmarks de este modelo. Frente a su modelo base, este fine-tuning añade la cabeza de clasificación de tres clases y los artefactos ONNX, pero no se documentan mejoras cuantificadas.

## Limitaciones y advertencias

- Solo soporta inglés; las consultas en otros idiomas pueden clasificarse de forma incorrecta.
- No se documenta el dataset de entrenamiento ni el proceso de anotación, por lo que se desconoce el sesgo de las etiquetas y la distribución de clases.
- Riesgo de alucinación no aplicable directamente (es un clasificador), pero sí riesgo de clasificación errónea en consultas ambiguas o de frontera entre tiers.
- La ventana de contexto efectiva no está documentada; el ejemplo de la model card trunca a 256 tokens, por lo que prompts largos pueden perder información relevante para la clasificación.
- Licencia MIT: permite uso comercial, modificación y redistribución sin restricciones significativas, pero sin garantías.
- No se han publicado métricas de rendimiento (accuracy, F1) ni benchmarks, lo que dificulta evaluar su fiabilidad en producción.
- El número de descargas (53) y likes (0) es bajo, lo que sugiere poca validación por parte de la comunidad.
- No es un modelo generativo: no puede usarse para responder consultas, solo para clasificarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohitMukhi/prompt_complexity_classifier
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper de DeBERTa-v3: https://arxiv.org/abs/2111.09543
