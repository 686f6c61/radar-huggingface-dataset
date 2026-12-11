# Rockerleo/partial-credit-grpo

## Resumen

partial-credit-grpo es un modelo de verificación de hechos (fact-verification) y atribución de evidencia, desarrollado por el usuario Rockerleo como parte del ensemble Partial Credit E7 para la competición White Circle Halo (pista ft-hf, liderada por @MohitGoyal09 con @isthatananya). Se construye sobre Qwen/Qwen3-4B-Instruct-2507 mediante un ajuste fino con LoRA que posteriormente se fusiona en los pesos base, seguido de una ronda de GRPO offline con la librería Halo.

El modelo resuelve una tarea concreta: dado un par formado por una afirmación y un conjunto de pasajes de evidencia, debe emitir una etiqueta de veracidad y los identificadores de los pasajes que sustentan la decisión, en formato JSON estricto. La recompensa del GRPO penaliza con -2 las respuestas "supported" falsas, lo que orienta el entrenamiento hacia la reducción de falsas confirmaciones, un fallo crítico en sistemas de atribución.

Con 4.022 millones de parámetros y una ventana de contexto heredada de Qwen3-4B-Instruct-2507, es un modelo compacto pensado para despliegue en producción con requisitos de hardware moderados. Su relevancia radica en su especialización estrecha: no es un modelo generalista, sino un componente de un pipeline de verificación con métricas publicadas sobre el conjunto de test de WiCE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA fusionado y GRPO offline |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible; pesos publicados en safetensors (sin GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA (partial-credit-qwen3-4b) que después se fusionó en los pesos, dando lugar a un checkpoint denso estándar compatible con transformers y text-generation-inference. Posteriormente se ejecutó una ronda de GRPO offline con la librería Halo, con una función de recompensa que asigna -2 a cualquier respuesta "supported" incorrecta.

Los datos de entrenamiento derivan de WiCE (Kamoi et al., EMNLP 2023), con anotaciones bajo ODC-BY y textos sujetos a CC BY-SA y términos de Common Crawl. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de esta procedencia. La innovación técnica principal es el uso de GRPO con recompensa asimétrica orientada a penalizar falsas confirmaciones, junto con un formato de salida JSON restringido (`{"label": ..., "evidence": [ids]}`) y decodificación greedy limitada a 96 tokens nuevos.

## Capacidades

- Verificación de afirmaciones contra pasajes de evidencia, emitiendo una etiqueta de veracidad y los identificadores de los pasajes que la sustentan.
- Salida estructurada en JSON con etiqueta y lista de evidencias, adecuada para consumo programático.
- Atribución de evidencia: selecciona los pasajes concretos que respaldan la decisión, no solo la etiqueta.
- Reducción de falsas confirmaciones gracias a la recompensa GRPO que penaliza "supported" incorrectos.
- Integración en ensembles por votación mayoritaria (el sistema presentado combina siete miembros).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Verificación automática de afirmaciones en redacciones periodísticas: el modelo recibe una afirmación y los pasajes recuperados por un buscador, y devuelve la etiqueta y los IDs de evidencia, permitiendo a un editor revisar solo las confirmaciones con respaldo explícito.
- Moderación de contenido factual en foros o redes: se ejecuta sobre afirmaciones candidatas junto con documentos de referencia y se filtran las que el modelo marca como no soportadas o falsas.
- Auditoría de respuestas de un RAG: se pasa la respuesta generada junto con los fragmentos recuperados y el modelo comprueba si cada afirmación está realmente respaldada por las fuentes citadas.
- Control de calidad en bases de conocimiento: se valida cada entrada contra sus fuentes y se detectan entradas con evidencia insuficiente antes de publicarlas.
- Componente de un ensemble de verificación: se despliega junto con otros seis modelos y se agrega por votación mayoritaria mediante `python -m partial_credit.eval_ensemble`, reduciendo la varianza de un único modelo.
- Filtrado previo en pipelines de anotación humana: el modelo preetiqueta pares afirmación-evidencia y los anotadores solo revisan los casos dudosos, con la ventaja de que la salida ya incluye los IDs de evidencia.
- Evaluación de atribución en investigación: sirve como línea base reproducible sobre WiCE para comparar técnicas de GRPO o de selección de evidencia.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test de WiCE (358 afirmaciones, decodificación greedy, una sola semilla de entrenamiento):

| Metrica | Valor |
|---|---|
| Macro-F1 | 0,726 |
| Accuracy | 0,763 |
| False assurance | 0,154 |
| Supported recall | 0,793 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 8 GB solo para pesos, más overhead de activaciones y KV cache; presupuesto práctico de 10-12 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB de pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2,5-3 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16 y en tarjetas de 8 GB con cuantización.
- Opciones de despliegue: transformers, text-generation-inference (el repo incluye la etiqueta text-generation-inference y endpoints_compatible), vLLM. No se distribuyen pesos GGUF, por lo que llama.cpp y Ollama requerirían conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada. La generación está limitada a 96 tokens nuevos en modo greedy, lo que acota el coste por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| partial-credit-grpo | 4.022 M | no disponible | Verificación de hechos y atribución (WiCE) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | Propósito general, instrucciones | Apache 2.0 | Hugging Face |
| Resto de miembros del ensemble Partial Credit E7 | no disponible | no disponible | Verificación de hechos | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Especialización estrecha: está entrenado para el formato y la tarea de WiCE; fuera de ese dominio su comportamiento no está caracterizado.
- Riesgo de alucinación en la evidencia: aunque la recompensa penaliza falsas confirmaciones, la tasa de false assurance publicada es de 0,154, es decir, aproximadamente una de cada seis respuestas "supported" podría ser incorrecta.
- El resultado de referencia corresponde a una sola semilla de entrenamiento y a 358 afirmaciones, por lo que la varianza de las métricas no está acotada.
- El sistema que se presentó a la competición es la votación mayoritaria de siete modelos; el rendimiento de este miembro aislado es inferior al del ensemble.
- Idiomas soportados no documentados; no hay garantía de funcionamiento fuera del inglés de WiCE.
- Longitud de contexto no documentada en la model card; conviene verificar los límites reales antes de usarlo con muchos pasajes.
- La salida requiere respetar el formato JSON y las funciones `prompt_messages(...)` de `partial_credit/task.py`; un prompt distinto puede degradar el rendimiento.
- Los datos de entrenamiento derivan de WiCE con anotaciones ODC-BY y textos bajo CC BY-SA y términos de Common Crawl; conviene revisar las obligaciones de atribución aplicables al uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Rockerleo/partial-credit-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper de WiCE (Kamoi et al., EMNLP 2023): no disponible en la información proporcionada
- Repositorio de la librería Halo: no disponible en la información proporcionada
- Blog o demo de la White Circle Halo Competition: no disponible en la información proporcionada
