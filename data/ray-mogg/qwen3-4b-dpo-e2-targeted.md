# ray-mogg/qwen3-4b-dpo-e2-targeted

## Resumen

qwen3-4b-dpo-e2-targeted es un adaptador LoRA entrenado por el usuario ray-mogg sobre el modelo Qwen3-4B-Instruct-2507 de Qwen, publicado en Hugging Face en diciembre de 2026. Se trata de un fine-tuning mediante DPO (Direct Preference Optimization) con la librería TRL y PEFT, lo que indica que el objetivo del entrenamiento es alinear el comportamiento del modelo base con preferencias humanas o de un modelo juez, presumiblemente en un dominio o conjunto de tareas concretos, tal como sugiere el sufijo "targeted" del nombre.

A diferencia de un modelo completo, este repositorio contiene únicamente los pesos del adaptador (aproximadamente 0,1 GB), por lo que debe combinarse con el modelo base Qwen/Qwen3-4B-Instruct-2507 en tiempo de carga. El modelo base es un modelo instruido de 4 mil millones de parámetros de la familia Qwen3, con arquitectura transformer densa y soporte de contexto largo.

La ficha técnica del repositorio está prácticamente vacía: la model card usa la plantilla por defecto y casi todos los campos indican "More Information Needed". Por tanto, no hay documentación sobre los datos de entrenamiento, los hiperparámetros, la evaluación ni la licencia, lo que limita la capacidad de evaluar el adaptador antes de probarlo directamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre Qwen3-4B-Instruct-2507 (transformer decoder denso) |
| Parametros totales | no disponible (el modelo base tiene 4 mil millones de parámetros aprox.) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo sino un adaptador LoRA (Low-Rank Adaptation), una técnica de fine-tuning parametralmente eficiente (PEFT) que congela los pesos del modelo base y entrena únicamente matrices de bajo rango insertadas en las capas de atención y, en su caso, de los MLP. Esto reduce drásticamente el tamaño del checkpoint (0,1 GB frente a los ~8 GB del modelo base en fp16) y el coste de entrenamiento.

El método de entrenamiento es DPO (Direct Preference Optimization), implementado con la librería TRL de Hugging Face. DPO optimiza el modelo directamente sobre pares de respuestas preferidas y rechazadas, sin necesidad de un modelo de recompensa intermedio como en el RLHF clásico. El sufijo "e2-targeted" sugiere una segunda época o experimento con un conjunto de datos de preferencias dirigido a un dominio específico, aunque el repositorio no documenta el dataset, el rango LoRA, la tasa de aprendizaje ni el hardware empleado. La versión de PEFT usada es la 0.22.0.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507 (pipeline text-generation, tag "conversational").
- Alineación de preferencias mediante DPO sobre el modelo base, presumiblemente orientada a mejorar el estilo, la utilidad o el cumplimiento de instrucciones en un dominio concreto ("targeted").
- Las capacidades del modelo base (razonamiento, código, matemáticas, soporte de herramientas, multilingüidad) deberían conservarse en gran medida tras aplicar el adaptador, aunque no hay evaluaciones que lo confirmen.
- No hay evidencia de capacidades añadidas específicas: el repositorio no documenta vision, audio, tool calling ni ningún modo especial.

## Casos de uso

- Prueba y comparación de alineación DPO: cargar el adaptador sobre Qwen3-4B-Instruct-2507 con PEFT para comparar sus respuestas con las del modelo base en el dominio objetivo del entrenamiento.
- Investigación reproducible sobre PEFT/TRL: usar el checkpoint como ejemplo de un pipeline DPO con LoRA en un modelo de 4B, útil para quien aprenda a montar este tipo de entrenamientos.
- Punto de partida para fine-tuning adicional: continuar el entrenamiento desde este adaptador con más datos de preferencias del mismo dominio.
- Asistente conversacional ligero: una vez fusionado con el modelo base, desplegar un chatbot de 4B en hardware modesto, si la calidad de las respuestas resulta aceptable tras la prueba manual.
- Generación de texto en aplicaciones locales: integración en pipelines con transformers + PEFT para tareas de texto genérico con el sesgo de alineación del DPO.
- Prototipado de agentes de bajo coste: dado el tamaño reducido del modelo base, puede servir para experimentos de agentes locales, aunque sin garantías documentadas de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador ocupa unos 0,1 GB, pero para inferencia hay que cargar además el modelo base Qwen3-4B-Instruct-2507: aproximadamente 8 GB en fp16/bf16, unos 4 GB en cuantización de 8 bits y unos 2-3 GB en 4 bits (estimaciones, no datos publicados).
- Cabe con holgura en GPUs de consumo: una RTX 4090 (24 GB) o incluso una RTX 3060 de 12 GB en fp16, y en 4 bits también en GPUs de 6-8 GB.
- Carga con transformers + peft mediante `PeftModel.from_pretrained`, o fusión del adaptador con `merge_and_unload` para inferencia sin dependencia de PEFT.
- Despliegue compatible con vLLM (que soporta adaptadores LoRA), llama.cpp (tras fusionar y convertir a GGUF), TGI y Ollama (tras conversión).
- No hay datos publicados de latencia ni throughput; dependerán del modelo base y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Licencia | Notas |
|---|---|---|---|---|
| ray-mogg/qwen3-4b-dpo-e2-targeted | Adaptador LoRA DPO | ~0,1 GB de pesos de adaptador | no disponible | Sin documentación ni benchmarks |
| Qwen/Qwen3-4B-Instruct-2507 | Modelo base completo | 4B aprox. | Apache 2.0 | Modelo instruido de referencia, bien documentado |
| Otros adaptadores LoRA DPO sobre Qwen3-4B | Adaptador LoRA | variable | variable | Categoría amplia en Hugging Face; comparación concreta no disponible |

## Limitaciones y advertencias

- La model card está vacía (plantilla sin rellenar): no hay información sobre datos de entrenamiento, hiperparámetros, evaluación ni intención del autor, lo que dificulta juzgar la calidad del fine-tuning.
- Licencia no declarada: el modelo base Qwen3-4B-Instruct-2507 se distribuye bajo Apache 2.0, pero conviene verificar los términos antes de cualquier uso comercial del adaptador.
- Cero descargas y cero likes en el momento de la ficha: no hay retroalimentación de la comunidad ni validación de terceros.
- Riesgo de regresión respecto al modelo base: un DPO con datos de baja calidad puede degradar el razonamiento o introducir sesgos no documentados; se recomienda evaluar antes de usar en producción.
- Sesgos y riesgo de alucinación: heredados del modelo base y potencialmente amplificados por el DPO; no hay análisis de sesgos publicado.
- Idiomas soportados no documentados; el modelo base es multilingüe, pero el efecto del fine-tuning sobre idiomas concretos es desconocido.
- No hay instrucciones de uso (sección "How to Get Started" vacía), por lo que la integración requiere conocimientos de PEFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray-mogg/qwen3-4b-dpo-e2-targeted
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Librería PEFT: https://github.com/huggingface/peft
- Librería TRL (DPO): https://github.com/huggingface/trl
- Calculadora de impacto de carbono citada en la model card: https://mlco2.github.io/impact#compute
- Artículo de referencia de emisiones: https://arxiv.org/abs/1910.09700
