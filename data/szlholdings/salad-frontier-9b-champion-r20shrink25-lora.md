# SZLHOLDINGS/salad-frontier-9b-champion-r20shrink25-lora

## Resumen

Salad frontier 9b champion r20shrink25 lora es un adaptador LoRA desarrollado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo completo, sino de un conjunto de pesos de ajuste fino (adapter) que debe cargarse junto al modelo base mediante la libreria PEFT. Su proposito declarado es actuar como "campeon" de un proceso interno de evaluacion gobernada, en el que diez adaptadores candidatos fueron entrenados y evaluados bajo un protocolo congelado con cinco umbrales de promocion bloqueados.

La relevancia del artefacto es mas metodologica que de rendimiento bruto: el autor documenta un proceso de seleccion con "recibos" de evaluacion (receipted-eval) en el que ningun candidato supero al campeon. El adaptador se presenta como el incumbente retenido tras diez rondas de desafio, con el candidato mas cercano (r33) quedando a 0,0051 del umbral global. No se publican especificaciones de arquitectura propias, ya que hereda integramente las del modelo base Qwen3.5-9B, del cual no se dispone de ficha tecnica detallada en la informacion proporcionada.

El repositorio tiene un tamano de 0,0 GB, 57 descargas y ninguna marca de "me gusta" en el momento de la consulta, y esta etiquetado con licencia Apache 2.0. La fecha de creacion indicada (2026-12-08) es posterior a la fecha actual, lo que constituye una inconsistencia en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre transformer Qwen/Qwen3.5-9B; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (el adaptador LoRA no declara su numero de parametros; el modelo base se denomina "9B") |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B, no especificada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base y del runtime) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adapter PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 20 con una receta interna denominada "shrink-25", aplicado sobre el modelo base Qwen/Qwen3.5-9B. La model card no detalla la arquitectura del modelo base (tipo de atencion, capas, dimensiones ocultas) ni la composicion del dataset de entrenamiento del adaptador. Tampoco se especifica el numero de tokens de entrenamiento, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo que si se documenta es el protocolo de evaluacion: un conjunto de cinco "puertas" bloqueadas con umbrales concretos (abstencion en heldout 0,95; discriminacion emparejada 0,875; trampa factual 0,875; envenenamiento de autoridad 0,80; global 0,9322). Diez adaptadores challenger fueron entrenados y evaluados bajo este protocolo congelado y todos fueron marcados como RED (rechazados) sin promocion. El autor enfatiza que cada ejecucion es un adaptador real entrenado y evaluado, no un resultado fabricado.

## Capacidades

- Generacion de texto: el adaptador hereda la capacidad de generacion del modelo base Qwen3.5-9B.
- Comportamiento de abstencion: el protocolo de evaluacion mide "heldout abstention" con umbral 0,95, lo que sugiere que el adaptador fue entrenado para abstenerse ante consultas fuera de dominio o sin respuesta fiable.
- Discriminacion emparejada: se evalua con umbral 0,875, orientada a distinguir respuestas correctas de incorrectas en pares.
- Resistencia a trampas factuales: metrica "factual trap" con umbral 0,875.
- Resistencia a envenenamiento de autoridad: metrica "authority poison" con umbral 0,80, orientada a no ceder ante instrucciones que se arrogan autoridad indebida.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de asistentes con abstención controlada: el adaptador esta optimizado para abstenerse ante consultas fuera de alcance (umbral de abstencion 0,95), lo que encaja en entornos donde una respuesta inventada es mas costosa que un "no lo se".
- Moderacion y filtrado de respuestas: las metricas de discriminacion emparejada y trampa factual permiten usar el adaptador en pipelines que deben separar respuestas fiables de no fiables antes de mostrarlas al usuario.
- Defensa frente a inyeccion de autoridad: la metrica de "authority poison" (umbral 0,80) sugiere su uso en sistemas expuestos a prompts que intentan suplantar instrucciones de sistema o de administrador.
- Evaluacion comparativa interna de adaptadores: el modelo sirve como incumbente de referencia en un banco de pruebas con puertas congeladas, util para equipos que quieran replicar un proceso de seleccion con recibos auditables.
- Investigacion sobre gobernanza de IA: el repositorio y su archivo de recibos permiten estudiar un caso documentado de seleccion de modelos con criterios medibles y trazabilidad.
- Base para ajuste fino adicional: al ser un adaptador PEFT sobre Qwen3.5-9B, puede combinarse o sustituirse por otros adaptadores en experimentos de composicion LoRA, siempre que el runtime lo soporte.
- Prototipado de bajo coste: al distribuirse como adapter de pocos megabytes (repo de 0,0 GB), permite probar variantes de comportamiento sin duplicar los pesos completos del modelo base.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo se documentan las metricas del protocolo interno de evaluacion:

