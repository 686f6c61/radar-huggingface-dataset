# rupeshs/laya-ov-int8

## Resumen

Laya-ov-int8 es una exportación a OpenVINO IR con compresión de pesos int8 del checkpoint inglés `convaiinnovations/laya`, un modelo basado en ModernBERT-large. Lo publica el desarrollador independiente rupeshs como derivado no oficial, pensado para inferencia rápida en CPU. A diferencia de un LLM generativo, Laya no produce texto: responde preguntas tipadas sobre un estado estructurado en una sola pasada forward, eligiendo entre opciones (`choice`), puntuando en una escala (`score`) o contestando sí/no (`noul`), siempre con una confianza calibrada.

El modelo resuelve un problema concreto de ingeniería: clasificar y extraer decisiones sobre entradas estructuradas (por ejemplo, un ticket de soporte con remitente, asunto y cuerpo) sin coste de generación autorregresiva. Al tratarse de un encoder ModernBERT-large cuantizado a int8, el artefacto ocupa 405 MB y responde una pregunta en unos 40 ms en una CPU Intel de 12.ª generación, lo que lo hace viable en servidores sin GPU.

Es relevante ahora porque ofrece una alternativa determinista y de baja latencia a los pipelines de clasificación con LLM, con una tasa de coincidencia del 98,9 % respecto al checkpoint original en torch sobre 90 preguntas predefinidas. La licencia Apache 2.0 facilita su integración comercial, aunque el soporte lingüístico se limita al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer), exportado a OpenVINO IR |
| Parametros totales | no disponible (ModernBERT-large, tamaño coherente con 405 MB en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 con compresión de pesos NNCF (OpenVINO); existe también una variante fp16 de 805 MB |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` / `openvino_model.bin`), tokenizer ModernBERT en `tokenizer/`, configuración en `rl_agent_config.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder ModernBERT-large adaptado por Convai Innovations para responder preguntas tipadas sobre un estado. La innovación clave es que todas las preguntas de una consulta se resuelven en una única pasada forward, sin decodificación autoregresiva: el modelo puntúa opciones, escalas o respuestas booleanas y devuelve una confianza calibrada mediante temperaturas de calibración ajustadas que se guardan en `rl_agent_config.json`. La exportación a OpenVINO aplica compresión de pesos int8 con NNCF, reduciendo el artefacto a 405 MB (la mitad que la variante fp16).

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información corresponde al proyecto upstream `NandhaKishorM/laya` y no está incluida en la documentación proporcionada. La cuantización introduce un desplazamiento medio de probabilidad de 0,0087 y un máximo de 0,145, por lo que conviene dejar margen al aplicar umbrales de confianza.

## Capacidades

- Clasificación zero-shot con opciones cerradas (`choice`): elige una categoría entre varias definidas por el usuario con criterios textuales.
- Puntuación en escala (`score`): asigna un valor ordinal a partir de criterios descriptivos.
- Respuesta booleana (`noul`): determina sí/no sobre una condición.
- Confianza calibrada por respuesta, útil para umbrales y enrutamiento.
- Respuesta multi-pregunta en una sola pasada forward: varias preguntas sobre el mismo estado se resuelven simultáneamente.
- Sin generación de texto: no produce explicaciones ni razonamiento en lenguaje natural.
- Sin soporte documentado de tool calling, function calling ni agentes multi-paso más allá del patrón de preguntas tipadas.
- Capacidad multilingüe limitada al inglés; el rendimiento cae con otros idiomas.

## Casos de uso

- Triaje de tickets de soporte: con un estado compuesto por remitente, asunto y cuerpo, el modelo clasifica el departamento (`choice`), la urgencia (`score`) y el riesgo de cancelación (`noul`) en una sola pasada, con latencias de decenas de milisegundos en CPU.
- Enrutamiento de modelos LLM: como clasificador previo que decide qué modelo o pipeline atenderá una petición, aprovechando la calibración de confianza para derivar casos ambiguos a un modelo mayor.
- Moderación de contenido: preguntas booleanas y de escala sobre textos de usuario para detectar toxicidad, spam o phishing antes de publicar.
- Análisis de sentimiento y satisfacción: puntuación ordinal de reseñas o correos con criterios definidos por el equipo, sin necesidad de entrenar un clasificador específico.
- Guardarraíles de LLM: evaluación de prompts y respuestas con preguntas tipadas (por ejemplo, si una salida contiene datos personales o instrucciones peligrosas) en el camino crítico de baja latencia.
- Procesamiento por lotes en servidores sin GPU: al ocupar 405 MB y ejecutarse en CPU, permite clasificar grandes volúmenes de documentos en infraestructura convencional.
- Agentes ligeros en tiempo real: el ejemplo Flappy Bird demuestra el uso del modelo como política de decisión por frame en CPU, aplicable a sistemas reactivos con presupuesto de latencia estricto.

## Benchmarks y rendimiento

Resultados de cuantización publicados por el autor, evaluados sobre 90 preguntas predefinidas (`choice`, `score`, `noul`) contra el checkpoint original en torch, en una CPU Intel de 12.ª generación:

| Pesos | Tamano | Coincidencia con la respuesta top | 1 pregunta | 5 preguntas |
|---|---|---|---|---|
| torch fp32 | no disponible | referencia | 136 ms | 815 ms |
| OpenVINO fp16 | 805 MB | 100,0 % | 90 ms | 554 ms |
| OpenVINO int8 (este modelo) | 405 MB | 98,9 % | 40 ms | 272 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: es el objetivo principal del artefacto; no requiere GPU.
- VRAM estimada: no aplica en el caso CPU; en GPU, el peso int8 de 405 MB más activaciones y tokenizer queda muy por debajo de 2 GB.
- GPU recomendadas: no disponibles; el autor no documenta despliegue en GPU, aunque OpenVINO puede ejecutar en iGPU y GPU Intel.
- Cabe en cualquier GPU de consumo, incluida una RTX 4090 o modelos inferiores, por el reducido tamaño del artefacto.
- Despliegue: librería `laya` del repositorio `rupeshs/laya-openvino` (instalable con `pip install git+https://github.com/rupeshs/laya-openvino.git`), con `OVAgent` sobre OpenVINO Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 40 ms por pregunta y 272 ms para cinco preguntas en CPU Intel de 12.ª generación; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-ov-int8 (este) | no disponible (ModernBERT-large, 405 MB int8) | no disponible | Clasificación tipada zero-shot en una pasada, int8 CPU | Apache 2.0 | Hugging Face, OpenVINO |
| convaiinnovations/laya (original) | ModernBERT-large | no disponible | Clasificación tipada zero-shot, torch fp32 | Apache 2.0 | Hugging Face |
| OpenVINO fp16 de Laya | ModernBERT-large (805 MB fp16) | no disponible | Igual, mayor precisión y tamaño | Apache 2.0 | Derivado del mismo autor |

No se dispone de datos de benchmarks comparativos frente a clasificadores zero-shot alternativos (por ejemplo, modelos NLI de tipo DeBERTa) en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la precisión cae bruscamente en otros idiomas, especialmente en escrituras no latinas, mientras la confianza reportada sigue siendo alta; no debe usarse con entradas en otros idiomas.
- La cuantización int8 cambia aproximadamente 1 de cada 90 resultados top respecto al checkpoint en torch; conviene validar umbrales en el dominio propio.
- El desplazamiento de probabilidad medio es 0,0087 y el máximo 0,145, por lo que los umbrales de confianza deben dejar margen.
- No genera texto ni justifica sus respuestas; no sirve para tareas de razonamiento abierto o explicación.
- Es un derivado no oficial y no está afiliado ni respaldado por Convai Innovations.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución al trabajo original.
- El uso de `snapshot_download` con `local_dir` es necesario porque `OVAgent` parchea `tokenizer_config.json` en el directorio; usar la caché del Hub puede provocar efectos secundarios.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un clasificador cerrado, el riesgo principal es la confianza mal calibrada en dominios fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rupeshs/laya-ov-int8
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Código de servicio: https://github.com/rupeshs/laya-openvino
- Repositorio upstream: https://github.com/NandhaKishorM/laya
- Demo Gradio: https://github.com/rupeshs/laya-openvino/tree/main/examples
- Demo Flappy Bird: https://github.com/rupeshs/flappy-laya-openvino-cpu
- Vídeo de la demo: https://www.youtube.com/watch?v=YfT6GL9sqwk
