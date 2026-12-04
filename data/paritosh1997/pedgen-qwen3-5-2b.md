# Paritosh1997/PedGen-Qwen3.5-2B

## Resumen

PedGen-Qwen3.5-2B es un conjunto de adaptadores LoRA (r=16, alpha=32) desarrollados por Paritosh1997 sobre el modelo base Qwen/Qwen3.5-2B. El modelo está especializado en la generación de escenarios urbanos de peatones para simulación con humano en el bucle (Human-in-the-Loop), en el contexto del proyecto PedGen. No se trata de un modelo de propósito general, sino de un ajuste fino orientado a una tarea muy concreta: producir descripciones estructuradas de escenarios de tráfico y comportamiento peatonal que puedan consumirse en un simulador WebVR.

El repositorio incluye dos adaptadores diferenciados. El primero, `city_sft`, se entrenó sobre 6.000 registros con identificadores explícitos y alcanza un 89,9% de exact pass en el conjunto de test no visto, con un 100% de validez de mapa y un 100% de precisión en rechazos. El segundo, `natural_sft_6k`, se entrenó de forma continuada sobre 6.001 registros en lenguaje natural sin identificadores ni coordenadas, logrando un 55,3% de exact pass y un 98,0% de precisión en rechazos, conservando además un 90,1% de exact pass en el conjunto de validación del primer adaptador.

La relevancia del modelo radica en su enfoque de dominio específico: demuestra cómo un modelo pequeño (2B parámetros) ajustado con LoRA puede resolver tareas de generación estructurada con altas tasas de validez y rechazo controlado, algo crítico en entornos de simulación donde una salida mal formada rompe el pipeline. El acceso al repositorio está restringido mediante gate automático, requiriendo declarar afiliación y uso previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores PEFT) sobre transformer Qwen3.5-2B |
| Parametros totales | 2B (modelo base); adaptadores LoRA con r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA de rango 16 y alpha 32 sobre el transformer Qwen/Qwen3.5-2B. Los adaptadores se distribuyen como pesos PEFT en formato safetensors, con un tamano de repositorio de 0,1 GB, lo que confirma que solo se publican los deltas de adaptación y no los pesos completos del modelo base. La arquitectura subyacente corresponde a la familia Qwen3.5, aunque no se detallan en la informacion disponible las características específicas de atención, número de capas o composición del dataset de preentrenamiento del modelo base.

El entrenamiento se realizó en dos fases. La primera, `city_sft`, utilizó 6.000 registros con identificadores explícitos (archivo `data_city/sft.jsonl`), orientados a generar escenarios referenciados por IDs. La segunda, `natural_sft_6k`, aplicó un SFT continuado sobre 6.001 registros en lenguaje natural sin IDs ni coordenadas, buscando generalizar la generación a descripciones textuales. No se especifica si se emplearon técnicas de RLHF o DPO, ni el número total de tokens de entrenamiento. La innovación principal es el diseño de la tarea: generación de escenarios estructurados con control de rechazo (refusal) para entradas inválidas, medido explícitamente en las métricas reportadas.

## Capacidades

- Generación de escenarios urbanos de peatones en formato estructurado, con identificadores y coordenadas (adaptador `city_sft`).
- Generación de escenarios en lenguaje natural sin identificadores ni coordenadas (adaptador `natural_sft_6k`).
- Control de rechazo (refusal) ante entradas inválidas o fuera de dominio, con precisión reportada del 98-100%.
- Producción de salidas validadas contra un mapa (100% map-valid en el adaptador `city_sft`).
- Integración con un reproductor WebVR y código asociado en el repositorio del proyecto.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de escenarios de simulación de tráfico: el adaptador `city_sft` produce escenarios con identificadores y coordenadas válidos al 100% contra el mapa, lo que permite alimentar directamente un simulador sin post-procesado manual.
- Simulación con humano en el bucle (HITL): los escenarios generados se cargan en el reproductor WebVR del proyecto para que un operador humano los valide o modifique en tiempo real.
- Pruebas de seguridad vial: generación masiva de escenarios peatonales variados para evaluar comportamientos de vehículos autónomos en entornos urbanos simulados.
- Generación de descripciones en lenguaje natural: el adaptador `natural_sft_6k` permite producir narrativas de escenarios sin coordenadas, útiles para documentación, revisión por expertos o interfaces conversacionales.
- Filtrado y validación de entradas: la alta precisión de rechazo (98-100%) permite usar el modelo como validador de peticiones de escenario mal formadas antes de pasarlas al simulador.
- Investigación en generación estructurada con modelos pequeños: sirve como referencia de cómo un modelo de 2B con LoRA alcanza altas tasas de validez en tareas de dominio restringido.
- Prototipado rápido de pipelines de simulación: al ser adaptadores de 0,1 GB sobre un base de 2B, el despliegue es ligero y permite iterar sobre el diseño de escenarios sin infraestructura pesada.

