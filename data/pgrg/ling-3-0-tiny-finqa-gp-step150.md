# PGRG/Ling-3.0-tiny-FinQA-Gp-step150

## Resumen

Ling-3.0-tiny-FinQA-Gp-step150 es un ajuste fino del modelo base inclusionAI/Ling-3.0-tiny, publicado por el usuario PGRG en Hugging Face el 24 de diciembre de 2026. El modelo está especializado en tareas de pregunta-respuesta sobre dominios financieros (FinQA), y se ha entrenado con datos de MMOPD Finance durante 150 pasos con una tasa de aprendizaje de 1e-6 y semilla 42. Su relevancia radica en que aplica un esquema de entrenamiento en el que solo los gradientes de la posición del prompt contribuyen a la actualización de Adam (alpha = 1), una variante poco habitual que puede resultar de interés para investigadores que estudian métodos de ajuste eficiente.

El modelo cuenta con 7.893.392.800 parámetros según los metadatos del Hub, se distribuye en formato safetensors con pesos en BF16 (conservando 59 tensores en FP32) y utiliza la arquitectura bailing_hybrid del modelo base. La licencia es MIT, lo que permite uso comercial sin restricciones significativas. El repositorio ocupa 15,8 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (arquitectura del modelo base inclusionAI/Ling-3.0-tiny) |
| Parametros totales | 7.893.392.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 con 59 tensores en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (indexado en cuatro shards raíz y ficheros rank_shards/rank-{0..3}.safetensors) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura bailing_hybrid del base inclusionAI/Ling-3.0-tiny, que requiere código remoto (custom_code) para su carga mediante Transformers. No se dispone de información detallada sobre el número de capas, dimensión de atención ni mecanismos híbridos concretos en la documentación proporcionada. El ajuste fino se realizó sobre datos de MMOPD Finance orientados a la evaluación FinQA, durante 150 pasos, con tasa de aprendizaje 1e-6 y semilla 42.

La innovación técnica destacable es el esquema de actualización: únicamente los gradientes correspondientes a la posición del prompt contribuyen a la actualización de Adam (alpha = 1), lo que sugiere un método de ajuste selectivo que reduce el coste computacional del entrenamiento. El modelo se distribuye solo para inferencia, con pesos en BF16 y 59 tensores preservados en FP32, y se incluyen digests SHA256 en `checksums.json` para verificación de integridad. No se mencionan datos sobre RLHF, DPO ni composición detallada del dataset de entrenamiento.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Respuesta a preguntas sobre dominio financiero (FinQA), con una precisión in-domain del 70,94% promediada sobre tres semillas de evaluación.
- Carga mediante Transformers con `trust_remote_code=True` y código fijado a la revisión `9a98e35fe1c9ee255f78dd64771c7ae15a799481` del modelo base.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de métodos de ajuste selectivo: investigadores que estudian esquemas de gradientes restringidos a la posición del prompt pueden reproducir y comparar este checkpoint frente al modelo base con la misma configuración de semilla y tasa de aprendizaje.
- Pregunta-respuesta sobre informes financieros: el modelo está ajustado específicamente sobre FinQA, por lo que resulta adecuado para extraer respuestas numéricas y textuales de documentos financieros estructurados.
- Prototipado de asistentes financieros internos: con licencia MIT y pesos en BF16, puede desplegarse en entornos de desarrollo para validar flujos conversacionales sobre datos contables antes de invertir en modelos mayores.
- Benchmark de referencia para FinQA: el 70,94% de precisión in-domain sirve como línea base para comparar futuros ajustes sobre el mismo dataset.
- Investigación sobre cuantización de modelos híbridos de ~7,9B parámetros: al publicarse en safetensors estándar, puede convertirse a GGUF u otros formatos para estudiar el impacto de la cuantización en tareas financieras.
- Reproducibilidad de experimentos: los digests SHA256 y la preservación de nombres, formas y dtypes originales de los tensores facilitan la verificación de resultados en publicaciones académicas.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Precisión in-domain (FinQA) | 70,94% | Media de tres semillas de evaluación |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos (7,89B parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda un mínimo de 20-24 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para BF16 sin cuantizar.
- Cabe en GPU consumer de gama alta (RTX 4090, RTX 3090) en BF16 con margen ajustado; en GPUs de 16 GB sería necesario cuantizar, aunque no se documentan formatos de cuantización publicados.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y carga manual de los rank_shards según el snippet de la model card; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.0-tiny-FinQA-Gp-step150 | 7,89B | no disponible | MIT | Hugging Face (PGRG) |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | no disponible | Hugging Face (inclusionAI) |
| Otros ajustes FinQA de ~7-8B | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible es con el modelo base inclusionAI/Ling-3.0-tiny, del que este checkpoint es un ajuste fino; no se dispone de datos de rendimiento del base en FinQA para cuantificar la mejora. No se han identificado otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado únicamente en FinQA; su rendimiento fuera de ese dominio no está caracterizado y probablemente sea inferior al del base.
- Riesgo de alucinación en respuestas financieras: no se documentan mecanismos de verificación ni calibración de confianza.
- Requiere `trust_remote_code=True` y código fijado a una revisión concreta del base; el repositorio no aloja Python propio, pero la carga depende de la implementación oficial de inclusionAI.
- La carga no es directa con `AutoModelForCausalLM.from_pretrained`: hay que reconstruir el state_dict manualmente desde `rank_shards/rank-{0..3}.safetensors` con `strict=True`.
- No se documentan idiomas soportados; no hay garantía de comportamiento multilingüe.
- La licencia MIT permite uso comercial, pero el modelo base inclusionAI/Ling-3.0-tiny podría tener condiciones adicionales no reflejadas en este repositorio; conviene revisar la licencia del base antes de producción.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de validación independiente.
- Los pesos están destinados solo a inferencia; no se recomienda continuar el entrenamiento a partir de ellos sin revisar la configuración original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PGRG/Ling-3.0-tiny-FinQA-Gp-step150
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revisión fijada del base: `9a98e35fe1c9ee255f78dd64771c7ae15a799481`
