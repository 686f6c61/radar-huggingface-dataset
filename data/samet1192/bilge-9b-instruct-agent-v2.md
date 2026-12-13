# samet1192/Bilge-9B-Instruct-Agent-v2

## Resumen

Bilge-9B-Instruct-Agent-v2 es un ajuste fino supervisado (SFT) del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por el usuario samet1192. Se trata de un asistente de inteligencia artificial especializado en turco, entrenado mediante un currículo de tres fases que cubre conversación limpia en turco, razonamiento en cadena de pensamiento (CoT) con Python y SQL, y capacidad de agente con llamada a herramientas (tool calling) y búsqueda web.

El modelo parte de una arquitectura de tipo transformer con 9.031.693.312 parámetros totales (aproximadamente 9B), empaquetados en formato safetensors BF16 con un tamaño de repositorio de 18,1 GB. El autor lo etiqueta con la familia qwen3, lo que sugiere que el modelo base Bilge-9B deriva de la arquitectura Qwen3, aunque esta ficha no dispone de confirmación explícita sobre la longitud de contexto nativa ni sobre los detalles de preentrenamiento del modelo base.

Su relevancia radica en ser uno de los pocos ajustes finos publicados específicamente para el ecosistema turco que integra de forma explícita razonamiento CoT, generación de código Python, Text-to-SQL y function calling en un único checkpoint de 9B con licencia Apache 2.0. La model card incluye una advertencia técnica crítica sobre la necesidad de fijar `repetition_penalty = 1.0` por la escala positiva de los logits del modelo base, un detalle poco habitual que conviene tener en cuenta en cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3, según tags del autor; detalles del modelo base no disponibles) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); GGUF disponible en repo separado (incluye Q4_K_M) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio aparte; adaptador LoRA en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint BILGEM-AI/Bilge-9B-base, con arquitectura transformer de aproximadamente 9B parámetros. No se dispone de información sobre el número de tokens de preentrenamiento del modelo base, la composición de su dataset original ni si se aplicaron técnicas de RLHF o DPO; el autor solo documenta la fase de SFT sobre el modelo base.

El entrenamiento se estructuró en tres etapas secuenciales con un total de 3.764 pasos. La fase 1 (conversación limpia en turco) usó 24.400 ejemplos y 1.525 pasos, con pérdida de entrenamiento que bajó de 1,5127 a 1,3696 y mejor pérdida de evaluación de 1,3015 en 34,91 minutos. La fase 2 (razonamiento CoT, Python, SQL y matices del turco) empleó 26.056 ejemplos y 1.629 pasos, con pérdida de 1,0723 a 0,6748 y evaluación de 0,7052 en 39,15 minutos. La fase 3 (agente de búsqueda web y tool calling) utilizó 9.746 ejemplos y 610 pasos, con pérdida de 0,9 a 0,7209 y evaluación de 0,5435 en 18,4 minutos. Los datasets empleados incluyen Turkce-Atlas-Instruct, Marul-SFT-TR, Turkish-CoT-Instruct-Dataset, turkish-math-reasoning, Turkish-Python-instruction, Instruct-Python-Code-Turkish, synthetic-text-to-sql-tr y turkish-function-calling-20k, con reutilización (replay) de Turkce-Atlas-Instruct y Turkish-CoT-Instruct-Dataset en fases posteriores para mitigar el olvido catastrófico.

Una innovación técnica destacable documentada por el autor es la regla de inferencia obligatoria de `repetition_penalty = 1.0`, ya que los logits del modelo base se sitúan en una escala positiva en torno a +200 y valores superiores a 1.0 (como el 1.1 por defecto de Ollama) rompen el token de parada `<|im_end|>`. Como alternativa para controlar la repetición, el autor recomienda `presence_penalty = 0.15` y `frequency_penalty = 0.10`, y ejecutar la capa `lm_head` en `float32` durante la inferencia BF16 con transformers.

## Capacidades

