# reaperdoesntknow/Discovered

## Resumen

Discovered es un modelo de lenguaje publicado en Hugging Face por el usuario reaperdoesntknow, vinculado al portfolio de Convergent Intelligence LLC: Research Division. Se distribuye como un modelo de tipo transformers con pesos en formato safetensors y un total de 54.657.008 parametros, lo que lo situa en la categoria de modelos pequenos (aproximadamente 55 millones de parametros). El repositorio ocupa 0,7 GB y registra 298 descargas desde su creacion en marzo de 2026.

La model card es una plantilla auto-generada sin contenido sustantivo: no documenta el tipo de modelo, los idiomas, la licencia, los datos de entrenamiento ni los resultados de evaluacion. La unica informacion tecnica relevante procede de los metadatos del Hub (tags como trl, sft y convergentintel, que sugieren un ajuste supervisado mediante la libreria TRL) y de una seccion final sobre el marco teorico "Discrepancy Calculus" (DISC) que el autor asocia a todos sus modelos.

Por tanto, esta ficha debe leerse como una evaluacion de un artefacto escasamente documentado. No hay evidencia publicada de capacidades, benchmarks ni condiciones de uso, y la licencia no esta declarada, lo que impide recomendar su uso en produccion sin una verificacion previa por parte del equipo que lo adopte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se deduce familia transformer por la libreria transformers, sin confirmar) |
| Parametros totales | 54.657.008 |
| Parametros activos | no aplica (no hay indicios de arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria de inferencia | transformers |
| Tamano del repositorio | 0,7 GB |
| Tags del Hub | transformers, safetensors, moa_metric, trl, sft, convergentintel, arxiv:1910.09700, endpoints_compatible, region:us |
| Descargas / likes | 298 / 0 |
| Fecha de creacion | 2026-03-09 |
| Ultima actualizacion | 2026-12-13 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. Los metadatos indican la libreria transformers y los tags trl y sft, lo que sugiere que el checkpoint se genero o ajusto mediante Supervised Fine-Tuning con la libreria TRL, pero no se especifica el modelo base, el numero de capas, la dimension oculta, el mecanismo de atencion ni la funcion de perdida. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni hiperparametros de entrenamiento: la model card deja todas estas secciones como "More Information Needed".

La unica aportacion conceptual es la seccion sobre Discrepancy Calculus (DISC), un marco teorico del autor que describe un operador de discrepancia, conjuntos de salto y "ghost imprinting" como herramientas para analizar la transferencia de conocimiento entre modelos docente y estudiante. Se trata de una descripcion teorica sin resultados empiricos asociados al checkpoint Discovered, por lo que no permite inferir caracteristicas concretas de arquitectura o entrenamiento.

## Capacidades

- Generacion de texto: no confirmada documentalmente; el modelo es compatible con la libreria transformers y, por tanto, tecnicamente ejecutable para tareas de modelado de lenguaje.
- Razonamiento, codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- El tag moa_metric sugiere algun tipo de evaluacion con metricas de mixture-of-agents, pero no se documenta su significado ni los resultados.

## Casos de uso

Dado que no hay documentacion sobre capacidades, contexto ni licencia, los casos de uso solo pueden plantearse como escenarios de evaluacion o experimentacion, nunca como despliegues de produccion sin validacion previa.

- Evaluacion interna de checkpoints pequenos: un equipo puede cargar el modelo con transformers para inspeccionar sus pesos, verificar que la inferencia funciona y medir perplejidad en un corpus propio antes de considerar cualquier uso.
- Investigacion sobre el marco DISC: el modelo sirve como artefacto de referencia para estudiar las ideas de discrepancia y transferencia descritas por el autor, comparando su comportamiento con el de otros checkpoints del mismo portfolio.
- Pruebas de pipeline de fine-tuning con TRL: al estar etiquetado como sft, puede utilizarse como ejemplo de checkpoint generado con TRL en entornos de formacion o validacion de tooling.
- Experimentos de destilacion a pequena escala: con 55 millones de parametros, es manejable en una sola GPU consumer para probar tecnicas de destilacion o ajuste supervisado sobre datos propios.
- Prototipado de servidores compatibles con OpenAI: el tag endpoints_compatible sugiere que puede desplegarse detras de una API compatible, util para probar infraestructura de serving sin coste de modelos grandes.
- Docencia y demostraciones: su tamano reducido permite ejecutarlo en portatiles con GPU modesta para ilustrar el ciclo completo de carga, inferencia y evaluacion de un modelo del Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 54,7 millones de parametros, los pesos en fp32 ocupan aproximadamente 219 MB; en fp16, unos 109 MB; en int8, unos 55 MB. El repositorio de 0,7 GB incluye probablemente el optimizador u otros artefactos de entrenamiento ademas de los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien es viable en CPU para inferencia de baja carga.
- Cabe en GPU consumer: si, con amplio margen, incluidas GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers de forma nativa; llama.cpp u Ollama solo si se generan conversiones GGUF, que no se distribuyen en el repositorio; vLLM y TGI son tecnicamente posibles pero desproporcionados para este tamano.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera latencia de milisegundos por token en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No hay informacion suficiente para establecer una comparativa rigurosa: se desconoce la arquitectura, el modelo base y las capacidades. A modo de referencia por tamano, se incluyen alternativas de la misma escala, aunque la comparacion de rendimiento no puede realizarse.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Discovered (reaperdoesntknow) | 54,7 M | no disponible | no disponible | Hugging Face, 298 descargas |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | Hugging Face, ampliamente usado |
| DistilGPT-2 (Hugging Face) | 82 M | 1024 tokens | Apache 2.0 | Hugging Face |
| Pythia-70M (EleutherAI) | 70 M | 2048 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a parametros y licencia: no existen datos de rendimiento de Discovered que permitan contrastarlo con estas alternativas, y su licencia sin declarar es una desventaja objetiva frente a las licencias permisivas de los modelos citados.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es una plantilla sin rellenar; no hay informacion sobre datos de entrenamiento, sesgos, idiomas ni evaluacion.
- Licencia no declarada: no puede asumirse permiso para uso comercial; cualquier adopcion requiere contactar con el autor o verificar los terminos en el repositorio.
- Riesgo de alucinacion: desconocido y no evaluado; sin benchmarks ni evaluaciones de seguridad, no hay garantia de calidad en ningun dominio.
- Sesgos conocidos: no documentados; al desconocerse el corpus de entrenamiento, no es posible estimar sesgos de genero, idioma o dominio.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados, por lo que no puede planificarse su uso en tareas multi-turno o multilingues.
- Trazabilidad del autor: el modelo pertenece a un portfolio con marco teorico propio y sin publicaciones revisadas por pares indexadas en la informacion disponible; conviene tratar las afirmaciones de la model card con cautela.
- Idoneidad para produccion: no recomendable sin una evaluacion independiente previa que cubra calidad, seguridad y licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Discovered
- Perfil del autor en Hugging Face: https://huggingface.co/reaperdoesntknow
- Documento del marco Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Documento Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Referencia citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental ML: https://mlco2.github.io/impact#compute
