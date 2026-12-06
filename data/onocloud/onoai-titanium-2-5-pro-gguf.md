# onocloud/onoai-titanium-2.5-pro-GGUF

## Resumen

OnoAI Titanium 2.5 Pro es un modelo multimodal de tipo image-text-to-text desarrollado por OnoCloud, distribuido en formato GGUF y orientado a despliegue local mediante Ollama y llama.cpp. Con aproximadamente 27.850 millones de parametros (27,85 B), se posiciona en la franja de modelos de gran tamano que requieren hardware de gama alta o cuantizacion agresiva para inferencia en entornos controlados. El modelo se presenta bajo el paraguas de "soberania" y "empresa", lo que sugiere un enfoque en despliegues privados y cumplimiento normativo mas que en uso abierto.

La relevancia del modelo radica en su combinacion de capacidades multimodales (procesamiento de imagen y texto) con soporte declarado para agentes autonomos y function calling, todo ello empaquetado en GGUF para facilitar su ejecucion en infraestructura propia. Sin embargo, la informacion publica disponible es muy limitada: no se han publicado detalles sobre arquitectura interna, datos de entrenamiento, benchmarks ni resultados de evaluacion, y el acceso esta restringido (gated) en Hugging Face, requiriendo la aceptacion de condiciones adicionales.

El modelo soporta unicamente ingles y arabe segun los metadatos oficiales, lo que limita su aplicacion directa en entornos hispanohablantes sin adaptacion. Su licencia propietaria "onocloud-sovereign-license" impone restricciones adicionales que deben revisarse antes de cualquier uso comercial o en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer multimodal presumiblemente, sin confirmar) |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas en la informacion disponible) |
| Idiomas soportados | Ingles (en), arabe (ar) |
| Licencia | onocloud-sovereign-license (licencia propietaria, acceso restringido) |
| Formato de pesos | GGUF (repo de 18,2 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo. Los metadatos indican que se trata de un modelo multimodal de tipo image-text-to-text, lo que implica un encoder de vision acoplado a un modelo de lenguaje, pero no se especifica si el componente de lenguaje es un transformer denso, un MoE o una arquitectura hibrida. Tampoco se confirma el numero de capas, dimensiones ocultas ni el mecanismo de atencion empleado.

Respecto al entrenamiento, no hay datos disponibles sobre el volumen de tokens, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion. La model card no detalla innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. Cualquier afirmacion sobre estos aspectos seria especulativa y no debe asumirse.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y arabe.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), lo que permite tareas de descripcion, respuesta a preguntas visuales y analisis de contenido grafico.
- Soporte declarado para function calling / tool calling, segun los tags del repositorio.
- Orientacion a agentes autonomos (tag "autonomous-agent"), lo que sugiere capacidad para razonamiento multi-paso y planificacion.
- Capacidades multimodales integradas en un unico modelo, sin necesidad de pipelines separados de vision y lenguaje.
- No se confirman capacidades de audio, video ni modos de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en ingles y arabe: el modelo puede gestionar conversaciones multi-turno con entrada de imagenes (por ejemplo, capturas de pantalla o fotos de productos) para resolver incidencias, aunque la longitud de contexto no esta confirmada y debe validarse antes de desplegar.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o tickets escaneados combinando OCR implicito con razonamiento textual, adecuado por su naturaleza image-text-to-text.
- Agentes autonomos de automatizacion de tareas: integracion mediante tool calling en flujos que requieran consultar APIs, bases de datos o servicios externos, aprovechando el soporte declarado para function calling.
- Asistentes de accesibilidad: descripcion de imagenes y respuesta a preguntas sobre contenido visual para usuarios con discapacidad visual, en entornos de habla inglesa o arabe.
- Despliegue soberano en infraestructura propia: el formato GGUF y la orientacion "enterprise/sovereign" permiten ejecutar el modelo en servidores controlados por la organizacion, sin dependencia de APIs externas, lo que encaja en sectores regulados.
- Moderacion de contenido multimodal: clasificacion y analisis de imagenes y texto enviados por usuarios en plataformas, apoyandose en la comprension conjunta de ambas modalidades.
- Prototipado de aplicaciones de vision-lenguaje en local: gracias a Ollama y llama.cpp, equipos de desarrollo pueden experimentar con un modelo de 27,85 B sin depender de servicios en la nube, siempre que dispongan de hardware suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de ~27,85 B en GGUF, se requiere aproximadamente 56 GB en FP16, ~28-30 GB en cuantizacion Q8, ~16-18 GB en Q4_K_M y ~12-14 GB en Q3 o inferior. Estas cifras son estimaciones basadas en el tamano parametrico, no en datos oficiales del modelo.
- GPU recomendadas: A100 80 GB, H100 80 GB o multiples GPU para precision completa; RTX 4090 (24 GB) puede ejecutar cuantizaciones Q4 o Q3 con posible offload a CPU; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: si, en cuantizaciones Q4 o inferiores con una RTX 4090 o 3090, aunque con posible degradacion de calidad y necesidad de gestionar el contexto cuidadosamente.
- Opciones de despliegue: llama.cpp, Ollama (tag explicito en el repo), y potencialmente vLLM si se convierte a otro formato, aunque no se confirma soporte oficial.
- Latencia y throughput: no disponibles. Dependeran fuertemente de la cuantizacion, el hardware y la longitud de contexto, que no esta especificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OnoAI Titanium 2.5 Pro | ~27,85 B | no disponible | Si (image-text-to-text) | Propietaria (onocloud-sovereign-license) | Gated en HF |
| Qwen2.5-VL 32B | ~32 B | 128K (segun version) | Si | Apache 2.0 (mayoritariamente) | Abierta |
| Llama 3.2 Vision 11B | ~11 B | 128K | Si | Llama license | Abierta (gated) |
| InternVL 2.5 26B | ~26 B | variable | Si | MIT / variable | Abierta |

La comparativa se basa en caracteristicas publicas de modelos de tamano y categoria similares; no se dispone de datos de rendimiento del modelo OnoAI para establecer comparaciones cuantitativas. La principal diferencia es la licencia propietaria y el acceso restringido, frente a alternativas de licencia abierta con documentacion y benchmarks publicos.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicos: no es posible evaluar su calidad frente a alternativas sin realizar pruebas propias.
- Idiomas limitados a ingles y arabe: no hay soporte declarado para castellano, lo que limita su uso directo en el mercado hispanohablante.
- Licencia propietaria "onocloud-sovereign-license": deben revisarse las condiciones exactas antes de cualquier uso comercial; el acceso gated implica aceptar terminos adicionales.
- Riesgo de alucinacion: inherente a los modelos generativos, agravado por la falta de documentacion sobre alineacion (RLHF/DPO) y datos de entrenamiento.
- Longitud de contexto desconocida: impide planificar casos de uso que requieran ventanas largas sin validacion previa.
- Arquitectura y detalles de entrenamiento no documentados: dificulta la reproducibilidad, el ajuste fino y la evaluacion de sesgos.
- Sesgos conocidos: no documentados; al no haber informacion sobre la composicion del dataset, no es posible anticipar sesgos culturales, linguisticos o de otro tipo.
- Madurez del ecosistema: con 75 descargas y 0 likes en el momento de la consulta, la comunidad es practicamente inexistente, lo que reduce el soporte y la validacion independiente.
- Fecha de creacion futura (2026-11-22) en los metadatos: inconsistencia que conviene verificar antes de confiar en la informacion del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/onocloud/onoai-titanium-2.5-pro-GGUF
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
