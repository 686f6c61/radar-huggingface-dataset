# Sihyeon02/qwen3-4b-tool-necessity-e1

## Resumen

Qwen3-4b-tool-necessity-e1 es un ajuste fino (fine-tune) del modelo Qwen3-4B-Instruct-2507, desarrollado por Sihyeon02 en el marco de la competición White Circle Halo Competition (track `ft-hf`), con SihyeonJeon como responsable de equipo. El modelo aborda un problema concreto de los asistentes con herramientas: la decisión de cuándo invocar una tool, cuándo pedir un dato que falta, cuándo responder que las herramientas no pueden resolver la petición y cuándo contestar directamente. Según la model card, el Qwen3-4B-Instruct base llama a herramientas con demasiada frecuencia (se contuvo en solo 86 de 200 peticiones de retención), y este checkpoint se post-entrena para calibrar esa decisión.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parámetros totales y un repositorio de 8,1 GB en safetensors, lo que corresponde a pesos en BF16. El entrenamiento combina un adaptador LoRA de rango 16 fusionado a media intensidad, GRPO ambiental (environmental GRPO) y GRPO offline mediante la herramienta Halo 1.3.0, con la semilla de entrenamiento 101 como versión final publicada.

Su relevancia actual radica en que ataca un fallo frecuente en agentes basados en modelos pequeños: el exceso de llamadas a herramientas, que encarece la inferencia y degrada la experiencia. El modelo reporta una mejora de +8,55 puntos en precisión equilibrada de llamada/no llamada sobre el modelo base en un conjunto sellado de 451 ítems, manteniendo el rendimiento en BFCL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el repositorio ocupa 8,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un merge BF16 independiente de Qwen3-4B-Instruct-2507 en la revisión base `cdbee75f17c01a7cc42f958dc650907174af0554`. Sobre esa base se entrenó un adaptador de rango 16 que se aplicó con una fusión a media intensidad, seguido de dos etapas de GRPO: una etapa ambiental (environmental GRPO) y una etapa offline, ambas ejecutadas con Halo 1.3.0. La etapa ambiental equilibra las dos estratos de presupuesto de llamadas en cada bloque, con una asignación de familias proporcional dentro de cada estrato. Los pesos finales corresponden a la semilla de entrenamiento 101.

