# trymirai/Muse-Glimmer-1.5-30B-M

## Resumen

Muse-Glimmer-1.5-30B-M es una cuantizacion de calidad media ("Medium") del modelo base meta-models/Muse-Glimmer-1.5-30B de Meta, preparada por el laboratorio trymirai (Mirai Labs) para inferencia local eficiente en Apple silicon. El checkpoint aplica cuantizacion de enteros asimetrica de 4 bits con escalas en bfloat16 y tamano de grupo 64, complementada con INT8 simetrico en las proyecciones de clave y valor y en el 5% de los embeddings de tokens, tanto en la tabla de entrada como en la cabeza de salida.

El modelo conserva la capacidad vision-language del original: incluye el codificador Glimmer 1.5 Vision-L en 8-bit RTN con proyeccion de parches en BF16, lo que eleva el peso total del repositorio a 17,19 GB frente a los 15,20 GB del modelo de lenguaje. Segun la evaluacion romakl del autor sobre 20 conversaciones, el checkpoint obtiene 0,0072 KL y un 97,4% de acuerdo top-1 frente al Muse-Glimmer-1.5-30B en BF16, lo que lo convierte en una opcion relevante para quien necesite ejecutar un modelo de 30B multimodales en hardware de consumo con perdida de calidad medida y acotada.

Su relevancia actual reside en el ecosistema de despliegue: se distribuye en formato safetensors con la libreria uzu y un CLI propio instalable mediante Homebrew en macOS 27 o posterior, y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificador vision-language Glimmer 1.5 Vision-L (detalles del modelo base no disponibles) |
| Parametros totales | 16.693.306.496 (metadatos del Hub); modelo base denominado 30B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit asimetrico con escalas bfloat16 y grupo 64; INT8 simetrico con grupo 64 en proyecciones K/V y 5% de embeddings; Vision-L en 8-bit RTN con proyeccion de parches BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria uzu) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B mas alla de su naturaleza multimodal: el checkpoint incluye un codificador visual Glimmer 1.5 Vision-L con una proyeccion de parches, lo que confirma que el modelo original acepta entradas de imagen ademas de texto. Tampoco se publican en esta ficha el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esos datos remiten a la model card original de meta-models/Muse-Glimmer-1.5-30B.

La innovacion tecnica destacable esta en el proceso de cuantizacion, que combina cuantizacion post-entrenamiento con destilacion de las escalas de cuantizacion desde el modelo original. Se emplean transformadas de Hadamard aleatorias en bloque diagonal (block-diagonal Random Hadamard Transforms) para reducir valores atipicos en activaciones y pesos, una tecnica que amortigua el impacto de los outliers tipicos de los modelos de gran tamano. El resultado es un checkpoint de 15,20 GB en pesos de lenguaje que mantiene un 97,4% de acuerdo top-1 con el BF16 segun la evaluacion romakl sobre 20 conversaciones.

## Capacidades

- Generacion de texto en el pipeline text-generation.
- Entrada de imagenes gracias al codificador Glimmer 1.5 Vision-L incluido en el checkpoint (requiere un runtime con soporte de vision Glimmer 1.5).
- Inferencia local en Apple silicon mediante el CLI de Mirai y la libreria uzu.
- Compatible con flujos de inferencia cuantizada en 4 y 8 bits segun el modulo del modelo.
- Razonamiento, codigo, matematicas, tool calling, comportamiento de agente y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio en Mac: ejecutar el modelo de forma local con `mirai --model trymirai/Muse-Glimmer-1.5-30B-M` en macOS 27 o posterior, aprovechando los 15,20 GB de pesos de lenguaje para conversacion y analisis de imagenes sin enviar datos a la nube.
- Analisis de documentos con imagenes: al incluir el codificador vision-language, el modelo puede procesar capturas de pantalla, diagramas o fotografias junto a texto siempre que el runtime soporte Glimmer 1.5 vision.
- Prototipado de pipelines multimodales: usar el checkpoint como sustituto del BF16 en fases de desarrollo, ya que el 97,4% de acuerdo top-1 permite validar prompts y flujos antes de migrar a la version completa.
- Investigacion sobre cuantizacion: el metodo (INT4 asimetrico con escalas BF16, INT8 en K/V y embeddings, Hadamard en bloque diagonal y destilacion de escalas) sirve como referencia reproducible para estudiar el compromiso entre tamano y fidelidad.
- Despliegue con restricciones de memoria en equipos Apple: un total de 17,19 GB hace viable cargar el modelo completo, incluyendo vision, en equipos con memoria unificada de 32 GB o superior.
- Evaluacion de calidad de cuantizaciones: comparar el score KL 0,0072 con otras cuantizaciones del mismo modelo base usando la evaluacion romakl como referencia.

