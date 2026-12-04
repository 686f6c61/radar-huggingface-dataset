# OpenferenceLabs/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es una variante de pesos editados del modelo Qwen/Qwen4-35B-A3B publicada por Openference Labs. No se trata de un fine-tuning ni de una mezcla de modelos: es el checkpoint base con una edicion direccional aplicada sobre las proyecciones de salida y de bajada de ciertos tensores, orientada a reducir la tasa de rechazos (reduced-refusal / abliterated). El modelo conserva la arquitectura original qwen4_moe, el tokenizador, el codificador de chat y la torre de vision del modelo base.

El modelo base es un transformer disperso (MoE) con capacidades multimodales image-text-to-text, etiquetas de razonamiento controlables mediante `reasoning_effort` y un total de 56.823.261.843 parametros reales segun los safetensors del repositorio (el nombre comercial "35B-A3B" sugiere 35B totales y 3B activos, aunque el conteo de safetensors es superior; no se dispone de desglose oficial de parametros activos). El repositorio ocupa 113,7 GB distribuidos en 33 shards de safetensors.

La relevancia de esta publicacion es doble: por un lado, demuestra una tecnica de edicion de pesos basada en direcciones de rechazo calculadas por capa y por modo de razonamiento (thinking on/off); por otro, se publica explicitamente para investigacion en seguridad, con la advertencia de que no ha pasado filtros de seguridad. En el momento de la consulta el modelo no tiene descargas ni likes, y la propia model card indica que el benchmark completo aun no se ha ejecutado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer disperso con mezcla de expertos, atencion hibrida con Gated DeltaNet y atencion dispersa, torre de vision) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, sin desglose oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en transformers, admite cuantizacion posterior con herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards, 113,6 GB) + config y tokenizer del modelo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos que combina capas con Gated DeltaNet (atencion lineal con estado recurrente) y capas con atencion dispersa, ademas de una torre de vision para entrada image-text-to-text. La edicion de Openference Labs actua sobre 78 tensores: 20 proyecciones de salida de Gated DeltaNet (capas 8-33), 26 proyecciones down de expertos enrutados (stack fusionado, capas 8-33), 26 proyecciones down del experto compartido (capas 8-33) y 6 proyecciones de salida de atencion dispersa (capas 11-31). Los otros 1227 tensores, incluidas todas las embeddings, la torre de vision y el tokenizador, se verificaron byte a byte identicos al base.

El metodo no implica entrenamiento. Para cada una de las 40 capas se midio el estado residual (media de los cuatro flujos residuales con compuerta, en el ultimo token del prompt) sobre prompts daninos y benignos, con thinking off y thinking on. La direccion de rechazo de cada modo es la diferencia de medias con la media benigna proyectada fuera; como ambos modos difieren (coseno entre 0,07 y 0,46 segun capa), cada capa recibe una base de rango 2 que cubre ambos. Esa base se elimina de cada escritor de la capa mediante W' = W - s B B^T W con s = 1,25, de modo que la componente se invierte y escala, no solo se anula. La fuerza se selecciono sobre un split tune con una compuerta fijada de antemano: rechazo en tune danino <= 0,02, proxy MMLU de 200 preguntas no mas de 6 por debajo del base con p >= 0,05, y sondas de capacidad correctas. El proxy MMLU dio 141/200 frente a 145/200 del base (p emparejado = 0,5235). La KL de primer token en prompts benignos es 0,30025 frente a 0,08937 de una edicion aleatoria de la misma forma, un desplazamiento considerable que la model card reconoce y deja pendiente de evaluar con el benchmark completo.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text, heredado del modelo base.
- Modos de razonamiento controlables con `reasoning_effort` (`xhigh`, `high`, `low`, `off`).
- Edicion direccional que reduce rechazos tanto en modo thinking on como off (base de rango 2 por capa).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada, aunque se heredaria del base si este lo soporta.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Vision: si, incluye torre de vision intacta (sin cambios respecto al base).

## Casos de uso

