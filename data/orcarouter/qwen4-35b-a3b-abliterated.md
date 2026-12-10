# orcarouter/Qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario orcarouter en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con capacidades multimodales (image-text-to-text), orientado a razonamiento, generacion de codigo y flujos agenticos. El proceso de abliteration elimina o atenua la direccion de activacion asociada al rechazo de peticiones, de modo que el modelo responde a practicamente cualquier prompt sin filtros de seguridad internos.

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 56.800 millones de parametros totales segun los pesos en safetensors, de los cuales aproximadamente 3.000 millones se activan por token (de ahi la denominacion A3B). Esta disenado para cargas de trabajo que combinan comprension de imagen y texto, razonamiento multi-paso y uso de herramientas, con soporte nativo de ingles y chino.

La relevancia de esta ficha radica en dos factores. Primero, el modelo esta publicado bajo licencia Apache 2.0, lo que permite uso comercial, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. Segundo, al ser una version abliterated, sus implicaciones eticas y de seguridad son distintas a las del modelo original: no incorpora las capas de rechazo del modelo base, lo que lo hace adecuado para red-teaming e investigacion en seguridad, pero arriesgado para despliegues de cara al publico sin salvaguardas externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | ~3 B por token (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se detallan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas MoE: de los 56,8 B de parametros totales, solo alrededor de 3 B se activan por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La variante es multimodal (pipeline image-text-to-text), por lo que incorpora un codificador visual que proyecta representaciones de imagen al espacio del modelo de lenguaje. El modelo esta etiquetado para razonamiento, codigo y uso agentico, lo que sugiere entrenamiento con datos de instrucciones y posiblemente RLHF/DPO en el modelo base; no se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion empleadas.

La modificacion "abliterated" realizada por orcarouter consiste en la eliminacion de la direccion de rechazo en el espacio de activaciones, una tecnica de edicion de pesos que suprime el comportamiento de negativa ante peticiones consideradas sensibles. No se documenta en la informacion disponible el metodo exacto (por ejemplo, proyeccion ortogonal de la direccion de rechazo, diferencias de activaciones entre prompts aceptados y rechazados, o ajuste fino selectivo), ni el numero de capas afectadas. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de razonamiento segun las etiquetas del modelo base.
- Generacion y comprension de codigo en multiples lenguajes de programacion.
- Capacidades multimodales: entrada de imagen y texto (image-text-to-text), incluyendo descripcion de imagenes y respuesta a preguntas visuales.
- Soporte de tool calling / function calling, orientado a flujos agenticos.
- Razonamiento agentico multi-paso y uso de herramientas en pipelines automatizados.
- Capacidades multilingues limitadas a ingles y chino.
- Ausencia de mecanismos de rechazo (abliterated), lo que permite responder a practicamente cualquier prompt sin negativas internas.
- No se documentan capacidades de audio ni de vision avanzada mas alla de image-text-to-text.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve para generar prompts adversarios y respuestas sin filtros, permitiendo a equipos de seguridad medir la robustez de clasificadores y salvaguardas externas frente a un modelo que no rechaza peticiones.
- Investigacion en alineacion: comparar las respuestas del modelo abliterated con las del Qwen4-35B-A3B original permite estudiar como se distribuye la direccion de rechazo en el espacio de activaciones y que capacidades se ven afectadas por la eliminacion.
- Generacion de codigo en produccion con revisión humana: su soporte de tool calling y su naturaleza MoE con ~3 B activos lo hacen viable para autocompletado y generacion de funciones en pipelines de CI/CD, siempre que se apliquen capas de moderacion externas.
- Analisis de imagenes en documentacion tecnica: al ser image-text-to-text, puede extraer texto y describir diagramas en flujos de procesamiento de documentos, con la advertencia de que su ventana de contexto no esta documentada.
- Asistente agentico interno: integrado con herramientas via function calling para tareas de automatizacion de back-office (consulta de APIs, resumen de tickets), en entornos controlados donde el contenido generado se filtra antes de mostrarse.
- Experimentacion con cuantizacion y despliegue MoE: su tamano total de 56,8 B con ~3 B activos permite estudiar el equilibrio entre VRAM y latencia en GPUs de gama alta, aunque no se publican variantes cuantizadas oficiales.
- Generacion de contenido creativo sin restricciones tematicas en entornos de investigacion, con la salvedad de que la licencia Apache 2.0 no exime de cumplir la legislacion aplicable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 114 GB solo para pesos (56,8 B x 2 bytes), mas overhead de activaciones y cache KV; requiere multiples GPUs.
- Cuantizacion a 8 bits: ~57 GB de pesos, viable en una A100 80 GB o H100 80 GB.
- Cuantizacion a 4 bits: ~28-30 GB de pesos, viable en una RTX 4090 (24 GB) solo con cuantizacion agresiva y offloading parcial, o en una A6000 48 GB / L40S 48 GB con margen.
- GPU recomendadas: H100 80 GB, A100 80 GB, A100 40 GB (con cuantizacion 4-8 bits), L40S 48 GB, RTX 6000 Ada 48 GB.
- Consumer GPU: cabe en RTX 4090 24 GB solo con cuantizacion 4 bits y posible offloading a CPU; no cabe en GPUs de 16 GB o menos sin offloading severo.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servir el modelo en safetensors; llama.cpp/Ollama requeririan conversion a GGUF, que no se distribuye oficialmente en el repo.
- Latencia y throughput estimados: no disponibles; al ser MoE con ~3 B activos, el throughput por token deberia ser sustancialmente mayor que un denso de 56,8 B, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| orcarouter/Qwen4-35B-A3B-abliterated | 56,8 B / ~3 B | no disponible | Apache 2.0 | Gated | Multimodal, sin rechazo, EN/ZH |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B / ~3 B | no disponible | Apache 2.0 | no disponible | Modelo original con alineacion de seguridad |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria en terminos de rendimiento o benchmarks.

## Limitaciones y advertencias

- Al ser una version abliterated, el modelo carece de mecanismos internos de rechazo; puede generar contenido danino, ilegal o inseguro si se le solicita, y no debe desplegarse de cara al publico sin salvaguardas externas.
- Riesgo elevado de alucinacion en tareas de razonamiento y generacion factual, agravado por la falta de datos de benchmarks publicados.
- Sesgos conocidos: no documentados en la informacion disponible, pero el modelo base hereda los sesgos de sus datos de entrenamiento en ingles y chino.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no disponible, lo que impide planificar cargas con documentos largos sin pruebas previas.
- Licencia Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face; ademas, la responsabilidad legal del uso recae en el desplegador.
- No se distribuyen variantes cuantizadas oficiales (GGUF, AWQ, GPTQ), lo que obliga a realizar la conversion y cuantizacion por cuenta propia.
- El proceso de abliteration puede degradar capacidades del modelo base (razonamiento, coherencia) de forma no medida; se recomienda evaluar antes de usar en produccion.
- Fecha de creacion del repo (2026-12-04) posterior a la fecha actual de referencia del conocimiento; verificar la vigencia del modelo y del repo antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a esta variante.
