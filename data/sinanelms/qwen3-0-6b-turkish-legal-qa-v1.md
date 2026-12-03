# sinanelms/Qwen3-0.6B-Turkish-Legal-QA-v1

## Resumen

Qwen3-0.6B-Turkish-Legal-QA-v1 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario sinanelms, orientado a la respuesta de preguntas jurídicas en turco. El modelo parte de la arquitectura transformer densa de Qwen3 y se ha entrenado sobre el conjunto de datos sinanelms/hukukisorularV2, compuesto por 278.550 pares pregunta-respuesta de derecho turco limpios (281.550 registros totales incluyendo validación y test). Su proposito es ofrecer un asistente legal de bolsillo que pueda ejecutarse en dispositivos de bajos recursos, incluidos CPU sin GPU dedicada.

La relevancia de este modelo radica en su extrema ligereza: con 751.632.384 parametros totales (segun los pesos en safetensors) y un tamano de repositorio de 1,5 GB, es capaz de ejecutarse en entornos edge. La model card reporta una version cuantizada GGUF Q4_K_M de tan solo 0,48 GB (461,8 MiB) que alcanza 78,36 tokens por segundo en CPU, lo que lo situa como una opcion viable para despliegues con recursos minimos.

El modelo se distribuye bajo licencia Apache 2.0, soporta unicamente el idioma turco y esta pensado para generacion de texto conversacional. No obstante, el propio autor advierte que su uso es academico y que no sustituye el asesoramiento juridico profesional, recomendando modelos mayores de la misma familia para casos complejos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 751.632.384 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (0,48 GB); pesos originales en bfloat16 |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF (version cuantizada separada) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3-0.6B, un transformer denso de la familia Qwen3. El ajuste fino se realizo sobre el dataset sinanelms/hukukisorularV2, que contiene 278.550 ejemplos de entrenamiento, 2.000 de validacion y 1.000 de test, todos ellos pares de pregunta-respuesta juridicos en turco. La model card indica el uso de LoRA (etiqueta lora) como tecnica de adaptacion sobre el modelo base.

Los datos de validacion muestran una reduccion significativa de la perdida: la validacion inicial (paso 0) partia de una val loss de 2,8433 y una perplejidad de 17,17, mientras que el resultado final alcanzo una val loss de 1,3334 y una perplejidad de 3,79. La evaluacion distingue entre ejemplos dentro del dominio (in_domain, val loss 1,3044) y ejemplos con estatutos no vistos (unseen_statute, val loss 1,3606), lo que sugiere cierta capacidad de generalizacion a normativa no presente literalmente en el entrenamiento. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en turco, orientada a preguntas y respuestas sobre derecho turco.
- Respuesta a consultas sobre plazos procesales y normativa (por ejemplo, la model card incluye un ejemplo sobre los plazos de interposicion de demanda segun el articulo 7 de la ley IYUK).
- Capacidad de responder preguntas de tipo si/no con una precision reportada del 77,78% (14 de 18) en el conjunto de evaluacion test_100.
- Identificacion de referencias legales: la metrica Law F1 alcanza 0,736 y la de articulo exacto (Exact Art F1) 0,488.
- Soporte de plantilla de chat (apply_chat_template) con rol de sistema configurable para definir el comportamiento del asistente.
- Modo de generacion sin etiquetas think (enable_thinking=False en el ejemplo de uso), lo que evita la emision de razonamiento explicito.
- No se reporta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia juridica de primer nivel en turco: el modelo puede responder consultas frecuentes sobre plazos, procedimientos y normativa basica, sirviendo como orientacion inicial antes de consultar a un profesional. Su tamano reducido permite integrarlo en aplicaciones moviles o web sin infraestructura costosa.
- Despliegue en dispositivos edge y CPU de bajos recursos: con la version GGUF Q4_K_M de 0,48 GB y una velocidad de 78,36 t/s en CPU, es adecuado para entornos sin GPU, como terminales de consulta en oficinas o kioscos de informacion juridica.
- Prototipado rapido de asistentes legales: investigadores y desarrolladores pueden usar el modelo para validar flujos conversacionales y plantillas de prompt antes de escalar a modelos mayores de la misma familia (1.7B, 4B).
- Filtrado y clasificacion de consultas juridicas: la capacidad de responder preguntas si/no con un 77,78% de acierto permite usarlo como primer filtro para derivar consultas a especialistas o a documentacion especifica.
- Generacion de borradores de respuestas informativas: el modelo puede redactar explicaciones preliminares sobre conceptos juridicos turcos que luego un profesional revise y complete.
- Educacion y formacion juridica: como herramienta de practica para estudiantes de derecho turco, permitiendo formular preguntas y obtener respuestas con referencias normativas, siempre con supervision docente.
- Investigacion sobre ajuste fino de modelos pequenos en dominios especializados: sirve como caso de estudio de LoRA sobre Qwen3-0.6B con un dataset juridico de gran tamano relativo al modelo.

