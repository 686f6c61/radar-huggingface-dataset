# PGRG/Ling-3.0-tiny-KK-Alpha0.5-step100

## Resumen

Ling-3.0-tiny-KK-Alpha0.5-step100 es un ajuste fino del modelo base inclusionAI/Ling-3.0-tiny publicado por el usuario PGRG en el Hub de Hugging Face. Se trata de un experimento de alineación de direcciones de Adam entre el prompt y la respuesta (mezcla con peso 0.5 para el prompt) entrenado durante tan solo 100 pasos con tasa de aprendizaje 1e-6 y semilla 42 sobre el conjunto de datos sintético "Knights and Knaves". El resultado es un checkpoint de inferencia en BF16 (con 59 tensores conservados en FP32) que alcanza un 88,33 % de precisión en dominio promediando tres semillas de evaluación.

El modelo conserva la arquitectura del base, etiquetada en el Hub como `bailing_hybrid`, un diseño híbrido de atención y estado recurrente propio de la familia Ling, con aproximadamente 7.893 millones de parámetros en los pesos completos. El repositorio ocupa 15,8 GB y se distribuye en safetensors fragmentados, con el formato estándar de Transformers en la raíz y los ficheros originales por rango en `rank_shards/`.

Su relevancia es acotada pero técnica: sirve como referencia reproducible de una técnica concreta de ajuste (mezcla de direcciones de Adam prompt/respuesta) y como ejemplo de cómo empaquetar pesos procedentes de un entrenamiento multi-rango en el formato estándar de Transformers sin alojar código Python personalizado en el repositorio. No es un modelo de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (etiqueta del Hub; modelo base inclusionAI/Ling-3.0-tiny) |
| Parametros totales | 7.893.392.800 (~7,89 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16 con 59 tensores en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (indexado en la raiz y shards originales en `rank_shards/rank-0..3.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de inclusionAI/Ling-3.0-tiny, un transformer con arquitectura etiquetada como `bailing_hybrid`, que combina mecanismos de atención con componentes híbridos de tipo estado (no se detalla en la información disponible la proporción exacta de capas ni el mecanismo de atención lineal). El ajuste se realiza sobre los pesos del base fijado en la revisión `9a98e35fe1c9ee255f78dd64771c7ae15a799481`.

El entrenamiento es deliberadamente mínimo: 100 pasos con tasa de aprendizaje 1e-6, semilla 42, sobre el conjunto "Knights and Knaves", un dominio de razonamiento lógico donde se plantean problemas de caballeros (que dicen la verdad) y bribones (que mienten). La innovación metodológica declarada es la mezcla de las direcciones de Adam del prompt y de la respuesta con un peso de 0,5 para el prompt, un enfoque de ajuste fino orientado a controlar el sesgo de actualización entre la parte de entrada y la de salida. El checkpoint resultante es únicamente de inferencia: no se ha publicado la receta completa de datos ni el pipeline de evaluación más allá de la precisión en dominio reportada (88,33 % en tres semillas). Los pesos se distribuyen con nombres, formas y dtypes originales, y el repositorio incluye un `checksums.json` con digestos SHA256 para verificación de integridad.

## Capacidades

- Generación de texto conversacional en el dominio de entrenamiento (razonamiento lógico tipo caballeros y bribones).
- Razonamiento lógico estructurado y respuesta a problemas de restricciones booleanas.
- Generación de texto básica heredada del modelo base.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de técnicas de ajuste de direcciones de Adam: el modelo constituye un punto de referencia reproducible (LR 1e-6, 100 pasos, semilla 42, alpha 0,5) para comparar el efecto de la mezcla prompt/respuesta en el rendimiento sobre un dominio controlado.
- Benchmark interno de razonamiento lógico: con una precisión en dominio del 88,33 % promediada sobre tres semillas, puede usarse como línea base para medir regresiones o mejoras al aplicar otros métodos de ajuste sobre Ling-3.0-tiny.
- Investigación sobre sobreajuste en dominios sintéticos: 100 pasos sobre un único conjunto temático permiten estudiar cómo evoluciona la precisión en dominio frente a la degradación de capacidades generales.
- Validación de pipelines de carga de pesos multi-rango: el repositorio demuestra cómo reconstruir un `state_dict` completo a partir de ficheros `rank_shards` disjuntos y cargarlo con `strict=True` en Transformers.
- Verificación de integridad de artefactos: los digestos SHA256 de `checksums.json` sirven como caso de prueba para pipelines de auditoría de modelos en entornos regulados.
- Repro ducción de experimentos de alineación: al fijar revisión base, semilla y número de pasos, el checkpoint permite replicar el experimento y comprobar la varianza entre semillas de evaluación.
- Docencia y formación técnica: ejemplo didáctico de un ajuste fino corto con cuantificación mixta de precisión (BF16 con 59 tensores FP32 preservados).

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Precision en dominio (Knights and Knaves), media de 3 semillas de evaluacion | 88,33 % | Dato declarado en la model card |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos (7,89 mil millones de parámetros), más overhead de activaciones y KV cache; el repositorio ocupa 15,8 GB.
- Con cuantización a 8 bits: del orden de 8-9 GB; a 4 bits: del orden de 4-5 GB (estimaciones calculadas a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 24 GB para BF16 sin compresión; RTX 3090/4080 o inferiores con cuantización.
- Cabe en GPU de consumo (RTX 4090, 3090) en BF16 con margen justo; en tarjetas de 16 GB requeriría cuantización.
- Opciones de despliegue: la carga documentada es manual mediante `transformers` con `trust_remote_code=True` y la revisión fijada del base, combinando `AutoModelForCausalLM.from_config` con la carga de shards por rango. No se proporcionan instrucciones para vLLM, llama.cpp, Ollama o TGI; la integración con ellos no está verificada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ling-3.0-tiny-KK-Alpha0.5-step100 (este) | ~7,89 mil millones | no disponible | MIT | Hub, 8 descargas | Ajuste fino experimental sobre Knights and Knaves |
| inclusionAI/Ling-3.0-tiny | no disponible en la informacion | no disponible | no disponible en la informacion | Hub (modelo base) | Modelo base del que deriva; capacidades generales sin evaluar aqui |
| Otros ajustes de Ling-3.0-tiny | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un checkpoint de investigación con 8 descargas y 0 likes; no hay evidencia de uso en producción ni de validación fuera del dominio de entrenamiento.
- El entrenamiento se limita a 100 pasos sobre un único conjunto sintético; es esperable un sobreajuste marcado al dominio de caballeros y bribones y una degradación de capacidades generales no cuantificada.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de un ajuste tan corto sobre un base general, el comportamiento fuera de dominio debe considerarse incierto.
- Idiomas soportados no disponibles: no se puede asumir multilingüismo más allá de lo que ofrezca el base.
- La carga requiere `trust_remote_code=True` y una revisión concreta del modelo base (`9a98e35fe1c9ee255f78dd64771c7ae15a799481`); si esa revisión o el código remoto cambian, el procedimiento puede fallar. El repositorio no aloja código Python personalizado.
- Licencia MIT: permite uso comercial sin restricciones declaradas, pero al derivar de un modelo base cuyo licenciamiento no se detalla en la información disponible, conviene verificar los términos de inclusionAI/Ling-3.0-tiny antes de un uso comercial.
- Longitud de contexto y estrategia de atención no disponibles: impide planificar cargas de trabajo con ventanas largas.
- El formato de pesos está pensado para inferencia; no se garantiza que el checkpoint sea reanudable para entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Ling-3.0-tiny-KK-Alpha0.5-step100
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revisión base fijada: 9a98e35fe1c9ee255f78dd64771c7ae15a799481 (en el repositorio inclusionAI/Ling-3.0-tiny)