- Generación de texto conversacional en turco con seguimiento de instrucciones.
- Razonamiento en cadena de pensamiento (CoT) mediante etiquetas think, entrenado sobre Turkish-CoT-Instruct-Dataset.
- Razonamiento matemático en turco, entrenado con 7.000 ejemplos de turkish-math-reasoning.
- Generación de código Python en turco, a partir de Turkish-Python-instruction e Instruct-Python-Code-Turkish.
- Generación de consultas SQL a partir de lenguaje natural en turco (Text-to-SQL), con 5.000 ejemplos sintéticos.
- Llamada a funciones y herramientas (tool calling / function calling) en turco, entrenado con 4.500 ejemplos de turkish-function-calling-20k.
- Comportamiento de agente con búsqueda web y razonamiento multi-paso, correspondiente a la fase 3 del currículo.
- Capacidades multilingües: limitadas al turco según la model card; no se declara soporte de otros idiomas.
- No se documentan capacidades de visión, audio ni modo thinking separado más allá del CoT entrenado.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo puede mantener diálogos multi-turno en turco con instrucciones claras, adecuado para sectores como banca o telecomunicaciones en Turquía, aunque la longitud de contexto no está documentada y conviene validarla antes de desplegar.
- Agente de búsqueda web y automatización de tareas: la fase 3 del entrenamiento le permite emitir llamadas a funciones estructuradas, integrándose en orquestadores de agentes que ejecuten búsquedas o consultas a APIs externas.
- Generación de código Python en producción: puede asistir a desarrolladores turcoparlantes en la escritura de scripts y algoritmos, integrándose en asistentes de IDE o pipelines de revisión de código.
- Text-to-SQL para business intelligence: útil para que usuarios no técnicos formulen consultas en turco sobre bases de datos relacionales, traduciéndolas a SQL ejecutable.
- Tutoría educativa de matemáticas en turco: el modelo está entrenado con ejemplos de razonamiento matemático paso a paso, lo que permite explicar procedimientos y no solo dar la respuesta.
- Automatización de soporte interno con function calling: puede invocar herramientas internas (consulta de pedidos, estado de tickets) a partir de peticiones en lenguaje natural en turco.
- Prototipado rápido de aplicaciones de IA en turco: al tener licencia Apache 2.0 y versiones GGUF y LoRA publicadas, es adecuado para experimentación local con Ollama o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento (train loss y eval loss por fase), resumidas en la sección de arquitectura y entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 18-20 GB para los pesos (9B parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización Q4_K_M (GGUF): aproximadamente 5,5-6,5 GB, apta para GPUs de consumo.
- GPU recomendadas: A100 40GB, H100 o L40S para BF16 en producción; RTX 4090 (24 GB) para BF16 en una sola GPU; RTX 3090/4080 (16-24 GB) para cuantizaciones de 8 bits; RTX 3060 12 GB o superiores para Q4_K_M.
- Cabe en GPU de consumo: sí, en cuantización GGUF Q4_K_M o similares; en BF16 requiere al menos 24 GB.
- Opciones de despliegue: transformers (BF16 con `lm_head` en float32), llama.cpp, Ollama (repositorio GGUF con etiqueta Q4_K_M), vLLM y TGI (compatibilidad no verificada explícitamente en la información disponible).
- Latencia y throughput: no disponibles. El autor no publica mediciones de rendimiento en inferencia.
- Advertencia de despliegue: fijar `repetition_penalty = 1.0` (o `repeat_penalty = 1.0` en Ollama) en todos los motores; usar `presence_penalty = 0.15` y `frequency_penalty = 0.10` para controlar repeticiones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas por el autor que permitan una comparativa cuantitativa fiable. A continuación se ofrece una comparación estructural con alternativas plausibles de la misma categoría, marcando los campos no verificados.

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Instruct-Agent-v2 | ~9B | no disponible | Apache 2.0 | Turco, CoT, tool calling, SQL, Python | HF (safetensors, GGUF, LoRA) |
| Qwen3-8B (referencia de familia) | ~8B | no disponible en esta ficha | Apache 2.0 (según versión) | Multilingüe general, razonamiento | HF |
| Modelos turcos SFT de 7-9B (p. ej. ajustes sobre Llama o Mistral) | 7-9B | variable | variable según base | Turco general | HF |

La comparación de rendimiento real entre estos modelos no está disponible en la información proporcionada; se recomienda evaluar con benchmarks propios en turco antes de elegir.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo con datos en turco, puede reflejar sesgos culturales y lingüísticos del corpus turco utilizado.
- Riesgo de alucinación: inherente a un modelo SFT de 9B; no se han publicado evaluaciones de fidelidad factual.
- Limitación idiomática: solo se declara soporte de turco; el rendimiento en otros idiomas no está garantizado y probablemente sea deficiente.
- Longitud de contexto no documentada: supone un riesgo para casos de uso con documentos largos o conversaciones extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base BILGEM-AI/Bilge-9B-base y de los datasets empleados, ya que algunos podrían tener condiciones adicionales.
- Caveat crítico de producción: `repetition_penalty` debe ser exactamente 1.0; valores por defecto de motores como Ollama (1.1) rompen el token de parada y provocan generaciones degeneradas.
- En BF16 con transformers, ejecutar `lm_head` en float32 para evitar inestabilidades numéricas.
- Métricas de entrenamiento limitadas: la pérdida de evaluación de la fase 3 (0,5435) no equivale a calidad en benchmarks; no hay validación externa publicada.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: ecosistema de validación comunitaria prácticamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samet1192/Bilge-9B-Instruct-Agent-v2
- Repositorio GGUF y Ollama: https://huggingface.co/samet1192/Bilge-9B-Instruct-Agent-v2-GGUF
- Adaptador LoRA: https://huggingface.co/samet1192/Bilge-9B-Instruct-Agent-v2-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset Marul-SFT-TR: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- Dataset Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
- Dataset turkish-math-reasoning: https://huggingface.co/datasets/Uunan/turkish-math-reasoning
- Dataset Turkish-Python-instruction: https://huggingface.co/datasets/bysismo/Turkish-Python-instruction
- Dataset Instruct-Python-Code-Turkish: https://huggingface.co/datasets/erythropygia/Instruct-Python-Code-Turkish
- Dataset synthetic-text-to-sql-tr: https://huggingface.co/datasets/Cognipeer/synthetic-text-to-sql-tr
- Dataset turkish-function-calling-20k: https://huggingface.co/datasets/atasoglu/turkish-function-calling-20k
