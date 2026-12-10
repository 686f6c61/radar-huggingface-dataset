# TheShellMaster/cypher-Huihui-Ornith-1.5-35B-A3B-abliterated

## Resumen

cypher-Huihui-Ornith-1.5-35B-A3B-abliterated es una publicacion de pesos en formato GGUF realizada por el usuario TheShellMaster, que republica sin modificaciones la cuantizacion i1-Q4_K_M generada por mradermacher a partir del modelo Huihui-Ornith-1.5-35B-A3B-abliterated. No se trata de un modelo entrenado desde cero, sino de una distribucion de inferencia pensada para ejecutarse con llama.cpp y llama-server en entornos con recursos limitados, concretamente GPU T4 de Kaggle y Colab. El autor lo emplea como motor del agente Cypher, integrado en OpenCode.

El modelo subyacente presenta una arquitectura de mezcla de expertos (MoE) con 35.505.251.456 parametros totales y una designacion A3B que sugiere aproximadamente 3.000 millones de parametros activos por token, aunque este dato no se confirma en la informacion disponible. La variante abliterated implica que se han eliminado o atenuado las direcciones de rechazo en el espacio de activaciones, lo que produce un modelo sin censura conversacional orientado a uso sin restricciones de contenido.

Su relevancia actual es limitada pero concreta: ofrece un artefacto GGUF listo para desplegar en hardware modesto, con licencia MIT y compatibilidad con endpoints, lo que facilita su integracion en pipelines de agentes y herramientas de desarrollo. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y el tamano del repo es de 21,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), designacion A3B; detalles internos no disponibles |
| Parametros totales | 35.505.251.456 |
| Parametros activos | aproximadamente 3.000 millones segun la designacion A3B (no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (i1, imatrix); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors segun metadatos |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la designacion MoE con 35.500 millones de parametros totales y un sufijo A3B que indica activacion dispersa de aproximadamente 3.000 millones de parametros. No se especifica el numero de expertos, la estrategia de enrutamiento, el tipo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. El modelo base procede de la familia Huihui-Ornith, de la que tampoco se aportan datos de composicion del dataset ni de fases de alineacion.

El proceso documentado es exclusivamente de cuantizacion: mradermacher genero la version i1 con imatrix en Q4_K_M, y TheShellMaster la republica sin cambios. La variante abliterated del modelo original implica una modificacion post-entrenamiento de las activaciones para reducir el comportamiento de rechazo, pero no se documenta el metodo concreto ni el volumen de datos empleado en esa intervencion. No hay informacion sobre tokens de entrenamiento, RLHF, DPO ni composicion del corpus.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta conversational del repositorio.
- Comportamiento sin censura conversacional derivado de la variante abliterated, orientado a contenidos que los modelos alineados suelen rechazar.
- Inferencia local mediante llama.cpp y llama-server con soporte de plantillas Jinja (--jinja).
- Compatibilidad con endpoints, segun la etiqueta endpoints_compatible, lo que permite exponerlo como API compatible con clientes OpenAI.
- Uso como motor de agente: el autor lo integra en Cypher, agente de OpenCode, lo que implica soporte practico de conversacion con herramientas en ese entorno.
- Capacidades de codigo, matematicas, vision, audio, tool calling nativo y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de desarrollo en notebooks: ejecucion de Cypher sobre llama-server en 2x T4 o una T4, aprovechando la cuantizacion Q4_K_M para mantener el modelo en VRAM y gestionar tareas de edicion y consulta de codigo dentro de OpenCode.
- Asistente conversacional sin filtros en local: despliegue en estaciones de trabajo con GPU consumer para conversaciones donde se requiere ausencia de rechazos tematicos, con la licencia MIT facilitando la integracion en productos propios.
- Backend compatible con API OpenAI: al estar marcado como endpoints_compatible, puede sustituir a un endpoint remoto en herramientas que esperan el esquema de OpenAI, reduciendo coste y latencia de red.
- Prototipado rapido en Kaggle y Colab: el autor lo usa en entornos gratuitos con T4, por lo que sirve para experimentar con un MoE de 35B sin infraestructura dedicada.
- Evaluacion de modelos abliterated: util como referencia practica para estudiar el efecto de la ablacion sobre el comportamiento conversacional en un MoE de este tamano.
- Automatizacion de tareas de texto por lotes: inferencia offline con llama.cpp sobre CPU o GPU mixta para clasificacion, resumen o reescritura donde no se requiere alineacion estricta.
- Base para fine-tuning ligero: al disponer de licencia MIT y pesos en safetensors en el modelo origen, puede servir de punto de partida para adaptaciones con LoRA, aunque la cuantizacion GGUF de este repo no es directamente entrenable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 21,7 GB de pesos, mas overhead de contexto y cache KV; en la practica requiere del orden de 22 a 24 GB para contexto moderado, aunque el dato exacto no esta disponible.
- GPU recomendadas: el autor lo ejecuta en T4 (16 GB) con 2x T4 en Kaggle y en una T4 de Colab, lo que implica que el despliegue real usa reparto entre GPU y posible offload; para carga completa en una sola GPU se necesitan A100 40 GB, L40S, RTX A6000 o similares con 24 GB o mas.
- GPU consumer: cabe en RTX 3090 y RTX 4090 (24 GB) con contexto limitado; en GPUs de 16 GB como la T4 requiere offload parcial a CPU o uso de --n-gpu-layers reducido.
- Opciones de despliegue: llama.cpp y llama-server (comando documentado: llama-server -m <fichero>.gguf --jinja -ngl 99 -fa on), con soporte de flash attention (-fa on) y offload completo (-ngl 99) cuando la VRAM lo permite. Ollama y vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| cypher-Huihui-Ornith-1.5-35B-A3B-abliterated | 35,5B totales, ~3B activos | no disponible | GGUF Q4_K_M | MIT | Republicacion de mradermacher i1; orientado a llama.cpp |
| Huihui-Ornith-1.5-35B-A3B-abliterated (original) | 35,5B totales, ~3B activos | no disponible | safetensors | no disponible | Modelo base antes de cuantizar; requiere GPU de mayor capacidad |
| mradermacher/Huihui-Ornith-1.5-35B-A3B-abliterated-i1-GGUF | 35,5B totales, ~3B activos | no disponible | GGUF (varias cuantizaciones) | no disponible | Fuente directa de esta republicacion; ofrece mas opciones de cuantizacion |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- La variante abliterated elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado sin advertencia; no es adecuada para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas en la informacion disponible.
- Longitud de contexto e idiomas soportados no documentados; no se puede garantizar un comportamiento correcto mas alla del conversacional generico ni en castellano especificamente.
- La cuantizacion Q4_K_M introduce perdida de precision frente a los pesos originales en safetensors; para tareas sensibles a exactitud conviene usar cuantizaciones mayores, no presentes en este repo.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado en el mismo dia; no hay evidencia de validacion por parte de la comunidad.
- Aunque la licencia declarada es MIT, el modelo base y la cuantizacion intermedia no documentan su licencia en la informacion disponible; conviene verificar los terminos del modelo original antes de uso comercial.
- El autor indica que todo el merito corresponde a los autores originales y que se aplica la licencia de origen, lo que puede entrar en conflicto con la etiqueta MIT de este repositorio.
- El uso esta documentado exclusivamente con llama-server y la flag --jinja; otros runtimes pueden no interpretar correctamente la plantilla de chat.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TheShellMaster/cypher-Huihui-Ornith-1.5-35B-A3B-abliterated
- Fuente de la cuantizacion: https://huggingface.co/mradermacher/Huihui-Ornith-1.5-35B-A3B-abliterated-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- OpenCode: no disponible en la informacion proporcionada
- Paper, blog o demo del modelo base: no disponibles en la informacion proporcionada
