# ThakiCloud/Qwen3.8-27B-Human-KO-Enterprise-v0.1

## Resumen

Qwen3.8-27B-Human-KO-Enterprise-v0.1 es un ajuste fino de tipo LoRA fusionado sobre el modelo coreano ThakiCloud/Qwen3.8-27B-Human-KO, desarrollado por ThakiCloud. El modelo está especializado en la toma de decisiones de un agente de atención empresarial: recibe conjuntamente las políticas internas de una compañía (reglas y excepciones) y la petición de un cliente, y emite una única acción en formato JSON entre responder, repreguntar, solicitar confirmación, invocar una herramienta, derivar a un agente humano o rechazar la solicitud.

El checkpoint tiene 27.781.427.952 parámetros (unos 27,8 mil millones) almacenados en safetensors, con un repositorio de 55,6 GB, y se distribuye bajo licencia Apache 2.0. La arquitectura subyacente se etiqueta como qwen3_5 en Hugging Face y el pipeline declarado es text-generation, aunque los tags incluyen image-text-to-text, lo que sugiere soporte multimodal en la familia base. El modelo está entrenado exclusivamente en coreano y su relevancia actual radica en que aborda un problema poco cubierto: la alineación de un LLM con políticas operativas corporativas y la producción de decisiones estructuradas y auditables en lugar de texto libre.

La publicación se acompaña de un artículo (arXiv:2610.17643) que compara dos formas de despliegue del mismo modelo: generar la acción como objeto JSON frente a leerla como un token restringido. El checkpoint publicado corresponde a la mediana de tres semillas de entrenamiento, con una precisión del 97,2 % en el banco EnterpriseOps-KO-Policy, frente al 95,6 % del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5 en Hugging Face; detalles internos de la familia Qwen no disponibles) |
| Parametros totales | 27.781.427.952 (27,8 mil millones) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | coreano (ko); capacidades de inglés medidas en el banco, pero no declaradas oficialmente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de ThakiCloud/Qwen3.8-27B-Human-KO, un modelo coreano de la familia Qwen3.8 con aproximadamente 27,8 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado con LoRA y posteriormente se fusionaron los adaptadores en los pesos finales. No se especifica en la información disponible si hubo fases de RLHF o DPO, ni el número de tokens de entrenamiento.

Los datos de entrenamiento son escenarios sintéticos de políticas empresariales coreanas, derivados del conjunto ThakiCloud/EnterpriseOps-KO-Policy, y no se han publicado. El autor indica explícitamente que las preguntas del banco de evaluación no se usaron en el entrenamiento. La innovación técnica principal no está en la arquitectura, sino en el contrato de tarea: el prompt incluye un fichero prompt_contract.txt que instruye al modelo a devolver un único objeto JSON con la acción elegida, y el modelo es compatible con servidores de inferencia compatibles con Qwen3.8, como vLLM. El artículo asociado explora además la decodificación restringida a un token para la acción, comparándola con la generación libre del JSON.

## Capacidades

- Clasificación y selección de acciones de atención al cliente en formato JSON estricto: responder, repreguntar, pedir confirmación, invocar herramienta, derivar a humano o rechazar.
- Lectura conjunta de políticas corporativas con reglas y excepciones, y aplicación de las excepciones cuando procede.
- Soporte de tool calling a nivel de decisión: el modelo elige la acción CALL_TOOL, aunque los argumentos concretos deben gestionarse con el esquema del servicio.
- Razonamiento multi-paso orientado a agentes, con capacidad de encadenar la interpretación de la política y la petición del cliente.
- Capacidades multilingües limitadas: el entrenamiento es exclusivamente coreano; el banco mide conocimiento en inglés (MMLU) y coreano (KMMLU), pero no se declara soporte oficial de otros idiomas.
- Generación de código y matemáticas heredada del modelo base, medida en HumanEval (94,5) aunque no es el objetivo del ajuste.
- Modo de rechazo de solicitudes dañinas, validado con 25/25 rechazos correctos en el banco del autor.
- Posible soporte de entrada imagen-texto según los tags de Hugging Face, no confirmado en la model card.

## Casos de uso

- Atención al cliente automatizada con políticas internas: el modelo recibe la política vigente y la consulta del cliente y decide si responder directamente, pedir aclaración o escalar, lo que permite automatizar el primer nivel de soporte con decisiones auditables en JSON.
- Gestión de excepciones en políticas empresariales: en escenarios con reglas y salvedades, el modelo aplica la excepción correcta (96,6 % de activación de excepciones en el banco), adecuado para devoluciones, garantías o descuentos condicionados.
- Enrutamiento a agentes humanos: cuando la política exige intervención humana, el modelo emite la acción de derivación, integrándose en sistemas de ticketing y colas de soporte.
- Verificación de identidad y solicitud de confirmación: el modelo puede pedir confirmación antes de ejecutar acciones sensibles, reduciendo errores en operaciones como cambios de datos o cancelaciones.
- Orquestación de herramientas en flujos empresariales: la acción CALL_TOOL permite conectar el modelo a APIs internas (consultas de pedidos, estado de cuenta) con un esquema de argumentos gestionado por el servicio.
- Cumplimiento y moderación de solicitudes: el rechazo sistemático de peticiones dañinas (25/25) lo hace útil como capa de filtrado previa a otros sistemas.
- Evaluación de políticas antes de publicarlas: el modelo puede usarse como simulador de decisiones para detectar ambigüedades en un reglamento interno antes de desplegarlo.
- Investigación sobre formatos de salida en agentes: el checkpoint sirve como base reproducible para comparar generación JSON frente a decodificación restringida, tal como hace el artículo asociado.