## Benchmarks y rendimiento

| Adaptador | Conjunto de evaluacion | Exact pass | Reward | Map-valid | Refusal accuracy |
|---|---|---|---|---|---|
| city_sft | data_city/test (no visto) | 89,9% | no disponible | 100% | 100% |
| natural_sft_6k | data_natural/test (no visto) | 55,3% | 0,810 | no disponible | 98,0% |
| natural_sft_6k | data_city/val | 90,1% | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de adaptadores LoRA sobre un modelo base de 2B, la VRAM depende del modelo base. En fp16 se estiman aproximadamente 4-5 GB; en cuantización de 4 bits, alrededor de 1,5-2 GB (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM para fp16 del base de 2B; RTX 3060, RTX 4060, RTX 4090 para mayor throughput. Para despliegue en producción, A100 o H100 si se sirven múltiples adaptadores.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 o superiores con cuantización.
- Opciones de despliegue: PEFT con transformers, vLLM (soporte de adaptadores LoRA), llama.cpp/Ollama si se convierte el base a GGUF y se aplican los adaptadores, TGI con soporte LoRA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PedGen-Qwen3.5-2B | 2B (base) + LoRA | no disponible | Generación de escenarios peatonales | apache-2.0 | Gate automático en HF |
| Qwen/Qwen3.5-2B | 2B | no disponible | Modelo base de propósito general | no disponible | Público en HF |
| Adaptadores LoRA de dominio específico (genéricos) | Variable | Variable | Tareas restringidas | Variable | Variable |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. La comparación directa más relevante es contra el modelo base Qwen3.5-2B sin ajuste, pero no se reportan métricas de este en la tarea de generación de escenarios.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse sobre un dataset específico de escenarios urbanos, puede reflejar sesgos de la fuente de datos original.
- Riesgo de alucinación: el adaptador `natural_sft_6k` presenta un exact pass del 55,3%, lo que implica que casi la mitad de las generaciones en lenguaje natural no coinciden exactamente con la referencia; requiere validación posterior.
- Limitaciones de contexto o idioma: no se especifican la longitud de contexto ni los idiomas soportados; el entrenamiento parece centrado en inglés técnico de simulación.
- Restricciones de licencia: licencia apache-2.0, que permite uso comercial, pero el repositorio tiene gate automático que exige declarar afiliación y uso previsto; verificar los términos del modelo base Qwen3.5-2B, cuya licencia no se detalla en la información disponible.
- Caveat para producción: el adaptador `city_sft` está optimizado para entradas con IDs explícitos; usar entradas en lenguaje natural con ese adaptador puede degradar el rendimiento. El adaptador `natural_sft_6k` pierde exactitud (55,3%) frente al `city_sft` (89,9%), por lo que la elección del adaptador debe alinearse con el formato de entrada.
- Dependencia del modelo base: los adaptadores no funcionan de forma autónoma; requieren cargar Qwen/Qwen3.5-2B, cuyo acceso y licencia deben verificarse por separado.
- Tamaño de entrenamiento limitado: 6.000 registros por adaptador es un volumen reducido, lo que puede limitar la generalización a dominios urbanos no representados en el dataset.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Paritosh1997/PedGen-Qwen3.5-2B
- Dataset PedGen: https://huggingface.co/Paritosh1997/PedGen-Dataset
- Código y reproductor WebVR: https://github.com/Paritosh97/urbanscenariogenerator
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
