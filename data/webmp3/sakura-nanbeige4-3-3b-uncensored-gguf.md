# webmp3/Sakura-Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

Sakura-Nanbeige4.3-3B-Uncensored-GGUF es una cuantización comunitaria en formato GGUF del modelo Nanbeige4.3-3B, publicada por el usuario webmp3. No se trata de una conversión directa de los pesos originales, sino de una recuantización realizada a partir de una versión ya cuantizada (Q8_0) y previamente "abliterated" (sin censura) publicada por barozp. El modelo base, Nanbeige4.3-3B, es un transformer de aproximadamente 4.170 millones de parámetros desarrollado por Nanbeige, orientado a conversación y con soporte para inglés y chino.

La relevancia de esta ficha radica en que ofrece una vía de despliegue ligera (entre 1,8 GB y 3,0 GB según cuantización) para ejecutar un modelo conversacional de tamano medio en hardware de consumo, con la particularidad de haber sido modificado para reducir los rechazos de peticiones. Es importante subrayar que el autor de esta cuantización no aporta mediciones propias de calidad, perplejidad ni benchmarks, y que la recuantización sobre un GGUF ya cuantizado puede acumular error adicional.

La licencia declarada es Apache 2.0, heredada del modelo original, y los pesos se distribuyen exclusivamente en formato GGUF para su uso con llama.cpp, LM Studio u Ollama. La arquitectura interna se identifica como `nanbeige`, y el contexto de despliegue recomendado en la model card es de 8192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (identificador `nanbeige` en llama.cpp) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de despliegue de la model card; no se confirma el maximo nativo) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors solo en el modelo base original) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 4.170 millones de parametros con arquitectura identificada como `nanbeige`. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card de esta cuantizacion no incluye informacion sobre el proceso de entrenamiento del modelo base.

La innovacion tecnica destacable de esta publicacion no esta en la arquitectura, sino en el pipeline de cuantizacion: se parte de un GGUF Q8_0 ya modificado (version abliterated de barozp) y se recuantiza a Q2_K, Q3_K_M, Q4_K_M y Q5_K_M mediante presets de llama.cpp, sin calibracion con matriz de importancia. El autor advierte explicitamente de que recuantizar una fuente ya cuantizada puede anadir error. Los tensores de normalizacion se mantienen en F32 (45 tensores) en todas las variantes, y cada archivo mezcla tipos (por ejemplo, Q4_K_M contiene 135 tensores Q4_K y 21 Q6_K). Se verifico la estructura GGUF y se realizo una prueba de inferencia real con cada archivo en la build `b13111-218c576c8` de llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento general y respuesta a instrucciones, heredado del modelo base Nanbeige4.3-3B.
- Modo "uncensored": segun el autor de la version abliterated, rechaza muchas menos peticiones que el original; esta afirmacion no ha sido medida por el autor de esta cuantizacion.
- Compatibilidad con endpoints OpenAI a traves de `llama-server` (`/v1`).
- Ejecucion local en CPU y GPU mediante llama.cpp, LM Studio y Ollama.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un asistente conversacional en equipos de gama media: con la variante Q4_K_M (2,6 GB) el modelo cabe en GPUs de consumo con 6-8 GB de VRAM y permite conversaciones multi-turno con contexto de hasta 8192 tokens.
- Prototipado rapido de chatbots en ingles o chino: la integracion con `llama-server` expone una API compatible con OpenAI, lo que facilita conectar el modelo a frameworks existentes sin reescribir el codigo de cliente.
- Investigacion sobre alineacion y censura: al ser una version abliterated, sirve para estudiar como la eliminacion de rechazos afecta al comportamiento del modelo en dominios sensibles, comparandolo con el original.
- Pruebas de cuantizacion y evaluacion de degradacion: las cuatro variantes permiten medir el impacto de la recuantizacion (Q2_K frente a Q5_K_M) en la calidad de las respuestas sobre el mismo modelo base.
- Generacion de texto creativo sin restricciones en entornos controlados: la reduccion de rechazos resulta util para escritura de ficcion o guiones donde el modelo original bloquearia contenido.
- Educacion y experimentacion con LLM en local: el tamano reducido (desde 1,8 GB en Q2_K) permite ejecutar el modelo en portatiles sin GPU dedicada mediante llama.cpp u Ollama, ideal para aprender el flujo de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no reclama ninguna puntuacion de codigo, perplejidad o calidad salvo que se liste un valor medido, y no se lista ninguno.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB (Q2_K), 2,5 GB (Q3_K_M), 3,0 GB (Q4_K_M) y 3,5 GB (Q5_K_M), sumando el peso del archivo y el contexto de 8192 tokens.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o A100 pueden ejecutarlo sin problemas, aunque el modelo no aprovecha el exceso de VRAM.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio y Ollama. Se requiere una build de llama.cpp que soporte la arquitectura `nanbeige` (probado con `b13111-218c576c8`).
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Sakura-Nanbeige4.3-3B-Uncensored-GGUF | 4,17 B | 8192 (despliegue) | en, zh | apache-2.0 | GGUF |
| Nanbeige/Nanbeige4.3-3B (original) | 4,17 B | no disponible | en, zh | apache-2.0 | safetensors |
| barozp/Nanbeige4.3-3B-Uncensored-GGUF | 4,17 B | no disponible | en, zh | apache-2.0 | GGUF (Q8_0) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de otros autores, por lo que la comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- La recuantizacion se realizo sobre un GGUF Q8_0 ya cuantizado y sin calibracion con matriz de importancia, lo que puede acumular error respecto a una cuantizacion desde los pesos originales.
- La condicion "uncensored" o abliterated no ha sido medida por el autor de esta cuantizacion; se desconoce el grado real de reduccion de rechazos y su efecto en la calidad general.
- Riesgo de alucinacion inherente a un modelo de 4B parametros; no se han publicado evaluaciones de fidelidad.
- Soporte limitado a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- La longitud de contexto de 8192 tokens es el valor usado en el ejemplo de despliegue, no necesariamente el maximo nativo del modelo base.
- Aunque la licencia es Apache 2.0, el contenido generado por una version sin censura puede incumplir normativas o politicas de uso en productos comerciales; se recomienda revision legal antes de produccion.
- Requiere una build reciente de llama.cpp con soporte para la arquitectura `nanbeige`; versiones antiguas o herramientas que no la reconozcan fallaran al cargar el modelo.
- El autor no ha probado el modelo en LM Studio ni en Ollama, solo en llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Version abliterated de origen: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-GGUF
- Model card de la version abliterated en el commit referenciado: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-GGUF/blob/1acd2902c78a9af63cc4c2f9bb2b072a952e8b1b/README.md