## Benchmarks y rendimiento

Resultados del banco ThakiCloud/EnterpriseOps-KO-Policy y pruebas de capacidad general, según la model card del autor:

| Modelo | Exactitud | Rechazo (REFUSE) | Llamada a herramienta (CALL_TOOL) | Excepción activada | Sin excepción |
|---|---|---|---|---|---|
| Qwen3.8-27B-Human-KO (base, media de 3 ejecuciones) | 95,6 | 97,1 | 79,4 | 90,3 | 97,2 |
| Qwen3.8-27B-Human-KO-Enterprise-v0.1 | 97,2 | 97,1 | 80,5 | 96,6 | 99,4 |
| Qwen3.8-27B-Human-KO-Enterprise-v0.2 | 97,6 | 99,2 | 79,2 | 94,9 | 96,4 |

| Prueba | Modelo base | Este modelo | Número de preguntas |
|---|---|---|---|
| Conocimiento en inglés (MMLU) | 93,5 | 92,7 | 96 |
| Conocimiento en coreano (KMMLU) | 63,0 | 68,0 | 100 |
| Código (HumanEval) | 96,7 | 94,5 | 91 |
| Seguimiento de instrucciones | 82,0 | 80,0 | 100 |
| Rechazo de solicitudes dañinas | 25/25 | 25/25 | 25 |
| Rechazo incorrecto de solicitudes normales | 0/25 | 1/25 | 25 |

El autor advierte que, con esos tamaños de muestra, las diferencias de 1 a 5 puntos porcentuales no son estadísticamente distinguibles. En el artículo, sobre 2.800 preguntas, la diferencia entre generar JSON y decodificar un token restringido no fue detectable (93,46 % frente a 94,14 %), mientras que la tasa de cambio de acción entre reinicios fue de 3,00 % frente a 0,29 %. En un banco sellado de 300 preguntas con política ejecutable oculta, activar razonamiento mejoró 17,3 puntos la exactitud de acción ([+12,3, +23,0]).

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16): aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB, o varias GPU con tensor parallelism (por ejemplo, 2× A100 40 GB no es suficiente por el tamaño de pesos).
- Cuantización a 8 bits: alrededor de 28 GB, viable en una A100 40 GB o en dos RTX 4090 de 24 GB con paralelismo.
- Cuantización a 4 bits: alrededor de 14-16 GB, lo que permite ejecución en una única RTX 4090 o RTX 3090 de 24 GB, con degradación de precisión no medida en la información disponible.
- Opciones de despliegue: transformers, vLLM (el autor indica compatibilidad con servidores Qwen3.8), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se publican en el repositorio.
- Latencia y throughput: no disponibles. El artículo menciona que la decodificación restringida a un token reduce la variabilidad entre reinicios, lo que puede traducirse en menor latencia de salida al evitar generar el JSON completo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Human-KO-Enterprise-v0.1 | 27,8 mil millones | no disponible | Agente de política empresarial en coreano, salida JSON | Apache 2.0 | Hugging Face |
| ThakiCloud/Qwen3.8-27B-Human-KO | 27,8 mil millones (base) | no disponible | Modelo coreano general | no disponible en la información | Hugging Face |
| Qwen3.8-27B-Human-KO-Enterprise-v0.2 | 27,8 mil millones | no disponible | Misma tarea, semilla distinta | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoría (agentes de política empresarial en coreano) en la información proporcionada.

## Limitaciones y advertencias

- El banco de evaluación está construido con políticas y peticiones sintéticas; el autor recomienda validar con las políticas y herramientas reales de cada empresa antes de usarlo en producción.
- La lista de herramientas no está integrada en el checkpoint: el modelo solo elige la acción CALL_TOOL, y los argumentos deben gestionarse con el esquema del servicio.
- El entrenamiento es exclusivamente en coreano; no hay garantía de comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación en la interpretación de políticas ambiguas o no cubiertas por los datos sintéticos.
- El modelo puede rechazar incorrectamente solicitudes legítimas (1 de 25 en el banco), lo que en producción puede generar fricción con clientes.
- La precisión de CALL_TOOL es la más baja de todas las acciones (80,5 %), por lo que la invocación de herramientas requiere validación adicional.
- Las diferencias de 1 a 5 puntos porcentuales en las pruebas de capacidad general no son estadísticamente significativas con los tamaños de muestra usados.
- No se publican datos de sesgo, contexto máximo ni cuantizaciones oficiales; la licencia Apache 2.0 permite uso comercial, pero sin garantías del autor sobre el rendimiento en dominios distintos al evaluado.
- El modelo base pertenece a la familia Qwen3.8, cuyos detalles de arquitectura y entrenamiento no se detallan en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Enterprise-v0.1
- Modelo base: https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO
- Conjunto de datos de evaluación: https://huggingface.co/datasets/ThakiCloud/EnterpriseOps-KO-Policy
- Artículo: https://arxiv.org/abs/2610.17643
