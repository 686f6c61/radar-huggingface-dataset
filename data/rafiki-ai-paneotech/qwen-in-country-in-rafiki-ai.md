# rafiki-ai-paneotech/qwen-in-country-in-rafiki-ai

## Resumen

Este repositorio de Hugging Face, publicado por rafiki-ai-paneotech (Rafiki AI, de PANEOTECH PTY LTD), no contiene pesos de ningun modelo. Es una model card de notas de uso que recomienda dos modelos abiertos de la familia Qwen, desarrollados por el equipo Qwen de Alibaba Cloud, para su despliegue en hosting dentro de un pais africano sobre GPUs de un socio: Qwen3-8B (nivel estandar, en bfloat16) y Qwen3.5-27B (nivel grande, en FP8).

El objetivo declarado es la residencia de datos: que los prompts de un cliente se procesen en el pais contratado, no en infraestructura remota. Rafiki AI revende hosting de modelos abiertos en GPUs de socios en Africa y sirve ambos modelos con vLLM, en una direccion privada, con clave en cada llamada, sin registro de prompts ni envio de estadisticas de uso. Solo se admiten pesos con licencia Apache-2.0 o MIT fijados a un commit.

A fecha de 26 de diciembre de 2026 el estado es "recomendado, no en produccion": el kit esta construido y probado sin GPU, pero ningun socio esta sirviendo todavia estos modelos a clientes. La tarjeta es relevante porque documenta un caso real de evaluacion de modelos abiertos para lenguas africanas (kiswahili) con requisitos de soberania de datos, y porque advierte explicitamente de que no existen mediciones propias de calidad en kiswahili.

## Especificaciones tecnicas

