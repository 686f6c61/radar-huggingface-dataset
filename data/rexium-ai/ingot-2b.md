# rexium-ai/Ingot-2B

## Resumen

Ingot-2B es un modelo de generacion de texto derivado de Qwen/Qwen3.5-2B mediante cuantizacion, publicado por rexium-ai bajo licencia Apache 2.0. Se distribuye en formato GGUF, lo que lo orienta a inferencia local y despliegue en entornos con recursos limitados. El modelo cuenta con 1.881.825.088 parametros totales (aproximadamente 1,88 mil millones) y un tamano de repositorio de 3,1 GB, coherente con pesos cuantizados de un modelo de esa escala.

La propuesta de valor es ofrecer una version ligera y cuantizada de un modelo base de la familia Qwen3.5, con soporte declarado para portugues e ingles y compatibilidad con endpoints conversacionales. El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, un detalle relevante para pipelines automatizados que dependan del modelo.

La informacion publica disponible es limitada: no se detallan receta de cuantizacion, regimen de entrenamiento adicional ni resultados de evaluacion. Esta ficha refleja exclusivamente los datos verificables de la model card y de los metadatos del repositorio, senalando de forma explicita los campos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B); detalles no disponibles |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados en la informacion disponible) |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3.5-2B |
| Tamano del repositorio | 3,1 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Pipeline | text-generation |
| Compatibilidad | endpoints_compatible, conversational |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada de Qwen/Qwen3.5-2B. La arquitectura subyacente es un transformer de aproximadamente 1,88 mil millones de parametros, si bien la model card no documenta el numero de capas, dimensiones ocultas, mecanismo de atencion ni estrategia posicional. Tampoco se especifica si el modelo base emplea atencion lineal, decodificacion especulativa u otras optimizaciones.

No se dispone de informacion sobre el proceso de cuantizacion aplicado (herramienta utilizada, calibracion, niveles GGUF publicados), ni sobre datos de entrenamiento, volumen de tokens, composicion del corpus o fases de alineacion como RLHF o DPO. El unico dato de entrenamiento verificable es la procedencia del modelo base. Cualquier afirmacion sobre innovaciones tecnicas adicionales seria especulativa y no se incluye.

## Capacidades

- Generacion de texto conversacional en portugues e ingles, segun los idiomas declarados en la model card.
- Formato GGUF, lo que permite ejecucion en CPU y GPU con herramientas de inferencia compatibles.
- Compatibilidad con endpoints y con el pipeline de Hugging Face `text-generation`.
- Etiquetado como `conversational`, lo que sugiere uso en dialogos multi-turno, aunque no se detalla el formato de plantilla de chat.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en portugues: el modelo puede gestionar dialogos multi-turno en portugues e ingles, lo que lo hace adecuado para productos dirigidos al mercado lusohablante con requisitos de inferencia ligera.
- Despliegue en hardware de consumo: con un repositorio de 3,1 GB en GGUF, es viable ejecutarlo en equipos sin GPU dedicada de gama alta, por ejemplo en estaciones de trabajo o portatiles con CPU moderna y memoria suficiente.
- Prototipado rapido de aplicaciones de texto: al ser compatible con el pipeline `text-generation` y con endpoints, permite validar ideas de producto sin infraestructura de servidores de alto coste.
- Clasificacion y resumen de documentos en entornos con restricciones de recursos: su tamano reducido facilita el procesamiento por lotes en maquinas modestas, siempre que la longitud de contexto lo permita (dato no disponible).
- Generacion de contenido asistida en ingles y portugues: redaccion de borradores, respuestas y textos cortos en ambos idiomas declarados.
- Educacion y experimentacion: util como modelo de referencia para comparar tecnicas de cuantizacion GGUF o para practicar el despliegue de modelos con acceso gated en flujos automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de ~1,88 mil millones de parametros en GGUF de 3,1 GB sugiere pesos de aproximadamente 4 bits; la VRAM necesaria dependera del nivel de cuantizacion concreto y de la longitud de contexto, y no se ha verificado en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del repositorio, es plausible su ejecucion en GPU de consumo con suficiente memoria, pero no hay datos oficiales que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada oficialmente; el formato GGUF y el tamano del repo lo hacen candidato, pero no se aporta evidencia.
- Opciones de despliegue: llama.cpp y Ollama son las herramientas naturales para GGUF, aunque la model card no las menciona explicitamente. La etiqueta `endpoints_compatible` sugiere integracion con endpoints gestionados de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Acceso |
|---|---|---|---|---|---|
| Ingot-2B | ~1,88 mil millones | no disponible | GGUF | Apache 2.0 | restringido (gated) |
| Qwen/Qwen3.5-2B (base) | ~2 mil millones (segun denominacion) | no disponible | no disponible | no disponible | no disponible |
| Alternativas de ~2B en GGUF | no disponible | no disponible | GGUF | variable | variable |

La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion cuantitativa fiable. La comparacion principal posible es con el modelo base Qwen/Qwen3.5-2B, del que Ingot-2B deriva por cuantizacion; las diferencias esperables se limitarian a precision numerica y requisitos de memoria, sin datos publicados que las cuantifiquen.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede romper automatizaciones de descarga en CI/CD si no se configura un token con los permisos adecuados.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el comportamiento del modelo base, pueden persistir sesgos de este, no evaluados aqui.
- Riesgo de alucinacion: no cuantificado; en modelos de ~2B el riesgo de generar contenido factualmente incorrecto es habitualmente elevado, pero no hay evaluaciones publicadas que lo midan.
- Limitaciones de contexto e idioma: solo se declaran portugues e ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado. La longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y del acceso gated.
- Caveat de produccion: la ausencia de benchmarks, de documentacion de cuantizacion y de especificaciones de contexto hace recomendable una evaluacion propia antes de desplegarlo en entornos criticos.
- Fecha de creacion del repositorio (2026-08-08) y actualizacion (2026-12-06): verificar la version concreta de los pesos antes de integrarlos.

## Enlaces

- Hugging Face: https://huggingface.co/rexium-ai/Ingot-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
