# vishwanathtanmai/nova-medical-beta

## Resumen

`nova-medical-beta` es un modelo compacto de clasificación de síntomas clínicos en inglés, desarrollado por el usuario de Hugging Face `vishwanathtanmai` y entrenado de extremo a extremo con el framework propio `nova-llm 0.7.2`. Se trata de un encoder tipo BERT de aproximadamente 65,8 millones de parámetros al que se le añade una cabeza de fusión denominada NOVA-UAC de 0,36 millones de parámetros, lo que da un total de 66,16 millones. Su tarea principal es mapear narrativas de síntomas en lenguaje natural a una de 22 clases diagnósticas.

El modelo se presenta como una alternativa ligera y de baja latencia para prototipado clínico: según la model card, alcanza un 95,75 % de top-1 en un conjunto de test conversacional de 212 muestras y un 98,63 % en un test clínico externo de 731 muestras, con una latencia media de inferencia en CPU de unos 39 ms por muestra. El repositorio ocupa 0,3 GB y se distribuye en formatos safetensors y joblib.

Su relevancia actual es limitada pero concreta: ocupa el nicho de clasificadores biomédicos pequeños y desplegables en CPU, útiles cuando no se quiere depender de un LLM grande para una tarea cerrada de triaje o enrutado de síntomas. No obstante, la información pública es escasa (45 descargas, 1 like, licencia no declarada) y el propio autor lo marca como beta y de uso exclusivamente investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder BERT con cabeza de clasificación y cabeza de fusión NOVA-UAC |
| Parametros totales | 66,16 M (65,80 M encoder + 0,36 M NOVA-UAC) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los ejemplos de la model card truncan a 128 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors, joblib |
| Tarea | Clasificación de texto (22 clases clínicas) |
| Framework de entrenamiento | nova-llm 0.7.2 |
| Latencia media (CPU) | ~39 ms por muestra |

## Arquitectura y entrenamiento

El modelo sigue un esquema de tres etapas documentado en la model card. La primera etapa es un preentrenamiento de modelado de lenguaje enmascarado (MLM) sobre narrativas de síntomas clínicos, con adaptación guiada por ECAL dentro de `nova-llm 0.7.2`; el autor reporta una reducción de perplejidad de 4,81 a 3,33. La segunda etapa es un ajuste supervisado de clasificación en 22 clases diagnósticas con `ECALController`, label smoothing de 0,05 y pesos consolidados independientes, alcanzando un 94,34 % de exactitud en held-out. La tercera etapa añade la cabeza de fusión NOVA-UAC (`nova_uac_v0`), un `nova.Engine` con normalización espectral que combina representaciones neuronales calibradas con representaciones léxicas clínicas, elevando la exactitud a 95,75 %.

Los componentes técnicos citados (`CausalLoRALinear`, `ECALController`, `NOVA-UAC`) pertenecen al framework propietario `nova-llm 0.7.2` del autor y no están descritos en detalle en la información disponible. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO; en un clasificador supervisado de este tipo no sería esperable RLHF, pero el dato no está confirmado. Tampoco se detalla la arquitectura exacta del encoder BERT subyacente (número de capas, dimensiones ocultas, cabezas de atención).

## Capacidades

- Clasificación de narrativas de síntomas en inglés en 22 clases diagnósticas clínicas.
- Salida de probabilidades por clase vía softmax, con soporte de top-k (top-3 en los ejemplos de la model card).
- Fusión de representaciones neuronales y léxicas mediante la cabeza NOVA-UAC.
- Inferencia en CPU con latencia baja (~39 ms por muestra).
- Integración con `transformers` mediante `AutoModelForSequenceClassification` y `pipeline("text-classification")`.
- Servidor REST local (`serve_nova_medical.py`) y CLI (`run_nova_medical.py`) proporcionados por el autor.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio: es un clasificador puro.
- Capacidad multilingüe: no, solo inglés.

## Casos de uso

- Triaje inicial de síntomas en aplicaciones de salud: el modelo recibe una descripción en lenguaje natural del paciente y devuelve las tres clases diagnósticas más probables con sus probabilidades, lo que permite enrutar al paciente hacia el especialista o cuestionario adecuado con una latencia de ~39 ms en CPU.
- Enrutado previo a un LLM grande: usar `nova-medical-beta` como clasificador barato que decide si una consulta médica debe escalarse a un modelo generativo o resolverse con una plantilla, reduciendo coste computacional en pipelines de atención al cliente sanitaria.
- Prototipado académico de sistemas de clasificación clínica: el modelo sirve como baseline ligero (66 M de parámetros) para comparar técnicas de fusión léxico-neuronal o de adaptación de dominio en investigación biomédica.
- Despliegue en entornos con recursos limitados: al caber en CPU y ocupar 0,3 GB en disco, es viable en dispositivos edge, portátiles o contenedores pequeños sin GPU, útil para demos y entornos de desarrollo.
- Filtrado y etiquetado de datasets clínicos: clasificar automáticamente narrativas de síntomas en un corpus para construir conjuntos etiquetados o auditar la distribución de clases antes de entrenar modelos mayores.
- Servicio REST interno de clasificación: el script `serve_nova_medical.py` expone una API local (documentada en `/docs`) que puede integrarse en un microservicio de pre-diagnóstico o en un sistema de formularios clínicos.
- Educación y formación médica: generar ejemplos de mapeo síntoma-diagnóstico con probabilidades para ilustrar casos en materiales docentes, siempre con la advertencia de que no sustituye diagnóstico profesional.