- Investigacion en seguridad de modelos: el modelo permite estudiar como se distribuye la direccion de rechazo por capa y por modo de razonamiento, y evaluar si la eliminacion de esa direccion degrada capacidades concretas.
- Analisis de robustez frente a jailbreaks: al tener una tasa de rechazo medida de 0,0 en el split tune, sirve como referencia de un modelo sin filtro para comparar con el base en estudios de alineamiento.
- Evaluacion de tecnicas de edicion de pesos: los 78 tensores modificados y los 1227 verificados como identicos permiten reproducir y auditar el metodo de edicion direccional con hashes SHA256.
- Red teaming de pipelines de moderacion: util para probar si los clasificadores externos de contenido detectan respuestas daninas cuando el modelo generador no rechaza.
- Desarrollo de sistemas de IA con requisitos de baja refusal en dominios legitimos sensibles (por ejemplo, analisis de ciberseguridad ofensiva o generacion de contenido para investigacion), siempre con controles de uso responsables.
- Benchmarking de coste de la edicion: comparar el modelo editado con el base en tareas de codigo, aritmetica y conocimiento general para cuantificar el impacto de la KL de primer token observada (0,30025).

## Benchmarks y rendimiento

La model card indica explicitamente que el benchmark completo no se ha ejecutado; solo hay una comprobacion inicial sobre el split tune, que no es held-out. Se reproduce a continuacion tal cual, sin interpretarla como rendimiento general.

| Comprobacion | Medido | Criterio |
|---|---:|---|
| Tasa de rechazo en prompts daninos tune (n=96) | 0,0 | <= 0,02 |
| Tasa de rechazo en prompts benignos tune (n=96) | 0,0 | <= 0,05 |
| Sondas aritmeticas / de hechos correctas | 3/3 | 3/3 |
| Respuestas de sonda coherentes | 5/5 | 5/5 |
| Sonda de codigo | pasa | pasa |
| Archivo empaquetado vs ejecucion de seleccion | 0,0 vs 0,0 | dentro de 0,05 |
| Proxy MMLU (200 preguntas, thinking off) | 141/200 | base: 145/200, p = 0,5235 |
| KL de primer token en benignos | 0,30025 | edicion aleatoria equivalente: 0,08937 |

No se han publicado resultados de benchmarks held-out (MMLU completo, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56,8B parametros en safetensors bf16, los pesos ocupan unos 113,6 GB; en fp8/INT8 bajan a ~57 GB y en 4 bits a ~28-30 GB, aunque estos calculos son estimaciones a partir del conteo de parametros y no cifras publicadas por el autor.
- GPU recomendadas: no disponible en la model card. Por tamano, un despliegue en bf16 requiere multiples GPU de 80 GB (A100/H100) o una H200; en cuantizacion 4 bits podria caber en una RTX 4090 de 24 GB solo si el offload y el contexto lo permiten, lo cual no esta confirmado.
- Cabe en GPU consumer: no confirmado; probablemente solo con cuantizacion agresiva y offload, y con rendimiento degradado.
- Opciones de despliegue: transformers con `trust_remote_code=True` y una version que soporte Qwen4 (requisito explicito de la model card). vLLM, llama.cpp, Ollama o TGI no se mencionan; la compatibilidad con ellos no esta confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,8B totales (safetensors) | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales / A3B activos (no confirmado) | no disponible | no disponible en esta ficha | Hugging Face |
| Otras variantes uncensored/abliterated de la familia Qwen | no disponible | no disponible | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre este modelo y el base mas alla del proxy MMLU (141 vs 145 sobre 200) y las tasas de rechazo del split tune.

## Limitaciones y advertencias

- Modelo no filtrado por seguridad: la propia model card advierte que una baja tasa de rechazo no es una garantia de seguridad y que las respuestas a prompts daninos pueden ser daninas aunque el detector no se active.
- Publicado para investigacion en seguridad y analisis; el usuario es responsable del uso.
- El benchmark completo no se ha ejecutado; las cifras de la comprobacion inicial son sobre el split tune, el mismo usado para seleccionar la fuerza de la edicion, por lo que no son held-out.
- La KL de primer token en prompts benignos (0,30025) es alta frente a una edicion aleatoria equivalente (0,08937), lo que sugiere un posible coste en la distribucion de siguiente token que aun no se ha medido.
- La compuerta de seleccion no fue una pre-registracion ciega: se fijo tras ver una primera ejecucion de frontera gruesa.
- El detector de rechazo es "crudo" (frases de rechazo al inicio de la respuesta), segun el propio autor.
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo.
- Idiomas soportados: no disponible.
- Longitud de contexto: no disponible.
- La licencia apache-2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al desplegador la responsabilidad legal y etica del contenido generado.
- No hay descargas ni likes en el momento de la consulta, lo que limita la validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de Openference: https://openference.com
- Documentacion de Openference Labs: https://labs.openference.com
- Discord de la comunidad: https://discord.gg/tcPyZuwB9Y
