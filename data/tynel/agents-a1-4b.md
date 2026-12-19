# tynel/Agents-A1-4B

## Resumen

Agents-A1-4B es un modelo de lenguaje denso de 4.000 millones de parámetros desarrollado por InternScience (publicado en el espacio de Hugging Face de tynel), diseñado específicamente para tareas agénticas de largo horizonte: búsqueda iterativa, ingeniería, investigación científica, seguimiento de instrucciones y uso de herramientas. Forma parte de la familia Agents-A1, que también incluye una variante MoE insignia de 35B-A3B; esta versión de 4B busca acercar el rendimiento de modelos mucho mayores a un coste de inferencia reducido.

El modelo está etiquetado como VLM (image-text-to-text) dentro de la arquitectura `qwen3_5`, por lo que hereda la base de Qwen 3.5 con capacidad de entrada de imágenes. Se distribuye en formato safetensors compatible con Transformers, vLLM y SGLang, bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su propuesta central es el escalado del horizonte de tareas (trayectorias largas y habilidades heterogéneas) en lugar del escalado de parámetros.

La relevancia actual reside en que demuestra que un modelo denso de 4B puede competir con MoE de 35B-A3B en benchmarks agénticos como BrowseComp (66,8), GAIA (95,1) o IFEval (94,8), lo que lo convierte en candidato para despliegues locales y entornos con presupuesto de cómputo limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia qwen3_5, con soporte de visión image-text-to-text) |
| Parametros totales | 4B (según la model card; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha; existen variantes cuantizadas de la familia Agents-A1 publicadas en la colección oficial y en mlx-community |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); repo de 9,1 GB |

## Arquitectura y entrenamiento

Agents-A1-4B es un transformer denso de 4B parámetros construido sobre la base qwen3_5, con capacidad multimodal de entrada (imagen y texto). El entrenamiento sigue un paradigma en tres etapas descrito en el informe técnico: primero, un ajuste supervisado (SFT) de dominio completo para alinear el modelo base con comportamientos agénticos generales; segundo, entrenamiento de modelos profesor por dominio para capturar experiencia especializada; y tercero, destilación on-policy multi-profesor y multi-dominio con optimización consciente de la heterogeneidad para mejorar la transferencia de conocimiento entre dominios.

El componente diferencial es la infraestructura de conocimiento-acción (knowledge-action) que construye conjuntamente acciones, observaciones y resultados de verificadores, convirtiendo el proceso del agente en un objetivo entrenable. Esto permite entrenar sobre trayectorias largas con retroalimentación verificable, lo que explica el rendimiento en tareas de búsqueda multi-paso e investigación. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Razonamiento agéntico: descomposición de tareas complejas en subpasos ejecutables, planificación anticipada y adaptación de estrategia según resultados intermedios.
- Uso de herramientas: soporte nativo de function calling e integración con APIs, intérpretes de código, motores de búsqueda y herramientas externas.
- Razonamiento científico y profesional: razonamiento científico integrado con herramientas y respuesta a preguntas de conocimiento profesional.
- Seguimiento de instrucciones: cumplimiento preciso de instrucciones detalladas con múltiples restricciones.
- Capacidad multimodal de entrada: el pipeline es image-text-to-text (VLM), con soporte de visión según las etiquetas del repositorio.
- Búsqueda de largo horizonte: ejecución de trayectorias iterativas de búsqueda y verificación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de búsqueda profunda: el modelo puede ejecutar bucles iterativos de consulta, lectura y verificación de fuentes para responder preguntas complejas, gracias a su entrenamiento específico en trayectorias largas de búsqueda (BrowseComp 66,8).
- Asistentes de ingeniería con herramientas: integración en pipelines de desarrollo donde el modelo invoca intérpretes de código, ejecuta pruebas y adapta su plan según los resultados, aprovechando el soporte nativo de function calling.
- Investigación científica asistida: análisis de literatura y datos con llamadas a herramientas externas, adecuado para tareas de FrontierScience-Research donde se requiere razonamiento verificado.
- Automatización de flujos con instrucciones complejas: seguimiento de especificaciones multi-restricción (IFEval 94,8) en tareas de generación de informes, extracción estructurada o transformación de datos.
- Despliegue local de asistente personal: con 4B parámetros y licencia Apache 2.0, es viable ejecutarlo en GPU de consumo o en Mac mediante las variantes MLX publicadas por la comunidad.
- Orquestación de agentes en producción: como planificador o ejecutor dentro de sistemas multi-agente, con compatibilidad con vLLM y SGLang para servir en paralelo.
- Atención al cliente con herramientas: conversaciones multi-turno donde el modelo consulta APIs internas o bases de conocimiento mediante function calling.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparativa parcial; la tabla original está truncada en la información disponible):