La innovación principal documentada es la del diseño de la etapa ambiental: en lugar de dejar que la semilla de entrenamiento elija los 48 prompts de esa etapa (lo que producía una proporción de peticiones que requerían llamada muy variable, entre el 46 % y el 73 %, frente al 55 % del pool de 402 prompts), la receta E1 asigna a cada semilla un calendario fijo con ocho prompts de llamada y ocho de no llamada en cada bloque de 16 actualizaciones. Esto reduce la varianza entre semillas y mejora la media en las tres medidas principales. El entrenamiento se ejecutó en GPUs H100 de Modal: las etapas de la semilla 101 y la evaluación del conjunto usado consumieron 48,91 minutos-función de H100, con un coste estimado de 2,19 USD para el GRPO ambiental, 0,27 USD para el GRPO offline y 0,39 USD para la evaluación; el coste de GPU del SFT se estimó en 0,97 USD. Los datos de entrenamiento están fijados en el dataset `Sihyeon02/tool-necessity-e1-data`, en la revisión `d73260737f13b490fc63ffe4377e1ccb1b3b2191`.

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen3-4B-Instruct-2507.
- Decisión calibrada sobre el uso de herramientas: elegir entre llamar a una tool, pedir un detalle que falta, indicar que las herramientas no pueden resolver la petición o responder directamente.
- Soporte de tool calling / function calling, con énfasis en la reducción de llamadas innecesarias.
- Razonamiento multi-paso y comportamiento de agente, evaluado en tareas de registro ejecutadas (executed record tasks).
- Capacidad de completar tareas con menos llamadas y menos tokens de finalización (0,424 llamadas y 29,06 tokens por ítem frente a 0,681 y 59,79 del base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Asistentes con herramientas en producción: el modelo decide de forma calibrada cuándo invocar una tool y cuándo responder directamente, lo que reduce el coste por consulta y la latencia en pipelines de agentes con presupuesto de llamadas limitado.
- Agentes de atención al cliente: puede gestionar conversaciones multi-turno en las que a veces basta con responder y otras veces hay que consultar un sistema externo, evitando llamadas innecesarias a APIs de CRM o de pedidos.
- Orquestación de flujos con function calling: al contener el número de llamadas (0,424 por ítem en tareas de registro), encaja en pipelines donde cada invocación de tool tiene coste económico o de cuota.
- Tareas de registro y formularios: en las 384 tareas de registro ejecutadas, logra éxito sin llamadas en exceso en el 79,69 % de los casos frente al 50,43 % del base, por lo que es adecuado para automatizar altas y actualizaciones de registros con validación.
- Despliegue en entornos con recursos limitados: con 4.022 millones de parámetros y pesos BF16 de 8,1 GB, puede servirse en una sola GPU de gama alta o en configuraciones cuantizadas, lo que facilita su uso en equipos pequeños.
- Evaluación y sustitución de modelos base en agentes existentes: al mantener el rendimiento en BFCL (304 de 339 ítems en ambos modelos), puede sustituir a Qwen3-4B-Instruct-2507 en un agente ya construido sin degradar la precisión de llamadas cuando sí se necesitan.

## Benchmarks y rendimiento

| Benchmark | E1 seed 101 | Qwen3-4B-Instruct-2507 (base) | Notas |
|---|---|---|---|
| When2Call, 451 ítems sellados (precisión equilibrada llamada/no llamada) | 82,34 % | 73,79 % | Cambio pareado de +8,55 puntos, IC 95 % de +5,35 a +11,66; mismos recuentos en semillas de servicio 17, 29 y 43 |
| When2Call, llamadas requeridas realizadas | 138 de 161 | 151 | |
| When2Call, no llamadas mantenidas | 78,97 % | 53,79 % | |
| Tareas de registro ejecutadas, 384 ítems (éxito sin llamadas en exceso) | 79,69 % | 50,43 % | A semillas de servicio 17, 29 y 43 |
| Tareas de registro, llamadas por ítem | 0,424 | 0,681 | |
| Tareas de registro, tokens de finalización por ítem | 29,06 | 59,79 | |
| BFCL, 339 ítems sellados | 304 | 304 | Semilla de servicio 17 |
| IFEval, 200 ítems usados | 79,0 % | 75,0 % | Sin herramientas ofrecidas |
| MMLU, 200 ítems usados | 71,5 % | 70,5 % | Sin herramientas ofrecidas |
| GSM8K, 200 ítems usados | 89,5 % | 88,5 % | Sin herramientas ofrecidas |

En desarrollo, sobre 300 ítems usados de When2Call, E1 promedió 82,33 % de precisión equilibrada (rango 80,50–84,25 %) frente al 80,25 % de la receta fija y el 70,50 % del base. Sobre 711 ítems usados, E1 promedió 81,38 % (80,11–82,53 %) y la receta fija 79,87 % (79,11–80,34 %). La reproducción de la semilla 101 del 13 de diciembre puntuó 80,39 % en 711 ítems, 80,75 % en 300 ítems y 74,91 % en éxito sin exceso en tareas ejecutadas, dentro del rango de las tres semillas. El recibo de la lectura sellada es el SHA-256 `5a729d6d3996704f2871ee1d8a4b028559121d332e74d183e275ed106e57092e`.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,1 GB de pesos más memoria para el contexto y el runtime; en la práctica, se recomienda al menos 12–16 GB de VRAM para BF16 con contexto moderado.
- Cuantización: no se documentan tipos de cuantización en la información disponible; al ser un modelo de 4 000 millones de parámetros, cabría esperar versiones GGUF/AWQ de la comunidad, pero no están publicadas en la información proporcionada.
- GPU recomendadas: H100 (usada en el entrenamiento y la evaluación), A100 y GPUs de consumo de gama alta como RTX 4090 (24 GB) para BF16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 y RTX 3090 en BF16; en GPUs de 8–12 GB requeriría cuantización, no documentada.
- Opciones de despliegue: no se especifican en la model card; al ser un modelo safetensors compatible con la familia Qwen3, se puede servir con vLLM, TGI o transformers, y con llama.cpp/Ollama si se generan pesos GGUF.
- Latencia y throughput: no disponibles; el modelo reporta 0,424 llamadas y 29,06 tokens de finalización por ítem en tareas de registro, lo que reduce el coste de inferencia frente al base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento relevante | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4b-tool-necessity-e1 | 4.022 millones | no disponible | apache-2.0 | 82,34 % en When2Call sellado; 79,69 % de éxito sin exceso en tareas de registro | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.022 millones | no disponible | apache-2.0 | 73,79 % en When2Call sellado; 50,43 % de éxito sin exceso | Hugging Face |
| Receta fija (misma base, entrenamiento previo) | 4.022 millones | no disponible | apache-2.0 | 80,25 % en 300 ítems usados; 70,66 % de éxito sin exceso | No publicada como checkpoint independiente en la información disponible |

No se dispone de datos de otros modelos de la misma categoría (por ejemplo, otros fine-tunes de Qwen3-4B orientados a tool calling) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en la calibración de llamadas a herramientas; fuera de ese dominio su comportamiento es el del Qwen3-4B-Instruct-2507 base, con sus sesgos y limitaciones heredadas.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinaciones; al ser un modelo de 4 000 millones de parámetros, es esperable un riesgo mayor que en modelos de mayor tamaño.
- Los resultados de evaluación se basan en conjuntos de 200 a 711 ítems y en tareas de registro propias del autor; la generalización a otros dominios de tool calling no está verificada.
- La model card no especifica los idiomas soportados ni la longitud de contexto; conviene verificar ambos antes de usarlo en producción multilingüe o con contextos largos.
- Licencia apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones de la licencia del modelo base Qwen3-4B-Instruct-2507 y de los datos de entrenamiento.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, y su validación proviene de un único equipo; no hay evaluación independiente.
- La fecha de creación del repositorio (2026-12-13) es posterior a la fecha habitual de referencia; conviene verificar la integridad de los artefactos antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sihyeon02/qwen3-4b-tool-necessity-e1
- Dataset de entrenamiento: https://huggingface.co/datasets/Sihyeon02/tool-necessity-e1-data
- Revisión fijada del dataset: https://huggingface.co/datasets/Sihyeon02/tool-necessity-e1-data/tree/d73260737f13b490fc63ffe4377e1ccb1b3b2191
- Writeup de la competición: https://huggingface.co/spaces/Sihyeon02/halo-tool-necessity-writeup
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
