# V3sr/GLM-5.4-DFlash2-chonk-GGUF

## Resumen

GLM-5.4-DFlash2-chonk-GGUF es una cuantizacion en formato GGUF del drafter DFlash2 de 5 capas, desarrollada por V3sr a partir de los pesos de Inferact/GLM-5.4-DFlash2 (derivado a su vez de zai-org/GLM-5.4). No es un modelo generador autonomo: es un componente auxiliar para decodificacion especulativa que debe emparejarse con el modelo objetivo V3sr/GLM-5.4-chonk-GGUF para acelerar la inferencia.

El modelo cuenta con aproximadamente 1.921 millones de parametros totales segun los metadatos del Hub y una arquitectura especifica de drafter (`arch=dflash`) con `block_size=8` y cinco capas objetivo (`target_layer_ids=[82,88,94,100,106]`). Se distribuye en tres cuantizaciones (Q4_K_M, Q8_0 y BF16) con tamanos de 1,05 GiB, 1,91 GiB y 3,67 GiB respectivamente, lo que permite encajar el drafter junto al modelo objetivo en GPUs de 24 GB.

Su relevancia actual radica en que la decodificacion especulativa es una de las tecnicas mas efectivas para reducir la latencia de generacion en modelos grandes, y esta publicacion ofrece pesos pre-cuantizados compatibles con chonk.cpp, lista para su uso en entornos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 drafter (5 capas, `arch=dflash`) para decodificacion especulativa |
| Parametros totales | 1.921.442.432 (aprox. 1,92B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo objetivo) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16 |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (81 tensores) |

Parametros de configuracion del drafter:

| Parametro | Valor |
|---|---|
| `block_size` | 8 |
| `target_layer_ids` | [82, 88, 94, 100, 106] |
| `mask_token_id` | 154856 |
| Modelo base | Inferact/GLM-5.4-DFlash2 |
| Modelo objetivo recomendado | V3sr/GLM-5.4-chonk-GGUF |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa de arquitectura DFlash2, compuesto por cinco capas que se anclan a las capas 82, 88, 94, 100 y 106 del modelo objetivo GLM-5.4. Opera con un tamano de bloque de 8 tokens y utiliza un token mascara con identificador 154856. El GGUF resultante contiene 81 tensores y sigue la etiqueta de arquitectura `arch=dflash`.

Los pesos provienen de Inferact/GLM-5.4-DFlash2, derivado de zai-org/GLM-5.4. La informacion disponible no detalla el proceso de entrenamiento del drafter (numero de tokens, composicion del dataset ni si se empleo destilacion o RLHF). La cuantizacion a GGUF (Q4_K_M, Q8_0 y BF16) la ha realizado V3sr para su uso con chonk.cpp, un runtime derivado que soporta la arquitectura DFlash.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa, proponiendo bloques de hasta 8 tokens que el modelo objetivo verifica.
- Aceleracion de la inferencia del modelo objetivo GLM-5.4-chonk-GGUF, reduciendo la latencia por token.
- Compatibilidad con el runtime chonk.cpp (formato GGUF, 81 tensores).
- No es un modelo autonomo: no tiene capacidades propias de generacion, razonamiento, codigo, vision ni tool calling; hereda las del modelo objetivo con el que se empareja.
- Idiomas soportados: no disponibles de forma explicita; depende del modelo objetivo.

## Casos de uso