## Benchmarks y rendimiento

La informacion proporcionada solo incluye la evaluacion de fidelidad de la cuantizacion, no benchmarks de capacidad como MMLU, HumanEval o GSM8K.

| Evaluacion | Resultado | Referencia |
|---|---|---|
| KL (romakl, 20 conversaciones) | 0,0072 | BF16 Muse-Glimmer-1.5-30B |
| Acuerdo top-1 | 97,4% | BF16 Muse-Glimmer-1.5-30B |
| Tamano pesos de lenguaje | 15,20 GB | Checkpoint BF16 del modelo base |
| Tamano total con vision | 17,19 GB | - |

No se han publicado resultados de benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- Memoria para inferencia: aproximadamente 15,20 GB de pesos de lenguaje, 17,19 GB con el codificador vision incluido; el repositorio completo ocupa 32,4 GB en el Hub.
- Hardware objetivo: Apple silicon en macOS 27 o posterior, segun el flujo de despliegue documentado con el CLI de Mirai.
- GPUs NVIDIA como A100, H100 o RTX 4090: no disponibles en la informacion proporcionada para este checkpoint, que esta orientado a Apple silicon.
- Opciones de despliegue: CLI de Mirai (`brew install --cask mirai`), libreria uzu y compilacion desde codigo fuente segun las instrucciones del repositorio trymirai/uzu.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trymirai/Muse-Glimmer-1.5-30B-M | 16.693.306.496 (metadatos Hub) | no disponible | 0,0072 KL y 97,4% top-1 frente a BF16 | Apache 2.0 | Hugging Face, via uzu/Mirai CLI |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | no disponible en esta ficha | no disponible | Referencia de fidelidad | Apache 2.0 (licencia enlazada por el autor de la cuantizacion) | Hugging Face |
| Otras cuantizaciones del mismo modelo base | no disponible | no disponible | no disponible | - | no disponible |

No se dispone de informacion sobre alternativas de otros autores en la misma categoria para esta comparativa.

## Limitaciones y advertencias

- El checkpoint es una cuantizacion: introduce una divergencia medible frente al BF16 (0,0072 KL, 97,4% de acuerdo top-1), por lo que puede degradarse en tareas sensibles a precision numerica.
- La evaluacion publicada cubre solo el modelo de lenguaje; no hay metricas de fidelidad para el codificador vision cuantizado a 8-bit RTN.
- Las entradas de imagen requieren un runtime con soporte de Glimmer 1.5 vision; en caso contrario solo estara disponible la parte de texto.
- No se indican idiomas soportados, longitud de contexto ni sesgos conocidos; deben consultarse en la model card del modelo base.
- El modelo base se denomina 30B en el nombre, pero los metadatos del Hub solo reportan 16.693.306.496 parametros de pesos; la discrepancia debe verificarse antes de planificar capacidad de hardware.
- El despliegue documentado apunta a Apple silicon con macOS 27 o posterior; no se ofrecen instrucciones para plataformas Linux/Windows o GPUs NVIDIA.
- La licencia es Apache 2.0, pero el autor enlaza la licencia del modelo base: conviene revisar ambos terminos antes de uso comercial.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al tratarse de un derivado cuantizado, las alucinaciones del modelo base pueden verse amplificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trymirai/Muse-Glimmer-1.5-30B-M
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Model card del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/README.md
- Repositorio uzu (instrucciones de desarrollo): https://github.com/trymirai/uzu#development
- Blog de cuantizacion de Mirai: https://trymirai.com/blog/quantization