## Benchmarks y rendimiento

Los datos de evaluacion proceden del conjunto test_100, ejecutado en CPU con la cuantizacion Q4_K_M, segun la model card:

| Metrica | Resultado |
|---|---|
| Tamano GGUF | 0,48 GB (461,8 MiB) |
| Velocidad de generacion en CPU | 78,36 t/s |
| Token F1 (global) | 0,238 |
| Token F1 (in_domain) | 0,256 |
| Token F1 (unseen_statute) | 0,219 |
| Law F1 | 0,736 |
| Exact Art F1 (global) | 0,488 |
| Exact Art F1 (in_domain) | 0,594 |
| Exact Art F1 (unseen_statute) | 0,380 |
| Precision si/no | 77,78% (14/18) |
| Higiene (CJK / cirilico / etiquetas think) | 0 / 0 / 0 |
| Repeticiones / 384 segmentos | 14 / 8 |
| Val loss final | 1,3334 |
| Perplejidad final | 3,79 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,5 GB para los pesos mas overhead de activaciones; cabe en cualquier GPU consumer con 4 GB o mas.
- Version GGUF Q4_K_M: 0,48 GB, ejecutable en CPU sin GPU dedicada; velocidad reportada de 78,36 t/s en CPU.
- GPU recomendadas: no se especifican en la model card; por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente. Tambien puede ejecutarse en A100/H100 aunque no es su objetivo.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales, e incluso en CPU.
- Opciones de despliegue: transformers (con device_map="auto"), llama.cpp/Ollama mediante la version GGUF, y text-generation-inference (la etiqueta text-generation-inference y endpoints_compatible aparece en los tags del repositorio).
- Latencia y throughput: 78,36 t/s en CPU con Q4_K_M segun la evaluacion del autor; no se reportan datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Turkish-Legal-QA-v1 | 751,6 M | no disponible | Apache 2.0 | QA juridica en turco, edge | Hugging Face (safetensors + GGUF) |
| Qwen3-1.7B-Turkish-Legal-QA-v1 | no disponible | no disponible | no disponible | QA juridica en turco, mayor capacidad | Hugging Face (recomendado por el autor) |
| Qwen3-4B-Turkish-Legal-QA-v1 | no disponible | no disponible | no disponible | QA juridica en turco, mayor capacidad | Hugging Face (recomendado por el autor) |
| Gemma4-E2B-Turkish-Legal-QA-v4-GGUF | no disponible | no disponible | no disponible | QA juridica en turco, formato GGUF | Hugging Face (recomendado por el autor) |

Los tres modelos alternativos son variantes de mayor tamano de la misma familia de ajustes finos juridicos del autor, citadas en su propia model card como opciones preferibles cuando el hardware lo permite. No se dispone de datos de benchmarks comparativos entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El limite de 0,6B parametros provoca bucles de repeticion en respuestas largas o ante preguntas juridicas complejas; la evaluacion reporta 14 repeticiones en 100 casos y 8 cortes en 384 segmentos.
- El Token F1 global es bajo (0,238), lo que indica que la coincidencia literal con las respuestas de referencia es limitada; la utilidad practica depende de la revision humana.
- El modelo solo soporta turco; no se ha entrenado ni evaluado en otros idiomas.
- Esta orientado a investigacion academica y no sustituye el asesoramiento juridico profesional, tal como advierte el autor.
- Riesgo de alucinacion inherente a los modelos de lenguaje pequenos, especialmente en la cita de articulos o normativa no vista durante el entrenamiento (Exact Art F1 de 0,380 en unseen_statute).
- La licencia Apache 2.0 permite uso comercial, pero el autor no garantiza la exactitud juridica de las respuestas en produccion.
- No se dispone de informacion sobre sesgos especificos, composicion detallada del dataset ni longitud de contexto soportada.
- Para casos de uso con requisitos de precision elevados, el autor recomienda explicitamente migrar a las variantes de 1.7B o 4B.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/sinanelms/Qwen3-0.6B-Turkish-Legal-QA-v1
- Version GGUF: https://huggingface.co/sinanelms/Qwen3-0.6B-Turkish-Legal-QA-v1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Variante 1.7B: https://huggingface.co/sinanelms/Qwen3-1.7B-Turkish-Legal-QA-v1
- Variante 4B: https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v1
- Variante Gemma4-E2B GGUF: https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF
