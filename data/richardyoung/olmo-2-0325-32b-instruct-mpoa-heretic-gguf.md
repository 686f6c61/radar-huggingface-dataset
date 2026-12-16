# richardyoung/OLMo-2-0325-32B-Instruct-MPOA-heretic-GGUF

## Resumen

`richardyoung/OLMo-2-0325-32B-Instruct-MPOA-heretic-GGUF` es una cuantizacion en formato GGUF del modelo `richardyoung/OLMo-2-0325-32B-Instruct-MPOA-heretic`, un derivado de OLMo 2 32B Instruct de AI2 (Allen Institute for AI) publicado por el usuario richardyoung. El modelo parte de la familia OLMo 2, disenada como una familia de modelos de lenguaje completamente abiertos (pesos, datos de entrenamiento y codigo), y sobre ella aplica tecnicas de "abliteration" y modificacion de preferencias (MPOA) orientadas a reducir los rechazos del modelo, etiquetadas en el repositorio como "heretic", "abliterated" y "uncensored".

La ficha corresponde exclusivamente a la version GGUF, pensada para su uso con llama.cpp y Ollama, con pesos cuantizados derivados de un modelo de 32.234.279.936 parametros. El repositorio ocupa 26,4 GB y esta sujeto a acceso restringido (gated) en Hugging Face, por lo que es necesario aceptar las condiciones de uso antes de descargarlo. La licencia declarada es Apache 2.0 y el unico idioma declarado en los metadatos es ingles.

Su relevancia practica es acotada: se trata de un modelo de investigacion con cero descargas y cero likes en el momento de la consulta, orientado a experimentacion sobre alineacion, censura y comportamiento de modelos abiertos, no a despliegues de produccion sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de OLMo 2, transformer decoder-only; no confirmado en la informacion proporcionada) |
| Parametros totales | 32.234.279.936 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (los tipos concretos, p. ej. Q4_K_M, Q5_K_M, Q8_0, no se detallan en la informacion proporcionada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base ni del derivado. Por el identificador y los metadatos del Hub, el modelo procede de OLMo 2 0325 32B Instruct de AI2, una familia de transformers decoder-only publicada con datos y receta de entrenamiento abiertos, pero esta ficha no puede confirmar detalles concretos de capas, atencion, datos de preentrenamiento, numero de tokens ni si hubo RLHF o DPO en el modelo original.

Lo que si se documenta en los metadatos es el proceso de derivacion: el modelo ha sido modificado mediante tecnicas de "abliteration" (eliminacion o supresion de direcciones de rechazo en el espacio de activaciones) y una etapa etiquetada como MPOA, con el resultado declarado de un modelo "heretic" y "uncensored". El repositorio incluye la etiqueta `imatrix`, lo que indica que las cuantizaciones GGUF se han generado usando una matriz de importancia (importance matrix) para reducir la perdida de calidad al cuantizar. No se especifica que dataset, calibracion ni hiperparametros se emplearon en esas etapas.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline `text-generation` y etiqueta `conversational`.
- Razonamiento y respuesta a instrucciones, heredados de la variante Instruct de OLMo 2.
- Comportamiento deliberadamente menos restrictivo en rechazos, segun las etiquetas `abliterated`, `uncensored` y `heretic`.
- Compatibilidad con llama.cpp y Ollama, lo que permite ejecucion local en CPU y GPU.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language` del Hub.

## Casos de uso

- Investigacion sobre alineacion y censura: el modelo sirve para estudiar como cambia la tasa de rechazo y la calidad de respuesta tras aplicar abliteration, comparando contra el OLMo 2 Instruct original en un conjunto fijo de prompts.
- Evaluacion de cuantizaciones GGUF con imatrix: al disponer de pesos cuantizados generados con importance matrix, es util para medir la degradacion de perplejidad y calidad conversacional frente al modelo en precision completa.
- Despliegue local en estaciones de trabajo: con 32.234 millones de parametros en GGUF, puede ejecutarse en llama.cpp u Ollama en equipos con GPU de consumo de gama alta o con CPU y suficiente RAM, para tareas de generacion de texto sin conexion.
- Generacion de texto en ingles para prototipos: util como backend de chat en aplicaciones experimentales donde se acepta un modelo de investigacion sin garantias de soporte.
- Analisis de robustez y seguridad: permite generar respuestas a prompts adversarios para estudiar modos de fallo de modelos "uncensored" antes de decidir si son aptos para un producto.
- Banco de pruebas de pipelines de inferencia: al ser un GGUF compatible con llama.cpp y Ollama y con endpoints, sirve para validar integraciones de servidores de inferencia y medicion de latencia en un modelo de 32B.
- Comparativas de familias abiertas: util como punto de comparacion frente a otras variantes de OLMo 2 y frente a modelos abliterated de tamano similar en estudios de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de calculo, un modelo de 32.234 millones de parametros en GGUF ocupa aproximadamente 4,5 bits por peso en cuantizaciones Q4 (en torno a 18-20 GB), 5,5 bits en Q5 (en torno a 22-24 GB) y 8 bits en Q8 (en torno a 34 GB), mas la memoria para la cache KV, que depende de la longitud de contexto no especificada.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, las cuantizaciones de 4-5 bits encajan en GPUs de 24 GB (RTX 4090, A5000) y las de 8 bits requieren 40-48 GB (A100 40GB, A6000, L40S) o reparto entre varias GPU.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 (24 GB) con cuantizaciones Q4 o Q5 y contextos moderados, aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: llama.cpp y Ollama (declarados en los tags), y servidores compatibles con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/OLMo-2-0325-32B-Instruct-MPOA-heretic-GGUF | 32.234.279.936 | no disponible | apache-2.0 | GGUF | Derivado abliterated/uncensored, acceso gated, solo ingles |
| richardyoung/OLMo-2-0325-32B-Instruct-MPOA-heretic | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva esta cuantizacion |
| OLMo 2 32B Instruct (AI2) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | Modelo original de AI2; datos no confirmados en esta ficha |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes en el momento de la consulta: no hay evidencia publica de validacion en produccion.
- El proceso de abliteration y MPOA puede degradar la calidad general, aumentar la probabilidad de respuestas daninas o inexactas y reducir la utilidad en tareas que requieren rechazos legitimos.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en la informacion disponible.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado ni evaluado.
- Longitud de contexto no disponible, lo que impide planificar cargas con documentos largos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade una dependencia de aprobacion para su uso automatizado.
- Licencia Apache 2.0 declarada, pero el modelo base y las condiciones del repositorio gated deben revisarse antes de uso comercial; la licencia del modelo original de AI2 no se detalla en la informacion proporcionada.
- Al tratarse de un derivado "uncensored", no es adecuado para aplicaciones orientadas a usuarios finales sin filtros y moderacion adicionales.
- Los tipos concretos de cuantizacion no se detallan, por lo que hay que inspeccionar el repositorio para conocer los archivos disponibles y su tamano exacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/OLMo-2-0325-32B-Instruct-MPOA-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/OLMo-2-0325-32B-Instruct-MPOA-heretic
- Referencia arXiv declarada en los tags: arxiv:2611.17846 (no verificada en la informacion proporcionada)
- Repositorio de llama.cpp: no disponible en la informacion proporcionada
- Repositorio de Ollama: no disponible en la informacion proporcionada
