# richardyoung/Olmo-3-7B-Think-heretic

## Resumen

Olmo-3-7B-Think-heretic es una variante "abliterated" (también etiquetada como heretic, uncensored o decensored) del modelo allenai/Olmo-3-7B-Think, publicada por el usuario richardyoung en Hugging Face. El modelo base es un transformer denso de 7.298.011.136 parámetros (aproximadamente 7,3 mil millones) desarrollado por el Allen Institute for AI (AI2) dentro de la familia Olmo 3, orientado a generación de texto con modo de razonamiento explícito. La modificación heretic consiste en una intervención sobre los pesos que reduce el comportamiento de rechazo y alineación del modelo original, de modo que responde a peticiones que el modelo base tendería a declinar.

La relevancia de esta ficha es doble. Por un lado, documenta una práctica cada vez más extendida en la comunidad open source: la publicación de derivados "abliterated" de modelos abiertos, que conservan la licencia permisiva del original pero eliminan parte de sus mecanismos de seguridad. Por otro, permite evaluar con rigor las implicaciones técnicas y legales de desplegar un modelo de este tipo en producción, dado que la licencia Apache 2.0 del modelo base se mantiene, pero las garantías de comportamiento seguro ya no.

El modelo está restringido (gated) en Hugging Face: requiere aceptar condiciones antes de descargar los pesos. Solo declara soporte para inglés, con 25 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y, por tanto, escasa validación comunitaria de su comportamiento real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Olmo 3, decoder-only) |
| Parámetros totales | 7.298.011.136 (7,3 B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible en la información proporcionada (repo en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tamaño del repo | 14,6 GB |
| Modelo base | allenai/Olmo-3-7B-Think |
| Dataset de referencia | allenai/Dolci-Think-RL-7B |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Olmo 3 7B Think de AI2: un transformer decoder-only denso de 7,3 mil millones de parámetros, entrenado sobre el corpus Dolci (con la variante Dolci-Think-RL-7B referenciada en la model card) y sometido a un proceso de ajuste con refuerzo (RL) orientado a razonamiento de tipo think. La model card referencia los papers arXiv 2406.11717, 2510.18892 y 2512.13961, que corresponden a la documentación técnica de la familia Olmo y a los métodos de intervención sobre pesos empleados en la derivación heretic. No se dispone del número exacto de tokens de entrenamiento ni de la composición detallada del dataset en la información proporcionada.

La modificación heretic/abliterated no reentrena el modelo desde cero: aplica una intervención sobre los pesos (típicamente una proyección ortogonal que elimina la dirección de activación asociada al rechazo) para reducir la tendencia del modelo a negarse a responder. Esto preserva la mayor parte de las capacidades del modelo base, pero puede degradar ligeramente la coherencia en tareas de razonamiento largo y afecta de forma no determinista a la calibración del modelo. No se documentan en la información disponible innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de formato multi-turno.
- Razonamiento explícito en modo think (etiquetas think), heredado del modelo base Olmo-3-7B-Think.
- Resolución de problemas matemáticos y de lógica de complejidad media, condicionada a la capacidad del modelo base de 7,3 B.
- Generación de código y explicación de fragmentos de código, sin garantías de calidad equivalentes a modelos especializados.
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones sensibles, que es precisamente el objetivo de la modificación.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente; el modo think facilita cadenas de razonamiento, pero no hay documentación de integración con frameworks de agentes.
- Capacidades multilingües: limitadas al inglés según la model card; no se declaran otros idiomas.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como objeto de estudio para medir cuánto cambia la tasa de rechazo y la calidad de las respuestas tras una intervención abliterated, comparándolo con el Olmo-3-7B-Think original en un entorno controlado.
- Generación de texto creativo sin restricciones temáticas: escritura de ficción, guiones o narrativa que aborde temas sensibles (violencia, contenido adulto no explícito) donde el modelo base tendería a rechazar la petición; requiere revisión humana posterior.
- Evaluación de robustez de filtros: uso del modelo como generador adversario para probar clasificadores de contenido y sistemas de moderación en pipelines de producción.
- Prototipado de asistentes conversacionales en inglés: despliegue local con transformers para experimentar con diálogo multi-turno, aceptando la ausencia de garantías de seguridad.
- Análisis de sesgos y comportamientos no deseados: estudio de cómo la eliminación de la dirección de rechazo afecta a la estereotipia y a la toxicidad en las respuestas, con fines de auditoría.
- Fine-tuning posterior sobre dominios específicos: al ser un modelo de 7,3 B con licencia Apache 2.0 y pesos safetensors, puede ajustarse en una GPU de 24 GB con cuantización o en varias GPU para tareas de nicho donde el rechazo del modelo base sea un obstáculo.
- Docencia y demostraciones de técnicas de intervención en pesos: ilustrar en un curso o taller cómo se modifica un modelo abierto y qué efectos tiene sobre el comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 14,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 18-20 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB; en 4 bits, en torno a 5-6 GB (estimaciones según el tamaño de parámetros, no verificadas para este derivado concreto).
- GPU recomendadas para FP16: NVIDIA A100 40/80 GB, H100, L40S, o dos RTX 4090 con tensor parallelism.
- GPU de consumo: cabe en una RTX 4090 (24 GB) en FP16 con margen ajustado, y en RTX 3090, 4080 o 4070 Ti Super con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving en FP16, llama.cpp/Ollama para cuantizaciones GGUF si se generan a partir de los safetensors. El tag endpoints_compatible sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán de la GPU y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| richardyoung/Olmo-3-7B-Think-heretic | 7,3 B | no disponible | Apache 2.0 | gated | Derivado abliterated, solo inglés |
| allenai/Olmo-3-7B-Think | 7,3 B | no disponible | Apache 2.0 | abierto | Modelo base original, con alineación intacta |
| Mistral-7B-Instruct (referencia de categoría) | 7,2 B | 32 K (según versión) | Apache 2.0 | abierto | Alternativa densa de 7 B ampliamente validada |
| Llama 3.1 8B Instruct | 8,0 B | 128 K | Llama 3.1 Community License | gated | Mayor contexto y ecosistema, licencia no Apache |

La comparación con Mistral-7B-Instruct y Llama 3.1 8B se ofrece como referencia de categoría (modelos densos de 7-8 B); no se dispone de datos de rendimiento de este derivado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La modificación heretic elimina parte de los mecanismos de rechazo del modelo base; no debe desplegarse en aplicaciones orientadas al público sin moderación externa.
- Riesgo elevado de generar contenido dañino, sesgado o inexacto sin las salvaguardas del modelo original; la tasa de alucinación no está documentada para este derivado.
- Solo declara soporte para inglés; el rendimiento en castellano u otros idiomas no está validado y probablemente sea deficiente.
- La licencia Apache 2.0 permite uso comercial, pero el autor del derivado no ofrece garantías sobre el comportamiento del modelo; la responsabilidad legal del contenido generado recae en el desplegador.
- Adopción muy baja (25 descargas, 1 like) y sin validación comunitaria: no hay evidencia independiente de que las capacidades del modelo base se conserven tras la intervención.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que añade fricción a la automatización de descargas en pipelines.
- La intervención abliterated puede degradar la coherencia en razonamientos largos y la calibración de la confianza; conviene evaluar caso por caso antes de producción.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks; cualquier cifra de rendimiento debe medirse por el propio equipo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Olmo-3-7B-Think-heretic
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Think
- Dataset de referencia: https://huggingface.co/datasets/allenai/Dolci-Think-RL-7B
- Paper Olmo (arXiv 2406.11717): https://arxiv.org/abs/2406.11717
- Paper arXiv 2510.18892: https://arxiv.org/abs/2510.18892
- Paper arXiv 2512.13961: https://arxiv.org/abs/2512.13961
