# UtkarshMidha/stichtag-app

## Resumen

Stichtag app models es un paquete de artefactos para recuperacion de informacion juridica en aleman, publicado por el usuario UtkarshMidha en Hugging Face. No es un modelo generativo unico, sino un conjunto que incluye dos modelos ONNX cuantizados a 8 bits (un modelo de embeddings y un reranker) junto con un fichero de vectores (`vectors.npz`) que contiene 6.934 fragmentos de texto de cinco leyes de la Union Europea extraidos de EUR-Lex. El objetivo es alimentar la aplicacion Stichtag, que localiza parrafos legales relevantes para una consulta.

El componente de embeddings deriva de `intfloat/multilingual-e5-large` (licencia MIT) y el de reranking de `BAAI/bge-reranker-v2-m3` (licencia Apache-2.0), ambos convertidos a ONNX de 8 bits para reducir el coste de despliegue. El repositorio ocupa 1,2 GB y esta etiquetado con `onnx`, `legal`, `german`, `eu-law` y `de`.

Su relevancia es limitada pero concreta: ofrece un pipeline de recuperacion legal aleman listo para ejecutar en local, con metricas reportadas por el autor sobre preguntas de evaluacion. Es importante senalar que el autor advierte de que las preguntas de entrenamiento y prueba fueron generadas por el mismo modelo de IA, por lo que el rendimiento con preguntas reales puede ser inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos base: `intfloat/multilingual-e5-large` para embeddings y `BAAI/bge-reranker-v2-m3` para reranking) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX 8 bits |
| Idiomas soportados | Aleman (de) |
| Licencia | MIT (embeddings), Apache-2.0 (reranker), CC BY 4.0 (textos legales); el campo `license` del repo figura como "other" con nombre `mit-apache-2.0-cc-by-4.0` |
| Formato de pesos | ONNX; vectores en `vectors.npz` |

## Arquitectura y entrenamiento

El repositorio no entrena modelos desde cero: reempaqueta dos modelos preentrenados de la comunidad. El modulo `embed/` se basa en `intfloat/multilingual-e5-large`, un modelo de embeddings multilingue con licencia MIT, y el modulo `rerank/` en `BAAI/bge-reranker-v2-m3`, un reranker cross-encoder con licencia Apache-2.0. Ambos se distribuyen como ONNX cuantizado a 8 bits, lo que reduce el tamano y acelera la inferencia en CPU o GPU modestas.

El corpus indexado son 6.934 fragmentos de texto de cinco leyes de la Union Europea obtenidos de EUR-Lex (© Union Europea, CC BY 4.0), divididos por parrafos. El fichero `vectors.npz` almacena los vectores correspondientes a esos fragmentos. No se detalla el procedimiento de chunking mas alla de la division por parrafos, ni el numero de dimensiones de los embeddings, ni la longitud maxima de secuencia utilizada.

## Capacidades

- Recuperacion semantica de fragmentos legales en aleman mediante embeddings densos.
- Reranking de candidatos recuperados para mejorar la precision del parrafo devuelto.
- Busqueda sobre un indice precalculado de 6.934 fragmentos de cinco leyes de la UE.
- Ejecucion en formato ONNX 8 bits, compatible con runtimes de inferencia ONNX en CPU y GPU.
- Integracion como backend de una aplicacion (Stichtag) que consume `data/models`.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Busqueda de articulos legales: dada una consulta en aleman, el modelo de embeddings recupera los parrafos mas proximos del indice y el reranker reordena los 10 candidatos finales para devolver el mas relevante. Es adecuado porque el pipeline esta calibrado especificamente sobre textos de EUR-Lex.
- Asistente de consulta normativa interna: integrar el pipeline en una herramienta de soporte para equipos juridicos que necesiten localizar la base legal de una obligacion concreta en legislacion europea.
- Verificacion de cambios normativos: el autor reporta metricas especificas para "reglas cambiadas", lo que sugiere su uso para localizar articulos afectados por modificaciones legislativas.
- Prototipado de aplicaciones legales en local: al ser ONNX 8 bits, el paquete permite levantar un buscador juridico sin depender de API externas ni de GPUs de gran memoria.
- Filtrado previo en pipelines RAG: usar el reranker como segunda etapa para descartar candidatos irrelevantes antes de pasar el contexto a un LLM generador.
- Evaluacion de tecnicas de recuperacion: el repositorio incluye un conjunto de vectores y metricas de referencia que sirven como linea base para comparar configuraciones de chunking o de modelos de embeddings alternativos.

