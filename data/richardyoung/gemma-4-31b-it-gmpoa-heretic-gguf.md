# richardyoung/gemma-4-31B-it-GMPOA-heretic-GGUF

## Resumen

`richardyoung/gemma-4-31B-it-GMPOA-heretic-GGUF` es una cuantizacion en formato GGUF de un modelo derivado de la familia Gemma 4 de 31B parametros, publicado por el usuario richardyoung. El modelo base (`richardyoung/gemma-4-31B-it-GMPOA-heretic`) es una variante "heretic" y "abliterated" del Gemma 4 31B instruct, es decir, una version modificada para eliminar o reducir los mecanismos de rechazo y censura del modelo original, orientada a investigacion sobre alineamiento y seguridad.

La ficha se centra en la version GGUF, disenada para su uso con llama.cpp y Ollama en entornos locales. El repositorio ocupa 115,1 GB y contiene multiples cuantizaciones generadas con imatrix, lo que permite desplegar el modelo en GPUs de consumo con distintos niveles de compresion. El acceso esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

Se trata de un modelo de investigacion con 30.697.345.596 parametros de pesos completos, licencia Apache 2.0 y soporte declarado unicamente para ingles. Su relevancia radica en que permite estudiar el comportamiento de modelos abliterated de gran tamano en local, aunque su uso en produccion conlleva riesgos importantes derivados de la eliminacion de salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 31B); detalles internos no disponibles |
| Parametros totales | 30.697.345.596 (aprox. 30,7B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones generadas mediante imatrix (niveles concretos no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Por el nombre y los metadatos, se trata de una variante del Gemma 4 31B instruct de Google, con modificaciones de tipo "heretic" y "abliterated": tecnicas de edicion de pesos o fine-tuning orientadas a suprimir la direccion de rechazo en el espacio de activaciones, de modo que el modelo deje de negarse a responder ciertas peticiones. El tag `arxiv:2611.17846` sugiere la existencia de un articulo asociado a la metodologia, pero no se dispone de su contenido en la informacion proporcionada.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original o en la variante heretic. Las cuantizaciones GGUF se han generado con imatrix, una tecnica de calibracion que ajusta la cuantizacion por capas para reducir la perdida de calidad respecto a las cuantizaciones estandar.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline `text-generation` y formato de chat.
- Razonamiento y respuesta a instrucciones heredados del Gemma 4 31B instruct.
- Capacidad de codigo y matematicas presumiblemente heredada del modelo base, aunque no se documenta explicitamente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo "uncensored": el modelo ha sido modificado para reducir rechazos, lo que constituye su rasgo diferencial.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como cambia el comportamiento de un LLM de 31B al eliminar sus mecanismos de rechazo, comparando respuestas con el Gemma 4 original en tareas de evaluacion de seguridad.
- Analisis de robustez de salvaguardas: util para equipos de red teaming que necesitan un modelo "sin censura" como referencia para medir la eficacia de filtros y clasificadores externos.
- Generacion de texto creativo sin restricciones tematicas: escritura de ficcion con contenido sensible (violencia, temas adultos) donde el modelo original rechazaria peticiones, siempre que el uso cumpla la legislacion aplicable.
- Despliegue local con llama.cpp u Ollama: las cuantizaciones GGUF permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo, sin depender de APIs externas ni de conexion a internet.
- Experimentos de cuantizacion: el repositorio incluye multiples niveles GGUF con imatrix, lo que lo convierte en un banco de pruebas para medir el impacto de la cuantizacion en un modelo de 31B.
- Evaluacion comparativa de modelos abliterated: investigadores que comparan distintas tecnicas de abliteracion pueden usar esta variante como punto de referencia frente a otros modelos heretic de la misma familia.
- Generacion de datos sinteticos para entrenamiento: en pipelines de destilacion o aumento de datos donde se necesita un generador sin filtros de contenido, con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 30,7B en GGUF requiere aproximadamente 18-20 GB en cuantizacion Q4_K_M, 22-24 GB en Q5_K_M y 26-30 GB en Q6_K u Q8_0. Las cuantizaciones de menor bit (Q3, Q2) pueden bajar de 15 GB con perdida notable de calidad.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para cuantizaciones altas y contexto largo. En consumer, RTX 4090 (24 GB) permite Q4/Q5 con contexto moderado; RTX 3090 (24 GB) es equivalente.
- Cabe en consumer GPU: si, en RTX 4090, RTX 3090, RTX 4080 Super (16 GB, solo cuantizaciones bajas con offload) y configuraciones con RAM del sistema para offload parcial en llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (tag `ollama` en los metadatos), y servidores compatibles con la API de endpoints de Hugging Face. vLLM y TGI no soportan GGUF de forma nativa completa, aunque existen variantes experimentales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/gemma-4-31B-it-GMPOA-heretic-GGUF | 30,7B | No disponible | Apache 2.0 | GGUF | Variante heretic/abliterated, solo ingles, acceso restringido |
| Gemma 4 31B it (original) | ~31B | No disponible | Gemma Terms | Safetensors | Modelo oficial con salvaguardas intactas |
| Otras variantes abliterated de 30-32B (p. ej. Qwen o Llama abliterated) | ~30-32B | Variable | Variable | GGUF/safetensors | Misma categoria de modelos sin censura; comparacion no disponible en detalle |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas con alternativas.

## Limitaciones y advertencias

- Modelo "uncensored": la eliminacion de salvaguardas implica un riesgo elevado de generar contenido danino, ilegal o eticamente inaceptable. No es apto para uso en produccion orientado al publico sin filtros externos.
- Riesgo de alucinacion: como cualquier LLM de 31B, puede inventar hechos; la modificacion heretic no reduce este riesgo y puede agravarlo al eliminar rechazos ante peticiones dudosas.
- Idioma: soporte declarado unicamente en ingles; el rendimiento en castellano no esta garantizado.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar despliegues con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base deriva de Gemma 4, cuyos terminos originales pueden imponer restricciones adicionales; conviene revisar la compatibilidad antes de uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la distribucion automatica en pipelines.
- Repositorio de 115,1 GB: requiere espacio en disco considerable y tiempos de descarga largos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad tras la cuantizacion ni tras la abliteracion.
- Uso responsable: debe limitarse a investigacion y entornos controlados, con supervision humana y cumplimiento de la normativa aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/gemma-4-31B-it-GMPOA-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/gemma-4-31B-it-GMPOA-heretic
- Articulo referenciado (arXiv): https://arxiv.org/abs/2611.17846
