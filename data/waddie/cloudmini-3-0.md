# waddie/cloudmini-3.0

## Resumen

cloudmini-3.0 es un ajuste fino conversacional del modelo base waddie/cloudmini-3.0-base, desarrollado por el usuario waddie y publicado en Hugging Face. Se construye sobre la arquitectura multimodal Gemma 4, lo que le permite procesar texto, imagen y audio de forma nativa, aunque el ajuste fino se ha aplicado únicamente sobre las proyecciones del modelo de lenguaje, manteniendo congelados los codificadores de visión y audio. El modelo cuenta con aproximadamente 7.941 millones de parámetros totales y un tamaño de repositorio de 15,9 GB en formato safetensors.

El objetivo declarado del autor es conseguir un diálogo natural, conciso y con cierto ingenio, evitando las fórmulas genéricas típicas de asistentes, sin sacrificar el razonamiento técnico ni las capacidades multimodales del modelo base. Para ello se ha aplicado una post-formación con optimización de preferencias contrastiva, además de módulos auxiliares de direccionamiento de estilo (vectores de activación y una compuerta LoRA residual por token). El modelo soporta de forma nativa el uso de herramientas (tool calling) siguiendo la plantilla canónica de Gemma 4.

Su relevancia radica en que combina un tamaño medio (cerca de 8.000 millones de parámetros) con capacidades multimodales y de agente, lo que lo hace desplegable en hardware de consumo con cuantización. No obstante, la información pública disponible es escasa: no se indican licencia, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Gemma 4 (codificadores de texto, visión y audio) |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 15,9 GB |
| Modelo base | waddie/cloudmini-3.0-base |
| Modulos auxiliares | extras/dynamic_gate.pt (169k parametros), extras/action_probe.pt, extras/style_vectors.pt |

## Arquitectura y entrenamiento

cloudmini-3.0 parte de la arquitectura multimodal Gemma 4, que integra un modelo de lenguaje de tipo transformer junto con codificadores de visión y audio. El ajuste fino se ha realizado mediante LoRA aplicado exclusivamente a las proyecciones del modelo de lenguaje (`language_model`), dejando los codificadores de visión y audio completamente congelados. De este modo se conservan íntegras las capacidades multimodales del modelo base mientras se modifica únicamente el comportamiento conversacional.

La post-formación emplea optimización de preferencias contrastiva orientada a eliminar frases genéricas de asistente y mantener respuestas directas. El autor incluye además tres módulos auxiliares en la carpeta `extras/`: una compuerta residual LoRA por token (`dynamic_gate.pt`, 169.000 parámetros), una sonda de acción y emoji de una sola pasada de prefill (`action_probe.pt`, sin tokens de decodificación) y vectores de direccionamiento en espacio de activación (`style_vectors.pt`, con los vectores `v_chaos` y `v_nerd`). No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en sentido estricto. Tampoco se documenta el mecanismo de plantilla de function calling más allá de las acciones `react`, `edit_message` e `ignore` mencionadas en la model card.

## Capacidades