## Benchmarks y rendimiento

El autor publica una tabla de aciertos del parrafo correcto en primera posicion:

| Configuracion | Articulos nuevos (702) | Leyes no vistas (1.413) | Reglas cambiadas, articulos nuevos (104) | Reglas cambiadas, leyes no vistas (64) |
|---|---|---|---|---|
| Modelos a tamano completo, 50 candidatos | 91% | 90% | 87% | 88% |
| App: modelos 8 bits, 10 candidatos | 92% | 89% | 84% | 91% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores proceden exclusivamente de la model card y deben interpretarse con la cautela que el propio autor indica: las preguntas de entrenamiento y prueba fueron generadas por el mismo modelo de IA (Qwen3.8-27B, revisado por Gemma 4 31B).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio completo ocupa 1,2 GB, por lo que la inferencia en 8 bits deberia caber holgadamente en GPUs de consumo con 8 GB o menos.
- GPU recomendadas: no disponible. Al ser modelos ONNX 8 bits, no requieren GPUs de datacenter; cualquier GPU consumer reciente con soporte ONNX Runtime es suficiente.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 4-8 GB de VRAM, aunque el dato no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime (CPU o GPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefactos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stichtag app models (este repo) | Embeddings + reranker ONNX 8 bits | No disponible | No disponible | MIT / Apache-2.0 / CC BY 4.0 | Hugging Face |
| `intfloat/multilingual-e5-large` | Embeddings multilingues | No disponible en la informacion | No disponible | MIT | Hugging Face |
| `BAAI/bge-reranker-v2-m3` | Reranker cross-encoder | No disponible en la informacion | No disponible | Apache-2.0 | Hugging Face |

La comparativa relevante es directa: este repositorio es una version cuantizada y empaquetada de los dos modelos base citados, con un indice vectorial adicional de legislacion europea en aleman. No se dispone de datos para comparar con otros pipelines legales especializados.

## Limitaciones y advertencias

- Las preguntas de entrenamiento y prueba fueron generadas por el mismo modelo de IA, por lo que el rendimiento con preguntas reales de usuarios puede ser inferior al reportado.
- Solo se ha probado sobre cinco leyes de la UE en aleman; no hay evidencia de generalizacion a otras jurisdicciones, idiomas o tipos de documento.
- El modelo no constituye asesoramiento juridico; el autor lo indica explicitamente.
- La licencia del repositorio figura como "other" con nombre compuesto `mit-apache-2.0-cc-by-4.0`, lo que obliga a respetar simultaneamente las condiciones de MIT, Apache-2.0 y CC BY 4.0 segun el componente utilizado.
- Los textos legales de EUR-Lex estan sujetos a CC BY 4.0 con atribucion a la Union Europea.
- No hay informacion sobre sesgos, riesgo de alucinacion (no aplica a un modelo generativo, pero si a la recuperacion de fragmentos erroneos) ni sobre longitud maxima de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/UtkarshMidha/stichtag-app
- Modelo base de embeddings: https://huggingface.co/intfloat/multilingual-e5-large
- Modelo base de reranking: https://huggingface.co/BAAI/bge-reranker-v2-m3
- EUR-Lex (fuente de los textos legales): https://eur-lex.europa.eu
