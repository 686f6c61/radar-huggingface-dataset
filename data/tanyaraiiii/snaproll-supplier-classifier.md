# tanyaraiiii/snaproll-supplier-classifier

## Resumen

SnapRoll Supplier Email Classifier es un adaptador LoRA de clasificación de texto en cuatro categorías, construido sobre el modelo base TinyLlama/TinyLlama-1.1B-Chat-v1.0. Lo desarrolla el usuario tanyaraiiii y su propósito es clasificar correos electrónicos de proveedores para monitorizar la cadena de suministro y detectar de forma temprana posibles disrupciones en la entrega de materiales. Las cuatro etiquetas de salida son delivery_delay, shortage, on_time_confirmation y unclear.

El modelo forma parte del flujo de trabajo SnapRoll Supply Signal Copilot, en el que los mensajes de proveedores se analizan para identificar riesgos de disponibilidad de material. No se trata de un modelo generativo de propósito general, sino de un adaptador PEFT (LoRA) especializado en una tarea concreta de clasificación, publicado con licencia Apache 2.0 y un tamaño de repositorio de 0.0 GB, lo que sugiere que solo se distribuyen los pesos del adaptador y no los del modelo base.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el propio autor reconoce que el conjunto de entrenamiento es sintético y pequeño (240 correos) y que el modelo fine-tuneado obtiene peor precisión (82,4%) que un baseline zero-shot con BART (92,2%). Es, por tanto, un artefacto académico o de demostración, no un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (TinyLlama-1.1B-Chat-v1.0) con adaptador LoRA para clasificación en 4 clases |
| Parametros totales | 1,1 mil millones (modelo base); parametros del adaptador LoRA: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base TinyLlama soporta 2048 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (los ejemplos de entrenamiento son correos de proveedores, presumiblemente en ingles, aunque no se especifica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre TinyLlama/TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de 1,1 mil millones de parámetros. La tarea es clasificación de texto en cuatro clases, implementada mediante PEFT y Hugging Face Transformers. No se especifica la configuración exacta del adaptador (rango, alpha, módulos objetivo) ni la cabeza de clasificación utilizada.

El entrenamiento se realizó con 240 correos sintéticos de proveedores, 60 por cada categoría (delivery_delay, shortage, on_time_confirmation, unclear). Se reservó un conjunto de test independiente de 51 correos. Los ejemplos fueron creados para un caso de uso académico de cadena de suministro y no representan comunicaciones reales de proveedores. El autor indica que la pérdida de entrenamiento se aproximó a cero, lo que apunta a sobreajuste. No se menciona el uso de RLHF, DPO ni ninguna innovación técnica adicional.

## Capacidades

- Clasificación de correos de proveedores en cuatro categorías: delivery_delay, shortage, on_time_confirmation y unclear.
- Soporte de flujo de trabajo de monitorización de cadena de suministro dentro del pipeline SnapRoll Supply Signal Copilot.
- Carga directa desde Hugging Face mediante Transformers y PEFT (verificado en una sesión limpia de Google Colab).
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No se documenta modo thinking ni capacidades especiales adicionales.

## Casos de uso

- Triaje de bandeja de entrada de proveedores: el clasificador puede etiquetar automáticamente correos entrantes como retraso, escasez, confirmación a tiempo o no claro, para priorizar la revisión humana de los mensajes de riesgo.
- Alerta temprana de disrupciones: integrado en un pipeline de monitorización, permite generar avisos cuando un correo se clasifica como shortage o delivery_delay, aunque con revisión humana obligatoria dado el riesgo de error.
- Enrutamiento de comunicaciones: dirigir los correos clasificados como on_time_confirmation a un archivo o cola de baja prioridad y los de riesgo a un equipo de compras.
- Prototipado académico: servir como ejemplo reproducible de fine-tuning LoRA para clasificación de texto en un dominio específico, útil en docencia o experimentación.
- Generación de métricas de cadena de suministro: agregar las etiquetas predichas para estimar la proporción de mensajes de riesgo en un período, siempre como señal aproximada.
- Base para comparativas de baselines: usar el modelo como referencia en experimentos que comparen enfoques de clasificación zero-shot (BART) frente a fine-tuning ligero.

## Benchmarks y rendimiento

| Modelo | Precision en test |
|---|---|
| TinyLlama fine-tuneado (este adaptador) | 82,4% (42/51) |
| BART zero-shot (baseline) | 92,2% |
| TinyLlama sin entrenar | 33,3% |
| Baseline con cabeza de clasificación | 29,4% |

La matriz de confusión muestra que los mensajes de delivery_delay fueron los más frecuentemente mal clasificados, en ocasiones como shortage u on_time_confirmation. El caso de test T07 se predijo incorrectamente como delivery_delay en lugar de shortage. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo de 1,1B, la inferencia en fp16 requiere aproximadamente 2-3 GB, y en cuantización de 4 bits podría caber en menos de 1 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM debería poder ejecutar el modelo base en fp16; no se especifican GPU de datacenter.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque el dato no está verificado en la model card.
- Opciones de despliegue: Transformers + PEFT (verificado en Google Colab); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SnapRoll Supplier Classifier (este) | 1,1B + LoRA | no disponible | 82,4% | apache-2.0 | Hugging Face |
| BART zero-shot (baseline del autor) | no disponible | no disponible | 92,2% | no disponible | no disponible |
| TinyLlama-1.1B-Chat-v1.0 sin entrenar | 1,1B | no disponible | 33,3% | apache-2.0 | Hugging Face |

No se dispone de comparativas con otros clasificadores de correos de proveedores ni con modelos especializados equivalentes en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de datos es sintético y pequeño (240 ejemplos de entrenamiento, 51 de test), por lo que la generalización a correos reales de proveedores no está garantizada.
- El modelo fine-tuneado rinde peor que el baseline zero-shot con BART (82,4% frente a 92,2%), lo que cuestiona su utilidad práctica frente a alternativas más simples.
- La pérdida de entrenamiento se aproximó a cero, lo que indica posible sobreajuste.
- Se producen errores en mensajes de shortage y delivery_delay; el caso T07 se clasificó erróneamente como delivery_delay en lugar de shortage.
- Las predicciones deben ser revisadas por una persona antes de tomar decisiones operativas.
- No se documentan sesgos específicos, pero al entrenarse con datos sintéticos puede reflejar los sesgos de su generación.
- Riesgo de alucinación: al ser un clasificador de cuatro clases, el riesgo se manifiesta como etiquetas incorrectas más que como texto inventado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe tenerse en cuenta la licencia del modelo base TinyLlama y la falta de garantías sobre el rendimiento en producción.
- No se especifican idiomas soportados ni longitud de contexto efectiva para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanyaraiiii/snaproll-supplier-classifier
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