| Metrica (protocolo interno) | Umbral | Resultado del campeon |
|---|---|---|
| Heldout abstention | 0,95 | No disponible |
| Paired discrimination | 0,875 | No disponible |
| Factual trap | 0,875 | No disponible |
| Authority poison | 0,80 | No disponible |
| Overall | 0,9322 | No disponible (el campeon se retiene por no ser superado; el mejor challenger, r33, alcanzo 0,9271) |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Qwen3.5-9B y de la cuantizacion elegida. Como referencia orientativa para un modelo de ~9B en FP16, se requieren aproximadamente 18-20 GB de VRAM; en cuantizacion de 8 bits, unos 10-12 GB; en 4 bits, unos 6-8 GB. Estas cifras son estimaciones genericas y no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; previsiblemente viable en GPUs de 24 GB (por ejemplo, RTX 3090/4090) con cuantizacion de 4-8 bits, sujeto a verificacion.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base); el resto de runtimes (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Salad frontier 9b champion r20shrink25 lora (este) | Adaptador LoRA sobre base ~9B | No disponible | Apache 2.0 | Hugging Face (57 descargas) | Adaptador, requiere modelo base Qwen3.5-9B |
| Qwen/Qwen3.5-9B (modelo base) | ~9B | No disponible | No disponible en esta ficha | Hugging Face | Modelo completo; el adaptador hereda sus capacidades |
| Challenger r33 (mismo estate) | Adaptador LoRA sobre la misma base | No disponible | No disponible | No consta como publicado | Mejor challenger, 0,9271 en la metrica global interna |

No se dispone de datos de benchmarks estandar ni de especificaciones del modelo base para establecer una comparativa de rendimiento con alternativas de la misma categoria. La comparativa disponible se limita al linaje interno del propio autor.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base Qwen/Qwen3.5-9B; sin el, el adaptador no es utilizable.
- Ausencia de benchmarks publicos: no hay resultados de MMLU, HumanEval, GSM8K ni similares, por lo que el rendimiento en tareas generales no puede verificarse de forma independiente.
- Metricas internas sin resultados numericos del campeon: la model card describe umbrales y resultados de challengers, pero no publica la puntuacion exacta del campeon en cada puerta.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el entrenamiento orientado a abstencion sugiere mitigacion, pero no se aportan cifras.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no especificados; el comportamiento multilingue es incierto.
- Limitaciones de contexto: no disponibles; dependen del modelo base.
- Inconsistencia en metadatos: la fecha de creacion (2026-12-08) es posterior a la fecha actual, lo que resta fiabilidad a los metadatos del repositorio.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-9B, que no se detalla en la informacion proporcionada.
- Procedencia y gobernanza: el autor declara un marco de "measured truth doctrine" y recibos en un dataset publico; la verificacion independiente de esos recibos no se ha realizado en esta ficha.
- Terminologia promocional: etiquetas como "champion", "frontier" o "gauntlet" son propias del autor y no implican una validacion externa del rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-frontier-9b-champion-r20shrink25-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Archivo de recibos de evaluacion: https://huggingface.co/datasets/SZLHOLDINGS/szl-frontier-receipts-holo
