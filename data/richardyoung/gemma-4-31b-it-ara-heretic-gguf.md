# richardyoung/gemma-4-31B-it-ARA-heretic-GGUF

## Resumen

`richardyoung/gemma-4-31B-it-ARA-heretic-GGUF` es una cuantizacion en formato GGUF del modelo `gemma-4-31B-it-ARA-heretic`, una variante "abliterated" (sin censura) del Gemma 4 de 31B en su version instruction-tuned. Lo publica el usuario richardyoung en Hugging Face y esta pensado para su uso con llama.cpp y Ollama, con pesos generados mediante cuantizacion con matriz de importancia (imatrix). El modelo cuenta con aproximadamente 30.700 millones de parametros y una licencia Apache 2.0, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en la plataforma.

La relevancia de esta ficha radica en que documenta una familia de modelos derivados de Gemma 4 orientados a investigacion sobre alineacion y comportamiento de modelos, ya que la tecnica "abliterated" elimina selectivamente la direccion de rechazo aprendida durante el ajuste por preferencias. El repositorio incluye referencias a dos articulos en arXiv (2611.17846 y 2612.06673) que presumiblemente describen la metodologia ARA y el proceso heretic. No obstante, la informacion disponible en la ficha del Hub es limitada: no se detallan la longitud de contexto, los idiomas reales mas alla del ingles declarado, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4, presumiblemente transformer decoder-only; no confirmado en la informacion proporcionada) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (variantes concretas no listadas en la informacion disponible) |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Por el nombre y el modelo base (`gemma-4-31B-it-ARA-heretic`), se trata de un derivado del Gemma 4 de 31B en su variante instruction-tuned, sobre el que se ha aplicado un proceso de "abliteration" (eliminacion de la direccion de rechazo) y presumiblemente la metodologia ARA referenciada en el nombre. Los tags `heretic`, `abliterated` y `uncensored` confirman que el ajuste por preferencias original ha sido modificado para reducir los rechazos del modelo.

El repositorio incluye dos referencias a articulos de arXiv (2611.17846 y 2612.06673), pero no se proporciona el contenido de dichos articulos ni detalles sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion del corpus o si se empleo RLHF o DPO. La cuantizacion se ha realizado con imatrix, una tecnica que pondera los canales segun su importancia para preservar la calidad en precisiones reducidas. No hay informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Modelo instruction-tuned, por lo que esta orientado a seguir instrucciones y mantener dialogos multi-turno.
- Reduccion de rechazos gracias al proceso de abliteration, lo que amplia el rango de peticiones que el modelo acepta responder.
- Compatibilidad con llama.cpp y Ollama, lo que habilita su ejecucion local en CPU y GPU.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se dispone de informacion sobre soporte de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteration afecta al comportamiento de rechazo y a la calidad de las respuestas, comparando con el Gemma 4 original. Es adecuado porque expone explicitamente la diferencia entre un modelo alineado y uno con la direccion de rechazo eliminada.
- Ejecucion local en estaciones de trabajo: al estar en formato GGUF con cuantizacion imatrix, puede desplegarse con llama.cpp u Ollama en equipos con GPU de consumo o incluso solo CPU, facilitando pruebas sin depender de la nube.
- Generacion de texto creativo sin filtros restrictivos: para tareas de escritura donde el modelo base podria rechazar contenido sensible, esta variante ofrece menos friccion, siempre que el usuario asuma la responsabilidad del contenido generado.
- Prototipado de asistentes conversacionales en ingles: el pipeline `text-generation` y el tag `conversational` lo hacen adecuado para construir demos de chat en entornos de desarrollo.
- Evaluacion comparativa de cuantizaciones: al ser una cuantizacion con imatrix de un modelo de ~30,7 B, sirve para medir la perdida de calidad frente a los pesos originales en tareas de generacion.
- Integracion en pipelines de investigacion reproducibles: el acceso restringido y la licencia Apache 2.0 permiten su uso en entornos academicos o industriales con trazabilidad de condiciones aceptadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa para un modelo de ~30,7 B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 18-20 GB de VRAM, las de 5-6 bits entre 22 y 28 GB, y las de 8 bits en torno a 32 GB; estos valores son estimaciones generales y no proceden de la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar que funcionase en A100 40/80 GB, H100, RTX 4090 (24 GB, con cuantizacion 4 bits) y GPUs similares, pero no se confirma.
- Cabe en GPU de consumo: presumiblemente si en RTX 4090 o RTX 3090 con cuantizacion de 4 bits, aunque no se detalla en la informacion disponible.
- Opciones de despliegue: llama.cpp y Ollama (confirmados por tags); tambien compatible con endpoints. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/gemma-4-31B-it-ARA-heretic-GGUF | ~30,7 B | No disponible | Apache 2.0 | GGUF | Variante abliterated de Gemma 4 31B, acceso restringido |
| Gemma 4 31B-it (original) | ~30,7 B (presumible) | No disponible | No disponible en esta ficha | No disponible | Modelo base alineado del que deriva; no se dispone de ficha comparativa en la informacion proporcionada |
| Otras variantes abliterated de modelos de ~30 B | No disponible | No disponible | Variable | GGUF | Existen en el ecosistema, pero no se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, lo que puede aumentar la probabilidad de generar contenido danino, sesgado o inapropiado; no debe desplegarse en produccion sin filtros adicionales.
- Riesgo de alucinacion no cuantificado; al no haber benchmarks publicados, no se conoce su fiabilidad en tareas factuales.
- Idioma: los metadatos solo declaran ingles; no se garantiza un buen rendimiento en castellano u otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar casos de uso que requieran ventanas largas.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatizacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las condiciones del repositorio gated pueden imponer restricciones adicionales que deben revisarse.
- El proceso de cuantizacion GGUF introduce perdida de precision respecto a los pesos originales; el impacto concreto no esta medido en la informacion disponible.
- No hay informacion sobre sesgos especificos ni sobre el impacto de la abliteration en la calidad general de las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/gemma-4-31B-it-ARA-heretic-GGUF
- Repositorio del modelo base: https://huggingface.co/richardyoung/gemma-4-31B-it-ARA-heretic
- Articulo arXiv 2611.17846: https://arxiv.org/abs/2611.17846
- Articulo arXiv 2612.06673: https://arxiv.org/abs/2612.06673