- Inferencia local en GPU de consumo: emparejar el drafter Q4_K_M (1,05 GiB) con GLM-5.4-chonk-GGUF en una GPU de 24 GB para reducir la latencia de generacion manteniendo el modelo objetivo cuantizado en la misma GPU.
- Servidores de baja latencia: usar el drafter Q8_0 (1,91 GiB) cuando se dispone de VRAM suficiente y se prioriza la tasa de aceptacion de tokens especulados sobre el ahorro de memoria.
- Evaluacion y desarrollo de la tecnica DFlash: el BF16 (3,67 GiB) permite reproducir el comportamiento del drafter sin perdida de cuantizacion en experimentos controlados.
- Integracion en pipelines con chonk.cpp: desplegar el par drafter + modelo objetivo para aplicaciones interactivas (chat, asistencia) donde la latencia por token es el cuello de botella.
- Experimentacion con decodificacion especulativa en investigacion: permite comparar configuraciones de `block_size` y `target_layer_ids` sin reentrenar el drafter.
- Produccion con restricciones de licencia permisivas: la licencia MIT del repositorio facilita su inclusion en productos comerciales, siempre que se respeten los terminos del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta tasas de aceptacion, aceleracion (speedup) ni comparativas de rendimiento.

## Requisitos de hardware

- VRAM del drafter: 1,05 GiB (Q4_K_M), 1,91 GiB (Q8_0) y 3,67 GiB (BF16), que deben sumarse a la VRAM del modelo objetivo.
- El autor recomienda, en una GPU de 24 GB, empezar con Q4_K_M (1,05 GiB) o Q8_0 (1,91 GiB).
- Cabe en GPUs de consumo como la RTX 4090 (24 GB) junto a un modelo objetivo cuantizado; en GPUs de menor VRAM dependera del tamano del modelo objetivo.
- GPUs recomendadas: no especificadas en la informacion disponible (A100, H100, RTX 4090 no mencionadas explicitamente; solo referencia generica a 24 GB).
- Despliegue: chonk.cpp (runtime indicado en la model card, con hilo de discusion especifico). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Funcion | Disponibilidad |
|---|---|---|---|---|---|
| V3sr/GLM-5.4-DFlash2-chonk-GGUF | 1,92B | No disponible | MIT | Drafter especulativo para GLM-5.4-chonk-GGUF | GGUF en Hugging Face |
| Inferact/GLM-5.4-DFlash2 | No disponible | No disponible | No disponible | Drafter original (fuente de esta cuantizacion) | Hugging Face |
| zai-org/GLM-5.4 | No disponible | No disponible | No disponible | Modelo objetivo | Hugging Face |

No se han identificado en la informacion disponible otros drafters de decodificacion especulativa comparables para incluir en la tabla.

## Limitaciones y advertencias

- Es un componente auxiliar: no puede usarse de forma autonoma sin emparejarlo con V3sr/GLM-5.4-chonk-GGUF; los resultados sin modelo objetivo son invalidos.
- La idoneidad depende de la compatibilidad exacta con el modelo objetivo (mismos `target_layer_ids` y `mask_token_id`); usar otro modelo puede degradar o anular la aceleracion.
- Riesgo de alucinacion: no aplica de forma directa al drafter, pero los tokens propuestos se verifican contra el modelo objetivo; un drafter mal calibrado reduce la tasa de aceptacion y puede incluso aumentar la latencia.
- Licencia MIT en este repositorio, pero deben respetarse los terminos del modelo base Inferact/GLM-5.4-DFlash2 y zai-org/GLM-5.4 (la model card remite a `LICENSE`).
- No se documentan sesgos, idiomas ni contexto maximo; estos dependen del modelo objetivo.
- Repositorio con pocas descargas (1258) y 1 like; el soporte de chonk.cpp es un ecosistema emergente sin garantias de estabilidad en produccion.
- Los checksums SHA-256 estan incluidos en la model card para verificar la integridad de los archivos descargados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/V3sr/GLM-5.4-DFlash2-chonk-GGUF
- Modelo base del drafter: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- Modelo base original: https://huggingface.co/zai-org/GLM-5.4
- Modelo objetivo recomendado: https://huggingface.co/V3sr/GLM-5.4-chonk-GGUF
- Runtime chonk.cpp: https://github.com/V3sr/chonk.cpp
- Discusiones de chonk.cpp: https://github.com/V3sr/chonk.cpp/discussions/18
- Contacto del autor: andy@v3sr.ca
