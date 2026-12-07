# wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw2-every1

## Resumen

El modelo `wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw2-every1` es un ajuste fino (fine-tuning) publicado en Hugging Face por el usuario wz7475, derivado aparentemente de Gemma 3 27B en su variante instruct (`gemma-3-27b-it`). El identificador del repositorio sugiere un entrenamiento orientado a dominio legal (componente "katcher-legal"), combinando datasets de instrucciones (OASST1) y posiblemente datos sinteticos o de preferencias (LWF, kw2). El modelo se distribuye en formato transformers con pesos safetensors y un tamano de repositorio de 0,9 GB, lo que resulta llamativamente pequeno para un modelo de 27B parametros en precision completa.

La relevancia de esta ficha es limitada por la escasez de informacion: la model card es la plantilla automatica de Hugging Face sin rellenar, no se declara licencia, idiomas, pipeline ni resultados de evaluacion. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y las fechas de creacion y actualizacion (diciembre de 2026) resultan inconsistentes con el calendario habitual, lo que sugiere un artefacto de publicacion automatizada o un error en los metadatos. Cualquier evaluacion practica debe hacerse con cautela y verificando el contenido real de los pesos.

A pesar de la falta de documentacion, la ficha se completa a continuacion con los datos disponibles y con las especificaciones conocidas de la familia Gemma 3 27B, marcando explicitamente como "no disponible" todo aquello que el autor no ha declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 3 27B, no confirmado por el autor) |
| Parametros totales | 27 000 millones (segun el identificador; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE segun la denominacion) |
| Longitud de contexto | no disponible en la model card (la familia Gemma 3 27B soporta hasta 128 000 tokens; no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

No hay informacion publicada por el autor sobre la arquitectura interna ni sobre el procedimiento de entrenamiento. Por el identificador del repositorio, se infiere que parte de Gemma 3 27B instruct (transformer decoder-only con atencion por ventanas deslizantes y atencion global alternada, segun la documentacion publica de Google DeepMind), y que se ha sometido a un ajuste fino supervisado sobre una mezcla de datos que incluiria el dataset legal "katcher", OASST1 y otros conjuntos identificados como "lwf" y "kw2". No se especifican hiperparametros, numero de tokens de entrenamiento, composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El tamano del repositorio (0,9 GB) es incompatible con pesos de 27B en bf16 (que rondarian los 54 GB), por lo que es probable que el repositorio contenga solo adaptadores LoRA, un checkpoint parcial o un error de publicacion. Esta circunstancia debe verificarse antes de cualquier uso: descargar y cargar el modelo es imprescindible para confirmar que los pesos son completos y funcionales.

## Capacidades

- Generacion de texto y respuesta a instrucciones, heredadas de la base Gemma 3 27B instruct (no verificadas en este ajuste).
- Razonamiento y matematicas de nivel medio-alto, segun las capacidades conocidas de la familia base.
- Generacion de codigo, presumiblemente conservada del modelo original.
- Capacidades multilingues: no declaradas por el autor; la familia Gemma 3 cubre decenas de idiomas, pero este ajuste no lo confirma.
- Soporte de tool calling / function calling: no declarado; la base Gemma 3 lo soporta, pero no hay evidencia de que el ajuste lo preserve.
- Modo "thinking" (etiquetas think): no declarado para este ajuste.
- Vision: la familia Gemma 3 incluye variantes multimodales, pero no se confirma que este checkpoint conserve el encoder visual.
- Especializacion legal: el identificador sugiere entrenamiento en dominio juridico, sin documentacion que lo respalde.

## Casos de uso

- Asistencia en consultas legales internas: si el ajuste "katcher-legal" funciona segun su nombre, podria emplearse para borradores de contratos o resumenes de normativa, siempre con revision humana obligatoria y verificacion de que los pesos cargan correctamente.
- Generacion de codigo en pipelines de desarrollo: la base Gemma 3 27B es competente en Python y lenguajes populares; el ajuste podria integrarse en asistentes de IDE si conserva esas capacidades, algo no confirmado.
- Atencion al cliente multilingue: solo si el ajuste preserva el multilingue de la base, lo cual no esta documentado; requiere evaluacion previa.
- Investigacion sobre fine-tuning de dominio: el repositorio sirve como caso de estudio de ajustes legales sobre Gemma 3, util para comparar metodologias (OASST1, LWF) en entornos academicos.
- Prototipado de agentes con tool calling: la base soporta function calling; el ajuste podria emplearse en agentes de recuperacion documental juridica si no ha degradado esa capacidad.
- Clasificacion y extraccion de entidades en textos legales: uso plausible dado el dominio declarado, pendiente de validacion empirica.
- Generacion de documentacion tecnica: uso generico heredado de la base, adecuado para redaccion asistida si el ajuste no ha sobreespecializado el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion rellenada ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este checkpoint concreto, dado que el repositorio (0,9 GB) no contiene pesos completos de 27B. Si se confirma que es un adaptador LoRA, requeriria cargar la base Gemma 3 27B (unos 54 GB en bf16, 27 GB en int8, 14-16 GB en int4).
- GPU recomendadas (asumiendo base 27B completa): A100 80 GB o H100 80 GB para bf16 sin cuantizar; 2x RTX 4090 (24 GB cada una) para int8 con tensor parallelism; una sola RTX 4090 solo con cuantizacion int4 agresiva y contexto reducido.
- Cabe en GPU consumer: solo con cuantizacion a 4 bits (aprox. 14-16 GB) y ventana de contexto limitada; no cabe en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (formato del repo), vLLM y TGI para la base 27B; llama.cpp u Ollama solo si se generan pesos GGUF, que no estan publicados.
- Latencia y throughput: no disponibles; dependen de la GPU y de si el checkpoint es un adaptador o pesos completos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw2-every1 | 27B (segun ID) | no disponible | no disponible | Hugging Face, 0 descargas |
| google/gemma-3-27b-it | 27B | 128 000 tokens | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Mistral Small 3 (24B) | 24B | 32 000-128 000 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-32B-Instruct | 32B | 131 072 tokens | Apache 2.0 (variantes) | Hugging Face |

La comparativa se limita a parametros y disponibilidad porque no hay datos de rendimiento publicados para el modelo de wz7475. Frente a la base Gemma 3 27B, este ajuste anade especializacion legal declarada pero pierde trazabilidad, licencia clara y evaluacion.

## Limitaciones y advertencias

- Model card sin rellenar: no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion de riesgos.
- Licencia no declarada: no se puede garantizar el uso comercial; ademas, al derivar de Gemma 3, estarian sujetas las Gemma Terms of Use, que el autor no menciona.
- Repositorio de 0,9 GB: probablemente incompleto (adaptador LoRA o publicacion parcial); verificar antes de usar.
- Riesgo de alucinacion elevado en dominio legal: un ajuste sin evaluacion publicada puede generar citas normativas falsas o interpretaciones erroneas, con consecuencias graves en contextos juridicos.
- Idiomas no declarados: no se puede asumir buen rendimiento en castellano sin pruebas.
- Sin datos de sesgos: no se ha realizado ninguna evaluacion de equidad o toxicidad documentada.
- Fechas de creacion y actualizacion anomales (diciembre de 2026): posibles metadatos corruptos o publicacion automatizada.
- Cero descargas y cero likes: sin validacion por parte de la comunidad; no hay evidencia de que el modelo funcione.
- No apto para produccion sin una evaluacion interna exhaustiva y sustitucion por la base oficial si no se confirma la integridad del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw2-every1
- Paper de Gemma 3 (familia base): https://arxiv.org/abs/2503.19786
- Documentacion de Gemma 3 en Google AI: https://ai.google.dev/gemma/docs
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact
- Dataset OASST1: https://huggingface.co/datasets/OpenAssistant/oasst1