- Generación de texto conversacional con estilo directo, conciso y con matiz de ingenio, orientado a evitar muletillas de asistente.
- Razonamiento técnico preservado del modelo base.
- Capacidades multimodales nativas: visión (imagen) y audio, mantenidas congeladas durante el ajuste fino.
- Soporte nativo de tool calling mediante la plantilla canónica de Gemma 4 (`react`, `edit_message`, `ignore`).
- Direccionamiento de estilo mediante vectores de activación (`v_chaos`, `v_nerd`) y compuerta LoRA residual por token.
- Sonda de acción y emoji en una sola pasada de prefill, sin coste de tokens de decodificación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional con personalidad definida: el ajuste con optimización de preferencias contrastiva y los vectores de estilo permiten configurar un tono concreto (por ejemplo, más técnico o más desenfadado) sin reentrenar el modelo, útil en productos de chat donde se quiere evitar el registro genérico de asistente.
- Atención al cliente con entrada multimodal: al conservar los codificadores de visión y audio, el modelo puede recibir capturas de pantalla o notas de voz del usuario y responder de forma directa, lo que encaja en soporte técnico de primera línea.
- Agentes con uso de herramientas: el soporte nativo de function calling con las acciones `react`, `edit_message` e `ignore` permite integrar el modelo en bucles de agente que consultan APIs, editan mensajes intermedios o descartan pasos.
- Clasificación y enrutado rápido de intenciones: la sonda `action_probe.pt` decide la acción y el emoji en una sola pasada de prefill, sin generar tokens de decodificación, lo que reduce la latencia en pipelines de enrutado previo a la respuesta.
- Generación de código y asistencia técnica en IDE: el razonamiento técnico del modelo base, junto con el tool calling, permite integrarlo en asistentes de programación que invocan funciones del entorno.
- Moderación y reescritura de estilo en producción: los vectores de dirección en espacio de activación permiten ajustar el registro de las respuestas sin cambiar los pesos, útil para adaptar un mismo despliegue a distintos canales (soporte, redes, documentación).
- Prototipado multimodal en investigación: al mantener congelados los codificadores de visión y audio, el modelo sirve como banco de pruebas para estudiar cómo afecta el ajuste del modelo de lenguaje al comportamiento multimodal sin reentrenar los codificadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~7,9 mil millones de parámetros en bf16 requiere en torno a 16 GB de VRAM solo para pesos, más memoria para el contexto; en cuantización de 8 bits bajaría a unos 8-9 GB y en 4 bits a unos 5-6 GB. Estos cálculos son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no especificadas. Por tamaño, cabría esperar ejecución en GPUs de 24 GB (RTX 4090, A5000) en cuantización de 8 o 4 bits, y en A100/H100 para bf16 con contexto largo.
- Cabe en GPU de consumo: previsiblemente sí en cuantización de 4 u 8 bits en GPUs de 16-24 GB, aunque el autor no lo confirma.
- Opciones de despliegue: no documentadas. Al ser un modelo basado en Gemma 4 con pesos safetensors, sería compatible con frameworks que soporten esa arquitectura (por ejemplo vLLM o TGI), pero no hay confirmación en la información disponible. Los módulos `extras/` (compuerta LoRA, sonda y vectores de estilo) requieren carga personalizada fuera de los servidores estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: no hay benchmarks publicados ni especificaciones de contexto, licencia o idiomas. Como referencia de categoría (modelos multimodales de ~8.000 millones de parámetros), podrían considerarse alternativas como Gemma 3 12B multimodal, Qwen2.5-VL 7B o Llama 3.2 11B Vision, pero no se han encontrado datos en la información proporcionada que permitan comparar parámetros, contexto, rendimiento, licencia y disponibilidad de forma verificable. Por tanto, la comparativa se marca como no disponible.

## Limitaciones y advertencias

- Licencia no especificada: no se indica si el uso comercial está permitido, lo que supone un riesgo legal relevante para producción. Al derivar de Gemma 4, habría que verificar además los términos del modelo base.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe más allá de lo que herede el modelo base.
- Contexto no documentado: se desconoce la longitud máxima de contexto, dato crítico para planificar despliegues.
- Riesgo de alucinación: no hay evaluaciones publicadas; el ajuste conversacional con optimización de preferencias contrastiva puede favorecer respuestas fluidas y seguras en tono pero no necesariamente verificadas.
- Sesgos: no se han publicado análisis de sesgos ni de seguridad del ajuste fino.
- Módulos auxiliares no estándar: `dynamic_gate.pt`, `action_probe.pt` y `style_vectors.pt` requieren integración personalizada y no están soportados por servidores de inferencia convencionales, lo que añade complejidad de despliegue.
- Repositorio sin adopción: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni resultados de evaluación, lo que indica un proyecto en fase temprana y sin validación comunitaria.
- Fecha de creación futura en los metadatos (2026-12-15): conviene verificar la procedencia y autenticidad del repositorio antes de usarlo en producción.
- El ajuste fino solo modifica el modelo de lenguaje; el comportamiento multimodal depende íntegramente del modelo base y no ha sido revalidado.

## Enlaces

- Hugging Face: https://huggingface.co/waddie/cloudmini-3.0
- Modelo base: https://huggingface.co/waddie/cloudmini-3.0-base (referenciado en la model card; no verificado)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