## Benchmarks y rendimiento

| Benchmark | Muestras | Top-1 | Top-3 | Macro F1 |
|---|---|---|---|---|
| Test conversacional primario | 212 | 95,75 % (203/212) | No disponible | 95,79 % |
| Test clínico externo | 731 | 98,63 % (721/731) | 99,59 % (728/731) | 98,43 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con modelos de referencia en la model card. Las cifras anteriores son autoinformadas por el autor y no se acompañan de detalles sobre la construcción de los conjuntos de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66 M de parámetros equivalen a ~264 MB de pesos); en fp16 ~132 MB; no se documentan cuantizaciones específicas.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; no se requiere GPU, ya que la model card reporta latencia de ~39 ms por muestra en CPU.
- Cabe en GPU consumer: sí, en cualquier RTX o incluso en iGPU; también en CPU.
- Opciones de despliegue: `transformers` (AutoModelForSequenceClassification, pipeline), servidor REST local del autor (`serve_nova_medical.py`), CLI (`run_nova_medical.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un encoder de clasificación).
- Latencia y throughput: ~39 ms por muestra en CPU según el autor; no se reporta throughput en GPU ni en batch.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nova-medical-beta | 66,16 M | No disponible | Clasificación de síntomas (22 clases) | No disponible | Hugging Face (45 descargas) |
| BioBERT / PubMedBERT | ~110 M | 512 tokens (típico) | MLM y clasificación biomédica | MIT / Apache-2.0 según variante | Hugging Face, ampliamente usado |
| ClinicalBERT | ~110 M | 512 tokens (típico) | Clasificación clínica | MIT (según variante) | Hugging Face |
| Modelos de clasificación clínica basados en RoBERTa | ~125 M | 512 tokens (típico) | Clasificación clínica | MIT / Apache-2.0 | Hugging Face |

La comparativa es aproximada: no se dispone de benchmarks comunes entre `nova-medical-beta` y los modelos citados, y las cifras de parámetros y contexto de las alternativas son valores típicos de sus familias, no extraídos de la información proporcionada. La principal diferencia de `nova-medical-beta` es su tamaño menor (66 M frente a ~110-125 M) y su cabeza de fusión NOVA-UAC propietaria, a cambio de una licencia no declarada y una documentación mucho más limitada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; el autor indica que es para investigación, prototipado y uso educativo.
- No es un dispositivo médico certificado ni sustituye el diagnóstico clínico profesional; no debe usarse en producción sanitaria sin validación regulatoria.
- Solo inglés: cualquier entrada en otro idioma degradará la clasificación.
- Contexto máximo no documentado; los ejemplos truncan a 128 tokens, por lo que narrativas largas pueden perder información relevante.
- Riesgo de alucinación de clase: al ser un clasificador cerrado de 22 clases, siempre devolverá una de ellas con probabilidad, incluso ante entradas fuera de dominio o ambiguas.
- Sesgos desconocidos: no se documenta la composición demográfica ni geográfica del dataset de entrenamiento, por lo que no se pueden evaluar sesgos por población.
- Resultados autoinformados: los benchmarks (95,75 % y 98,63 %) provienen de la model card sin validación independiente ni detalles del protocolo de evaluación.
- Repositorio con muy poca tracción (45 descargas, 1 like) y estado beta: la API y los scripts pueden cambiar sin aviso.
- Dependencia de componentes propietarios (`nova-llm 0.7.2`, `ECALController`, `NOVA-UAC`) cuyo código y documentación no están descritos en la información disponible.
- El tamaño del repo (0,3 GB) es desproporcionado para 66 M de parámetros, lo que sugiere artefactos adicionales (joblib, scripts) no detallados.

## Enlaces

- Hugging Face: https://huggingface.co/vishwanathtanmai/nova-medical-beta
- Documentación del modelo en el repo: `NOVA_MEDICAL_BETA_DOCUMENTATION.md` (referenciada en la model card, sin URL directa disponible)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