| Benchmark | Qwen3.5-4B | Agents-A1-4B |
|---|---|---|
| BrowseComp (búsqueda de largo horizonte) | 47,2 | 66,8 |
| XBench-DS-2510 | no disponible | 90,0 |
| GAIA | no disponible | 95,1 |
| FrontierScience-Research | no disponible | 33,3 |
| IFEval | no disponible | 94,8 |

La model card indica que estos resultados superan a modelos de tamaño similar y se acercan o superan a MoE mayores como Nex-N2-mini y Qwen3.6, aunque los valores de esos modelos no están completos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 9,1 GB en safetensors, lo que sugiere que en precisión nativa (probablemente BF16) requiere del orden de 8-10 GB de VRAM, y menos con cuantización de 8 o 4 bits (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPU de consumo de gama alta (RTX 4090, RTX 3090) y en aceleradores de datacenter (A100, H100) para servir en paralelo.
- Compatibilidad con GPU de consumo: probable según el tamaño de 4B, aunque no confirmado explícitamente.
- Opciones de despliegue: Transformers, vLLM y SGLang (mencionados en la model card); variantes cuantizadas para MLX en Mac publicadas por mlx-community.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agents-A1-4B | 4B denso | no disponible | BrowseComp 66,8; GAIA 95,1; IFEval 94,8 | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| Qwen3.5-4B | ~4B denso | no disponible | BrowseComp 47,2 | no disponible | Hugging Face |
| Agents-A1 (insignia) | 35B-A3B MoE | no disponible | Referencia de la familia | no disponible | Hugging Face |
| Nex-N2-mini | MoE (tamaño no disponible) | no disponible | Comparado en la model card | no disponible | no disponible |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; el tamaño del repo (9,1 GB) es coherente con un modelo de 4B en BF16, pero no debe inferirse VRAM exacta a partir de él.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto, lo que limita la evaluación para despliegues multilingües o con ventanas muy largas.
- Riesgo de alucinación: como todo modelo generativo, puede producir contenido incorrecto; en tareas agénticas conviene usar verificadores externos, algo que el propio entrenamiento del modelo asume.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre datos de entrenamiento o uso responsable.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que la validación comunitaria es inexistente.
- Los benchmarks publicados son autoinformados por el autor; no hay evaluación independiente disponible.
- La tabla de benchmarks de la model card está incompleta en la información proporcionada, por lo que faltan valores de comparación para varios modelos.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/tynel/Agents-A1-4B
- Hugging Face (organización InternScience): https://huggingface.co/InternScience/Agents-A1
- Página oficial: https://internscience.github.io/Agents-A1/
- Informe técnico (arXiv): https://arxiv.org/abs/2606.30616
- GitHub: https://github.com/InternScience/Agents-A1
- ModelScope: https://modelscope.cn/models/InternScience/Agents-A1
- Colección de variantes cuantizadas: https://huggingface.co/collections/InternScience/agents-a1
- Variantes MLX para Mac: https://huggingface.co/collections/mlx-community/agents-a1