Los datos siguientes corresponden a los dos modelos referenciados en la tarjeta. El repositorio en si no contiene pesos ni ficheros de modelo.

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la tarjeta no detalla la arquitectura; remite a las tarjetas de Qwen/Qwen3-8B y Qwen/Qwen3.5-27B) |
| Parametros totales | 8B (nivel estandar, Qwen3-8B); 27B (nivel grande, Qwen3.5-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (contexto servido por Rafiki AI en ambos niveles) |
| Tipos de cuantizacion | bfloat16 (nivel estandar); FP8 (nivel grande); no se mencionan otras cuantizaciones |
| Idiomas soportados | kiswahili (sw), ingles (en), frances (fr) |
| Licencia | Apache-2.0 (segun las tarjetas de los modelos); el texto de esta tarjeta tambien se publica bajo Apache-2.0 por PANEOTECH PTY LTD |
| Formato de pesos | no disponible en esta tarjeta (los pesos se descargan de las paginas de Qwen3-8B y Qwen3.5-27B) |

## Arquitectura y entrenamiento

La tarjeta no aporta informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento de Qwen3-8B o Qwen3.5-27B: no indica si son transformers densos o MoE, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo RLHF o DPO. Toda esa informacion se delega a las tarjetas originales del equipo Qwen de Alibaba Cloud.

Lo que si documenta la tarjeta es el modo de despliegue: ambos modelos se sirven con vLLM sobre GPUs de un socio, con revisiones de pesos fijadas a un commit concreto (`b968826d` para Qwen3-8B y `81a287ca` para Qwen3.5-27B), en precision bfloat16 para el nivel estandar y FP8 para el nivel grande. El modo de razonamiento (thinking mode) se desactiva en la ruta del gateway y en la prueba de humo. El kit solo admite pesos Apache-2.0 o MIT fijados a commit.

## Capacidades

- Generacion de texto en kiswahili, ingles y frances, con un contexto servido de 32.768 tokens.
- Razonamiento y generacion de codigo: capacidades propias de la familia Qwen, aunque la tarjeta no las detalla ni las evalua.
- Modo de razonamiento (thinking mode) presente en los modelos, pero desactivado por Rafiki AI en la ruta del gateway y en la prueba de humo.
- Uso orientado a agentes: la tarjeta menciona "agent test suites" como requisito previo al uso con clientes.
- Hosting con residencia de datos por pais: cada modelo se etiqueta con su pais y un espacio de trabajo fijado a un pais solo usa los modelos de ese pais (falla en cerrado en lugar de enviar el prompt al extranjero).
- Sin registro de prompts ni envio de estadisticas de uso en la configuracion de despliegue.
- No se documentan capacidades multimodales (vision, audio) ni tool calling o function calling en la informacion disponible.

## Casos de uso

- Atencion al cliente en kiswahili: la tarjeta apunta al nivel grande (Qwen3.5-27B) como el que se espera que sea suficiente para servicio al cliente en kiswahili, con conversaciones multi-turno de hasta 32.768 tokens de contexto.
- Hosting con soberania de datos para clientes que exigen procesamiento en un pais concreto: los modelos se sirven en GPUs de un socio dentro del pais, con etiqueta de pais y espacios de trabajo que fallan en cerrado si no hay modelo local.
- Despliegue de agentes sobre el modelo: Rafiki Studio (studio.rafikiai.io) permite construir agentes; ambos niveles pasan por pruebas de humo y suites de agentes antes de atender clientes.
- Procesamiento en ingles y frances como idiomas secundarios: la tarjeta declara sw, en y fr, lo que cubre mercados africanos con esos tres idiomas oficiales o de trabajo.
- Escenarios con presupuesto de 24 GB de VRAM por GPU: el nivel estandar (Qwen3-8B en bfloat16) cabe en una sola tarjeta L4, A10G o RTX 4090, adecuado para cargas de menor exigencia o entornos de prueba.
- Escenarios con presupuesto de 48 GB de VRAM: el nivel grande (Qwen3.5-27B en FP8) cabe en una L40S o A6000, o en dos tarjetas de 24 GB.
- Evaluacion interna de modelos abiertos para lenguas africanas: el dataset african-language-open-models indexa los modelos abiertos que Rafiki AI usa o ha revisado para lenguas africanas, util como referencia para terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que no hay mediciones propias de calidad en kiswahili: antes de cualquier uso con clientes, cada modelo debe superar una prueba de humo en la GPU del socio con 10 prompts (5 en kiswahili y 5 en ingles) que comprueban palabras esperadas, idioma de la respuesta y latencia, con al menos 8 de 10 aprobados, mediana inferior a 4 s y percentil 95 inferior a 12 s. Los resultados se anadiran a la tarjeta cuando existan.

## Requisitos de hardware

- Nivel estandar (Qwen3-8B, bfloat16): una GPU de 24 GB (L4, A10G o RTX 4090).
- Nivel grande (Qwen3.5-27B, FP8): una GPU de 48 GB (L40S o A6000), o dos GPUs de 24 GB.
- Cabe en GPU consumer: si, el nivel estandar en una RTX 4090 de 24 GB; el nivel grande no cabe en una sola tarjeta consumer de 24 GB y requiere dos.
- Despliegue: vLLM, tal como indica la tarjeta, sobre GPUs de un socio, en direccion privada, con clave en cada llamada, sin registro de prompts y sin estadisticas de uso.
- Latencia objetivo de la prueba de humo: mediana inferior a 4 s y percentil 95 inferior a 12 s.
- Throughput estimado: no disponible.
- Nota de estado: el kit esta construido y probado sin GPU; ningun socio esta ejecutando todavia estos modelos para clientes.
- Ruta alternativa: Qwen3.5-27B tambien es accesible a traves del gateway de Rafiki AI mediante la API internacional de Alibaba Cloud (endpoint de Singapur), pero esa ruta esta etiquetada como "modelo abierto" y no como procesamiento dentro del pais.

## Comparativa con modelos similares

| Criterio | Qwen3-8B (nivel estandar) | Qwen3.5-27B (nivel grande) | Ruta API internacional (Alibaba Cloud, Singapur) |
|---|---|---|---|
| Desarrollador | Equipo Qwen, Alibaba Cloud | Equipo Qwen, Alibaba Cloud | Alibaba Cloud |
| Parametros | 8B | 27B | No disponible |
| Precision | bfloat16 | FP8 | No disponible |
| Contexto servido | 32.768 tokens | 32.768 tokens | No disponible |
| GPU necesaria | 1x 24 GB (L4, A10G, RTX 4090) | 1x 48 GB (L40S, A6000) o 2x 24 GB | Infraestructura del proveedor |
| Licencia | Apache-2.0 | Apache-2.0 | No aplica (servicio) |
| Procesamiento en pais | Si (GPU de socio local) | Si (GPU de socio local) | No (Singapur) |
| Calidad en kiswahili medida | No medida; se espera mas debil | No medida; se espera adecuada para atencion al cliente | No medida |

La tarjeta no incluye comparaciones con modelos de terceros (Llama, Mistral, etc.) ni datos de rendimiento frente a ellos; no disponible.

## Limitaciones y advertencias

- No hay mediciones propias de calidad en kiswahili: la eleccion de niveles se baso en tamano, licencia y ajuste a GPU, no en una puntuacion de kiswahili.
- Se espera que el modelo de 8B sea mas debil en kiswahili que el de 27B o que modelos hospedados grandes; el nivel grande es el previsto para servicio al cliente en kiswahili.
- "Dentro del pais" significa que el modelo se ejecuta en el pais, pero las llamadas pasan por el gateway de Rafiki AI en Sudafrica y las conversaciones se almacenan en servidores de Rafiki AI en Sudafrica. La tarjeta pide decir "procesado en <pais>" y nunca "nunca sale de <pais>".
- El hardware es del socio: el tiempo de actividad y la ubicacion del centro de datos dependen del contrato con el socio.
- Estado no en produccion (26 de diciembre de 2026): el kit funciona sin GPU y ningun socio esta sirviendo estos modelos a clientes.
- Riesgo de alucinacion y sesgos: no documentado en la tarjeta; no disponible.
- Restricciones de licencia: los pesos se rigen por Apache-2.0 segun las tarjetas de Qwen; el kit de Rafiki AI solo admite pesos Apache-2.0 o MIT fijados a commit. El texto de esta tarjeta tambien es Apache-2.0.
- El modo de razonamiento (thinking mode) se desactiva en la ruta del gateway; no se documenta el efecto de esa desactivacion en la calidad.
- Este repositorio no contiene pesos: cualquier uso requiere descargar los modelos de sus paginas originales y cumplir sus licencias y tarjetas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rafiki-ai-paneotech/qwen-in-country-in-rafiki-ai
- Modelo Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Despliegue de agentes en Rafiki AI: https://rafikiai.io/platform/deployment.html
- Rafiki Studio: https://studio.rafikiai.io
- Dataset african-language-open-models: https://huggingface.co/datasets/rafiki-ai-paneotech/african-language-open-models
- Los resultados de busqueda web proporcionados (videos de YouTube, articulos de Wikipedia sobre Rafiki) no guardan relacion con este modelo y se descartan.
