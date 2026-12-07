# Tsengel-mn/qwen2.5-3b-mongolian-v3

## Resumen

Qwen2.5-3B Mongolian v3 es un ajuste fino del modelo Qwen/Qwen2.5-3B-Instruct orientado a gramática, ortografía y asistencia bilingüe mongol-inglés. Lo desarrolla el usuario independiente Tsengel-mn y se distribuye principalmente como un GGUF cuantizado en Q4_K_M de 1,93 GB, pensado para despliegue en entornos de borde (edge) y ejecución local mediante Ollama. El modelo parte de la arquitectura transformer densa de Qwen2.5-3B, con 3.085.938.688 parámetros totales, y conserva las capacidades conversacionales del modelo base.

La propuesta del autor es un asistente compacto especializado en la norma ortográfica mongola de 2018, las definiciones de Tsevel, correcciones de GEC (grammatical error correction) y la escritura clásica Hudum Bichig según la norma UTN #57. El entrenamiento se realizó sobre 43.324 instrucciones en formato ChatML. Su relevancia actual radica en cubrir un nicho poco atendido (mongol) con un modelo pequeño que cabe en hardware de consumo, aunque su rendimiento medido en la propia benchmark del autor es todavía modesto.

La versión v3 se presenta como una mejora sobre v2, con un incremento declarado de 2x en la categoría de síncopa cirílica dentro de la benchmark estratificada de 120 preguntas del autor. No obstante, el rendimiento global reportado (22,5%) indica que se trata de un modelo experimental más que de una solución lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base admite otras cuantizaciones, no confirmadas para este ajuste |
| Idiomas soportados | mongol (mn), inglés (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | GGUF (repo de 1,9 GB); no se indica disponibilidad de safetensors en el repo |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer denso Qwen2.5-3B-Instruct, que emplea atención estándar con RoPE y las innovaciones del modelo base de Qwen2.5 (entre ellas Group Query Attention y decodificación especulativa en el ecosistema del modelo original, aunque no se confirma su activación en este ajuste). El autor no detalla cambios estructurales sobre el modelo base; el trabajo se concentra en el ajuste de instrucciones.

El entrenamiento se realizó sobre 43.324 instrucciones soberanas en formato ChatML, con foco en la ortografía mongola de 2018, las definiciones de Tsevel, correcciones GEC y la escritura Hudum Bichig conforme a UTN #57. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO. Tampoco se documentan hiperparámetros, épocas ni estrategia de mezcla de datos.

## Capacidades

- Generación de texto conversacional en mongol e inglés.
- Asistencia en gramática y ortografía mongola (norma de 2018).
- Corrección de errores gramaticales (GEC) en mongol.
- Traducción trilingüe (evaluada en la benchmark del autor, con resultado bajo).
- Manejo de escritura clásica Hudum Bichig según UTN #57 (evaluada con resultado bajo).
- Formato de chat ChatML para conversaciones multi-turno.
- Compatibilidad con endpoints y despliegue vía Ollama.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente de escritura en mongol: el modelo puede revisar y sugerir correcciones ortográficas en textos conforme a la norma de 2018, aprovechando su ajuste específico en GEC y síncopa cirílica.
- Herramienta educativa de gramática: útil para practicar la distinción de converbos y la ortografía clásica, aunque con la advertencia de que su precisión medida es baja (20-33% en las categorías evaluadas).
- Traducción asistida mongol-inglés: puede emplearse como borrador inicial en flujos donde un revisor humano valide la salida, dado su rendimiento limitado en traducción trilingüe.
- Despliegue local en hardware de consumo: al ser un GGUF Q4_K_M de 1,93 GB, cabe en portátiles y equipos sin GPU dedicada mediante Ollama o llama.cpp, lo que facilita prototipos sin infraestructura cloud.
- Chatbot de nicho para comunidades mongolohablantes: conversación multi-turno en mongol e inglés con contexto conversacional heredado de Qwen2.5-3B-Instruct.
- Preservación y normalización de texto clásico: apoyo a la transcripción y normalización de Hudum Bichig según UTN #57, con revisión humana obligatoria por su baja precisión reportada.
- Filtrado o preprocesado lingüístico: uso como componente en pipelines de NLP para detectar errores ortográficos en corpus mongoles antes de un procesamiento posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor en la benchmark estratificada de 120 preguntas (Mongolian-Grammar-Bench):

| Categoria | v3 | v2 |
|---|---|---|
| cyrillic_syncope | 33,3% | 16,7% |
| converb_disambiguation | 23,3% | no disponible |
| trilingual_translation | 20,0% | no disponible |
| classical_orthography | 13,3% | no disponible |
| Overall | 22,5% | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden exclusivamente de la benchmark propia del autor y no son comparables con evaluaciones externas.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 2-3 GB, suficiente para GPUs de gama de entrada y ejecución en CPU.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060); en A100/H100 el modelo está sobredimensionado para su tamaño y no aprovecha dichas GPUs.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más; también en CPU con llama.cpp.
- Opciones de despliegue: Ollama (etiqueta explícita en el repo), llama.cpp y servidores compatibles con GGUF; no se confirma soporte de vLLM o TGI para este ajuste.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-3B Mongolian v3 | 3,09 B | no disponible | mn, en | GPL-3.0 | Ajuste de nicho, benchmark propia 22,5% |
| Qwen2.5-3B-Instruct (base) | 3,09 B | 32.768 tokens (según modelo base) | multilingüe | Apache-2.0 | Mayor cobertura idiomática y licencia permisiva |
| Modelos mongoles especializados de mayor tamaño | no disponible | no disponible | mn | no disponible | No se dispone de comparativas publicadas en la información |

La comparación directa con alternativas mongolas no está disponible en la información proporcionada. Frente al modelo base, este ajuste gana especialización en mongol pero pierde cobertura multilingüe y adopta una licencia GPL-3.0 más restrictiva para uso comercial.

## Limitaciones y advertencias

- Rendimiento global bajo en la benchmark del autor (22,5%), lo que sugiere alta tasa de error en tareas gramaticales y de traducción.
- La benchmark es propia del autor, con 120 preguntas, y no ha sido validada externamente; los resultados no son comparables con evaluaciones estándar.
- Riesgo elevado de alucinación en tareas fuera del dominio mongol o en traducciones, dado el tamaño reducido y el ajuste estrecho.
- Licencia GPL-3.0: impone obligaciones de copyleft que pueden ser incompatibles con productos comerciales cerrados; revisar antes de uso en producción.
- Idiomas limitados a mongol e inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada para este ajuste; no asumir la ventana del modelo base sin verificación.
- Sin datos de sesgos, composición del dataset ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar riesgos éticos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines agénticos sin verificación previa.

## Enlaces

- Hugging Face: https://huggingface.co/Tsengel-mn/qwen2.5-3b-mongolian-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
