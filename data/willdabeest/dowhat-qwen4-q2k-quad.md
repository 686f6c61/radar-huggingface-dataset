# willdabeest/dowhat-qwen4-q2k-quad

## Resumen

`willdabeest/dowhat-qwen4-q2k-quad` es un archivo de transporte sin pérdida de los 104 tensores Q2_K correspondientes a expertos enrutados (routed experts) extraídos de una cuantización GGUF de Qwen4-35B-A3B publicada por bartowski. No es un modelo entrenado por el autor del repositorio: el modelo original pertenece a Qwen y la cuantización de origen la produjo bartowski. El repositorio redistribuye esos tensores con una codificación distinta y un índice de rangos propios ("DoWhat Tensors"), de modo que cada fotograma decodificado es idéntico byte a byte al tensor de origen.

Su relevancia es auxiliar: sirve como dato complementario para clientes compatibles con el formato DoWhat, no como checkpoint autocontenido para inferencia convencional. El tamaño del repositorio es de 8,3 GB y la licencia declarada es Apache-2.0. El modelo base, Qwen4-35B-A3B, es una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos, según la denominación del propio identificador.

Conviene señalar que la información disponible procede de la model card y de los metadatos del repositorio; no hay pipeline declarado, no se listan idiomas y no se han publicado benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) del modelo base Qwen4-35B-A3B; el repositorio distribuye 104 tensores Q2_K de expertos enrutados |
| Parametros totales | 35B (modelo base, según el identificador Qwen4-35B-A3B) |
| Parametros activos | 3B aproximados (modelo base, según el identificador Qwen4-35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K (expertos enrutados); el repo aplica una codificación de transporte DoWhat sobre ellos |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Archivo DoWhat Tensors con índice de rangos (codificación de transporte); el origen es GGUF de bartowski |

## Arquitectura y entrenamiento

El objeto de este repositorio no es un modelo completo, sino un subconjunto de tensores: los 104 tensores Q2_K de expertos enrutados del GGUF de Qwen4-35B-A3B cuantizado por bartowski (revisión `beca70cfdea28322e3ed11e224848936fb0ccfc6`). El modelo base es una mezcla de expertos de 35B parámetros totales y 3B activos. El archivo cambia la codificación de fichero y el índice de rangos mediante el esquema DoWhat Tensors; la decodificación debe reproducir cada tensor de forma byte a byte idéntica al original.

No se especifican datos de entrenamiento, composición del dataset, técnicas de alineamiento (RLHF, DPO) ni innovaciones de inferencia en la información disponible. El repositorio solo documenta la trazabilidad del checkpoint de origen mediante el SHA-256 `0a98f11243e76e070c462fd51d9abec300c39e03c13f0cb3010ae990b6d35bb9`.

## Capacidades

- Almacenamiento y transporte sin pérdida de expertos enrutados Q2_K para clientes compatibles con DoWhat Tensors.
- Verificación de integridad mediante el SHA-256 del checkpoint de origen.
- No incorpora capacidad de generación de texto por sí mismo: requiere el resto de pesos del modelo base y un cliente que decodifique el formato.
- Soporte de tool calling, función calling y razonamiento multietapa: heredado del modelo base en caso de reconstruirse el checkpoint completo, pero no disponible directamente en este repositorio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Reconstrucción de un checkpoint GGUF completo: combinando estos 104 tensores con el resto de rangos servidos por el publicador original del GGUF, un cliente compatible puede restaurar el modelo Qwen4-35B-A3B cuantizado a Q2_K.
- Distribución eficiente de rangos de expertos: el formato de archivo permite servir únicamente el subconjunto de tensores necesarios para un rango determinado.
- Verificación de integridad de cuantizaciones: la promesa de identidad byte a byte permite auditar que una recodificación no ha modificado los pesos.
- Espejo y archivado de artefactos de cuantización: el repositorio de 8,3 GB actúa como réplica con índice de rangos propio frente a la publicación de bartowski.
- Investigación sobre formatos de transporte de pesos cuantizados: permite comparar overhead de codificación y recuperación sobre tensores Q2_K reales de un MoE.
- Integración en pipelines de despliegue con clientes DoWhat: como dato auxiliar cargado bajo demanda por un cliente que entienda el índice de rangos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 8,3 GB en disco; el espacio en memoria dependerá de si el cliente decodifica los tensores en memoria o los vuelca a disco.
- No es una cuantización completa: los requisitos de VRAM para inferencia corresponden al checkpoint GGUF completo de Qwen4-35B-A3B en Q2_K y no se pueden derivar de este archivo aislado.
- GPU recomendadas: no disponible para el archivo auxiliar; para el modelo base dependerá del tamaño total de 35B parámetros con 3B activos y de la cuantización empleada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: cliente compatible con DoWhat Tensors; el modelo base de origen se sirve vía llama.cpp o entornos compatibles con GGUF, aunque no se detallan en la información suministrada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Naturaleza |
|---|---|---|---|---|
| willdabeest/dowhat-qwen4-q2k-quad | 35B totales / 3B activos (modelo base) | No disponible | Apache-2.0 | Archivo auxiliar de 104 tensores Q2_K de expertos enrutados |
| bartowski/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | No disponible | No disponible en la información proporcionada | Cuantización GGUF completa del modelo base |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible en la información proporcionada | Modelo original del publicador |

No se dispone de datos de parámetros, contexto, rendimiento ni licencia de otros modelos comparables más allá de los indicados.

## Limitaciones y advertencias

- No es un modelo autocontenido: no puede ejecutarse sin el resto de rangos del GGUF de bartowski y sin un cliente compatible con DoWhat Tensors.
- Dependencia de una revisión concreta del GGUF de origen (`beca70cfdea28322e3ed11e224848936fb0ccfc6`); si esa revisión cambia o desaparece, la reconstrucción puede verse afectada.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria de la integridad de la recodificación.
- No se han publicado evaluaciones de rendimiento ni verificaciones externas de la equivalencia byte a byte.
- La licencia Apache-2.0 se aplica a los ficheros del repositorio; conviene verificar la licencia del modelo base y de la cuantización de bartowski antes de uso comercial.
- No hay información sobre idiomas, contexto o sesgos heredados del modelo base.
- La información del modelo base es escasa en la ficha proporcionada: no se documentan tamaño de contexto ni datos de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/willdabeest/dowhat-qwen4-q2k-quad
- Cuantización GGUF de origen (bartowski): https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF/tree/beca70cfdea28322e3ed11e224848936fb0ccfc6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
